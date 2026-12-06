# 19. Վաճառքների աճի կանխատեսման նախապատրաստում

import pandas as pd
data = {
    'Ամսաթիվ': [
        '2025-01-15', '2025-02-15', '2025-03-15',
        '2025-04-15', '2025-05-15', '2025-06-15',
        '2026-01-15', '2026-02-15', '2026-03-15',
        '2026-04-15', '2026-05-15', '2026-06-15'
    ],
    'Վաճառք': [
        100000, 120000, 110000,
        150000, 140000, 160000,
        130000, 150000, 145000,
        200000, 170000, 190000
    ]
}
df = pd.DataFrame(data)

df['Ամսաթիվ'] = pd.to_datetime(df['Ամսաթիվ'])

df['Ամիս'] = df['Ամսաթիվ'].dt.to_period('M')

monthly_sales = (
    df.groupby('Ամիս')['Վաճառք']
    .sum()
    .reindex(pd.period_range(df['Ամիս'].min(), df['Ամիս'].max(), freq='M'))
    .rename_axis('Ամիս')
    .reset_index()
)

print("Ամսական վաճառքներ՝")
print(monthly_sales)

monthly_sales['Աճ (%)'] = (
    monthly_sales['Վաճառք'].pct_change(fill_method=None) * 100
)

print("\nԱմսական վաճառքների աճը՝")
print(monthly_sales)

monthly_sales['3 ամսվա շարժական միջին'] = (
    monthly_sales['Վաճառք'].rolling(window=3).mean()
)

print("\n3 ամսվա շարժական միջինը՝")
print(monthly_sales)

print("\nԿտրուկ աճեր՝")
print(
    monthly_sales[
        monthly_sales['Աճ (%)'] > 20
    ]
)

print("\nԿտրուկ անկումներ՝")
print(
    monthly_sales[
        monthly_sales['Աճ (%)'] < -20
    ]
)

sales_by_month = monthly_sales.set_index('Ամիս')['Վաճառք']

monthly_sales['Նախորդ տարվա վաճառք'] = (
    monthly_sales['Ամիս'].apply(
        lambda month: sales_by_month.get(
            month - 12, float('nan')
        )
    )
)

monthly_sales['Տարեկան աճ (%)'] = (
    (monthly_sales['Վաճառք'] -
     monthly_sales['Նախորդ տարվա վաճառք'])
    / monthly_sales['Նախորդ տարվա վաճառք'] * 100
)

print("\nՆախորդ տարվա նույն ամսվա համեմատություն՝")
print(monthly_sales)

# Բացակայող ամիսները մնում են NaN, ոչ թե զրո վաճառք։
