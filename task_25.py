# 25. Pivot Table-ի բարդ վերլուծություն

import pandas as pd
df = pd.DataFrame({
    'City': ['Yerevan', 'Yerevan', 'Gyumri', 'Gyumri', 'Yerevan', 'Gyumri'],
    'Product': ['Phone', 'Laptop', 'Phone', 'Laptop', 'Phone', 'Phone'],
    'Date': ['2024-01-05', '2024-01-10', '2024-01-15',
             '2024-02-05', '2024-02-10', '2024-02-15'],
    'Sales': [50000, 100000, 45000, 90000, 60000, 55000]
})

df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')
df['Cost'] = [35000, 80000, 30000, 72000, 42000, 38000]
df['Profit'] = df['Sales'] - df['Cost']

pivot = pd.pivot_table(
    df,
    values='Sales',
    index='City',
    columns=['Product', 'Month'],
    aggfunc='sum',
    fill_value=0
)

print("Pivot Table՝")
print(pivot)

print("\nԸնդհանուր վաճառքներ՝")
print(df['Sales'].sum())

city_product_sales = df.groupby(
    ['City', 'Product']
)['Profit'].sum()

print("\nՅուրաքանչյուր քաղաքի ամենաշահութաբեր ապրանքը՝")
print(city_product_sales.groupby(level=0).idxmax())

print("\nԲազմամակարդակ վերլուծություն՝")
print(df.groupby(['City', 'Product', 'Month'])['Sales'].sum())
