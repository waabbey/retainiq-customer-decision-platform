# RetainIQ: Intelligent Customer Retention & Decision Platform

## 1. Executive Summary

RetainIQ is a data-driven customer decision intelligence platform designed to help e-commerce businesses make more informed marketing decisions.

The platform analyses customer characteristics, estimates the potential impact of marketing campaigns, evaluates experimental evidence and translates analytical findings into actionable business recommendations.

The project uses the Hillstrom Email Marketing dataset, a randomised email marketing experiment involving 64,000 customers. It compares two marketing campaigns — Mens E-Mail and Womens E-Mail — against a No E-Mail control group.

RetainIQ combines machine learning, uplift modelling, experimental validation and financial analysis within an interactive Streamlit dashboard.

The central objective is to move beyond predicting which customers are likely to purchase and instead investigate which customer groups may respond positively to a marketing intervention.

**Important:** The current implementation evaluates email marketing effectiveness. It does not directly measure churn reduction or long-term customer retention. Retention-focused capabilities are part of the platform's longer-term vision.

## 2. Business Problem

E-commerce businesses frequently spend money on marketing campaigns without fully understanding which customers are likely to respond positively to them.

Traditional predictive models often estimate the probability that a customer will purchase. However, a customer who is likely to purchase without receiving a campaign may not generate additional value from being targeted.

This creates several business challenges:

- Marketing budgets may be spent on customers who would have purchased anyway.
- Campaigns may target customers who are unlikely to respond.
- Businesses may confuse purchase probability with incremental marketing impact.
- Campaign profitability may be difficult to evaluate.
- Marketing decisions may rely on assumptions rather than experimental evidence.

RetainIQ addresses these challenges by combining customer-level uplift estimation with experimental evidence and financial decision-making.

## 3. Project Objectives

The primary objectives were to:

1. Explore and prepare a real-world customer marketing dataset.
2. Identify customer characteristics associated with marketing responsiveness.
3. Develop machine learning models to estimate treatment effects.
4. Compare campaign performance against a control group.
5. Evaluate the reliability of model-generated customer rankings.
6. Validate selected customer segments using experimental evidence.
7. Translate analytical results into business decisions.
8. Estimate campaign profitability under explicit financial assumptions.
9. Develop an interactive application for communicating analytical results.

## 4. Dataset Description

**Dataset:** Hillstrom Email Marketing Dataset

**Number of records:** 64,000 customers

**Number of original features:** 12

The dataset contains customer characteristics, marketing treatment assignments and post-treatment outcomes.

### Experimental groups

| Campaign group | Customers |
|---|---:|
| Womens E-Mail | 21,387 |
| Mens E-Mail | 21,307 |
| No E-Mail | 21,306 |
| **Total** | **64,000** |

The dataset contains a randomised experimental design, making it suitable for investigating the incremental impact of marketing campaigns.

### Important variables

| Variable | Description |
|---|---|
| recency | Time since the customer's previous purchase |
| history_segment | Historical purchasing category |
| history | Historical customer spending |
| mens | Whether the customer purchased men's merchandise previously |
| womens | Whether the customer purchased women's merchandise previously |
| newbie | Whether the customer is a new customer |
| zip_code | Customer geographical category |
| channel | Customer acquisition channel |
| segment | Assigned experimental marketing group |
| visit | Whether the customer visited the website |
| conversion | Whether the customer made a purchase |
| spend | Customer spending during the experiment |

The modelling process used pre-treatment customer characteristics as predictors. Post-treatment outcomes were reserved for evaluation.

## 5. Data Preparation and Feature Engineering

The dataset was inspected and prepared before model development.

The preparation process included:

- Reviewing dataset dimensions and column types.
- Checking missing values and data consistency.
- Examining the distribution of experimental groups.
- Identifying the distinction between pre-treatment features and post-treatment outcomes.
- Preparing campaign-specific treatment and control datasets.
- Separating training and testing observations.

### Feature selection

The following eight features were used for model training:

- recency
- history_segment
- history
- mens
- womens
- newbie
- zip_code
- channel

Numerical and categorical variables were handled separately as appropriate for the modelling pipeline.

Variables such as `visit`, `conversion` and `spend` were excluded from the predictor features because they represent outcomes observed after treatment assignment. Including them as predictors would introduce data leakage.

## 6. Machine Learning and Uplift Modelling

### 6.1 Why uplift modelling?

