# loan-counterfactual-dashboard
Building a credit risk model using anonymized Indian banking and CIBIL data containing 51k applicants. The system predicts approval probability and generates counterfactual recommendations like reducing loan amount or improving credit utilization

## Business Problem

### Context

A leading Indian bank receives thousands of loan applications daily. Each application represents a decision: approve and earn interest income, or reject and avoid potential losses. Manual underwriting is slow, inconsistent, and expensive. The bank needs an automated, data-driven system to assess creditworthiness at scale.

### The Problem

Given a loan applicant's financial history — both internal bank records and external CIBIL credit bureau data — **predict the applicant's risk level** (P1: high risk to P4: very low risk) before approving or rejecting the loan.

This is a **multi-class classification problem** with real financial consequences:
- **False positives** (approving a high-risk applicant): Direct financial loss through default
- **False negatives** (rejecting a low-risk applicant): Lost revenue and customer dissatisfaction

### Why It Matters

- **Scale:** 51,336+ historical cases to learn from — too many for manual review
- **Fairness:** Decisions must comply with RBI lending guidelines — the model must not discriminate based on gender, age, or marital status
- **Explainability:** Rejected applicants deserve to know why they were denied and what they can change — motivating a counterfactual explanation dashboard

### Solution Approach

1. **Data Integration:** Merge internal bank data (account types, trade lines) with CIBIL bureau data (credit score, delinquency history, enquiries)
2. **Predictive Modelling:** Train classification models to predict `Approved_Flag`
3. **Fairness Audit:** Evaluate model bias across demographic groups
4. **Counterfactual Dashboard:** Build an interactive tool that explains decisions and suggests actionable changes for rejected applicants

### Dataset

This project uses the [Leading Indian Bank & CIBIL Real World Dataset](https://www.kaggle.com/datasets/saurabhbadole/leading-indian-bank-and-cibil-real-world-dataset) from Kaggle, containing 51,336 customer records with 87 features spanning internal banking data and external credit bureau information.

## File Structure

```
loan-counterfactual-dashboard/
│
├── data/
│   └── raw/
│       ├── External_Cibil_Dataset.xlsx
│       ├── Internal_Bank_Dataset.xlsx
│       └── Unseen_Dataset.xlsx
│
├── docs/
│   └── data_dictionary.md
│
├── notebooks/
│   └── 01_initial_data_inspection.ipynb
│
├── src/
│   ├── __init__.py
│   │
│   └── data/
│       ├── __init__.py
│       └── load_data.py
│
├── config.yaml
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```