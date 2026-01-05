"""
Statistical utility functions
"""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pingouin as pg
import scienceplots  # https://github.com/garrettj403/SciencePlots/wiki/FAQ#installing-latex
import seaborn as sns
from scipy.stats import (
    BootstrapMethod,
    MonteCarloMethod,
    boxcox,
    chi2_contingency,
    f_oneway,
    false_discovery_control,
    gaussian_kde,
    pearsonr,
    pointbiserialr,
    shapiro,
    spearmanr,
    yeojohnson,
    zscore,
)
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import PCA
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer, KNNImputer, SimpleImputer
from sklearn.linear_model import BayesianRidge
from sklearn.neighbors import LocalOutlierFactor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

# from statsmodels.api import OLS, add_constant
# from statsmodels.stats.multitest import multipletests
from tabulate import tabulate


## Display
# ===========================================================
def summarize_groups(series: pd.Series, show=False, fmt="heavy_grid"):
    counts = series.fillna("?").value_counts()
    percent = (counts / counts.sum() * 100).round(1)
    summary = pd.DataFrame({"value": counts.index, "n": counts.values, "%": percent.values})
    summary = summary.set_index("value").sort_values("%", ascending=False)

    if show:
        print(tabulate(summary, headers="keys", tablefmt=fmt), end="\n\n")  # type: ignore

    return summary


def format_pstar(p, limits=[0.05, 0.01, 0.001]):
    """
    Formats a p-value stars for display.
    """
    if pd.isna(p) or p > max(limits):
        return ""

    for ix, lim in enumerate(sorted(limits, reverse=True)):  # descending order
        if p < lim:
            return "*" * (ix + 1)

    raise Exception(f"Problem formatting pstar: p={p}, limits={limits}")


v_pstar = np.vectorize(format_pstar)

## Basic
# ===========================================================


def normalize(x, scale_to=(0, 1), likert_range=None):
    """
    Normalizes a numeric array to a specific range.
    Can also take a dataframe, which will be normalized column-wise.
    """
    # Apply column-wise if dataframe
    if isinstance(x, pd.DataFrame):
        return x.apply(lambda col: normalize(col, scale_to=scale_to, likert_range=likert_range))

    # Handle empty input
    if len(x) == 0:
        return np.array([])

    # Handle constant input
    if x.max() == x.min():
        return np.zeros_like(x)

    # Standardize datatype while preserving the original index if series was passed
    if isinstance(x, pd.Series):
        x = pd.Series(np.asarray(x, dtype=np.float64), index=x.index)
    else:
        x = pd.Series(np.asarray(x, dtype=np.float64))

    # Determine the expected min/max bounds based on likert_range or what data implies
    if likert_range is not None:
        min_, max_ = likert_range
    else:
        min_, max_ = x.min(), x.max()

    # normalize
    x_normed = (x - min_) / (max_ - min_)

    # scale to target range if specified (default=0-1)
    lbound, ubound = scale_to
    x_scaled = x_normed * (ubound - lbound) + lbound

    return x_scaled


def clip(x, rng: tuple = (0, 1)):
    """
    Clips values in x to the range defined by rng.
    """
    if not isinstance(rng, (list, tuple)) or len(rng) != 2:
        raise ValueError("Range must be a list or tuple of length 2.")
    return np.clip(x, a_min=rng[0], a_max=rng[1])


def ptiles(x, rng: tuple = (0, 101), inc: int = 1):
    """
    Computes the percentiles of a numeric array.
    """
    if len(x) == 0:
        return np.array([])

    percentiles = np.percentile(x, np.arange(rng[0], rng[1], step=inc))

    return percentiles


def zscore(x):
    """
    Computes the z-scores of a numeric array.
    """
    if not np.issubdtype(type(x), np.number):
        raise TypeError("Input x must be numeric.")

    if len(x) == 0:
        return np.array([])

    x = pd.Series(np.asarray(x, dtype=np.float64))
    z = (x - x.mean()) / x.std(ddof=0)

    return z