Traditional predictive modelling estimates the likelihood of an outcome.

Uplift modelling attempts to estimate how much an outcome changes because a customer receives a particular treatment.

Conceptually:

**Individual treatment effect:**

\[
\tau(x)=E[Y(1)\mid X=x]-E[Y(0)\mid X=x]
\]

Where:

- \(Y(1)\) represents the potential outcome under treatment.
- \(Y(0)\) represents the potential outcome under control.
- \(X\) represents customer characteristics.
- \(\tau(x)\) represents the estimated incremental treatment effect.

In practice, both potential outcomes cannot be observed for the same customer. Uplift modelling therefore estimates these effects using experimental data.

### 6.2 Campaign-specific modelling

Two separate campaign comparisons were developed:

1. Mens E-Mail versus No E-Mail.
2. Womens E-Mail versus No E-Mail.

This approach allowed each marketing campaign to be evaluated against its corresponding control group.

### 6.3 Models explored

The project explored:

- T-Learner
- S-Learner
- X-Learner

The X-Learner approach was used for the final uplift modelling workflow.

The implementation used Random Forest models with:

- 300 estimators.
- Minimum samples per leaf of 100.
- A 70/30 training and testing split.
- Random state of 42.
- Stratification by experimental segment.

The resulting models generated customer-level estimates of conversion and spending uplift.

## 7. Model Evaluation and Experimental Validation

Model evaluation focused on whether customer-level uplift rankings could identify groups with genuinely different treatment responses.

### 7.1 Qini evaluation

Qini-based evaluation was used to assess the quality of customer uplift rankings.

| Campaign | Qini score | Random ranking percentile | p-value |
|---|---:|---:|---:|
| Mens E-Mail | 0.417714 | 56.3% | 0.4376 |
| Womens E-Mail | 2.082604 | 77.8% | 0.2228 |

The random-ranking comparisons did not provide statistically convincing evidence that either model produced reliable individual customer rankings.

Consequently, the models should be treated as exploratory decision-support tools rather than deployment-ready causal targeting systems.

### 7.2 Average predicted campaign uplift

| Campaign | Predicted conversion uplift | Predicted spend uplift |
|---|---:|---:|
| Mens E-Mail | +0.0075926 | +0.894336 |
| Womens E-Mail | +0.0044571 | +0.551149 |

Both campaigns produced positive average predicted uplift estimates.

These are model predictions, not independently verified business outcomes.

## 8. Financial Segment Validation

To assess whether model-selected customer groups showed evidence of incremental spending, bootstrap validation was performed.

The observed spending uplift and 95% bootstrap confidence intervals were examined.

### Mens E-Mail

| Segment | Observed spend uplift | 95% confidence interval | Evidence |
|---|---:|---|---|
| High Potential | +0.5797 | [+0.0647, +1.1406] | Promising |
| Review | +0.4922 | [-0.5690, +1.6936] | Inconclusive |
| Do Not Target | -0.6041 | [-1.8984, +0.2980] | Inconclusive |

The Mens E-Mail High Potential segment showed promising positive spending evidence because its confidence interval excluded zero.

### Womens E-Mail

| Segment | Observed spend uplift | 95% confidence interval | Evidence |
|---|---:|---|---|
| High Potential | +0.2620 | [-0.2211, +0.7524] | Inconclusive |
| Review | -0.2678 | [-0.9264, +0.2414] | Inconclusive |
| Do Not Target | +0.0586 | [-0.9641, +1.1499] | Inconclusive |

The Womens E-Mail segments did not demonstrate statistically convincing spending uplift.

These analyses are exploratory. The groups were selected using model-generated predictions, and the confidence intervals do not account for all uncertainty arising from model training, selection and multiple comparisons.

## 9. Business Decision Engine

The decision engine converts customer-level model outputs and experimental evidence into practical recommendations.

Three principal decision categories are used:

### High Potential

Customers whose predicted conversion and spending uplift indicate potential incremental value.

They are prioritised for a controlled pilot only when supporting experimental evidence is promising.

### Review

Customers whose predicted outcomes or experimental evidence are mixed or inconclusive.

These customers require further evaluation rather than automatic campaign targeting.

### Do Not Target

Customers whose predicted conversion and spending uplift are both non-positive.

The current decision engine applies the following rules:

1. If both predicted conversion uplift and predicted spending uplift are non-positive, classify the customer as Do Not Target.
2. If the customer has promising evidence and is classified as High Potential, recommend Prioritise for Controlled Pilot.
3. Otherwise, recommend Review.

