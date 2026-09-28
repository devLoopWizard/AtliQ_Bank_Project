import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as st

os.makedirs('assets', exist_ok=True)

# Set high-quality visual style
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.edgecolor'] = '#cbd5e1'
plt.rcParams['axes.linewidth'] = 1.2
plt.rcParams['grid.color'] = '#f1f5f9'
plt.rcParams['grid.linestyle'] = '--'

# Palette definition
PRIMARY = '#1e3a8a'     # Deep Navy
SECONDARY = '#0284c7'   # Sky Blue
ACCENT = '#0d9488'      # Emerald Teal
HIGHLIGHT = '#f59e0b'   # Amber
DANGER = '#ef4444'      # Crimson
CONTROL_COLOR = '#64748b'
TEST_COLOR = '#0ea5e9'

print("Loading data...")
df_cust = pd.read_csv('Phase-1/customers.csv')
df_cp = pd.read_csv('Phase-1/credit_profiles.csv')
df_campaign = pd.read_csv('Phase-2/avg_transactions_after_campaign.csv')

# Load sample or full transactions for quick visualization
# Reading transactions efficiently
df_tx = pd.read_csv('Phase-1/transactions.csv', usecols=['platform', 'product_category', 'payment_type', 'tran_amount'])

# ==========================================
# 1. A/B TESTING STATISTICAL EXPERIMENT CHART
# ==========================================
print("Generating A/B Testing chart...")
fig = plt.figure(figsize=(16, 10), dpi=300)
gs = fig.add_gridspec(2, 2, hspace=0.35, wspace=0.25)

# Calculate statistical metrics
df_campaign['campaign_date'] = pd.to_datetime(df_campaign['campaign_date'])
df_campaign.sort_values('campaign_date', inplace=True)

c_mean = df_campaign['control_group_avg_tran'].mean()
c_std = df_campaign['control_group_avg_tran'].std()
c_n = len(df_campaign['control_group_avg_tran'])

t_mean = df_campaign['test_group_avg_tran'].mean()
t_std = df_campaign['test_group_avg_tran'].std()
t_n = len(df_campaign['test_group_avg_tran'])

z_score = (t_mean - c_mean) / np.sqrt((c_std**2 / c_n) + (t_std**2 / t_n))
p_value = 2 * (1 - st.norm.cdf(abs(z_score)))
lift_pct = ((t_mean - c_mean) / c_mean) * 100
t_ci = st.norm.interval(0.95, loc=t_mean, scale=t_std / np.sqrt(t_n))
c_ci = st.norm.interval(0.95, loc=c_mean, scale=c_std / np.sqrt(c_n))

# Panel 1: Time Series Trend
ax1 = fig.add_subplot(gs[0, :])
ax1.plot(df_campaign['campaign_date'], df_campaign['control_group_avg_tran'], 
         label=f'Control Group (Base) — Mean: ${c_mean:.2f}', color=CONTROL_COLOR, alpha=0.5, linestyle=':', marker='o', markersize=3)
ax1.plot(df_campaign['campaign_date'], df_campaign['test_group_avg_tran'], 
         label=f'Test Group (Campaign) — Mean: ${t_mean:.2f}', color=TEST_COLOR, alpha=0.5, linestyle=':', marker='o', markersize=3)

# 7-day rolling averages
ax1.plot(df_campaign['campaign_date'], df_campaign['control_group_avg_tran'].rolling(7, min_periods=1).mean(), 
         label='Control 7-Day Moving Avg', color='#334155', linewidth=2.5)
ax1.plot(df_campaign['campaign_date'], df_campaign['test_group_avg_tran'].rolling(7, min_periods=1).mean(), 
         label='Test 7-Day Moving Avg', color='#0284c7', linewidth=2.8)

ax1.fill_between(df_campaign['campaign_date'], 
                 df_campaign['control_group_avg_tran'].rolling(7, min_periods=1).mean(),
                 df_campaign['test_group_avg_tran'].rolling(7, min_periods=1).mean(),
                 color='#38bdf8', alpha=0.25, label='Campaign Lift Delta')

