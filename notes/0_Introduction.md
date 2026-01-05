# Introduction

---

## Available Variables from Self-Report Questionnaire:

- **`<u>`Relationship Q `</u>`**: scores range [1 - 7] with n=1 per dimension.
  Considered a categorical measure. It is weak because of low sampling and potential overlap/tied scores. It also ignores the most popularly recognized 2-dimensional approach to attachment analysis via the ECR.
  ⤷ **Can be ignored from the paper** **or included in additional analysis.**
  `<span style="color: red">`**⤷ Deviates quite a bit from the ECR suggesting it is not measuring the same things.**
- **`<u>`Behavioural Inhibition & Activation Scales `</u>`**: scores range  [1 - 4]

  - Drive (n=4) //  tendency to work towards goals and pursue them persistently.
  - Fun Seeking (n=4) // tendency to seek out new and exciting experiences
  - Reward responsiveness (n=5) // positive emotional and motivational response to receiving a reward
  - Inhibition (n=7) // works in opposition to reward-seeking behavior that responds to threats, punishment, and non-reward

  `<span style="color: red">`**⤷ Not the target of our study but may be interesting to assess relationships to CECA**
- **`<u>`Barret's Impulsiveness Scale `</u>`**: scores range [1 - 4]

  - Motor Impulsiveness (n=11)
  - Cognitive Impulsiveness (n=8)
  - Non-Planning Impulsiveness (n=11)

  `<span style="color: red">`**⤷ Not the target of our study but may be interesting to assess relationships to CECA**
- **`<u>`Rosenberg Self-Esteem Scale (RSE)`</u>`**: scores range [1 - 4] (n=10) to yield a final score.
  The RSE consists of 10-items that assess explicit global self-esteem (i.e., feelings of self-worth). This measure contains five positively worded and five negatively worded items. The measure has demonstrated convergent, discriminant, and predictive validity and high reliability in various studies.
  `<span style="color: green">`**⤷ Highly related to adult attachment so it should be included in the statistical tests.**
- **`<u>`Cognitive Style Questionnaire (CSQ)-Short Form `</u>`**: scores range [1 - 5] and provide  information on:

  - Internality (It is my fault if I am not in an intimate, romantic relationship)
  - Globality (The reason people reacted negatively to my talk will cause failures in all areas of my life)
  - Stability (The reason I failed to complete the work will cause similar failure in completing work in classes in the future)
  - Negative Consequences (This negative evaluation will lead to other negative things happening to me)
  - Self-worth (This person not wanting to be my friend means there is something wrong with me as a person)

  `<span style="color: green">`**⤷ These constructs can be paricularly sensitive to childhood adversity and may be related to adult attachment so it should be included in the statistical tests.**
- **`<u>`Types of Thinking Scale (CDS)`</u>`**: scores range [1 - 7] and assess tendency to make (n=10) cognitive distortions across two contexts: (1) social situations and (2) achievement situations. The measure has demonstrated excellent internal consistency (alpha = .85) and very good concurrent validity. These are:

  - Mind Reading / Catastrophizing / All or nothing thinking / Emotional reasoning / Labeling / Mental filter / Overgeneralization / Personalization / Should Statements / Minimizing or disqualifying the positive.\

  `<span style="color: orange">`**⤷ These constructs may be sensitive to childhood adversity, close interpersonal relationships, and CSQ so it does not need to be included in the statistical tests.**
- **`<u>`Experiences in Close Relationships (ECR)`</u>`**: scores range [1 - 7] and measure anxious/avoidant dimensions with power (n=18) specifically in the context of romantic relationships rather than more global personas as is seen with the RQ.

  `<span style="color: green">`**⤷ Most direct and granular measure of adult romantic attachment .**

  ***Because a lot of studies are limited by weak effects and death by a thousand p-values, I believe there may be an opportunity to strengthen our research by adopting a broader set of constructs in our analysis to help uncover more explainability in the variance of the data. Things like attachment, cognitive styles, and self-esteem are interrelated and likely to be correlated, and by accounting for all of these within a statistical web that produces odds ratios for these individually, we can possibly yield a more informative paper on the interaction of all these constructs and their possible use a therapeutic targets.***

---

## Literature Review

### Adult Attachment  Theory & Research

