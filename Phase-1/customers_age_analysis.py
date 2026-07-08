import pandas as pd
from sqlalchemy import create_engine
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
engine = create_engine(
    "mysql+pymysql://root:Prakshmi@localhost/e_master_card"
)

df_transaction = pd.read_sql("SELECT * FROM transactions", engine)
df_cust = pd.read_sql("SELECT * FROM customers", engine)
df_cs = pd.read_sql("SELECT * FROM credit_profiles", engine)
df_cust['annual_income'] = (
    df_cust.groupby('occupation')['annual_income']
           .transform(lambda x:  x.fillna(x.median()))
)

#print(df_cust.age.describe())
# mean = df_cust.age.mean()
# std = df_cust.age.std()
#
# sns.histplot(df_cust.age,kde=True)
# # Mean
# plt.axvline(mean, color='red', linestyle='-', linewidth=2,
#             label=f'Mean = {mean:.0f}')
#
# # Mean - Std
# plt.axvline(mean - std, color='green', linestyle='--', linewidth=2,
#             label=f'Mean - Std = {mean-std:.0f}')
#
# # Mean + Std
# plt.axvline(mean + std, color='green', linestyle='--', linewidth=2,
#             label=f'Mean + Std = {mean+std:.0f}')
#
# # Mean-2*Std
# plt.axvline(mean - 2*std, color='blue', linestyle='--', linewidth=2,
#             label=f'Mean - Std = {mean-std:.0f}')
#
# # Mean + 2*Std
# plt.axvline(mean + 2*std, color='blue', linestyle='--', linewidth=2,
#             label=f'Mean + Std = {mean+std:.0f}')
#
# #Mean-3*Std
# plt.axvline(mean - 3*std, color='violet', linestyle='--', linewidth=2,
#             label=f'Mean - Std = {mean-std:.0f}')
#
# # Mean + 3*Std
# plt.axvline(mean + 3*std, color='violet', linestyle='--', linewidth=2,
#             label=f'Mean + Std = {mean+std:.0f}')
#
# plt.legend()
# plt.title("Annual Income Distribution")
# plt.show()

df_cust['age'] = (
    df_cust.groupby('occupation')['age']
           .transform(lambda x:  x.mask((x<15)|(x>80),x.median()))
)
#print(df_cust.age.describe())

df_cust['age_group'] = pd.cut(
    df_cust['age'],
    bins=[17, 25, 48, 80],
    labels=['18-25', '26-48', '49-80']
)
# a = df_cust['age_group'].value_counts()
#
# plt.pie(a, labels=a.index, autopct='%1.1f%%',shadow=True,explode=[0.1,0,0])
# plt.show()
#
# # Count customers by location and gender
# location_gender = (
#     df_cust.groupby(['location', 'gender'])
#            .size()
#            .unstack(fill_value=0)
# )
#
# # Plot stacked bar chart
# location_gender.plot(
#     kind='bar',
#     stacked=True,
#     color=['blue', 'pink'],
#     figsize=(12, 6)
# )
#
# plt.title('Customer Count by Location and Gender')
# plt.xlabel('Location')
# plt.ylabel('Number of Customers')
# plt.legend(title='Gender')
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()


# Gender count by location for stacked bar chart
location_gender = (
    df_cust.groupby(['location', 'gender'])
           .size()
           .unstack(fill_value=0)
)

# Overall gender distribution for pie chart
age_group_count = df_cust['age_group'].value_counts()

# Create figure with 2 subplots
fig, axes = plt.subplots(1, 2, figsize=(15, 6))

# -------- Bar Chart --------
location_gender.plot(
    kind='bar',
    stacked=True,
    color=['blue', 'pink'],
    ax=axes[0]
)

axes[0].set_title('Customer Count by Location and Gender')
axes[0].set_xlabel('Location')
axes[0].set_ylabel('Customer Count')
axes[0].legend(title='Gender')
axes[0].tick_params(axis='x', rotation=45)

# -------- Pie Chart --------
axes[1].pie(
    age_group_count,
    labels=age_group_count.index,
    autopct='%1.1f%%',
    explode=[0.1,0,0],
    shadow = True
)

axes[1].set_title('Overall Age_Group Distribution')

# Adjust spacing
plt.tight_layout()
plt.show()