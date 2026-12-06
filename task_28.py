# 28. Տվյալների վիճակագրական վերլուծություն

import pandas as pd

df = pd.DataFrame({
    'Group': ['A', 'A', 'A', 'A', 'A', 'B', 'B', 'B', 'B', 'B'],
    'Score': [70, 80, 90, 85, 100, 60, 65, 70, 75, 150]
})

print("Mean՝")
print(df.groupby('Group')['Score'].mean())

print("\nMedian՝")
print(df.groupby('Group')['Score'].median())

print("\nMode՝")
print(df.groupby('Group')['Score'].agg(lambda x: x.mode().tolist()))

print("\nVariance՝")
print(df.groupby('Group')['Score'].var())

print("\nStandard Deviation՝")
print(df.groupby('Group')['Score'].std())

print("\nՔվանտիլներ՝")
print(df.groupby('Group')['Score'].quantile([0.25, 0.50, 0.75]))

Q1 = df['Score'].quantile(0.25)
Q3 = df['Score'].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df['Score'] < lower) | (df['Score'] > upper)]

print("\nOutliers՝")
print(outliers)

print("\nԵրկու խմբերի վիճակագրական համեմատություն՝")
print(df.groupby('Group')['Score'].describe())
