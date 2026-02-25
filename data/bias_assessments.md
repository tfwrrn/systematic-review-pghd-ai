**Article:** Artificial Intelligence Applications Using Patient-Generated Health Data for Pre-Care Processes in Elective Healthcare: A Systematic Review

**Journal:** Journal of Healthcare Informatics Research

**Authors:** Tristan Warren¹²*, Walter van der Weegen³, Rudolf B. Kool¹, Mark Hoogendoorn⁴, Thomas Timmers¹²

¹ IQ Health Science Department, Radboud University Medical Center, Nijmegen, the Netherlands
² Research and Development Department, Interactive Studios, 's-Hertogenbosch, the Netherlands
³ Department of Orthopedic Surgery, Sports & Orthopedics Research Centre, Anna Hospital, Geldrop, the Netherlands
⁴ Department of Computer Science, Vrije Universiteit Amsterdam, Amsterdam, the Netherlands

*Corresponding author: Tristan Warren, tristan.warren@radboudumc.nl

---

# Supplement S6: Risk of Bias Assessments

---

# Part 1: PROBAST+AI Assessments (n=19)

# Arora et al. (2021)

**Title:** Assessing Parkinson's Disease at Scale Using Telephone-Recorded Speech: Insights from the Parkinson's Voice Initiative

**DOI:** 10.3390/diagnostics11101892

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Self-selected participants with self-reported diagnosis; substantial age difference between PD and control groups (13.5 years); no clinical verification |
| D2: Predictors | Low | Automated, objective feature extraction using validated dysphonia algorithms; consistent assessment across all participants |
| D3: Outcome | High | Self-reported PD diagnosis without clinical verification; no gold-standard reference assessment |
| D4: Analysis | High | No recalibration after class balancing; no calibration assessment; internal validation on artificially balanced data |

## Key Concerns
- Self-reported Parkinson's diagnosis without clinical verification introduces substantial outcome misclassification risk
- Model trained on 50:50 balanced data but not recalibrated for real-world prevalence (~5% PD)
- Substantial age confounding (PD group 13.5 years older) may allow classification based on age-related voice changes
- Modest discrimination (~67% balanced accuracy) with no calibration or clinical utility assessment

---

# Kim et al. (2023)

**Title:** Predicting medical specialty from text based on a domain-specific pre-trained BERT

**DOI:** 10.1016/j.jbi.2023.104394

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Single-center data from Korean hospital; limited to patients who submitted online inquiries; potential selection bias |
| D2: Predictors | Low | Standardized text preprocessing; consistent BERT tokenization; clear predictor definition |
| D3: Outcome | High | Specialty labels assigned retrospectively; no validation of assignment accuracy; some specialties underrepresented |
| D4: Analysis | High | Class imbalance not adequately addressed; no calibration assessment; limited external validity |

## Key Concerns
- Single Korean hospital limits generalizability to other healthcare systems and languages
- Specialty classification based on routing decisions, not verified appropriate specialty
- Severe class imbalance across specialties with inadequate handling
- No external validation; unclear performance in real-world deployment

---

# Carrón et al. (2021)

**Title:** A mobile-assisted voice condition analysis system for Parkinson's disease: assessment of usability conditions

**DOI:** 10.1007/s11517-021-02429-8

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Very small sample (n=40); single-center; convenience sampling; unclear inclusion criteria |
| D2: Predictors | High | Variable recording conditions; inconsistent smartphone models; no standardization of acoustic environment |
| D3: Outcome | High | PD diagnosis not independently verified; no disease severity characterization |
| D4: Analysis | Some Concerns | Small sample; limited validation; appropriate statistical methods for sample size |

## Key Concerns
- Very small sample size (n=40) severely limits generalizability and statistical power
- Variable recording conditions and smartphone models introduce measurement heterogeneity
- Primarily a usability study rather than rigorous prediction model development
- No external validation or prospective testing

---

# Compton et al. (2023)

**Title:** Developing an Artificial Intelligence Tool to Predict Vocal Cord Pathology in Primary Care Settings

**DOI:** 10.1177/00034894221104249

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Single tertiary referral center; patients already referred for ENT evaluation; not representative of primary care |
| D2: Predictors | Low | Standardized voice recording protocol; consistent acoustic feature extraction |
| D3: Outcome | Low | Laryngoscopy-confirmed diagnoses by ENT specialists; appropriate reference standard |
| D4: Analysis | High | Moderate sample size but limited outcome events; no external validation in primary care setting |

