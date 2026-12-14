import numpy as np
import pandas as pd
from scipy.stats import chisquare
import matplotlib.pyplot as plt

# reads dataset from current directory.
file_path = 'FY 2025 Disability Compensation Recipients by County.txt'
data = pd.read_csv(file_path, thousands=',')

# Calcs reported recipient totals
total_recipients = data['Total: Disability Compensation Recipients'].sum()
age_columns = ['Age: 17-44', 'Age: 45-64', 'Age: 65 or older']
age_groups = ['17-44', '45-64', '65+']
observed = data[age_columns].sum().to_numpy()
classified_total = np.sum(observed)
percentages = observed / total_recipients * 100

print(f'Overall reported recipients: {total_recipients:,.0f}')
for i in range(len(age_groups)):
    print(f'Age {age_groups[i]}: {observed[i]:,.0f} ({percentages[i]:.2f}%)')
print(f'Total reported age counts: {classified_total:,.0f}')
print(f'Unaccounted difference: {total_recipients - classified_total:,.0f}')

# tests against an equal distribution of reported age counts
expected_proportions = np.array([1/3, 1/3, 1/3])
expected = classified_total * expected_proportions
chi2_stat, p_value = chisquare(observed, f_exp=expected)
alpha = 0.05

print('\nChi-square goodness-of-fit test')
print('H0: Recipient proportions match the expected distribution.')
print('H1: Recipient proportions differ from the expected distribution.')
print(f'Expected counts: {expected}')
print(f'Chi-square statistic: {chi2_stat:.2f}')
print(f'p-value: {p_value:.6e}')
if p_value < alpha:
    print('Reject the null hypothesis.')
else:
    print('Fail to reject the null hypothesis.')

# plots distribution of reported age counts
plt.figure(figsize=(7, 6))
def format_label(pct):
    count = round(pct / 100 * np.sum(observed))
    return f'{pct:.2f}%\n({count:,})'
plt.pie(observed, labels=age_groups, autopct=format_label, startangle=90)
plt.title('FY 2025 Disability Compensation Recipients by Age Group')
plt.legend(title='Age groups', loc='upper right')
plt.axis('equal')
plt.tight_layout()
plt.show()