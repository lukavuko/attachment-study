"""
File for storing variable collections
"""

import numpy as np

# These are the SPSS label values extracted from prs.read_sav() metadata.
# Most are kept the same except for some likert scales which were normalized to a 0-1 scale.
SPSS_label_values = {
    # DEMOGRAPHIC
    # ================================================================
    "sex": {
        1.0: "male",
        2.0: "female",
    },
    "marital": {
        1.0: "MARRIED/COMMON-LAW",
        2.0: "WIDOWED",
        3.0: "DIVORCED/ANNULLED",
        4.0: "SEPARATED",
        5.0: "NEVER MARRIED/SINGLE",
    },
    "MarStat_re": {1.0: "MARRIED", 2.0: "WIDOWED/DIVORCED/SEPARATED", 3.0: "NEVER MARRIED/SINGLE"},
    "living_with": {
        0.0: "Alone",
        1.0: "With partner/spouse and children",
        2.0: "With partner/spouse only",
        3.0: "With children only",
        4.0: "Parents",
        5.0: "Other relatives",
        6.0: "Friends/roommates",
        7.0: "Group home/foster home",
        8.0: "Other",
    },
    "LivWi_re": {
        0.0: "Alone",
        1.0: "With parner and children",
        2.0: "With partner only",
        3.0: "With children only/parents or other relatives",
        4.0: "Other",
    },
    "education": {
        1.0: "Grade 6 or less",
        2.0: "Grade 7 to 12 Did not graduate HS",
        3.0: "Graduated HS",
        4.0: "Part college",
        5.0: "Graduated 2-year college",
        6.0: "Graduated 4-year college",
        7.0: "Part graduate/pro school",
        8.0: "Completed graduate/pro school",
    },
    "Edu_di": {
        1.0: "None/Some post-secondary education",
        2.0: "Completed post-secondary education",
    },
    "education_cont": {
        1.0: "Part/completed highschool",
        2.0: "part college",
        3.0: "completed 2-yr college",
        4.0: "completed 4-yr/part grad school.",
        5.0: "completed grad school",
    },
    "occupation": {
        0.0: "Executive/Professional",
        1.0: "Administrative",
        2.0: "Technical/Clerical",
        3.0: "Skilled laborer",
        4.0: "Unskilled laborer",
        5.0: "Homemaker",
        6.0: "Student",
        7.0: "Other",
    },
    "Occ_re": {
        0.0: "Administrative/Executive",
        1.0: "Technical/Clerical/Skilled Labor",
        2.0: "Unskilled labor/Homemaker",
        3.0: "Student",
        4.0: "Other",
    },
    # SCID
    # ================================================================
    "moodgroup": {
        1.0: "MDD",
        2.0: "BP1",
        3.0: "BP2",
    },
    "dx_mdd": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "MDDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "MDE_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "dx_dysthymia": {
        0.0: "no",
        1.0: "yes",
    },
    "AODys": {
        1.0: "Early onset (<21)",
        2.0: "Late onset (21+)",
    },
    # ================================================================
    "MDDepMood": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDLossInt": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MD_core": {
        0.0: "no",
        1.0: "yes",
    },
    "MDDecrApp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDIncrApp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDAppChange": {
        0.0: "no",
        1.0: "yes",
    },
    "MDInsom": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDHyperSom": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDSlpChange": {
        0.0: "no",
        1.0: "yes",
    },
    "MDIncrAgit": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDDecrAgit": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDAgitChange": {
        0.0: "no",
        1.0: "yes",
    },
    "MDFatig": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDWorth": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDGuilt": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDWorthOrGuilt": {
        0.0: "no",
        1.0: "yes",
    },
    "MDConc": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDIndec": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDConcChange": {
        0.0: "no",
        1.0: "yes",
    },
    "MDSI": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDSP": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDSA": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "MDSuicidality": {
        0.0: "no",
        1.0: "yes",
    },
    "MD5Sx": {
        0.0: "no",
        1.0: "yes",
    },
    "MDE4orMoreSx": {
        0.0: "no",
        1.0: "yes",
    },
    "impairment_mdd": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "episodes_mdd_ord": {
        1.0: "1-3 episodes",
        2.0: "4-20 episodes",
        3.0: ">25 episodes",
    },
    # ================================================================
    "dx_bp1": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "BP1Dx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "dx_bp2": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "BP2Dx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "BPEleMood": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BPIrrMood": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BP_core": {
        0.0: "no",
        1.0: "yes",
    },
    "BPIncrSelfEst": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BPDecrSlp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BPIncrTalk": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BPRacTh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BPDistr": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BPIncrAct": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BPIncrAgit": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BPActORAgit": {
        0.0: "no",
        1.0: "yes",
    },
    "BPRiskAct": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BP3Sx": {
        0.0: "no",
        1.0: "yes",
    },
    "BP3orMoreSx": {
        0.0: "no",
        1.0: "yes",
    },
    "impairment_bp1": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "BP2ChgFunct": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        88.0: "N/A",
    },
    "BP2ObsOth": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        88.0: "N/A",
    },
    "ManicEp": {
        0.0: "no",
        1.0: "yes",
    },
    "HypomanicEp": {
        0.0: "no",
        1.0: "yes",
    },
    "episodes_manias_ord": {
        1.0: "0-1 episodes",
        2.0: "2-4 episodes",
        3.0: ">5 episodes",
    },
    # "episodes_manias_cont": {1.0: "0-1 episodes", 2.0: "2-4 episodes", 3.0: ">5 episodes",},
    # ================================================================
    "dx_schizoaffective": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "PsyDelRef": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PsyPara": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PsyGrand": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PsySoma": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PsyRelig": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PsyErot": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PsyAH": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PsyVH": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PsyOth": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    # ================================================================
    "dx_alcaholabuse": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "AADx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "AAFailObl": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "AADangSit": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "AALegProb": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "AAIntperProb": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    # ================================================================
    "dx_alcoholdep": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "ADDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "ADTol": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ADWithd": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ADMoreInt": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ADCantCut": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ADTime": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ADActSacr": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ADPhyPsyProb": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    # ================================================================
    "dx_substanceabuse": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "SADx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "SAFailObl": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SADangSit": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SALegProb": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SAIntperProb": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    # ================================================================
    "dx_substancedep": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "SDDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "SDTol": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SDWithd": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SDMoreInt": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SDCantCut": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SDTime": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SDActSacr": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SDPhyPsyProb": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    # ================================================================
    "dx_panic": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "PDDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "PDRecPA": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDWorryImpl": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDMorePA": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDChgBeh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PD_core": {
        0.0: "no",
        1.0: "yes",
    },
    "PDPeak10": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDPalp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDSweat": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDTremb": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDSOB": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDChoke": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDChest": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDNaus": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDDizzy": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDDereal": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDLossCont": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDFearDie": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDPara": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PDChills": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PD4Sx": {
        0.0: "no",
        1.0: "yes",
    },
    "PA4orMore": {
        0.0: "no",
        1.0: "yes",
    },
    "PA_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "PDNot2nd": {
        0.0: "NO",
        1.0: "yes",
    },
    # ================================================================
    "dx_agoraphobia": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "AGDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "AGAnxSit": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "AGAvoSit": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "AGNot2nd": {
        0.0: "no",
        1.0: "yes",
    },
    # ================================================================
    "dx_socialphobia": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "SocPDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "SocPAnxJudg": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SocPGen": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SocPAlwAnx": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SocPFearExc": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SocPSitAvoid": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SocPFunct": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SocPNot2nd": {
        0.0: "no",
        1.0: "yes",
    },
    # ================================================================
    "dx_specificphobia": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "SpPDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "SpPFearObj": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SpPAlwAnx": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SpPFearExc": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SpPSitAvoid": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SpPFunct": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "SpPNot2nd": {
        0.0: "no",
        1.0: "yes",
    },
    # ================================================================
    "dx_ocd": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "OCDDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "OCObsTh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "OCNotGADTh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "OCAttSuppTh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "OCRecOwnTh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "Obs_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "OCRepBeh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "OCPrevBeh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "Comp_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "ObsOrComp": {
        0.0: "no",
        1.0: "yes",
    },
    "OCRecExc": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "OCFunct": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "OCNot2nd": {
        0.0: "no",
        1.0: "yes",
    },
    # ================================================================
    "dx_ptsd": {
        0.0: "NO",
        1.0: "yes",
        2.0: "SUBTHRESHOLD",
    },
    "PTDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "PTTrauEve": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTFearResp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PT_core": {
        0.0: "no",
        1.0: "yes",
    },
    "PTIntrRec": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTDisDre": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTRelEve": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTPsyDis": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTPhysRea": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PT_reexp": {
        0.0: "no",
        1.0: "yes",
    },
    "PTAvoThFe": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTAvoAct": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTMemGap": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTLessInter": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTFeelDeta": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTRestAff": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTShrFut": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTSlp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTIrr": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTConc": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTHypVig": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTExgStr": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PT1mon": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "PTImp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    # ================================================================
    "dx_gad": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "GADDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "GAExcWor": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GACantCtl": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GANotMood": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GARestless": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GAFatig": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GAConc": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GAIrr": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GAMusc": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GASlp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "GAD3Sx": {
        0.0: "no",
        1.0: "yes",
    },
    "GADNot2nd": {
        0.0: "no",
        1.0: "yes",
    },
    "GADImp": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    # ================================================================
    "dx_anorexia": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "ANDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "ANRefWgt": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ANFearGain": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ANDistPerc": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ANAmen": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "ANRestTyp": {
        0.0: "no",
        1.0: "yes",
        77.0: "DK",
    },
    "ANBingeTyp": {
        0.0: "no",
        1.0: "yes",
        77.0: "DK",
    },
    # ================================================================
    "dx_bulimia": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "BNDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "BNLackCtl": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BNEatLg": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BNCompBeh": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BNDur": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BNSelfEval": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BNNotAN": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BNNoPurgTyp": {
        0.0: "no",
        1.0: "yes",
        77.0: "DK",
    },
    "BNPurgTyp": {
        0.0: "no",
        1.0: "yes",
        77.0: "DK",
    },
    # ================================================================
    "dx_bingeeating": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
    },
    "BEDDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "EDNOSDx_dsm": {
        0.0: "no",
        1.0: "yes",
    },
    "BELackCtl": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BEEatLg": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BEEatRap": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BEEatFull": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BENotHung": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BEEatAlo": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BEDisg": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BE_BingeCount": {
        0.0: "no",
        1.0: "yes",
    },
    "BE3Sx": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BEDist": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BEDur": {
        0.0: "no",
        1.0: "yes",
        2.0: "ST",
        77.0: "DK",
    },
    "BENoComp": {
        0.0: "no",
        1.0: "yes",
    },
    # ================================================================
    # 'MDQ1': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ2': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ3': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ4': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ5': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ6': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ7': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ8': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ9': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ10': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ11': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ12': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ13': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ13B': {0.0: 'no', 1.0: 'yes'},
    # 'MDQ13C': {0.0: 'no problem', 1.0: 'minor problem', 2.0: 'moderate problem', 3.0: 'serious problem'},
    # 'MDQ_7orMoreSx': {0.0: 'fewer than 7 manic symptoms', 1.0: '7 or more manic symptoms'},
    # 'MDQ_ModOrSevere': {0.0: 'severity is mild to none', 1.0: 'severity is moderate or severe'},
    # 'MDQ_ScreenerPos': {0.0: 'screened negative for BAD', 1.0: 'screened positive for BAD'},
    # ATTACHMENT
    # ================================================================
    r"(ECR\d{1,2})(?!.)": dict(zip(range(1, 8), np.linspace(-1, 1, 7))),  # ECR range adjusted from 1-7 to -1 to +1
    "RQ_secure": dict(zip(range(1, 8), range(1, 8))),
    "RQ_fearful": dict(zip(range(1, 8), range(1, 8))),
    "RQ_preoccupied": dict(zip(range(1, 8), range(1, 8))),
    "RQ_dismissing": dict(zip(range(1, 8), range(1, 8))),
    "RQ_distrustful": dict(zip(range(1, 8), range(1, 8))),
    "RQ_selected": {
        1.0: "secure",
        2.0: "fearful",
        3.0: "pre-occupied",
        4.0: "dismissing",
        5.0: "distrustrful",
    },
    "RQ_highest": {
        1.0: "secure",
        2.0: "fearful",
        3.0: "pre-occupied",
        4.0: "dismissing",
        5.0: "distrustrful",
    },
    # CECA
    # ================================================================
    "CECAQB": {
        0.0: "male",
        1.0: "female",
    },
    "CECAQ1A_1": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1A_2": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1A_3": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1A_4": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1A_5": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1A_6": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1A_7": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1C_1": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1C_2": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1C_3": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1C_4": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1C_5": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1C_6": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ1C_7": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ2A": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ3A": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ3C": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ4A": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ4C": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ4F": {
        1.0: "illness",
        2.0: "work",
        3.0: "divoce/separation",
        4.0: "never knew parent",
        5.0: "abandoned",
        6.0: "other",
    },
    "CECAQ6a": {
        1.0: "birth mother",
        2.0: "step-mother",
        3.0: "other relative",
        4.0: "other non-relative",
        5.0: "other",
    },
    "CECAQ13a": {
        1.0: "birth father",
        2.0: "step-father",
        3.0: "other relative",
        4.0: "other non-relative",
        5.0: "other",
    },
    # ================================================================
    # For the following section (CECAQ7), string values were replaced with numeric valuesd:
    # {1.0: 'not at all', 3.0: 'Unsure', 5.0: 'yes, Definitely'},
    r"(CECAQ7\d{1,2})(?!.)": dict(zip([1, 2, 3, 4, 5], [0.0, 0.25, 0.50, 0.75, 1.0])),
    r"(CECAQ9\d{1,2})(?!.)": {
        0.0: "no",
        1.0: "uncertain",
        2.0: "yes",
    },
    r"(CECAQ10\d{1,2})(?!.)": {
        0.0: "Never",
        1.0: "Once",
        2.0: "Rarely",
        3.0: "Often",
    },
    # For the following section (CECAQ14), this was replaced:
    # {1.0: 'not at all', 3.0: 'Unsure', 5.0: 'yes, Definitely'},
    r"(CECAQ14\d{1,2})(?!.)": dict(zip([1, 2, 3, 4, 5], [0.0, 0.25, 0.50, 0.75, 1.0])),
    r"(CECAQ16\d{1,2})(?!.)": {
        0.0: "no",
        1.0: "uncertain",
        2.0: "yes",
    },
    r"(CECAQ17\d{1,2})(?!.)": {
        0.0: "Never",
        1.0: "Once",
        2.0: "Rarely",
        3.0: "Often",
    },
    # Role reversal
    # {1.0: 'not at all', 3.0: 'Unsure', 5.0: 'yes, Definitely'},
    r"(CECAQ20\d{1,2})(?!.)": dict(zip([1, 2, 3, 4, 5], [0.0, 0.25, 0.50, 0.75, 1.0])),
    # ================================================================
    "CECAQ21": {
        1.0: "Mother figure",
        2.0: "father figure",
        3.0: "both mother and father figure",
        4.0: "other",
    },
    # did a parent have emotional/mental health problems?
    "CECAQ22": {
        0.0: "no",
        1.0: "unsure",
        2.0: "yes",
    },
    # did a parent have disability/physical illness?
    "CECAQ23": {
        0.0: "no",
        1.0: "unsure",
        2.0: "yes",
    },
    # ================================================================
    "CECAQ24A": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ24B_1": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ24B_2": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ24B_3": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ24B_4": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ24B_5": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ24B_6": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ25A": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ25B_1": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ25B_2": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ25B_3": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ25B_4": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ25B_5": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ25B_6": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ26A_1": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ26A_2": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ26A_3": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ26A_4": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ26A_5": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ26A_6": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ26A_7": {
        0.0: "no",
        1.0: "yes",
    },
    # ================================================================
    # Physical Abuse screener (unsure values are counted as yes by definition)
    "CECAQ27": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ28B": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ28C_1": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ28C_2": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ28C_3": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ28C_4": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ28D": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ28E": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ29B": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ29C_1": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ29C_2": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ29C_3": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ29C_4": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ29D": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ29E": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ31A": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ32": {
        0.0: "no",
        1.0: "yes",
        2.0: "yes",
    },  # 1.0: 'Unsure', is counted as yes
    "CECAQ33": {
        0.0: "no",
        1.0: "yes",
        2.0: "yes",
    },
    "CECAQ34": {
        0.0: "no",
        1.0: "yes",
        2.0: "yes",
    },
    "CECAQ351": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ352": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ353": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ354": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ355": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ356": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ357": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ361": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ362": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ363": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ364": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ365": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ366": {
        0.0: "no",
        1.0: "yes",
    },
    "CECAQ367": {
        0.0: "no",
        1.0: "yes",
    },
    # ================================================================
    "parentloss_di": {
        0.0: "no",
        1.0: "yes",
    },
    "AntiMat_di": {
        0.0: "no",
        1.0: "yes",
    },
    "AntiPat_di": {
        0.0: "no",
        1.0: "yes",
    },
    "NeglMat_di": {
        0.0: "no",
        1.0: "yes",
    },
    "NeglPat_di": {
        0.0: "no",
        1.0: "yes",
    },
    "PhyAbSevMat_di": {
        0.0: "no",
        1.0: "yes",
    },
    "PhyAbSevPat_di": {
        0.0: "no",
        1.0: "yes",
    },
    "SexAbScreen_di": {
        0.0: "no",
        1.0: "yes",
    },
    "SexAbSev1st_di": {
        0.0: "no",
        1.0: "yes",
    },
    "SexAbSev2nd_di": {
        0.0: "no",
        1.0: "yes",
    },
}