## Key Concerns
- Development in tertiary ENT clinic but intended for primary care screening creates setting mismatch
- Patients already referred for specialist evaluation likely differ from general primary care population
- No validation in intended primary care setting where prevalence and presentation differ
- Model performance may not generalize to lower-prevalence primary care populations

---

# Mohamed et al. (2024)

**Title:** Facia-fix: mobile application for Bell's palsy diagnosis and assessment using computer vision and deep learning

**DOI:** 10.1007/s11042-023-16406-4

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Limited sample size; convenience sampling; narrow demographic representation |
| D2: Predictors | High | Variable image quality; inconsistent lighting and positioning; limited standardization |
| D3: Outcome | High | Clinician-assigned severity grades with unclear inter-rater reliability; no gold standard validation |
| D4: Analysis | High | Small sample for deep learning; no external validation; overfitting risk |

## Key Concerns
- Sample size insufficient for robust deep learning model development
- Image capture conditions highly variable across participants
- House-Brackmann grading has known inter-rater variability not addressed
- No external validation; app performance in real-world use unknown

---

# Garcia-Moreno et al. (2020)

**Title:** A Microservices e-Health System for Ecological Frailty Assessment Using Wearables

**DOI:** 10.3390/s20123427

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Very small sample (n=23); single nursing home; highly selected elderly population |
| D2: Predictors | High | Variable sensor placement; incomplete data collection; technical failures not fully addressed |
| D3: Outcome | High | Frailty assessment criteria not validated against gold standard; limited clinical correlation |
| D4: Analysis | High | Sample far too small for ML; no validation; primarily feasibility demonstration |

## Key Concerns
- Extremely small sample (n=23) renders statistical analysis unreliable
- Single nursing home setting limits generalizability
- Primarily a technical feasibility study, not rigorous prediction model development
- Wearable sensor data collection had substantial missing data and technical issues

---

# Angonese et al. (2024)

**Title:** Prediction of Hearing Help Seeking to Design a Recommendation Module of an mHealth Hearing App: Intensive Longitudinal Study of Feature Importance Assessment

**DOI:** 10.2196/53246

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Self-selected app users; significant attrition; non-representative of general hearing-impaired population |
| D2: Predictors | Low | Standardized in-app data collection; consistent feature extraction from app usage |
| D3: Outcome | High | Self-reported hearing help-seeking; no verification of actual healthcare utilization |
| D4: Analysis | High | High attrition introduces selection bias; no external validation; class imbalance issues |

## Key Concerns
- Self-selected app users likely differ systematically from general population with hearing concerns
- High attrition (>50%) introduces substantial selection bias in outcome assessment
- Self-reported outcomes without verification of actual healthcare utilization
- Model predicts intention rather than actual help-seeking behavior

---

# Hirten et al. (2022)

**Title:** Evaluation of a machine learning approach utilizing wearable data for prediction of SARS-CoV-2 infection in healthcare workers

**DOI:** 10.1038/s41746-022-00689-0

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Healthcare workers only; high compliance cohort; not representative of general population |
| D2: Predictors | Low | Standardized Apple Watch data collection; consistent physiological measurements |
| D3: Outcome | High | PCR testing frequency variable; asymptomatic cases may be missed; testing dependent on symptoms |
| D4: Analysis | High | Limited COVID-positive cases; temporal confounding with pandemic phases; no external validation |

## Key Concerns
- Healthcare worker population with high health awareness differs from general population
- Outcome ascertainment dependent on PCR testing, which varied with symptom presence
- Limited number of COVID-positive cases for robust model development
- Model developed during specific pandemic phase; generalizability to other periods unclear

---

# Katsuki et al. (2023)

**Title:** Developing an artificial intelligence-based headache diagnostic model and its utility for non-specialists' diagnostic accuracy

**DOI:** 10.1177/03331024231156925

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Single specialized headache center; patients with complex/refractory headaches; not representative of primary care |
| D2: Predictors | Low | Standardized 17-item questionnaire; consistent data collection; patient-reported predictors available at point of care |
| D3: Outcome | High | Specialists used predictor questionnaire when assigning diagnoses, creating incorporation bias |
| D4: Analysis | High | Development and intended-use settings differ substantially; no calibration assessment |

