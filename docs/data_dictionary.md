# Data Dictionary — Indian Bank Credit Risk Dataset

## Overview

This dataset combines **internal banking data** and **external CIBIL bureau data** from a leading Indian bank, merged on a unique customer identifier (`PROSPECTID`). It is used to predict a customer's creditworthiness, represented by the target variable `Approved_Flag`.

- **Total rows (post-merge):** 51,336
- **Total columns:** 87 (1 merge key + 25 internal features + 61 external features)
- **Merge key:** `PROSPECTID`
- **Target:** `Approved_Flag`

---

## Target Variable

| # | Variable | Description | Values |
|---|----------|-------------|--------|
| 1 | `Approved_Flag` | Customer priority/risk level assigned by the bank | `P1` — Highest risk / likely defaulter<br>`P2` — Medium risk<br>`P3` — Low risk<br>`P4` — Very low risk / excellent customer |

**Distribution:**
- P1: 5,803 (11.3%)
- P2: 32,199 (62.7%)
- P3: 7,452 (14.5%)
- P4: 5,882 (11.5%)

> ⚠️ **Note:** The target is highly imbalanced. P2 dominates with ~63% of samples.

---

## Merge Key

| # | Variable | Description | Type | Source |
|---|----------|-------------|------|--------|
| 1 | `PROSPECTID` | Unique customer identifier used to join internal and CIBIL datasets | Integer | Both |

---

## Section A: Internal Banking Data (25 features)

These features come from the bank's own records — account types, trade lines, and payment history they already hold on the customer.

### A1 — Trade Line Summary

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 2 | `Total_TL` | Total trade lines (credit accounts) in the customer's credit bureau report | Integer |
| 3 | `Tot_Closed_TL` | Total closed trade lines / accounts | Integer |
| 4 | `Tot_Active_TL` | Total currently active accounts | Integer |
| 5 | `pct_active_tl` | Percentage of trade lines that are active | Float |
| 6 | `pct_closed_tl` | Percentage of trade lines that are closed | Float |
| 7 | `pct_of_active_TLs_ever` | Percent of accounts that have ever been active | Float |

### A2 — Recent Account Activity (Last 6 Months)

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 8 | `Total_TL_opened_L6M` | Total accounts opened in the last 6 months | Integer |
| 9 | `Tot_TL_closed_L6M` | Total accounts closed in the last 6 months | Integer |
| 10 | `pct_tl_open_L6M` | Percentage of accounts opened in the last 6 months | Float |
| 11 | `pct_tl_closed_L6M` | Percentage of accounts closed in the last 6 months | Float |

### A3 — Recent Account Activity (Last 12 Months)

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 12 | `Total_TL_opened_L12M` | Total accounts opened in the last 12 months | Integer |
| 13 | `Tot_TL_closed_L12M` | Total accounts closed in the last 12 months | Integer |
| 14 | `pct_tl_open_L12M` | Percentage of accounts opened in the last 12 months | Float |
| 15 | `pct_tl_closed_L12M` | Percentage of accounts closed in the last 12 months | Float |

### A4 — Payment & Delinquency Summary

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 16 | `Tot_Missed_Pmnt` | Total number of missed payments across all accounts | Integer |

### A5 — Account Type Breakdown

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 17 | `Auto_TL` | Count of automobile (car) loan accounts | Integer |
| 18 | `CC_TL` | Count of credit card accounts | Integer |
| 19 | `Consumer_TL` | Count of consumer durable goods loan accounts | Integer |
| 20 | `Gold_TL` | Count of gold loan accounts | Integer |
| 21 | `Home_TL` | Count of housing (home) loan accounts | Integer |
| 22 | `PL_TL` | Count of personal loan accounts | Integer |
| 23 | `Secured_TL` | Count of secured (collateral-backed) accounts | Integer |
| 24 | `Unsecured_TL` | Count of unsecured (no collateral) accounts | Integer |
| 25 | `Other_TL` | Count of other/miscellaneous account types | Integer |