# # Mapping new names
# mapping_ = {
#     # socio-demographic
#     "Sex": "sex",
#     "Age": "age",
#     "Edu": "education",
#     "Edu_cont": "education_cont",
#     "LivWi": "living_with",
#     "MarStat": "marital",
#     "NoKids": "children",
#     "Occ": "occupation",
#     # mood groups and general clinical milestones/outcomes
#     "MoodDX": "moodgroup",
#     "AOMoodDx": "onset_mood",
#     "AOmin_allDx": "onset_earliest",
#     "AOMD": "onset_mdd",
#     "AOBP1": "onset_bp1",
#     "AOBP2": "onset_bp2",
#     "AOPsySx": "onset_symptoms",
#     "A1stHelp": "age_sought_help",
#     "A1stPsyCon": "age_first_consult",
#     "NoPsyHosp": "hospitalizations",
#     "NoSA": "n_attempts",
#     # mdd specific
#     "MDEnoRawSx": "MDE_count_raw",
#     "MDEnoRawSx_ST": "MDE_count_st",
#     "MDImp": "impairment_mdd",
#     "NoMDEinMD": "episodes_mdd",
#     "NoMDEinMD_cont": "episodes_mdd_cont",
#     "NoMDEinMD_ord": "episodes_mdd_ord",
#     "NoMDEHospinMD": "admissions_mdd",
#     # bp specific
#     "BPNoRawSx": "BP_count_raw",
#     "BPNoRawSx_ST": "BP_count_st",
#     "BP1Imp": "impairment_bp1",
#     "NoHypo": "episodes_hypomania",
#     "NoMDEinBP": "episodes_dep",
#     "NoMania": "episodes_mania",
#     "NoMania_ord": "episodes_manias_cont",
#     "NoMania_cont": "episodes_manias_ord",
#     "NoMixed": "episodes_mixed",
#     "NoMDEHospinBP": "admissions_dep",
#     "NoManiaHosp": "admissions_mania",
#     "NoMixHosp": "admissions_mixed",
#     # comorbidities
#     "MDDx": "dx_mdd",
#     "DysDx": "dx_dysthymia",
#     "BP1Dx": "dx_bp1",
#     "BP2Dx": "dx_bp2",
#     "SchAffDx": "dx_schizoaffective",
#     "AlcAbDx": "dx_alcaholabuse",
#     "AlcDepDx": "dx_alcoholdep",
#     "SubAbDx": "dx_substanceabuse",
#     "SubDepDx": "dx_substancedep",
#     "PDDx": "dx_panic",
#     "AGDx": "dx_agoraphobia",
#     "SocPDx": "dx_socialphobia",
#     "SpPDx": "dx_specificphobia",
#     "OCDDx": "dx_ocd",
#     "PTDx": "dx_ptsd",
#     "GADDx": "dx_gad",
#     "ANDx": "dx_anorexia",
#     "BNDx": "dx_bulimia",
#     "BEDDx": "dx_bingeeating",
#     "NoComorbidDx_Anx": "n_comorbidities_anx",
#     "NoComorbidDx_dsm": "n_comorbidities_dsm",
#     "NoComorbidDx_ED": "n_comorbidities_ed",
#     "NoComorbidDx_ST": "n_comorbidities_st",
#     "NoComorbidDx_Sub": "n_comorbidities_subs",
#     "NoComorbidDxCat": "n_comorbid_categories",
#     "NoComorbidDx": "n_comorbidities",
#     # ceca
#     "CECA_MatAntipathy_valid": "AntiMat_valid",
#     "CECA_PatAntipathy_valid": "AntiPat_valid",
#     "CECA_MatNeglect_valid": "NeglMat_valid",
#     "CECA_PatNeglect_valid": "NeglPat_valid",
#     "CECA_MatPsychAbuse_valid": "PsyAmtMat_valid",
#     "CECA_PatPsychAbuse_valid": "PsyAmtPat_valid",
#     "CECA_RoleReversal_valid": "RoleRev_valid",
#     # rq
#     "RQStyA": "RQ_secure",
#     "RQStyB": "RQ_fearful",
#     "RQStyC": "RQ_preoccupied",
#     "RQStyD": "RQ_dismissing",
#     "RQStyE": "RQ_distrustful",
#     "RQStyFin": "RQ_selected",
#     "RQStyFin_score": "RS_selected_score",
#     "RQstyHighest": "RQ_highest",
#     "RQstyDiscrepancy": "RQ_discrepency",
# }