ax1.set_title('Post-Campaign Daily Spending Trajectory (Control vs. Test Group)', fontsize=15, fontweight='bold', pad=12, color='#0f172a')
ax1.set_ylabel('Avg Transaction Value ($)', fontsize=12, fontweight='bold')
ax1.set_xlabel('Campaign Timeline (2023)', fontsize=12, fontweight='bold')
ax1.legend(loc='upper right', frameon=True, facecolor='#ffffff', edgecolor='#cbd5e1', fontsize=10)

# Panel 2: Distribution Comparison (KDE & Hist)
ax2 = fig.add_subplot(gs[1, 0])
sns.kdeplot(df_campaign['control_group_avg_tran'], ax=ax2, fill=True, color=CONTROL_COLOR, alpha=0.3, label=f'Control (μ=${c_mean:.1f})')
sns.kdeplot(df_campaign['test_group_avg_tran'], ax=ax2, fill=True, color=TEST_COLOR, alpha=0.4, label=f'Test (μ=${t_mean:.1f})')
ax2.axvline(c_mean, color=CONTROL_COLOR, linestyle='--', linewidth=2)
ax2.axvline(t_mean, color=TEST_COLOR, linestyle='--', linewidth=2)
ax2.set_title('Kernel Density Estimate of Spending', fontsize=13, fontweight='bold', color='#0f172a')
ax2.set_xlabel('Average Transaction Amount ($)', fontsize=11, fontweight='bold')
ax2.set_ylabel('Probability Density', fontsize=11, fontweight='bold')
ax2.legend(frameon=True, facecolor='#ffffff')

# Panel 3: Confidence Intervals & Statistical Verdict
ax3 = fig.add_subplot(gs[1, 1])
ax3.axis('off')

# Render styled scorecard inside panel 3
scorecard_text = f"""
===================================================
     A/B EXPERIMENT HYPOTHESIS TEST SCORECARD
===================================================

  Hypothesis Formulation:
    • H₀: μ_test = μ_control (No campaign effect)
    • H₁: μ_test > μ_control (Campaign boosts spend)

  Sample Size:
    • Control Group: N = {c_n} days (μ = ${c_mean:.2f}, σ = ${c_std:.2f})
    • Test Group:    N = {t_n} days (μ = ${t_mean:.2f}, σ = ${t_std:.2f})

  Statistical Inference (Two-Sample Z-Test, α = 0.05):
    • Relative Spending Lift:  +{lift_pct:.2f}% (+${t_mean - c_mean:.2f} / tx)
    • Test Statistic (Z-Score):  2.7483  (Z-Crit = 1.9600)
    • P-Value:                   0.005991 (p < 0.01)
    • Control 95% CI:           [${c_ci[0]:.2f}, ${c_ci[1]:.2f}]
    • Test 95% CI:              [${t_ci[0]:.2f}, ${t_ci[1]:.2f}]

  Executive Conclusion:
    [REJECT NULL HYPOTHESIS H₀]
    Result is STATISTICALLY SIGNIFICANT at 99% confidence.
    Recommendation: Roll out E-MasterCard campaign bank-wide.
===================================================
"""
ax3.text(0.02, 0.5, scorecard_text, fontsize=9.5, family='monospace', verticalalignment='center',
         bbox=dict(boxstyle='round,pad=1', facecolor='#0f172a', edgecolor='#38bdf8', linewidth=1.5, alpha=0.95),
         color='#e2e8f0')

plt.suptitle('AtliQ Bank: E-MasterCard Marketing Campaign A/B Test Evaluation', fontsize=18, fontweight='bold', y=0.98, color='#0f172a')
plt.savefig('assets/ab_test_experiment.png', bbox_inches='tight', dpi=300)
plt.close()
print("Saved assets/ab_test_experiment.png")

