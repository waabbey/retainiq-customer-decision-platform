# RetainIQ – Intelligent Customer Retention & Decision Platform

RetainIQ is a data-driven customer intelligence and marketing decision platform designed to help e-commerce businesses make better customer targeting and campaign investment decisions.

The platform combines machine learning, causal uplift modelling, experimental validation, and financial analysis to transform customer data into actionable business recommendations.

## Project Overview

Many e-commerce businesses spend money on marketing campaigns without knowing which customers are most likely to respond positively or whether the campaign investment will generate incremental value.

RetainIQ explores how machine learning and experimental evidence can support more informed customer targeting decisions.

Using the Hillstrom Email Marketing dataset, the project evaluates two marketing campaigns and develops a decision framework for identifying promising customer groups.

**Important:** The underlying Hillstrom experiment evaluates email marketing effectiveness, not customer churn or long-term retention directly. RetainIQ's current implementation focuses on campaign decision intelligence.

## Key Features

- **Customer Intelligence:** Estimates customer-level responses to marketing interventions.
- **Uplift Modelling:** Implements T-Learner, S-Learner and X-Learner approaches.
- **Experimental Validation:** Evaluates campaign effects using confidence intervals, bootstrap validation and ranking comparisons.
- **Decision Engine:** Combines model predictions with experimental evidence to generate business recommendations.
- **Financial Analysis:** Estimates campaign profitability, return on investment and break-even email costs.
- **Interactive Dashboard:** Presents campaign performance, customer recommendations, evidence and financial scenarios.

## Technology Stack

- Python
- Pandas and NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- Plotly
- Google Colab
- Git and GitHub

## Dataset

The project uses the **Hillstrom Email Marketing Dataset**, containing approximately 64,000 customers assigned to three experimental groups:

- Mens E-Mail
- Womens E-Mail
- No E-Mail (control)

The dataset includes customer characteristics, campaign assignment, website visits, purchases and spending.

## Modelling Methodology

The project follows an experimental marketing analytics workflow:

1. Data cleaning and exploratory analysis.
2. Customer feature preparation.
3. Campaign-specific treatment and control comparisons.
4. Uplift modelling using meta-learners.
5. Evaluation of predicted treatment-effect rankings.
6. Bootstrap-based experimental validation.
7. Financial scenario analysis.
8. Evidence-informed decision recommendations.

## Decision Framework

RetainIQ combines predicted financial potential with experimental evidence.

Its decision categories include:

| Decision | Meaning |
|---|---|
| Prioritise for Controlled Pilot | Promising financial potential with supporting experimental evidence |
| Review | Evidence or predicted outcomes are inconclusive |
| Do Not Target | Predicted conversion and spending uplift are both non-positive |

These are exploratory recommendations, not guarantees of individual customer response.

## Important Findings

- The Mens E-Mail campaign showed stronger overall experimental effects than the control group.
- The Womens E-Mail campaign also showed positive average effects, although individual financial segments had inconclusive validation.
- The Mens High Potential segment showed promising observed spending uplift.
- Individual-level uplift rankings were not yet statistically convincing against shuffled-ranking benchmarks.
- Financial projections depend on assumed email delivery costs and model-predicted spending uplift.

## Project Limitations

- The dataset comes from a historical email marketing experiment.
- The project does not directly establish long-term customer retention or churn reduction.
- Individual treatment effects cannot be observed directly.
- Some financial estimates rely on model predictions rather than verified realised revenue.
- The assumed email delivery cost is illustrative.
- Further validation is required before
