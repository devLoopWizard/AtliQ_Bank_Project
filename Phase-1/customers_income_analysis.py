# import pandas as pd
# df = pd.read_csv('transactions.csv')
# print(df.head())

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
#print(df_cust.isnull().sum())
#print(df_cust[df_cust.annual_income.isnull()].occupation)
#df_cust.annual_income.fillna(df_cust.annual_income.median(), inplace=True)
#print(df_cust.annual_income.median())
#print(df_cust.head(15))
#occupation_wise_median = df_cust.groupby("occupation")['annual_income'].median()
#print(occupation_wise_median)

# def get_median_null(row):
#     df_rows = df_cust[row].unique()
#
#     for single_row in df_rows:
#         median_income = df_cust.loc[
#             df_cust[row] == single_row,
#             'annual_income'
#         ].median()
#
#         df_cust.loc[
#             df_cust[row] == single_row,
#             'annual_income'
#         ] = df_cust.loc[
#             df_cust[row] == single_row,
#             'annual_income'
#         ].fillna(median_income)
#
# get_median_null('occupation')
df_cust['annual_income'] = (
    df_cust.groupby('occupation')['annual_income']
           .transform(lambda x:  x.mask(x<100,x.median()))
)
#print(df_cust[df_cust['annual_income']<100])
#print(df_cust.loc[[31,316]])
# plt.figure(figsize=(5, 5))
# sns.histplot(df_cust['annual_income'],kde=True)
# plt.show()

#occupation_wise_mean = df_cust.groupby('occupation')['annual_income'].mean()
#print(occupation_wise_mean)
# occupation_wise_mean_index = occupation_wise_mean.index
# occupation_wise_mean_values = occupation_wise_mean.values
# plt.figure(figsize=(10,5))
# sns.barplot(x=occupation_wise_mean_index, y=occupation_wise_mean_values,palette=sns.color_palette("muted"))
# plt.show()

# categorical_coloumns = ['gender','occupation','location','marital_status']
# for coloumn_1 in categorical_coloumns:
#     coloumn_wise_mean = df_cust.groupby(coloumn_1)['annual_income'].mean().sort_values()
#     sns.barplot(x=coloumn_wise_mean.index,y=coloumn_wise_mean.values,palette=sns.color_palette("muted"))
#     plt.xticks(rotation=45)
#     plt.show()