### A6 — Account Age

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 26 | `Age_Oldest_TL` | Age (in months) of the customer's oldest opened account | Integer |
| 27 | `Age_Newest_TL` | Age (in months) of the customer's most recently opened account | Integer |

---

## Section B: External CIBIL Bureau Data (61 features)

These features come from **CIBIL** (Credit Information Bureau India Limited), India's largest credit bureau — equivalent to Experian or Equifax. They represent the customer's public credit reputation.

### B1 — Payment Delinquency History

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 28 | `time_since_recent_payment` | Months since the most recent payment was made | Integer |
| 29 | `time_since_first_deliquency` | Months since the first ever delinquency (missed payment) | Integer |
| 30 | `time_since_recent_deliquency` | Months since the most recent delinquency | Integer |
| 31 | `num_times_delinquent` | Total number of times the customer has been delinquent | Integer |
| 32 | `max_delinquency_level` | Maximum delinquency level ever reached | Integer |
| 33 | `max_recent_level_of_deliq` | Maximum delinquency level in the recent period | Integer |
| 34 | `recent_level_of_deliq` | Most recent delinquency level recorded | Integer |

### B2 — Delinquency Counts (Time-Windowed)

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 35 | `num_deliq_6mts` | Number of delinquencies in the last 6 months | Integer |
| 36 | `num_deliq_12mts` | Number of delinquencies in the last 12 months | Integer |
| 37 | `num_deliq_6_12mts` | Number of delinquencies between 6 and 12 months ago | Integer |
| 38 | `max_deliq_6mts` | Maximum delinquency level in the last 6 months | Integer |
| 39 | `max_deliq_12mts` | Maximum delinquency level in the last 12 months | Integer |

### B3 — Days Past Due (DPD) Counters

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 40 | `num_times_30p_dpd` | Number of times payment was 30+ days past due | Integer |
| 41 | `num_times_60p_dpd` | Number of times payment was 60+ days past due | Integer |

### B4 — Payment Quality Classifications

In Indian banking, asset quality is classified into Standard, Substandard, Doubtful, and Loss categories per RBI guidelines.

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 42 | `num_std` | Number of standard (on-time, full) payments | Integer |
| 43 | `num_std_6mts` | Standard payments in last 6 months | Integer |
| 44 | `num_std_12mts` | Standard payments in last 12 months | Integer |
| 45 | `num_sub` | Number of substandard payments (not making full payment) | Integer |
| 46 | `num_sub_6mts` | Substandard payments in last 6 months | Integer |
| 47 | `num_sub_12mts` | Substandard payments in last 12 months | Integer |
| 48 | `num_dbt` | Number of doubtful payments (likely unrecoverable) | Integer |
| 49 | `num_dbt_6mts` | Doubtful payments in last 6 months | Integer |
| 50 | `num_dbt_12mts` | Doubtful payments in last 12 months | Integer |
| 51 | `num_lss` | Number of loss accounts (confirmed write-offs) | Integer |
| 52 | `num_lss_6mts` | Loss accounts in last 6 months | Integer |
| 53 | `num_lss_12mts` | Loss accounts in last 12 months | Integer |

### B5 — Credit Enquiries

Every time a lender checks your CIBIL report (e.g., when you apply for a loan), an "enquiry" is recorded. Too many enquiries in a short period signals credit-hungry behaviour.

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 54 | `tot_enq` | Total number of credit enquiries ever made | Integer |
| 55 | `CC_enq` | Total credit card enquiries | Integer |
| 56 | `CC_enq_L6m` | Credit card enquiries in last 6 months | Integer |
| 57 | `CC_enq_L12m` | Credit card enquiries in last 12 months | Integer |
| 58 | `PL_enq` | Total personal loan enquiries | Integer |
| 59 | `PL_enq_L6m` | Personal loan enquiries in last 6 months | Integer |
| 60 | `PL_enq_L12m` | Personal loan enquiries in last 12 months | Integer |
| 61 | `time_since_recent_enq` | Months since the most recent enquiry | Integer |
| 62 | `enq_L12m` | Total enquiries in last 12 months | Integer |
| 63 | `enq_L6m` | Total enquiries in last 6 months | Integer |
| 64 | `enq_L3m` | Total enquiries in last 3 months | Integer |

