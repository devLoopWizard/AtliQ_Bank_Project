import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
import statsmodels.api as sm
import statsmodels.stats.api as sms
import scipy.stats as st

alpha = 0.05
power = 0.8
effect_sizes = [0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9]
# for effect_size in effect_sizes:
#     sample_size = sms.tt_ind_solve_power(
#         effect_size=effect_size,
#         power=power,
#         alpha=alpha,
#         ratio = 1,
#         alternative = 'two-sided',
#     )
#
#     print(f'effect_size: {effect_size}, sample_size: {sample_size}')

df = pd.read_csv('avg_transactions_after_campaign.csv')
control_mean = df.control_group_avg_tran.mean()
control_std = df.control_group_avg_tran.std()
control_size = len(df.control_group_avg_tran)

test_mean = df.test_group_avg_tran.mean()
test_std = df.test_group_avg_tran.std()
test_size  =   len(df.test_group_avg_tran)

a = control_std**2/control_size
b = test_std**2/test_size
z_score = (test_mean - control_mean)/np.sqrt(a+b)
z_critical = st.norm.ppf(1-alpha/2)
print(z_critical, z_score)

# to find 95 percent confidence level interval range
test_group_CI = st.norm.interval(0.95,loc=test_mean,scale=test_std/np.sqrt(test_size))
print(test_group_CI)