def transform(v: pd.Series):
    """
    Apply a normality transformation

    Example:
        x_trans, x_lam, x_method = transform(x)
        y_trans, y_lam, y_method = transform(y)
    """
    if (v <= 0).any():
        v_trans, lam = yeojohnson(v)
        method = "Yeo-Johnson"
    else:
        v_trans, lam = boxcox(v)
        method = "Box-Cox"
    return pd.Series(v_trans, index=v.index), lam, method


## Advanced
# ===========================================================


def multivariate_imputation(data):
    """
    Assumptions for using into the iterative imputer:
    - No categorical variables: only int, float, and boolean dtypes.
    - Values are normalized across all columns to 0-1.
    - Uses the most frequent strategy for initializing missing values
    - Uses BayesianRidgeRegressor for estimating missing values (on par with RandomForest regressors)
    """
    data = data.copy()
    n_missing = data.isna().sum(axis=1)  # add column for number of items imputed

    imputer = IterativeImputer(
        estimator=BayesianRidge(),
        initial_strategy="most_frequent",  # 'mean', 'median', 'most_frequent'
        imputation_order="ascending",  # start w features with fewest missing
        sample_posterior=True,
        n_nearest_features=40,
        missing_values=np.nan,
        skip_complete=False,
        add_indicator=True,
        min_value=0,
        max_value=1,
        max_iter=100,
        verbose=2,
        random_state=0,
    )
    imputed_data = imputer.fit_transform(data)
    data_imp = pd.DataFrame(imputed_data, columns=data.columns, index=data.index)
    data_imp["n_missing"] = n_missing

    return data_imp


# Class that --> preprocesses dataframe --> rotates data (PCA) --> detects outliers --> visualizes outliers


