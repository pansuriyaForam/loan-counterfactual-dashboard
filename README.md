# loan-counterfactual-dashboard
Building a credit risk model using anonymized Indian banking and CIBIL data containing 51k applicants. The system predicts approval probability and generates counterfactual recommendations like reducing loan amount or improving credit utilization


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