- Adult attachment mirrors infant attachment: The same motivational system governs both infant-caregiver and adult romantic bonds, with similar distributions of secure (60%), anxious-resistant (20%), and avoidant (~20%) patterns across the lifespan.
- Two core dimensions: Attachment-related anxiety (worrying about partner availability) and avoidance (discomfort  with intimacy) define attachment styles. Secure adults score low on both, showing greater relationship  satisfaction and stability.
- Weak childhood-to-adulthood stability: Correlations between infant and adult attachment are modest (.17-.50),
  questioning whether early experiences are deterministic or if attachment representations get "overwritten" over
  time.
- Outstanding research questions: (1) How to determine if relationships actually serve attachment functions, (2)
  whether attachment serves an evolutionary function in adults (unlike clear infant survival benefits), and (3)
  identifying factors that change attachment styles to promote security and relational well-being.

---

## Statistical Approach

1. General points:
   - Severe items (suicide attempts) left blank are assumed zero
   - Complete missing sets result in patient removal from statistical tests
   - Partial missing items should be used two-fold. Once **with** multivariate imputation and once **without** in order to assess if there is a difference between the two. If there isn't, we can include the samples that have been imputed, otherwise they must be removed!
   - For all constructs, a useful procedure for circumventing "equally weighted items" is factor analysis. We can perform FA on a set of items keeping only enough to explain >90% of variability. These should produce constructs with somewhat larger variability, better capturing what we are trying to measure.
   - Every construct should be assessed for internal consistency (Cronbach alpha >=0.75)
2. Reporting on demographics, CECA, SCID, and Constructs:
   - Chi-square tests for categorical/proportion data and ANOVA for continuous variable comparisons. We can also use a Mann-Whitney U since data is not necessarily normally distributed. See the [Stats Guide](https://biodatamining.biomedcentral.com/articles/10.1186/s13040-025-00465-6#:~:text=Mann%2DWhitney%20U%20test,-The%20Mann%2DWhitney&text=The%20test%20compares%20the%20ranks,data%20that%20violate%20parametric%20assumptions.)
   - Data will be presented in tables. No visualization required.
3. Reporting on exploratory associations between CECA, SCID, and Constructs.
   - (exploratory) Network Analysis via Pearson and Point Biserial correlations for continuous and bivariate data respectively.
     While regressions are used to ***predict*** a certain outcome (quantify the relationship), a correlation is primarily used to quickly and concisely summarize the direction and strength of 2 numerical variables. For hypothesis building, it is likely better to do correlations initially and then to visualize these networks plainly (table or graph).
4. Creating a statistical Multi-Group SEM model based on hypotheses generated from Network analysis via Mplus, lavaan, or a Bayesian library to account for low sample size.
   - To account for multiple mood groups (levels) within SEM we will need to use a **Multi Group SEM** approach. It answers the question: "does my theoretical model hold equally well across these different groups, or are there significant differences in the strength of the relationships?". An analogy is as follows. Multi-level modeling attempts to control for the effect of different schools on student performance across a region, whereas multi-group modeling attempts to compare if the structural relationships among variables is consistent or not across groups. MGSEM assesses group-specific patterns.
   - Do moderations get accounted for within SEM? --> Yes, implicitly. If two random variables (rather than fixed variables) have significant slopes/intercepts, then we can say they are being moderated by the group. To validate, we would compare the two models statistically using a Chi-Square difference test.
   - Small sample sizes can be addressed using Bayesian MLMs
   - If we wanted to go a step further we could include Sex and Perpetrator (maternal/paternal) as a random effects variable within each model to include aspects of multi-level modeling in the approach. This would elucidate if there are differences across these groups without splitting the data into further smaller groups.
   - (datacamp) **Guidelines on Centering Data**: Grand-mean centering of predictors is usually recommended to improve interpretability, especially in models with cross-level interactions. Group-mean centering can clarify within-group relationships but should be used only when those relationships are of specific interest.
   - Three criteria for establishing causation: temporal precedence, covariance, internal validity. We are not reporting causation, just relationships so we can develop an argument for specific screening measures and a causal hypothesis that can stress the importance of particular therapeutic targets (latent constructs) within particular mood groups.

---

## Presenting Results

For associations follow presentation of tables like so:
`<img src="C:\Users\Luka\AppData\Roaming\Typora\typora-user-images\image-20251105092916526.png" alt="image-20251105092916526; " style="zoom:50%;" />`

For generated models of mediation, describe the % variance that's explained as well as whether the model has been burdened with the problem of multi-collinearity. That means checking if the VIF - variance inflation factor.

For multivariate hierarchical regressions, present tables of all fitted variables as follows:
`<img src="C:\Users\Luka\AppData\Roaming\Typora\typora-user-images\image-20251105093210586.png" alt="image-20251105093210586;" style="zoom:50%;" />`