class OutlierDetector:

    def __init__(
        self,
        df,
        dataset_name,
        missing_threshold=0.5,
        n_neighbours=None,
        contamination="auto",
        rotate_orthogonal=True,
        seed=42,
    ):
        self.raw = df.copy()
        self.dataset_name = dataset_name
        self.missing_threshold = missing_threshold
        self.n_neighbours = n_neighbours
        self.contamination = contamination
        self.rotate_orthogonal = rotate_orthogonal
        self.seed = seed

        self.screen_for_missingness()
        self.preprocess_data()

    def screen_for_missingness(self):
        "Screen for missingness and keep only rows that have fewer missing features than the < missing_threshold"
        threshold = self.missing_threshold
        missing_pct = self.raw.isna().sum(axis=1) / self.raw.shape[1]
        omitted_rows = self.raw[missing_pct > threshold].copy()
        raw_reduced = self.raw.drop(omitted_rows.index)

        assert (
            len(raw_reduced) < len(self.raw) if len(omitted_rows) > 0 else True
        ), "Failed to drop the rows with substantial missing data"

        print(
            f"\nSkipping {len(omitted_rows)} rows in the '{self.dataset_name}' dataset (missing >{threshold:.1%} of data)"
        )
        print(
            f"The average missingness of the {len(raw_reduced)} remaining rows is {missing_pct[missing_pct <= threshold].mean():.2%})"
        )

        self.omitted_rows = omitted_rows
        self.raw = raw_reduced  # overwrite

    def preprocess_data(self):
        "Standardize the data that will be included in outlier detection"

        df = self.raw.copy()

        # Identify numeric and categorical columns and ensure NA -> np.nan
        num_cols = df.select_dtypes(include=np.number).columns
        df[num_cols] = df[num_cols].convert_dtypes().replace(pd.NA, np.nan)

        cat_cols = df.select_dtypes(exclude=np.number).columns
        df[cat_cols] = df[cat_cols].convert_dtypes().astype(object).replace(pd.NA, np.nan)

        # Scale and apply multivariate imputation for numeric data
        numeric_transformer = Pipeline(
            steps=[
                ("scaler", StandardScaler()),  # scale first
                (
                    "imputer",
                    IterativeImputer(  # then impute
                        initial_strategy="most_frequent",  # 'mean', 'median', 'most_frequent'
                        imputation_order="ascending",  # start w features with fewest missing
                        sample_posterior=True,
                        n_nearest_features=50,
                        missing_values=np.nan,
                        skip_complete=False,
                        add_indicator=True,
                        max_iter=10,
                        verbose=1,
                        random_state=self.seed,
                    ),
                ),
            ]
        )
        # Impute categorical data with most frequent groups and then one-hot encode them
        categorical_transformer = Pipeline(
            steps=[
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore")),
            ]
        )
        preprocessor = ColumnTransformer(
            transformers=[("num", numeric_transformer, num_cols), ("cat", categorical_transformer, cat_cols)],
            remainder="passthrough",
        )

        X = preprocessor.fit_transform(df)
        X_features = preprocessor.get_feature_names_out()
        imputed = pd.DataFrame(X, columns=X_features, index=df.index)

        # convert all missing indicators into a single boolean
        imputed_cols = get_cols(imputed, "missingindicator")
        imputed["imp_indicator"] = imputed[imputed_cols].max(axis=1)

        self.imputed = imputed.drop(columns=imputed_cols)

    def detect_outliers(self, visualize=True):
        "Detects outliers using a KNN-based (Local Outlier Factor) method."

        # Rotate the standardized data to reduce dimensionality
        ncomp = min([self.imputed.shape[1], 5])
        self.pca = PCA(n_components=ncomp, random_state=self.seed)
        self.X_pca = self.pca.fit_transform(self.imputed)

        if self.rotate_orthogonal:
            n_neighbours = ncomp  # use all PCA components
            X = np.float64(self.X_pca)
        else:
            if self.n_neighbours is None:
                print(f"Number of neighbours was unspecified. Defaulting to all variables (n={self.imputed.shape[1]})")
                n_neighbours = self.imputed.shape[1]
            else:
                n_neighbours = self.n_neighbours
            X = self.imputed

        # Nearest neighbours detector (-1 = outlier)
        self.lof = LocalOutlierFactor(
            n_neighbors=n_neighbours,
            contamination=self.contamination,
            algorithm="ball_tree",
            metric="euclidean",
            n_jobs=-1,
        )

        # Predict outlying points
        y_pred = self.lof.fit_predict(X)
        outlier_index = np.where(y_pred == -1, True, False)
        outlier_score = -self.lof.negative_outlier_factor_

        # Add outlier scores to the raw and preprocessed datasets
        self.raw["outlier"] = outlier_index
        self.raw["outlier_score"] = outlier_score
        self.imputed["outlier"] = outlier_index
        self.imputed["outlier_score"] = outlier_score
        self.outlier_ix = pd.Series(outlier_index, index=self.imputed.index)

        print(f"Detected {sum(outlier_index)} outliers -> {self.raw[self.raw.outlier].index.tolist()}")
        print()

        if visualize:
            self.visualize()

        return {
            "results": self.raw.sort_values("outlier_score", ascending=False),  # original input data
            "imputed_rows": self.imputed.sort_values("outlier_score", ascending=False),  # standardized + imputed data
            "ommitted_rows": self.omitted_rows,  # ommitted data
        }

    def visualize(self):
        "Visualizes outliers in 2D PCA space"

        plt.rcParams.update(
            {
                "font.size": 11,  # Base font size
                "axes.titlesize": 12,  # Title font size
                "axes.labelsize": 11,  # X/Y label font size
                "xtick.labelsize": 9,  # X tick font size
                "ytick.labelsize": 9,  # Y tick font size
                "legend.fontsize": 11,  # Legend font size
            }
        )

        X_pca = self.X_pca
        ncomp = X_pca.shape[1]

        outlier = self.outlier_ix.astype(bool)
        imputed = self.imputed.imp_indicator.astype(bool)

        fig, axes = plt.subplots(1, ncomp - 1, figsize=(16, 4.5))
        pairs = [(0, 1), (1, 2), (2, 3), (3, 4)][: (ncomp - 1)]

        for ax, (i, j) in zip(axes, pairs):

            # isolate the 4 types of data: inliers/outliers * complete data/imputed data
            inliers = X_pca[~outlier & ~imputed]
            inliers_imp = X_pca[~outlier & imputed]
            outliers = X_pca[outlier & ~imputed]
            outliers_imp = X_pca[outlier & imputed]

            # inliers
            ax.scatter(
                inliers[:, i],
                inliers[:, j],
                c="skyblue",
                label="Inlier",
                marker="o",
                alpha=0.6,
                s=25,
            )
            ax.scatter(
                inliers_imp[:, i],
                inliers_imp[:, j],
                c="skyblue",
                label="Inlier (imputed)",
                marker="^",
                alpha=0.6,
                s=28,
            )

            # outliers
            ax.scatter(
                outliers[:, i],
                outliers[:, j],
                c="red",
                label="Outlier",
                edgecolor="black",
                marker="o",
                alpha=0.6,
                s=28,
            )
            ax.scatter(
                outliers_imp[:, i],
                outliers_imp[:, j],
                c="red",
                label="Outlier (imputed)",
                edgecolor="black",
                marker="^",
                alpha=0.6,
                s=28,
            )

            # add the PID label for each outlier
            for pid in outlier[outlier].index:
                pca_ix = outlier.index.get_loc(pid)  # convert from PID index to absolute index which the PCA frame uses
                ax.text(
                    X_pca[pca_ix, i],
                    X_pca[pca_ix, j],
                    str(pid),
                    fontsize=9,
                    fontweight="bold",
                    color="black",
                    alpha=0.8,
                    ha="left",
                    va="top",
                )

            # configure the axes and graph
            ax.set_xlabel(f"PC{i+1}")
            ax.set_ylabel(f"PC{j+1}")
            ax.set_title(f"PC{i+1} vs PC{j+1}")
            ax.grid(True, linestyle="--", alpha=0.3)

        # Add one global legend (bottom center)
        handles, labels = axes[0].get_legend_handles_labels()
        fig.legend(handles, labels, loc="upper right", ncol=2)
        fig.suptitle(f"Outlier Detection across PCA Components ({self.dataset_name})", fontsize=12, weight="bold")
        plt.tight_layout(rect=[0, 0.05, 1, 0.95])
        plt.show()


