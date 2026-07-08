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

df_cs.drop_duplicates(subset='cust_id', keep='last', inplace=True)
#print(df_cs.shape)

#print(df_cs[df_cs['credit_limit'].isnull()])
#print(df_cs.credit_limit.value_counts())
# plt.figure(figsize=(20,7))
# plt.scatter(x = df_cs.credit_limit, y = df_cs.credit_score)
# plt.grid(True)
# plt.xticks(range(0,90000,5000))
# plt.show()
bins_range = [300,450,500,550,600,650,700,750,800]
bins_label = [f'{start}-{end}' for start,end in zip(bins_range,bins_range[1:])]
df_cs['credit_score_groups']=pd.cut(df_cs['credit_score'],bins=bins_range,labels=bins_label)
df_cs_new = df_cs.copy()
mode_df = df_cs.groupby('credit_score_groups')['credit_limit'].apply(lambda x: x.mode().iloc[0]).reset_index()
df_cs_updated = pd.merge(df_cs,mode_df,on='credit_score_groups')
df_cs_updated['credit_limit_x']=df_cs_updated.groupby("credit_score_groups")['credit_limit_x'].transform(lambda x: x.fillna(df_cs_updated['credit_limit_y']))
# sns.boxplot(data=df_cs_updated['outstanding_debt'])
# plt.show()
df_cs_updated['outstanding_debt']=df_cs_updated['outstanding_debt'].transform(lambda x: x.mask(x>df_cs_updated['credit_limit_x'],df_cs_updated['credit_limit_x']))
# sns.boxplot(data=df_cs_updated['outstanding_debt'])
# plt.show()
# print(df_cs_updated.loc[1,'outstanding_debt'])

corr_mat=df_cs_updated[['credit_score','credit_limit_x']].corr()
sns.heatmap(corr_mat,annot=True,fmt='g')
plt.show()