## Key Concerns
- Model developed in tertiary headache center but intended for primary care/telemedicine use
- Specialists had access to predictor questionnaire when making reference diagnoses (incorporation bias)
- Case mix at specialized center differs from primary care where model intended to be deployed
- No external validation in intended primary care setting

---

# Lee et al. (2021)

**Title:** Medical Specialty Recommendations by an Artificial Intelligence Chatbot on a Smartphone: Development and Deployment

**DOI:** 10.2196/27460

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Single Korean hospital; users who accessed chatbot; selection bias toward tech-savvy users |
| D2: Predictors | Low | Standardized symptom collection via chatbot interface; consistent NLP processing |
| D3: Outcome | High | Specialty assignment based on routing decisions, not verified appropriate specialty |
| D4: Analysis | High | No calibration; class imbalance across specialties; limited external validation |

## Key Concerns
- Single-center Korean data limits generalizability to other healthcare systems
- Reference standard is routing decision, not verified optimal specialty
- Chatbot users may differ from general patient population
- No external validation; performance in other settings unknown

---

# Liu et al. (2025)

**Title:** Development and external validation of an algorithm for self-identification of risk for microvascular complications in patients with type 1 diabetes

**DOI:** 10.1016/j.diabres.2024.111946

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | Low | Large registry-based cohort; multicenter data; appropriate inclusion criteria |
| D2: Predictors | High | Self-reported HbA1c may differ from laboratory values; recall bias for diabetes duration |
| D3: Outcome | Low | Validated complication definitions; clinical diagnoses from registry data |
| D4: Analysis | High | Temporal validation only; no calibration in external population; limited geographic external validity |

## Key Concerns
- Self-reported predictors (HbA1c, duration) may introduce measurement error compared to clinical records
- External validation limited to temporal split within same registry system
- No validation in geographically or demographically different populations
- Model relies on patient ability to accurately report clinical values

---

# López Seguí et al. (2020)

**Title:** Teleconsultations between Patients and Healthcare Professionals in Primary Care in Catalonia: The Evaluation of Text Classification Algorithms

**DOI:** 10.2196/16165

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Four convenience-selected primary care centers; early adopter population (~7% of citizens) |
| D2: Predictors | Low | Standardized text extraction from teleconsultation platform; consistent NLP preprocessing |
| D3: Outcome | Unclear | Face-to-face visit avoidance determined by treating clinician; no independent verification |
| D4: Analysis | High | No adjusted analyses for confounding; no external validation; class imbalance for multi-class task |

## Key Concerns
- Convenience sampling of high-usage centers limits generalizability
- Early adopter teleconsultation users may differ from general population
- Outcome (visit avoidance) determined by treating clinician without independent validation
- Poor performance (48% precision) for multi-class type prediction task

---

# Mermin-Bunnell et al. (2023)

**Title:** Use of Natural Language Processing of Patient-Initiated Electronic Health Record Messages to Identify Patients With COVID-19 Infection

**DOI:** 10.1001/jamanetworkopen.2023.22299

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | Low | Large sample from 5 hospitals; random sampling for labeling; appropriate source population |
| D2: Predictors | Low | Standardized EHR portal messages; consistent BERT tokenization; clear predictor definition |
| D3: Outcome | High | Labeling based on clinician interpretation of messages; patient self-report of COVID status not verified |
| D4: Analysis | High | Single health system; limited temporal validation during specific pandemic phase; no external validation |

## Key Concerns
- Single health system (Emory, Atlanta) limits generalizability to other settings
- Outcome labels based on clinician interpretation, not verified COVID test results
- Model developed during specific pandemic phase; performance in other periods unclear
- No external validation in different healthcare systems or populations

---

# Qiu et al. (2025)

**Title:** Predicting rheumatoid arthritis in the middle-aged and older population using patient-reported outcomes: insights from the SHARE cohort

**DOI:** 10.1186/s12891-024-08088-8

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | Low | Large population-based cohort (SHARE); multicountry European data; representative sampling |
| D2: Predictors | Low | Standardized survey instruments; consistent data collection across waves |
| D3: Outcome | High | Self-reported RA diagnosis without clinical verification; potential for misclassification |
| D4: Analysis | High | No external validation outside SHARE; self-reported outcome may bias performance estimates |