## Visualization
# ===========================================================

palette = sns.color_palette("pastel", 3)
colors = {g: palette[i] for i, g in enumerate(["MDD", "BP1", "BP2"])}


def view_distribution(df, var: str, bw=1):
    sns.set_context(rc={"patch.linewidth": 0.5})
    fig, axes = plt.subplots(1, 3, figsize=(8, 2), dpi=220, sharex=True, sharey=True)

    for ax, mood, color in zip(axes, moodgroups, palette):
        x = df.loc[df["moodgroup"] == mood, var].dropna().astype(float)

        if len(x) and len(set(x)) > 1:
            if max(x) - min(x) > 25:
                bw = 5
            sns.histplot(x=x, binwidth=bw, kde=False, alpha=0.7, color=color, ax=ax)

        for p in ax.patches:
            # Add annotations
            height = p.get_height()
            if height > 0:
                ax.annotate(
                    f"{int(height)}",
                    (p.get_x() + p.get_width() / 2, 0.8 * height),
                    ha="center",
                    va="bottom",
                    fontsize=5,
                    color="black",
                    alpha=0.9,
                    rotation=0,
                )
            # Center the ticks on the lowest bound
            # bin_edges = [p.get_x() - p.get_width() / 2 for p in ax.patches]
            # ax.set_xticks(bin_edges)

        ax.set_title(mood, fontsize=7)
        ax.set_ylabel("n", fontsize=8)
        ax.set_xlabel("")
        ax.tick_params(axis="both", labelsize=6)  # Adjust x-axis tick labels

        if mood == "BP1":
            pretty = (
                var.replace("_", " ")
                .replace("epi", "episodes")
                .replace("adm", "admissions")
                .replace("hosp", "hospitalizations")
                .replace("dx", "Diagnoses")
                .replace("sx", "Symptoms")
                .replace("dep", "depressive")
                .replace("man", "mania")
                .replace("hypo", "hypomania")
                .replace("mix", "mixed")
                .replace("n ", "Suicide ")
                .title()
            )
            ax.set_xlabel(f"{pretty} ({var})", fontsize=9, fontweight="bold")

    plt.tight_layout()
    plt.show()

    return fig, axes