# pd.DataFrame({"original": mapping_.keys(), "renamed": mapping_.values()}).to_csv("column_mappings.csv", index=False)


# from fuzzywuzzy import process
# v1 = set(df.columns)
# v2 = """ID Interviewer YearInterview MonthInterview DayInterview Sex Age MarStat MarStat_re LivWi LivWi_re
#     NoKids Edu Edu_di Edu_cont Occ Occ_re AOPsySx A1stHelp A1stPsyCon DurUntx_PsySx1 DurUntx_minDx1
#     DurUntx_MoodDx1 DurUntx_PsySx2 DurUntx_minDx2 DurUntx_MoodDx2 MDDx AOMD MDDx_dsm NoPsyHosp NoSA
#     DysDx AODys MDDepMood MDLossInt MD_core MDDecrApp MDIncrApp MDAppChange MDInsom MDHyperSom
#     MDSlpChange MDIncrAgit MDDecrAgit MDAgitChange MDFatig MDWorth MDGuilt MDWorthOrGuilt MDConc
#     MDIndec MDConcChange MDSI MDSP MDSA MDSuicidality MD5Sx MDE_count MDEnoRawSx MDEnoRawSx_ST
#     MDE4orMoreSx MDImp MDE_dsm NoMDEinMD NoMDEinMD_ord NoMDEinMD_cont NoMDEHospinMD BP1Dx BP1Dx_dsm
#     AOBP1 AMDEcodedinBP1 AManiacodedinBP1 BP2Dx MoodDX MoodDX_di BP2Dx_dsm AOBP2 AMDEcodedinBP2
#     AHypocodedinBP2 BPEleMood BPIrrMood BP_core BPIncrSelfEst BPDecrSlp BPIncrTalk BPRacTh BPDistr
#     BPIncrAct BPIncrAgit BPActORAgit BPRiskAct BP3Sx BP_count BPNoRawSx BPNoRawSx_ST BP3orMoreSx BP1Imp
#     BP2ChgFunct BP2ObsOth ManicEp HypomanicEp NoMania NoMania_ord NoMania_cont NoManiaHosp NoMixed
#     NoMixHosp NoMDEinBP NoMDEHospinBP NoHypo SchAffDx AOSchAff PsyDelRef PsyPara PsyGrand PsySoma
#     PsyRelig PsyErot PsyAH PsyVH PsyOth NoPsy NoPsy_ST Psychosis_di AlcAbDx AADx_dsm AOAlcAb AAFailObl
#     AADangSit AALegProb AAIntperProb AlcDepDx ADDx_dsm AOAlcDep ADTol ADWithd ADMoreInt ADCantCut
#     ADTime ADActSacr ADPhyPsyProb AD_count SubAbDx SADx_dsm AOSubAb SAFailObl SADangSit SALegProb
#     SAIntperProb SubDepDx SDDx_dsm AOSubDep SDTol SDWithd SDMoreInt SDCantCut SDTime SDActSacr
#     SDPhyPsyProb SD_count PDDx PDDx_dsm AOPD PDRecPA PDWorryImpl PDMorePA PDChgBeh PD_core PDPeak10
#     PDPalp PDSweat PDTremb PDSOB PDChoke PDChest PDNaus PDDizzy PDDereal PDLossCont PDFearDie PDPara
#     PDChills PD4Sx PA_count PA4orMore PA_dsm PDNot2nd AGDx AGDx_dsm AOAG AGAnxSit AGAvoSit AGNot2nd
#     SocPDx SocPDx_dsm AOSocP SocPAnxJudg SocPGen SocPAlwAnx SocPFearExc SocPSitAvoid SocPFunct
#     SocPNot2nd SpPDx SpPDx_dsm AOSpP SpPFearObj SpPAlwAnx SpPFearExc SpPSitAvoid SpPFunct SpPNot2nd
#     OCDDx OCDDx_dsm AOOCD OCObsTh OCNotGADTh OCAttSuppTh OCRecOwnTh Obs_dsm OCRepBeh OCPrevBeh Comp_dsm
#     ObsOrComp OCRecExc OCFunct OCNot2nd PTDx PTDx_dsm AOPT PTTrauEve PTFearResp PT_core PTIntrRec
#     PTDisDre PTRelEve PTPsyDis PTPhysRea PT_reexp PTAvoThFe PTAvoAct PTMemGap PTLessInter PTFeelDeta
#     PTRestAff PTShrFut PT_AvoidCount PT_Avoid PTSlp PTIrr PTConc PTHypVig PTExgStr PT_IncArousalCount
#     PT_IncArousal PT1mon PTImp GADDx GADDx_dsm AOGAD GAExcWor GACantCtl GANotMood GARestless GAFatig
#     GAConc GAIrr GAMusc GASlp GA_PhysSxCount GA_PhysSx GAD3Sx GADNot2nd GADImp ANDx ANDx_dsm AOAN
#     ANRefWgt ANFearGain ANDistPerc ANAmen ANRestTyp ANBingeTyp BNDx BNDx_dsm AOBN BNLackCtl BNEatLg
#     BNCompBeh BNDur BNSelfEval BNNotAN BNNoPurgTyp BNPurgTyp BEDDx BEDDx_dsm EDNOSDx_dsm AOBED
#     BELackCtl BEEatLg BEEatRap BEEatFull BENotHung BEEatAlo BEDisg BE_BingeCount BE_Binge BE3Sx BEDist
#     BEDur BENoComp IAT NoComorbidDx NoComorbidDx_ST NoComorbidDx_dsm NoComorbidDx_Sub NoComorbidDx_Anx
#     NoComorbidDx_ED NoComorbidDxCat AOmin_allDx AOMoodDx MDQ1 MDQ2 MDQ3 MDQ4 MDQ5 MDQ6 MDQ7 MDQ8 MDQ9
#     MDQ10 MDQ11 MDQ12 MDQ13 MDQ13B MDQ13C MDQ_total MDQ_valid MDQ_7orMoreSx MDQ_ModOrSevere
#     MDQ_ScreenerPos RQStyA RQStyB RQStyC RQStyD RQStyE RQStyFin RQStyFin_score RQstyHighest
#     RQstyDiscrepancy BB1 BB1_R BB2 BB3 BB3_R BB4 BB4_R BB5 BB5_R BB6 BB6_R BB7 BB7_R BB8 BB8_R BB9
#     BB9_R BB10 BB10_R BB11 BB11_R BB12 BB12_R BB13 BB13_R BB14 BB14_R BB15 BB15_R BB16 BB16_R BB17
#     BB17_R BB18 BB18_R BB19 BB19_R BB20 BB20_R BB21 BB21_R BB22 BB23 BB23_R BB24 BB24_R BasDrive
#     BasFunSeeking BasRewardResponse BB_BIS_total BB_BIS_valid BasRewardResponse_valid
#     BasFunSeeking_valid BasDrive_valid BIS1 BIS1_R BIS2 BIS3 BIS4 BIS5 BIS6 BIS7 BIS7_R BIS8 BIS8_R
#     BIS9 BIS9_R BIS10 BIS10_R BIS11 BIS12 BIS12_R BIS13 BIS13_R BIS14 BIS15 BIS15_R BIS16 BIS17 BIS18
#     BIS19 BIS20 BIS20_R BIS21 BIS22 BIS23 BIS24 BIS25 BIS26 BIS27 BIS28 BIS29 BIS29_R BIS30 BIS30_R
#     BIS_1st_Attention BIS_1st_CogInst BIS_2nd_Attentional BIS_2nd_Attentional_valid BIS_1st_Motor
#     BIS_1st_Perseverance BIS_2nd_Motor BIS_2nd_Motor_valid BIS_1st_SelfControl BIS_1st_CogComplex
#     BIS_2nd_NonPlanning BIS_2nd_NonPlanning_valid BIS_total BIS_total_valid RSE1 RSE2 RSE2_R RSE3 RSE4
#     RSE5 RSE5_R RSE6 RSE6_R RSE7 RSE8 RSE8_R RSE9 RSE9_R RSE10 RSE_total RSE_total_valid CSQ1_1 CSQ1_2
#     csq1_2_R CSQ1_3 CSQ1_4 csq1_4_R CSQ1_5 csq1_5_R CSQ1_6 CSQ1_7 csq1_7_R CSQ1_8 CSQ2_1 CSQ2_2 CSQ2_3
#     csq2_3_R CSQ2_4 CSQ2_5 csq2_5_R CSQ2_6 CSQ2_7 CSQ2_8 csq2_8_R CSQ3_1 csq3_1_R CSQ3_2 CSQ3_3
#     csq3_3_R CSQ3_4 csq3_4_R CSQ3_5 csq3_5_R CSQ3_6 CSQ3_7 CSQ3_8 CSQ4_1 csq4_1_R CSQ4_2 CSQ4_3 CSQ4_4
#     csq4_4_R CSQ4_5 CSQ4_6 csq4_6_R CSQ4_7 csq4_7_R CSQ4_8 csq4_8_R CSQ5_1 CSQ5_2 CSQ5_3 csq5_3_R
#     CSQ5_4 CSQ5_5 csq5_5_R CSQ5_6 CSQ5_7 CSQ5_8 csq5_8_R CSQ6_1 csq6_1_R CSQ6_2 CSQ6_3 CSQ6_4 csq6_4_R
#     CSQ6_5 csq6_5_R CSQ6_6 csq6_6_R CSQ6_7 csq6_7_R CSQ6_8 CSQ7_1 CSQ7_2 csq7_2_R CSQ7_3 csq7_3_R
#     CSQ7_4 csq7_4_R CSQ7_5 CSQ7_6 CSQ7_7 CSQ7_8 CSQ8_1 CSQ8_2 CSQ8_3 csq8_3_R CSQ8_4 csq8_4_R CSQ8_5
#     csq8_5_R CSQ8_6 csq8_6_R CSQ8_7 CSQ8_8 CSQ9_1 CSQ9_2 CSQ9_3 csq9_3_R CSQ9_4 CSQ9_5 csq9_5_R CSQ9_6
#     csq9_6_R CSQ9_7 CSQ9_8 csq9_8_R CSQ1_Internality CSQ1_Globality CSQ1_Stability CSQ1_SelfWorth
#     CSQ1_total CSQ2_Internality CSQ2_Globality CSQ2_Stability CSQ2_SelfWorth CSQ2_total
#     CSQ3_Internality CSQ3_Globality CSQ3_Stability CSQ3_SelfWorth CSQ3_total CSQ4_Internality
#     CSQ4_Globality CSQ4_Stability CSQ4_SelfWorth CSQ4_total CSQ5_Internality CSQ5_Globality
#     CSQ5_Stability CSQ5_SelfWorth CSQ5_total CSQ6_Internality CSQ6_Globality CSQ6_Stability
#     CSQ6_SelfWorth CSQ6_total CSQ7_Internality CSQ7_Globality CSQ7_Stability CSQ7_SelfWorth CSQ7_total
#     CSQ8_Internality CSQ8_Globality CSQ8_Stability CSQ8_SelfWorth CSQ8_total CSQ9_Internality
#     CSQ9_Globality CSQ9_Stability CSQ9_SelfWorth CSQ9_total CSQ_Internality_total CSQ_Internality_valid
#     CSQ_Globality_total CSQ_Globality_valid CSQ_Stability_total CSQ_Stability_valid CSQ_SelfWorth_total
#     CSQ_SelfWorth_valid CSQ_total CSQ_total_valid TT1_1 TT1_2 TT_MindReading_Dich TT2_1 TT2_2
#     TT_Catastrophizing_Dich TT3_1 TT3_2 TT_AllorNothing_Dich TT4_1 TT4_2 TT_EmotionalReasoning_Dich
#     TT5_1 TT5_2 TT_Labeling_Dich TT6_1 TT6_2 TT_MentalFilter_Dich TT7_1 TT7_2
#     TT_Overgeneralization_Dich TT8_1 TT8_2 TT_Personalization_Dich TT9_1 TT9_2 TT_ShouldStatements_Dich
#     TT10_1 TT10_2 TT_Minimizing_Dich TT_Interpersonal TT_Achievement TT_total TT_total_valid
#     TT_Achievement_valid TT_Interpersonal_valid ECR1 ECR2 ECR3 ECR3_R ECR4 ECR5 ECR6 ECR7 ECR8 ECR9
#     ECR10 ECR11 ECR12 ECR13 ECR14 ECR15 ecr15_R ECR16 ECR17 ECR18 ECR19 ecr19_R ECR20 ECR21 ECR22
#     ecr22_R ECR23 ECR24 ECR25 ecr25_R ECR26 ECR27 ecr27_R ECR28 ECR29 ecr29_R ECR30 ECR31 ecr31_R ECR32
#     ECR33 ecr33_R ECR34 ECR35 ecr35_R ECR36 ECR_Anxious_sum ECR_Anxious ECR_Anvoidant_sum ECR_Anvoidant
#     ECR_Anvoidant_sum_valid ECR_Anxious_sum_valid CECAQB CECAQ1A_1 CECAQ1A_2 CECAQ1A_3 CECAQ1A_4
#     CECAQ1A_5 CECAQ1A_6 CECAQ1A_7 CECAQ1C_1 CECAQ1C_2 CECAQ1C_3 CECAQ1C_4 CECAQ1C_5 CECAQ1C_6 CECAQ1C_7
#     CECAQ2A CECAQ3A CECAQ3C CECAQ3F CECAQ4A CECAQ4C CECAQ4F CECAQ6a CECAQ71 CECAQ72 CECAQ72_R CECAQ73
#     CECAQ73_R CECAQ74 CECAQ75 CECAQ75_R CECAQ76 CECAQ77 CECAQ78 CECAQ78_R CECAQ79 CECAQ710 CECAQ711
#     CECAQ711_R CECAQ712 CECAQ712_R CECAQ713 CECAQ713_R CECAQ714 CECAQ714_R CECAQ715 CECAQ716 CECAQ91
#     CECAQ92 CECAQ93 CECAQ94 CECAQ95 CECAQ96 CECAQ97 CECAQ98 CECAQ99 CECAQ910 CECAQ911 CECAQ912 CECAQ913
#     CECAQ914 CECAQ915 CECAQ916 CECAQ917 CECAQ101 CECAQ102 CECAQ103 CECAQ104 CECAQ105 CECAQ106 CECAQ107
#     CECAQ108 CECAQ109 CECAQ1010 CECAQ1011 CECAQ1012 CECAQ1013 CECAQ1014 CECAQ1015 CECAQ1016 CECAQ1017
#     CECAQ13a CECAQ141 CECAQ142 CECAQ142_R CECAQ143 CECAQ143_R CECAQ144 CECAQ145 CECAQ145_R CECAQ146
#     CECAQ147 CECAQ148 CECAQ148_R CECAQ149 CECAQ1410 CECAQ1411 CECAQ1411_R CECAQ1412 CECAQ1412_R
#     CECAQ1413 CECAQ1413_R CECAQ1414 CECAQ1414_R CECAQ1415 CECAQ1416 CECAQ161 CECAQ162 CECAQ163 CECAQ164
#     CECAQ165 CECAQ166 CECAQ167 CECAQ168 CECAQ169 CECAQ1610 CECAQ1611 CECAQ1612 CECAQ1613 CECAQ1614
#     CECAQ1615 CECAQ1616 CECAQ1617 CECAQ171 CECAQ172 CECAQ173 CECAQ174 CECAQ175 CECAQ176 CECAQ177
#     CECAQ178 CECAQ179 CECAQ1710 CECAQ1711 CECAQ1712 CECAQ1713 CECAQ1714 CECAQ1715 CECAQ1716 CECAQ1717
#     CECAQ201 CECAQ202 CECAQ203 CECAQ204 CECAQ205 CECAQ206 CECAQ207 CECAQ208 CECAQ209 CECAQ209_R
#     CECAQ2010 CECAQ2011 CECAQ2012 CECAQ2013 CECAQ2014 CECAQ2015 CECAQ2016 CECAQ2017 CECAQ21 CECAQ22
#     CECAQ23 CECAQ24A CECAQ24B_1 CECAQ24B_2 CECAQ24B_3 CECAQ24B_4 CECAQ24B_5 CECAQ24B_6 CECAQ25A
#     CECAQ25B_1 CECAQ25B_2 CECAQ25B_3 CECAQ25B_4 CECAQ25B_5 CECAQ25B_6 CECAQ26A_1 CECAQ26A_2 CECAQ26A_3
#     CECAQ26A_4 CECAQ26A_5 CECAQ26A_6 CECAQ26A_7 CECAQ27 CECAQ28B CECAQ28C_1 CECAQ28C_2 CECAQ28C_3
#     CECAQ28C_4 CECAQ28D CECAQ28E CECAQ29B CECAQ29C_1 CECAQ29C_2 CECAQ29C_3 CECAQ29C_4 CECAQ29D CECAQ29E
#     CECAQ31A CECAQ32 CECAQ33 CECAQ34 CECAQ351 CECAQ352 CECAQ353 CECAQ354 CECAQ355 CECAQ356 CECAQ357
#     CECAQ361 CECAQ362 CECAQ363 CECAQ364 CECAQ365 CECAQ366 CECAQ367 parentloss_cont parentloss_di
#     AntiMat_cont CECA_MatAntipathy_valid AntiMat_di AntiPat_cont CECA_PatAntipathy_valid AntiPat_di
#     NeglMat_cont CECA_MatNeglect_valid NeglMat_di NeglPat_cont CECA_PatNeglect_valid NeglPat_di
#     PsyAmtMat_cont CECA_MatPsychAbuse_valid PsyFrqMat_cont CECA_MatPsychAbuseFreq_valid PsyAmtPat_cont
#     CECA_PatPsychAbuse_valid PsyFrqPat_cont CECA_PatPsychAbuseFreq_valid RoleRev_cont
#     CECA_RoleReversal_valid CECAQ28C CECAQ29C PhyAbSevMat_cont PhyAbSevPat_cont PhyAbSevMat_di
#     PhyAbSevPat_di SexAbScreen_cont SexAbScreen_di SexAbSev1st SexAbSev1st_di SexAbSev2nd
#     SexAbSev2nd_di PsyAmtMat_di PsyAmtPat_di RoleRev_di AntiMatOrPat NeglMatOrPat PsychAbMatOrPat
#     PhyAbMatOrPat NoComorbidCAtypes NoComorbidCAtypes_Mat NoComorbidCAtypes_Pat""".split(
#     " "
# )
# # Create a dictionary to map v2 to v1
# mapping = {}
# for col in v2:
#     # match, score = process.extractOne(col, v1)
#     if col in v1:  # Adjust the threshold as needed
#         mapping[col] = v1
#         v1 = v1 - set(v2)
#
# remaining = sorted([c for c in v1 if c not in mapping.keys()])
# remaining
