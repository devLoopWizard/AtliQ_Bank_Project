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

df_transaction['platform']=df_transaction['platform'].transform(lambda x: x.fillna(x.mode().iloc[0]))
print(df_transaction.groupby('product_category')['platform'].value_counts().unstack())
sns.countplot(y='product_category',hue='platform',data=df_transaction)
plt.show()