def plot_ptiles(data, var, hlines=None):

    mdd = data.mg.mdd()
    bp1 = data.mg.bp1()
    bp2 = data.mg.bp2()

    fig, ax = plt.subplots(figsize=(9, 2))

    if len(data) and var in data.columns:
        complete = data[var].dropna()
        sns.lineplot(ptiles(complete), label=f"Global (n={len(complete)})", linestyle="--", alpha=0.4)

    if len(mdd) and var in mdd.columns:
        mdd = mdd[var].dropna()
        sns.lineplot(ptiles(mdd), label=f"MDD (n={len(mdd)})", lw=2, color=palette[0])

    if len(bp1) and var in bp1.columns:
        bp1 = bp1[var].dropna()
        sns.lineplot(ptiles(bp1), label=f"BP1 (n={len(bp1)})", lw=2, color=palette[1])

    if len(bp2) and var in bp2.columns:
        bp2 = bp2[var].dropna()
        sns.lineplot(ptiles(bp2), label=f"BP2 (n={len(bp2)})", lw=2, color=palette[2])

    if hlines is not None:
        plt.hlines(hlines, 0, 100, color="gray", linestyle="--")

    plt.xlim(0, 101)
    plt.title(f"Percentiles for [{var}]")
    plt.xlabel("Percentile")
    plt.ylabel(var)

    return fig, ax


# function to compare score distributions between the calculated variables and prior known variable
# ---------------------------------------------------------------------------------------------------
def compare_scores(data: pd.DataFrame, vars: list, vcutoff: float | None = None, title: str = "", bins=20):
    """
    Compare and visualize the distribution of different variables in data.

    Parameters:
    - data (pd.DataFrame): The dataframe containing the score variables.
    - vars (list): List of column names representing the score variables to compare.
    - vcutoff (float): The cutoff value for dichotomous master.
    - title (str, optional): The title for the plot.

    Returns:
    - fig (matplotlib.figure.Figure): The figure object containing the plots.
    """
    colors = sns.color_palette("pastel")
    colors.pop(1)  # exclude pink at index 1

    fig, axs = plt.subplots(nrows=1, ncols=len(vars), figsize=(20, 3), sharex=True, sharey=True)

    plt.subplots_adjust(top=0.92)
    plt.suptitle(title, fontsize=11, fontweight="bold", fontfamily="sans-serif", y=1.02)

    xmax = data[vars].max().max()
    bins = np.arange(0, xmax + 0.1, xmax / bins)

    for i, (var, color) in enumerate(zip(vars, colors)):

        # plot the original data for overlay
        _ = sns.histplot(
            data[vars[0]],
            bins=bins,
            alpha=0.1,
            ax=axs[i],
            label=vars[0],
            color="black",
            edgecolor="black",
            linewidth=1,
            linestyle="--",
        )

        # plot the current master with data labels
        tmp = sns.histplot(data[var], bins=bins, alpha=0.5, ax=axs[i], label=var, color=color)
        tmp.bar_label(tmp.containers[1], padding=2, color=color, fontsize=8, fontweight="bold")  # type: ignore
        del tmp

        if i > 0:
            axs[i].legend()
        axs[i].set_ylabel("")
        axs[i].set_xlabel(var)
        axs[i].tick_params(axis="x", which="major", length=6, width=1.5, direction="inout")
        axs[i].set_xlim(0, xmax + 0.05)

        # add a cutoff line for dichotomous master and clean up the graph
        if vcutoff is not None:
            axs[i].axvline(vcutoff, ymax=50, color="red")

        if i == len(vars) - 1:
            axs[i].set_xticks(np.linspace(0, xmax, 11))

    return fig, axs

    return fig, axs