### Decision distribution

| Campaign | Prioritise for Controlled Pilot | Review | Do Not Target |
|---|---:|---:|---:|
| Mens E-Mail | 10,694 | 1,324 | 766 |
| Womens E-Mail | 0 | 9,672 | 3,136 |

The Womens E-Mail High Potential customers remain under Review because their experimental evidence was inconclusive.

This is intentional: a favourable prediction alone is insufficient justification for a confident business recommendation.

## 10. Financial Analysis

RetainIQ includes financial analysis to estimate the potential economic implications of campaign decisions.

The current financial model assumes an email marketing cost of $0.01 per targeted customer.

### Estimated campaign profitability

| Campaign | Estimated incremental profit |
|---|---:|
| Mens E-Mail | $12,227.20 |
| Womens E-Mail | $9,497.41 |

These figures are modelled estimates based on predicted uplift and the assumed campaign cost.

They are not verified realised profits.

The results are sensitive to the assumed campaign cost, model accuracy and the actual incremental customer spending generated by a campaign.

The financial analysis also includes:

- Campaign profitability.
- Return on investment estimates.
- Break-even analysis.
- Scenario analysis.
- Executive-level financial summaries.

## 11. Interactive Dashboard

The RetainIQ application was developed using Streamlit.

The dashboard contains five main sections:

### Executive Overview

Provides a high-level summary of campaign performance, customer decisions and financial outcomes.

### Customer Intelligence

Allows users to explore customer-level predictions, uplift estimates and business explanations.

### Campaign Decisioning

Displays customer classifications and campaign recommendations.

### Experimental Evidence

Communicates the experimental validation results and supporting evidence behind recommendations.

### Financial Analysis

Presents campaign profitability, ROI estimates, break-even analysis and financial scenarios.

## 12. Technology Stack

| Technology | Application |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning |
| Joblib | Model and decision-data serialisation |
| Streamlit | Interactive dashboard |
| Plotly / Matplotlib | Data visualisation |
| Git and GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

## 13. Project Limitations

Several limitations must be considered before using RetainIQ in a real business environment.

1. **Dataset scope:** The Hillstrom dataset evaluates email marketing interventions rather than long-term customer retention or churn.

2. **Model ranking reliability:** The Qini-based random-ranking comparisons did not establish statistically convincing individual uplift ranking performance.

3. **Exploratory segment validation:** The financial segment results are subject to model-selection and multiple-comparison limitations.

4. **Financial assumptions:** Campaign profitability depends on an assumed email cost and predicted incremental spending.

5. **External validity:** Results from this experimental dataset may not generalise to other e-commerce businesses, customer populations or marketing environments.

6. **Production readiness:** The current application is a working prototype. Production use would require additional monitoring, security, data governance, testing and integration work.

## 14. Future Improvements

Potential future development includes:

- Incorporating real e-commerce transaction and customer lifecycle data.
- Developing direct churn prediction and retention measurement capabilities.
- Evaluating customer lifetime value.
- Improving uplift model calibration and ranking reliability.
- Performing more rigorous out-of-sample and prospective experimental validation.
- Introducing campaign budget optimisation.
- Integrating with Shopify and marketing platforms.
- Developing automated data ingestion and model monitoring.
- Adding user authentication and business-specific workspaces.
- Supporting controlled campaign experiments and feedback loops.

The long-term vision is to develop RetainIQ into a broader customer decision intelligence platform that helps businesses understand customer behaviour, evaluate marketing interventions and allocate resources more effectively.

## 15. Conclusion

RetainIQ demonstrates how machine learning, experimental data and financial analysis can be combined to support practical marketing decisions.

The project goes beyond producing predictions by introducing experimental validation, evidence-based decision rules and financial evaluation.

An important finding is that promising model predictions do not automatically establish reliable individual treatment effects. RetainIQ therefore incorporates experimental evidence into its recommendations rather than relying entirely on predicted uplift.

The completed prototype demonstrates an end-to-end Data Science workflow, from data preparation and machine learning to business decision-making and cloud deployment.

**Project:** RetainIQ — Intelligent Customer Retention & Decision Platform

**Author:** Adeboye Waliyi Abiodun

**GitHub:** https://github.com/waabbey/retainiq-customer-decision-platform

**Application:** Deployed using Streamlit Community Cloud