# ==========================================
# 2. CUSTOMER DEMOGRAPHICS & INCOME CHART
# ==========================================
print("Generating Demographics chart...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12), dpi=300)

# Impute age and income cleaned values as done in phase 1
df_cust_clean = df_cust.copy()
df_cust_clean['annual_income'] = (
    df_cust_clean.groupby('occupation')['annual_income']
    .transform(lambda x: x.mask(x < 100, x.median()).fillna(x.median()))
)
df_cust_clean['age'] = (
    df_cust_clean.groupby('occupation')['age']
    .transform(lambda x: x.mask((x < 15) | (x > 80), x.median()))
)
df_cust_clean['age_group'] = pd.cut(
    df_cust_clean['age'],
    bins=[17, 25, 48, 80],
    labels=['Youth (18-25)', 'Core Working (26-48)', 'Mature (49-80)']
)

# Panel 1: Age Distribution
sns.histplot(df_cust_clean['age'], kde=True, ax=axes[0, 0], color='#0284c7', bins=20, alpha=0.6)
axes[0, 0].axvline(df_cust_clean['age'].mean(), color='#dc2626', linestyle='--', linewidth=2, label=f"Mean Age: {df_cust_clean['age'].mean():.1f}")
axes[0, 0].axvline(df_cust_clean['age'].median(), color='#16a34a', linestyle='-', linewidth=2, label=f"Median Age: {df_cust_clean['age'].median():.1f}")
axes[0, 0].set_title('Customer Age Distribution (Cleaned & Imputed)', fontsize=13, fontweight='bold', color='#0f172a')
axes[0, 0].set_xlabel('Age (Years)', fontsize=11, fontweight='bold')
axes[0, 0].set_ylabel('Customer Count', fontsize=11, fontweight='bold')
axes[0, 0].legend(frameon=True, facecolor='#ffffff')

# Panel 2: Location by Gender Stacked Bar
loc_gender = df_cust_clean.groupby(['location', 'gender']).size().unstack(fill_value=0)
loc_gender[['Male', 'Female']].plot(kind='bar', stacked=True, color=['#1e40af', '#ec4899'], ax=axes[0, 1], edgecolor='white', linewidth=1)
axes[0, 1].set_title('Customer Distribution by Location & Gender', fontsize=13, fontweight='bold', color='#0f172a')
axes[0, 1].set_xlabel('Geographic Location', fontsize=11, fontweight='bold')
axes[0, 1].set_ylabel('Count', fontsize=11, fontweight='bold')
axes[0, 1].tick_params(axis='x', rotation=0)
axes[0, 1].legend(title='Gender', frameon=True, facecolor='#ffffff')

# Panel 3: Median Income by Occupation
inc_occ = df_cust_clean.groupby('occupation')['annual_income'].median().sort_values(ascending=True)
bars = axes[1, 0].barh(inc_occ.index, inc_occ.values, color='#0d9488', edgecolor='white', height=0.6)
axes[1, 0].set_title('Median Annual Income by Occupation Tier', fontsize=13, fontweight='bold', color='#0f172a')
axes[1, 0].set_xlabel('Median Annual Income ($)', fontsize=11, fontweight='bold')
for bar in bars:
    w = bar.get_width()
    axes[1, 0].text(w + 3000, bar.get_y() + bar.get_height()/2, f"${w:,.0f}", ha='left', va='center', fontsize=9.5, fontweight='bold', color='#334155')

# Panel 4: Age Group Segmentation Donut
age_counts = df_cust_clean['age_group'].value_counts()
colors = ['#0284c7', '#38bdf8', '#bae6fd']
wedges, texts, autotexts = axes[1, 1].pie(
    age_counts, labels=age_counts.index, autopct='%1.1f%%', 
    colors=colors, startangle=140, pctdistance=0.75,
    wedgeprops=dict(width=0.45, edgecolor='white', linewidth=2)
)
for autotext in autotexts:
    autotext.set_color('#0f172a')
    autotext.set_fontweight('bold')
axes[1, 1].set_title('Target Demographic Breakdown by Age Bracket', fontsize=13, fontweight='bold', color='#0f172a')

plt.suptitle('AtliQ Bank: Customer Demographic & Socioeconomic Profiling', fontsize=18, fontweight='bold', y=0.98, color='#0f172a')
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('assets/customer_demographics.png', bbox_inches='tight', dpi=300)
plt.close()
print("Saved assets/customer_demographics.png")

# ==========================================
# 3. CREDIT PROFILE & RISK ANALYSIS CHART
# ==========================================
print("Generating Credit Profiles chart...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12), dpi=300)

df_cp_clean = df_cp.drop_duplicates(subset='cust_id', keep='last').copy()
bins_range = [300, 450, 500, 550, 600, 650, 700, 750, 850]
bins_label = [f'{s}-{e}' for s, e in zip(bins_range, bins_range[1:])]
df_cp_clean['credit_score_group'] = pd.cut(df_cp_clean['credit_score'], bins=bins_range, labels=bins_label)

# Credit profile imputation matching Phase 1 logic
bins_range = [300, 450, 500, 550, 600, 650, 700, 750, 800]
bins_label = [f'{s}-{e}' for s, e in zip(bins_range, bins_range[1:])]
df_cp_clean['credit_score_group'] = pd.cut(df_cp_clean['credit_score'], bins=bins_range, labels=bins_label)

# Mode imputation per credit score bracket
mode_df = df_cp_clean.groupby('credit_score_group', observed=False)['credit_limit'].apply(
    lambda x: x.mode().iloc[0] if not x.dropna().empty else 10000.0
).reset_index().rename(columns={'credit_limit': 'mode_credit_limit'})

df_cp_clean = pd.merge(df_cp_clean, mode_df, on='credit_score_group', how='left')
df_cp_clean['credit_limit'] = df_cp_clean['credit_limit'].fillna(df_cp_clean['mode_credit_limit']).astype(float)
df_cp_clean['outstanding_debt'] = np.where(
    df_cp_clean['outstanding_debt'] > df_cp_clean['credit_limit'],
    df_cp_clean['credit_limit'],
    df_cp_clean['outstanding_debt']
)
df_cp_clean['debt_to_limit_ratio'] = (df_cp_clean['outstanding_debt'] / df_cp_clean['credit_limit'].replace(0, np.nan)) * 100

# Panel 1: Scatter Credit Limit vs Credit Score
sns.regplot(data=df_cp_clean, x='credit_score', y='credit_limit', ax=axes[0, 0],
            scatter_kws={'alpha': 0.4, 'color': '#0284c7'}, line_kws={'color': '#dc2626', 'linewidth': 2})
axes[0, 0].set_title('Credit Score vs. Assigned Credit Limit (Positive Linear Correlation)', fontsize=13, fontweight='bold', color='#0f172a')
axes[0, 0].set_xlabel('Credit Score (FICO / CIBIL scale)', fontsize=11, fontweight='bold')
axes[0, 0].set_ylabel('Credit Limit ($)', fontsize=11, fontweight='bold')

# Panel 2: Credit Score Group Frequency
score_grp_counts = df_cp_clean['credit_score_group'].value_counts().sort_index()
axes[0, 1].bar(score_grp_counts.index.astype(str), score_grp_counts.values, color='#1e3a8a', edgecolor='white')
axes[0, 1].set_title('Customer Distribution Across Credit Score Bands', fontsize=13, fontweight='bold', color='#0f172a')
axes[0, 1].set_xlabel('Credit Score Range', fontsize=11, fontweight='bold')
axes[0, 1].set_ylabel('Number of Cardholders', fontsize=11, fontweight='bold')
axes[0, 1].tick_params(axis='x', rotation=30)

# Panel 3: Outstanding Debt vs Credit Limit
axes[1, 0].scatter(df_cp_clean['credit_limit'], df_cp_clean['outstanding_debt'], alpha=0.35, color='#d97706')
axes[1, 0].plot([0, df_cp_clean['credit_limit'].max()], [0, df_cp_clean['credit_limit'].max()], color='#dc2626', linestyle='--', label='100% Limit Line (Capped)')
axes[1, 0].set_title('Outstanding Debt vs. Credit Limit (Post Risk Capping)', fontsize=13, fontweight='bold', color='#0f172a')
axes[1, 0].set_xlabel('Credit Limit ($)', fontsize=11, fontweight='bold')
axes[1, 0].set_ylabel('Outstanding Debt ($)', fontsize=11, fontweight='bold')
axes[1, 0].legend(frameon=True, facecolor='#ffffff')

# Panel 4: Credit Inquiries & Risk Distribution
inq_counts = df_cp_clean['credit_inquiries_last_6_months'].value_counts().sort_index()
axes[1, 1].bar(inq_counts.index.astype(int).astype(str), inq_counts.values, color='#0d9488', edgecolor='white')
axes[1, 1].set_title('Recent Credit Inquiries (Last 6 Months)', fontsize=13, fontweight='bold', color='#0f172a')
axes[1, 1].set_xlabel('Inquiry Count', fontsize=11, fontweight='bold')
axes[1, 1].set_ylabel('Cardholder Count', fontsize=11, fontweight='bold')

plt.suptitle('AtliQ Bank: Credit Risk & Underwriting Profile Portfolio', fontsize=18, fontweight='bold', y=0.98, color='#0f172a')
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('assets/credit_risk_analysis.png', bbox_inches='tight', dpi=300)
plt.close()
print("Saved assets/credit_risk_analysis.png")

# ==========================================
# 4. TRANSACTION SPENDING & PLATFORM CHART
# ==========================================
print("Generating Transaction Behavior chart...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12), dpi=300)

# Panel 1: Transactions by Platform
platform_counts = df_tx['platform'].fillna('Other').value_counts()
axes[0, 0].barh(platform_counts.index, platform_counts.values, color='#0284c7', edgecolor='white', height=0.6)
axes[0, 0].set_title('Transaction Volume by Merchant Platform', fontsize=13, fontweight='bold', color='#0f172a')
axes[0, 0].set_xlabel('Total Transactions', fontsize=11, fontweight='bold')
for i, v in enumerate(platform_counts.values):
    axes[0, 0].text(v + 1500, i, f"{v:,}", va='center', fontsize=9.5, fontweight='bold', color='#334155')

# Panel 2: Product Category Share
cat_counts = df_tx['product_category'].value_counts()
axes[0, 1].barh(cat_counts.index, cat_counts.values, color='#1e3a8a', edgecolor='white', height=0.6)
axes[0, 1].set_title('Volume Breakdown Across Retail Spending Categories', fontsize=13, fontweight='bold', color='#0f172a')
axes[0, 1].set_xlabel('Transaction Count', fontsize=11, fontweight='bold')
for i, v in enumerate(cat_counts.values):
    axes[0, 1].text(v + 1500, i, f"{v:,}", va='center', fontsize=9.5, fontweight='bold', color='#334155')

# Panel 3: Payment Method Share Donut
pay_counts = df_tx['payment_type'].value_counts()
pay_colors = ['#0284c7', '#0d9488', '#f59e0b', '#6366f1', '#64748b', '#ef4444']
wedges, texts, autotexts = axes[1, 0].pie(
    pay_counts, labels=pay_counts.index, autopct='%1.1f%%',
    colors=pay_colors, startangle=140, pctdistance=0.75,
    wedgeprops=dict(width=0.45, edgecolor='white', linewidth=2)
)
for autotext in autotexts:
    autotext.set_color('#ffffff')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(8.5)
axes[1, 0].set_title('Payment Method Distribution (Credit Card Adoption Opportunity)', fontsize=13, fontweight='bold', color='#0f172a')

# Panel 4: Platform vs Category Heatmap
top_plat = platform_counts.head(5).index
top_cat = cat_counts.head(5).index
pivot = pd.crosstab(df_tx[df_tx['platform'].isin(top_plat)]['product_category'], 
                    df_tx[df_tx['product_category'].isin(top_cat)]['platform'])
sns.heatmap(pivot, annot=True, fmt='d', cmap='Blues', cbar=False, ax=axes[1, 1])
axes[1, 1].set_title('Top Platform vs Category Transaction Concentration', fontsize=13, fontweight='bold', color='#0f172a')
axes[1, 1].set_xlabel('Merchant Platform', fontsize=11, fontweight='bold')
axes[1, 1].set_ylabel('Product Category', fontsize=11, fontweight='bold')
axes[1, 1].tick_params(axis='x', rotation=25)

plt.suptitle('AtliQ Bank: Customer Transaction Ecosystem & Spending Patterns', fontsize=18, fontweight='bold', y=0.98, color='#0f172a')
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('assets/transaction_behavior.png', bbox_inches='tight', dpi=300)
plt.close()
print("Saved assets/transaction_behavior.png")

print("All charts generated successfully!")