## Key Concerns
- Self-reported rheumatoid arthritis diagnosis without clinical or laboratory verification
- No external validation in clinical cohorts with verified diagnoses
- Middle-aged and older population may not generalize to younger patients
- Cross-sectional prediction of existing diagnosis rather than incident disease prediction

---

# Raghavan et al. (2025)

**Title:** Using Machine Learning Models to Diagnose Chronic Rhinosinusitis: Analysis of Pre-Treatment Patient-Generated Health Data to Predict Cardinal Symptoms and Sinonasal Inflammation

**DOI:** 10.1002/lary.31918

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Single academic medical center; patients already referred for CRS evaluation; selection bias |
| D2: Predictors | Low | Standardized SNOT-22 questionnaire; consistent patient-reported outcome measures |
| D3: Outcome | High | CT-based inflammation scores have measurement variability; threshold for inflammation arbitrary |
| D4: Analysis | High | Moderate sample size; no external validation; multiple outcome definitions tested |

## Key Concerns
- Single-center referral population differs from general population with sinonasal symptoms
- Patients already referred to ENT specialists represent advanced disease spectrum
- CT-based outcome thresholds somewhat arbitrary; no external validation
- Multiple models and thresholds tested without clear pre-specification

---

# Ren et al. (2024)

**Title:** Automatic uncovering of patient primary concerns in portal messages using a fusion framework of pretrained language models

**DOI:** 10.1093/jamia/ocae079

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Single academic health system; English-language messages only; portal users may differ from general population |
| D2: Predictors | Low | Standardized message extraction; consistent NLP preprocessing; clear feature definition |
| D3: Outcome | High | Manual annotation of "primary concerns" subjective; inter-annotator agreement not fully reported |
| D4: Analysis | High | Single health system limits generalizability; no external validation in other settings |

## Key Concerns
- Single health system (Stanford) limits generalizability to other EHR systems and patient populations
- "Primary concern" labeling inherently subjective; inter-rater reliability details limited
- English-language messages only; excludes non-English speaking patients
- No external validation in other healthcare systems or patient populations

---

# Schillinger et al. (2021)

**Title:** Employing computational linguistics techniques to identify limited patient health literacy: Findings from the ECLIPPSE study

**DOI:** 10.1016/j.pec.2021.02.021

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | High | Single safety-net healthcare system; predominantly low-income, minority population |
| D2: Predictors | High | Portal message text varies with patient comfort with written communication; confounded by literacy itself |
| D3: Outcome | High | Health literacy assessments (S-TOFHLA) have known limitations; single assessment timepoint |
| D4: Analysis | High | Predictor (writing) inherently confounded with outcome (literacy); no external validation |

## Key Concerns
- Fundamental circularity: using written text features to predict literacy creates confounding
- Single safety-net health system limits generalizability to other populations
- Patients with lowest literacy may not use patient portals, creating selection bias
- Health literacy tools have known limitations; no gold standard reference

---

# Xiao et al. (2025)

**Title:** A web-based tool for predicting gastric ulcers in Chinese elderly adults based on machine learning algorithms and noninvasive predictors: A national cross-sectional and cohort study

**DOI:** 10.1016/j.dld.2024.10.014

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | Low | Large national survey (CHARLS); representative population-based sampling |
| D2: Predictors | Low | Standardized survey instruments; non-invasive predictors feasible for web tool |
| D3: Outcome | High | Self-reported gastric ulcer diagnosis; no endoscopic or clinical verification |
| D4: Analysis | High | Self-reported outcome may overestimate or misclassify true gastric ulcers; limited validation |

## Key Concerns
- Self-reported gastric ulcer without endoscopic verification leads to outcome misclassification
- Patients may confuse gastric ulcers with other GI conditions (dyspepsia, GERD)
- Elderly Chinese population may not generalize to other demographics
- No validation with endoscopically confirmed cases

---

# Xu et al. (2022)

**Title:** Web-Based Risk Prediction Tool for an Individual's Risk of HIV and Sexually Transmitted Infections Using Machine Learning Algorithms: Development and External Validation Study

**DOI:** 10.2196/37850

**Tool:** PROBAST+AI | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Rating | Justification |
|--------|--------|---------------|
| D1: Participants | Low | Large clinic-based cohort; appropriate for sexual health screening tool development |
| D2: Predictors | Low | Standardized CASI system; consistent self-reported behavioral data |
| D3: Outcome | Low | Laboratory-confirmed HIV/STI diagnoses; appropriate gold standard |
| D4: Analysis | High | Single Australian clinic limits generalizability; temporal validation only within same center |

