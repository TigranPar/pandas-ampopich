# 4. Բացակայող արժեքների հայտնաբերում

import pandas as pd
data = {
    'Անուն': ['Արամ', 'Աննա', None, 'Մարիամ', 'Հայկ'],
    'Տարիք': [25, 30, 35, None, 27],
    'Աշխատավարձ': [250000, None, 400000, 280000, None]
}
df = pd.DataFrame(data)
print(df)

print("\nԲացակայող արժեքների քանակը՝")
print(df.isnull().sum())

print("\nԲացակայող արժեքների տոկոսը՝")
print(df.isnull().mean() * 100)

df['Տարիք'] = df['Տարիք'].fillna(df['Տարիք'].mean())
df['Աշխատավարձ'] = df['Աշխատավարձ'].fillna(df['Աշխատավարձ'].mean())

df = df.dropna(subset=['Անուն'])
print("\nՎերջնական աղյուսակը՝")
print(df)