### B6 — Enquiry Ratios & Product Flags

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 65 | `pct_PL_enq_L6m_of_L12m` | % of PL enquiries in L6M vs L12M | Float |
| 66 | `pct_CC_enq_L6m_of_L12m` | % of CC enquiries in L6M vs L12M | Float |
| 67 | `pct_PL_enq_L6m_of_ever` | % of PL enquiries in L6M vs total ever | Float |
| 68 | `pct_CC_enq_L6m_of_ever` | % of CC enquiries in L6M vs total ever | Float |
| 69 | `pct_opened_TLs_L6m_of_L12m` | % accounts opened in L6M compared to L12M | Float |
| 70 | `last_prod_enq2` | Latest financial product the customer enquired about | Categorical |
| 71 | `first_prod_enq2` | First financial product the customer ever enquired about | Categorical |

### B7 — Credit Utilisation

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 72 | `CC_utilization` | Credit card utilisation rate (amount used / limit) | Float |
| 73 | `CC_Flag` | Whether customer has a credit card (binary indicator) | Binary |
| 74 | `PL_utilization` | Personal loan utilisation rate | Float |
| 75 | `PL_Flag` | Whether customer has a personal loan (binary indicator) | Binary |
| 76 | `pct_currentBal_all_TL` | Current balance as percentage across all trade lines | Float |
| 77 | `max_unsec_exposure_inPct` | Maximum unsecured exposure as a percentage | Float |

### B8 — Other Flags

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 78 | `HL_Flag` | Housing loan flag (1 = has home loan) | Binary |
| 79 | `GL_Flag` | Gold loan flag (1 = has gold loan) | Binary |

### B9 — Credit Score

| # | Variable | Description | Type |
|---|----------|-------------|------|
| 80 | `Credit_Score` | Applicant's CIBIL credit score (higher = more creditworthy) | Integer |

### B10 — Demographics

| # | Variable | Description | Type | Values |
|---|----------|-------------|------|--------|
| 81 | `MARITALSTATUS` | Marital status of the applicant | Categorical | e.g., Married, Single |
| 82 | `EDUCATION` | Highest education level attained | Categorical | e.g., Graduate, Post-Graduate |
| 83 | `AGE` | Age of the applicant (in years) | Integer | — |
| 84 | `GENDER` | Gender of the applicant | Categorical | Male, Female |
| 85 | `NETMONTHLYINCOME` | Net monthly income of the applicant (in INR) | Float | — |
| 86 | `Time_With_Curr_Empr` | Time (in months) with current employer | Integer | — |

---

## Notes

1. **Source:** This dataset is from Kaggle — [Leading Indian Bank & CIBIL Real World Dataset](https://www.kaggle.com/datasets/saurabhbadole/leading-indian-bank-and-cibil-real-world-dataset) by Saurabh Badole.
2. **License:** World Bank Dataset Terms of Use.
3. **Merge Logic:** Internal and external datasets are joined on `PROSPECTID` using an inner join. All 51,336 customers have records in both sources.
4. **Data Quality Caveats:**
   - Some features (especially CIBIL ones) may contain missing values — to be assessed during EDA.
   - Demographics (gender, age, marital status) are included — these require fairness analysis per RBI lending guidelines.
   - Target class imbalance (P2 = 62.7%) will need handling during modelling.
5. **Delinquency Levels:** While the exact numeric encoding isn't documented, typically higher values indicate more severe delinquency (e.g., 0 = current, 1 = 30 DPD, 2 = 60 DPD, 3 = 90+ DPD).

---

*Last updated: July 2026 — Milestone 1*