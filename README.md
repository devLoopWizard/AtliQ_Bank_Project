# 💳 AtliQ Bank — E-MasterCard Analytics & A/B Testing

<div align="center">

![AtliQ Bank Banner](assets/banner.png)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![SciPy](https://img.shields.io/badge/SciPy-1.10%2B-8CAAE6?logo=scipy&logoColor=white)](https://scipy.org/)
[![Statsmodels](https://img.shields.io/badge/Statsmodels-0.14%2B-brightgreen)](https://www.statsmodels.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7%2B-orange)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-0.12%2B-teal)](https://seaborn.pydata.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-4479A1?logo=mysql&logoColor=white)](https://www.mysql.com/)
[![A/B Testing](https://img.shields.io/badge/A%2FB%20Testing-Statistically%20Significant%20(p%3C0.01)-success)](#phase-2-marketing-campaign-evaluation--ab-testing)

**A data-driven credit card portfolio analysis, customer segmentation, credit risk underwriting audit, and rigorous A/B marketing campaign hypothesis evaluation for AtliQ Bank.**

[Executive Summary](#-executive-summary) •
[Key Insights](#-key-insights--findings) •
[A/B Experiment](#-phase-2-marketing-campaign-evaluation--ab-testing) •
[Visual Dashboards](#-visual-dashboards) •
[Repository Structure](#-repository-structure) •
[Getting Started](#-getting-started)

---

</div>

## 📌 Executive Summary

AtliQ Bank launched the **E-MasterCard** credit card product to expand its retail consumer banking portfolio and capture digital transaction market share. To maximize adoption and profitability while controlling underwriting risk, the analytics team executed a comprehensive two-phase analytical strategy:

1. **Phase 1: Exploratory Data Analysis & Customer Risk Profiling**
   - Cleaned, imputed, and processed multi-table demographic, credit profile, and transactional records.
   - Identified core target demographics, income brackets across occupations, and geographical hot-spots.
   - Audited credit underwriting parameters (FICO/CIBIL credit score bands, assigned limits, outstanding debt exposure, and recent credit inquiries).
   - Mapped merchant ecosystem spending across dominant e-commerce channels (Amazon, Flipkart, Alibaba, Meesho) and payment methods to target conversion of debit and UPI users to credit cardholders.

2. **Phase 2: Post-Campaign Evaluation & Statistical A/B Testing**
   - Conducted statistical hypothesis testing (Two-Sample Z-Test, $\alpha = 0.05$) to measure whether a promotional cashback campaign generated a statistically significant uplift in daily cardholder transaction values.
   - Confirmed a **+6.70% spending lift** ($+\$14.81$ per transaction) at a **99% confidence level** ($p = 0.00599 < 0.01$), delivering executive justification for bank-wide rollout.

---

## 🚀 Key Insights & Findings

| Domain | Observation | Strategic Action / Takeaway |
| :--- | :--- | :--- |
| **A/B Campaign Impact** | Test Group mean spend (**$235.98**) exceeded Control Group (**$221.18**) with $Z = 2.748$ and $p = 0.00599$. | **Reject $H_0$**. Roll out the E-MasterCard promotional cashback campaign portfolio-wide. |
| **Demographics** | Core working demographic (**age 26–48**) comprises **56.7%** of the customer base. Urban/metro residents represent over **70%** of cardholders. | Focus acquisition marketing on urban professionals in the 26–48 bracket. |
| **Income Tiers** | Business Owners (median: **$261,192**) and Data Scientists (median: **$135,759**) boast the highest earning power. | Introduce tiered premium rewards (lounge access, international concierge) for top earning tiers. |
| **Credit Underwriting** | Strong positive linear correlation between Credit Score and assigned Credit Limit; highest customer counts in prime bands (**750–800**). | Maintain conservative credit limits on sub-600 scores; cap outstanding debt at 100% of limits to curb default risk. |
| **Merchant Platforms** | **Amazon** (151k txns) and **Flipkart** (122k txns) dominate total volume, concentrated in **Electronics** and **Fashion**. | Establish merchant co-branded partnership offers and category cashbacks with Amazon & Flipkart. |
| **Payment Channels** | UPI payments (**PhonePe 28.8%**, **GPay 21.8%**) total **50.6%** of transactions vs. **Credit Cards at 28.0%**. | High-potential conversion opportunity: incentivize UPI-linked credit card payments and fuel/utility reward multipliers. |

---

## 📊 Visual Dashboards

### 1. A/B Testing Statistical Experiment Evaluation
> Post-campaign daily spending trajectory, Kernel Density Estimation (KDE), and two-sample hypothesis scorecard.

![A/B Testing Experiment Dashboard](assets/ab_test_experiment.png)

* **Daily Trend**: 7-day moving averages illustrate sustained uplift in the test cohort throughout the 62-day experimental window.
* **Density Spread**: Test group distribution demonstrates a noticeable rightward shift in spending mass towards $\$250 - \$300+$ transaction values.
* **Statistical Scorecard**:
  * Control Group: $N = 62\text{ days}$, $\mu = \$221.18$, $\sigma = \$21.36$, $95\%\text{ CI} = [\$215.86, \$226.49]$
  * Test Group: $N = 62\text{ days}$, $\mu = \$235.98$, $\sigma = \$36.66$, $95\%\text{ CI} = [\$226.86, \$245.11]$
  * Test Statistic: $Z\text{-Score} = 2.7483$ ($Z_{\text{crit}} = 1.9600$ at $\alpha = 0.05$)
  * **$P\text{-Value} = 0.005991$ ($p < 0.01$) $\rightarrow$ Statistically Significant**

---

### 2. Customer Demographics & Socioeconomic Profiling
> Distribution of customer age, geographic location by gender, median income by profession, and age cohort segmentation.

![Customer Demographics Dashboard](assets/customer_demographics.png)

* **Age Profile**: Cleaned distribution centers on a mean of **35.5 years** and median of **32.0 years**, ideal for active credit card borrowing.
* **Age Groups**: Core Working (**56.7%**), Youth 18–25 (**24.6%**), Mature 49–80 (**18.7%**).
* **Location & Gender**: Strongest presence in urban metro regions with balanced gender representation across suburban and rural catchments.
* **Income by Occupation**: High-margin potential in Business Owners ($\$261\text{k}$) and Tech Professionals ($\$76\text{k} - \$135\text{k}$).

---

### 3. Credit Risk & Underwriting Profile Portfolio
> Risk assessment comparing credit score tiers, credit limit allocation, debt ceiling compliance, and recent inquiry frequency.

![Credit Risk Analysis Dashboard](assets/credit_risk_analysis.png)

* **Underwriting Discipline**: Direct positive correlation aligning assigned credit limits with proven creditworthiness.
* **Score Clustering**: Bimodal peaks at **300–450** (credit builders) and **750–800** (prime / super-prime borrowers).
* **Risk Capping**: Capped all debt balances that previously exceeded credit limits, enforcing clean regulatory ratios.
* **Inquiry Velocity**: Cardholders monitored for rapid inquiry velocity (0 to 4 credit pulls within the trailing 6 months).

---

### 4. Customer Transaction Ecosystem & Spending Patterns
> High-volume retail merchant platforms, category breakdowns, payment method splits, and merchant-category interaction.

![Transaction Behavior Dashboard](assets/transaction_behavior.png)

* **Platform Volume**: Amazon leads with **151,443** transactions, followed closely by Flipkart with **122,660** transactions.
* **Dominant Categories**: Electronics (**134,535** transactions) and Fashion & Apparel (**116,892** transactions) comprise over 60% of all spending.
* **Cross-Concentration Heatmap**: Amazon Electronics (**43,486**) and Amazon Fashion (**34,752**) represent the highest single transaction clusters.
* **Adoption Opportunity**: UPI platforms (PhonePe + GPay) command **50.6%** of volume, indicating a substantial addressable market to transition customers to E-MasterCard reward rails.

---

## 🔬 Phase 1: Data Cleaning & Customer Profiling

The raw data sources consist of customer records, credit bureau files, and transaction logs. Several preprocessing rules were implemented to ensure analytical validity:

1. **Annual Income Imputation**:
   - Outliers and zero values (`annual_income < 100`) were rectified by computing the **occupation-specific median income** and imputing missing records accordingly:
   $$\text{annual\_income}_{i} = \operatorname{median}(\text{annual\_income} \mid \text{occupation}_i)$$
2. **Age Normalization**:
   - Erroneous age entries (`age < 15` or `age > 80`) were replaced with the median age of the customer's occupation tier.
   - Customers were partitioned into three strategic cohorts:
     - **Youth (18–25)**
     - **Core Working (26–48)**
     - **Mature (49–80)**
3. **Credit Profile Deduplication & Mode Imputation**:
   - Deduplicated duplicate records per `cust_id` keeping the most recent bureau pull.
   - Segmented credit scores into 50-point bins: $[300-450, 450-500, \dots, 750-800]$.
   - Imputed missing credit limits using the **mode credit limit** of each respective credit score band.
4. **Risk Capping & Debt Enforcement**:
   - Applied risk constraint capping outstanding debt to the maximum credit limit:
   $$\text{outstanding\_debt}^* = \min(\text{outstanding\_debt},\, \text{credit\_limit})$$

---

## 🧪 Phase 2: Marketing Campaign Evaluation & A/B Testing

### Experiment Design
* **Control Group**: Cardholders engaging in regular baseline spending patterns without promotional communication.
* **Test Group**: Cardholders enrolled in the targeted E-MasterCard promotional cashback campaign.
* **Sample Size**: 62 daily observation intervals across both test and control segments.
* **Significance Level ($\alpha$)**: $0.05$ (Two-sided test; critical threshold $Z_{\alpha/2} = \pm 1.96$).
* **Statistical Power ($1 - \beta$)**: $0.80$ across effect sizes $[0.1, 0.9]$.

### Hypothesis Formulation
$$\begin{aligned}
H_0 &: \mu_{\text{test}} - \mu_{\text{control}} = 0 \quad \text{(The promotional campaign has no impact on average spend)} \\
H_1 &: \mu_{\text{test}} - \mu_{\text{control}} > 0 \quad \text{(The promotional campaign significantly increases average spend)}
\end{aligned}$$

### Test Statistic (Two-Sample Z-Test)
$$Z = \frac{\bar{X}_{\text{test}} - \bar{X}_{\text{control}}}{\sqrt{\frac{s^2_{\text{control}}}{n_{\text{control}}} + \frac{s^2_{\text{test}}}{n_{\text{test}}}}}$$

### Results
* **Control Group Mean ($\bar{X}_C$)**: $\$221.18$ ($\sigma_C = 21.36$)
* **Test Group Mean ($\bar{X}_T$)**: $\$235.98$ ($\sigma_T = 36.66$)
* **Incremental Dollar Lift**: **$+\$14.81$** per transaction
* **Relative Percentage Lift**: **$+6.70\%$**
* **Computed $Z$-Score**: **$2.7483$**
* **$P$-Value**: **$0.005991$** ($p < 0.01$)
* **Statistical Conclusion**: Since $Z = 2.7483 > 1.96$ and $p = 0.005991 < 0.05$, we **reject the null hypothesis $H_0$**. The campaign achieved statistically significant revenue uplift.

---

## 📁 Repository Structure

```text
AtliQ Bank Project/
├── assets/                                 # High-resolution charts and visual assets
│   ├── banner.png                          # Project header banner
│   ├── ab_test_experiment.png              # A/B test trajectory, KDE & scorecard
│   ├── customer_demographics.png           # Age, gender, location & income profiling
│   ├── credit_risk_analysis.png            # Credit score, limits, debt & inquiries
│   └── transaction_behavior.png            # Merchant platforms, categories & payment types
├── Phase-1/                                # Phase 1: Data cleaning & EDA
│   ├── E_MasterCardDump.sql                # Complete MySQL database export
│   ├── customers.csv                       # Customer demographics dataset
│   ├── credit_profiles.csv                 # Credit bureau scores, limits & debt records
│   ├── transactions.csv                    # Granular retail transactions dataset
│   ├── avg_transactions_after_campaign.csv # Campaign summary data
│   ├── customers_age_analysis.py           # Age distribution & demographic profiling
│   ├── customers_income_analysis.py        # Income cleaning & occupation analysis
│   ├── credit_scores_analysis.py           # Credit score binning & debt capping
│   └── transactions_analysis.py            # Platform & category cross-tabulation
├── Phase-2/                                # Phase 2: Hypothesis testing & A/B experiment
│   ├── avg_transactions_after_campaign.csv # Daily control vs. test transaction averages
│   └── post_campaign.py                    # Power analysis & two-sample Z-test calculation
├── scripts/                                # Utility scripts
│   └── generate_charts.py                  # Generates all 300-DPI visual assets
├── requirements.txt                        # Python dependencies
├── .gitignore                              # Git exclusion rules
└── README.md                               # Project documentation
```

---

## ⚙️ Getting Started

### 1. Prerequisites
* Python 3.10 or higher
* `pip` package manager
* *(Optional)* MySQL Server 8.0+ if you wish to query directly from the SQL database

### 2. Clone and Setup Environment

```bash
# Clone the repository
git clone https://github.com/your-username/AtliQ-Bank-Project.git
cd "AtliQ Bank Project"

# Create and activate a virtual environment
python -m venv .venv

# Windows:
.venv\Scripts\activate

# macOS / Linux:
source .venv/bin/activate

# Install required dependencies
pip install -r requirements.txt
```

### 3. Run Analysis Scripts

#### Generate All Visual Dashboards (300 DPI)
```bash
python scripts/generate_charts.py
```
*Outputs all high-resolution figures directly to the `assets/` directory.*

#### Run Phase 2 Hypothesis Test
```bash
cd Phase-2
python post_campaign.py
```

#### Run Phase 1 Demographic & Credit Audits
```bash
cd Phase-1

# Demographic & age segmentation
python customers_age_analysis.py

# Income imputation by occupation
python customers_income_analysis.py

# Credit score & debt limit capping
python credit_scores_analysis.py

# Transaction merchant platform analysis
python transactions_analysis.py
```

### 4. Optional: Import MySQL Database Dump
If you want to run SQL queries locally:
```bash
mysql -u root -p -e "CREATE DATABASE e_master_card;"
mysql -u root -p e_master_card < Phase-1/E_MasterCardDump.sql
```

---

## 💡 Strategic Business Recommendations

1. **Full Campaign Deployment**:
   - Roll out the E-MasterCard promotional cashback program across the entire active cardholder base. The $+6.70\%$ spend increase is statistically validated ($p < 0.01$) and yields immediate transactional fee expansion.
2. **Co-Branded E-Commerce Partnerships**:
   - Partner with **Amazon** and **Flipkart** to offer 5% accelerated cashback on **Electronics** and **Fashion & Apparel**, capturing the highest volume transaction corridors.
3. **UPI-to-Credit Transition Strategy**:
   - Over **50%** of customer transactions are processed via PhonePe and GPay. Introduce a "Scan & Pay via E-MasterCard Credit Card" feature with zero markup and 2x reward points to convert debit/UPI habitual spenders.
4. **Targeted Premium Tier for Affluent Professionals**:
   - Design a premium card tier ("E-MasterCard Black") customized for Business Owners and Tech Specialists (median earnings $>\$100\text{k}$) offering airport lounge access, dynamic credit line adjustments, and higher reward caps.
5. **Credit Risk Mitigation**:
   - Strictly maintain the $100\%$ debt-to-limit ceiling and set automated freeze triggers on cardholders registering $>3$ credit inquiries within a 6-month span.

---

## 🛠️ Technology Stack

* **Data Manipulation**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
* **Statistical Modeling**: [SciPy Stats](https://docs.scipy.org/doc/scipy/reference/stats.html), [Statsmodels](https://www.statsmodels.org/)
* **Data Visualization**: [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/)
* **Database & ORM**: [MySQL](https://www.mysql.com/), [SQLAlchemy](https://www.sqlalchemy.org/), [PyMySQL](https://pymysql.readthedocs.io/)
* **IDE & Tooling**: PyCharm, VS Code, Git

---

## 📜 License

This project is licensed under the [MIT License](LICENSE) - feel free to use and adapt this repository for educational and analytical purposes.
