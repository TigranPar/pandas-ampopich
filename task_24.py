# 24. Բանկային գործարքների վերլուծություն

import pandas as pd

data = {
    'Հաճախորդ': [
        'Արամ', 'Աննա', 'Կարեն', 'Արամ',
        'Մարիամ', 'Աննա', 'Կարեն', 'Դավիթ',
        'Արամ', 'Մարիամ'
    ],
    'Ամսաթիվ': [
        '2026-01-01', '2026-01-01', '2026-01-02',
        '2026-01-02', '2026-01-02', '2026-01-03',
        '2026-01-03', '2026-01-03', '2026-01-03',
        '2026-01-04'
    ],
    'Գումար': [
        50000, -15000, -20000, -30000,
        40000, -10000, 25000, -5000,
        -10000, -45000
    ],
    'Տեսակ': [
        'Մուտք', 'Ելք', 'Ելք', 'Ելք',
        'Մուտք', 'Ելք', 'Մուտք', 'Ելք',
        'Ելք', 'Ելք'
    ]
}

df = pd.DataFrame(data)

df['Ամսաթիվ'] = pd.to_datetime(df['Ամսաթիվ'])

print("Բանկային գործարքներ՝")
print(df)

income = df[df['Գումար'] > 0].groupby('Հաճախորդ')['Գումար'].sum()
expenses = df[df['Գումար'] < 0].groupby('Հաճախորդ')['Գումար'].sum().abs()

summary = pd.DataFrame({
    'Մուտքեր': income,
    'Ելքեր': expenses
}).fillna(0)

summary['Մնացորդ'] = summary['Մուտքեր'] - summary['Ելքեր']

print("\nՅուրաքանչյուր հաճախորդի մուտքերն ու ելքերը՝")
print(summary)

transaction_count = df.groupby('Հաճախորդ').size()

print("\nԳործարքների քանակը՝")
print(transaction_count)

max_transactions = transaction_count[
    transaction_count == transaction_count.max()
]

print("\nԱմենաշատ գործարքներ կատարած հաճախորդները՝")
print(max_transactions)

negative_balance = summary[summary['Մնացորդ'] < 0]

print("\nԲացասական մնացորդ ունեցող հաճախորդները՝")
print(negative_balance)

df['Օրվա ծախս'] = df['Գումար'].where(df['Գումար'] < 0, 0).abs()

daily_expenses = df.groupby(
    ['Հաճախորդ', 'Ամսաթիվ']
)['Օրվա ծախս'].sum()

print("\nՅուրաքանչյուր հաճախորդի մեկօրյա ծախսերը՝")
print(daily_expenses)

max_daily_expense = daily_expenses.groupby(level=0).max()

print("\nԱմենամեծ մեկօրյա ծախսը՝")
print(max_daily_expense)