## Key Concerns
- Single sexual health clinic in Australia; unclear generalizability to other countries and healthcare settings
- Clinic attendees differ from general population; model for testing encouragement may miss those not seeking care
- Temporal validation only; no geographic external validation
- Exclusion of transgender individuals limits applicability

---


# Part 2: Newcastle-Ottawa Scale Assessment (n=1)

# López Seguí et al. (2020)

**Title:** Teleconsultations between Patients and Healthcare Professionals in Primary Care in Catalonia: The Evaluation of Text Classification Algorithms

**DOI:** 10.2196/16165

**Tool:** Newcastle-Ottawa Scale (Cohort) | **Overall Rating:** Good Quality (7/9 stars)

## Domain Ratings

| Domain | Stars | Justification |
|--------|-------|---------------|
| Selection | 4/4 | Somewhat representative sample; same community for comparison; secure EHR records; outcome not present at start |
| Comparability | 0/2 | No adjusted analyses controlling for confounders (age, clinical complexity, provider experience) |
| Outcome | 3/3 | Record linkage for outcome; adequate follow-up period (90 days); complete follow-up |

## Key Concerns
- No adjusted analyses for potential confounders limits causal inference
- Convenience sampling of 4 high-usage centers (only 6.8% of population had activated teleconsultation)
- Early adopter population may not generalize to broader primary care
- Outcome (visit avoidance) determined by treating clinician, not independently verified

**Note:** This study was also assessed with PROBAST for the ML model development component.

---


# Part 3: QUADAS-2 Adapted Assessment (n=1)

# Liu et al. (2024)

**Title:** Using large language model to guide patients to create efficient and comprehensive clinical care message

**DOI:** 10.1093/jamia/ocae142

**Tool:** QUADAS-2 Adapted (AI Studies) | **Overall Rating:** High Risk of Bias

## Domain Ratings

| Domain | Risk of Bias | Justification |
|--------|--------------|---------------|
| Data Selection | High | Only 7 scenarios; convenience sampling; no sample size justification; single-center |
| Index Test (AI) | Low | AI models well-described; outputs generated independently before expert rating |
| Reference Standard | Low | Blinded expert rating; ICC=0.76 demonstrating high inter-rater agreement |
| Flow and Timing | Low | All scenarios evaluated by all raters using same metrics |
| Analysis | Unclear | Appropriate statistics but very small sample limits power; no bias assessment of training data |

## Key Concerns
- Very small sample size (n=7 scenarios) severely limits generalizability and statistical power
- Convenience sampling based on physician selection of "common scenarios"
- Single US academic medical center; no external validation
- Physician ratings as surrogate outcomes rather than actual patient communication effectiveness

**Applicability:** High concern - selected sample may not represent diverse patient messages; surrogate outcomes only.

---


# Part 4: ROBINS-I Assessment (n=1)

# Busch et al. (2025)

**Title:** Evaluation of a Retrieval-Augmented Generation-Powered Chatbot for Pre-CT Informed Consent: a Prospective Comparative Study

**DOI:** 10.1007/s10278-025-01483-w

**Tool:** ROBINS-I | **Overall Rating:** Moderate Risk of Bias

## Domain Ratings

| Domain | Risk of Bias | Justification |
|--------|--------------|---------------|
| Confounding | Moderate | Groups balanced on measured factors; no formal adjustment; unmeasured confounders possible |
| Classification | Low | Clear intervention definition; assignment before outcome assessment |
| Selection | Low | All eligible patients invited; no differential selection based on prognosis |
| Missing Data | Low | Minimal missing data (~9%); complete outcome data for all participants |
| Outcome Measurement | Moderate | Self-reported outcomes; unblinded participants; potential novelty bias |
| Reported Results | Low | All pre-specified outcomes reported; both favorable and unfavorable results presented |

## Key Concerns
- Self-reported outcomes by unblinded participants creates potential for novelty or social desirability bias
- Single-center study with limited timeframe (86 participants)
- Allocation on specific days without formal randomization
- Chatbot less effective than physician at reducing patient concerns

**Direction of Bias:** Unpredictable - novelty bias could favor chatbot; social desirability could favor physician.
