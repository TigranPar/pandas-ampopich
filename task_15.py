# 15. Ամսական վաճառքների վերլուծություն

import pandas as pd
data = {
    'Ամսաթիվ': ['2026-01-10', '2026-01-20',
                '2026-02-05', '2026-02-15',
                '2026-03-10', '2026-03-20'],
    'Վաճառք': [200000, 300000, 400000,
               350000, 500000, 600000]
}
df = pd.DataFrame(data)
df['Ամսաթիվ'] = pd.to_datetime(df['Ամսաթիվ'])

df['Ամիս'] = df['Ամսաթիվ'].dt.to_period('M')

print(df)

monthly_sales = df.groupby('Ամիս')['Վաճառք'].sum()

print("\nՅուրաքանչյուր ամսվա վաճառքները՝")
print(monthly_sales)

print("\nԱմենաշատ վաճառք ունեցող ամիսը՝")
print(monthly_sales.idxmax())

print("\nՎաճառքների աճը կամ նվազումը՝")
print(monthly_sales.diff())
