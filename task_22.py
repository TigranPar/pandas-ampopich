# 22. Տվյալների միավորում (Advanced Merge) Ունես երեք DataFrame՝ Customers, Orders, Products։

import pandas as pd
customers_data = {
    'CustomerID': [1, 2, 3, 4, 5],
    'Անուն': ['Արամ', 'Աննա', 'Կարեն', 'Մարիամ', 'Դավիթ']
}
Customers = pd.DataFrame(customers_data)
orders_data = {
    'OrderID': [101, 102, 103, 104, 105],
    'CustomerID': [1, 2, 1, 3, 2],
    'ProductID': [201, 202, 203, 201, 202],
    'Քանակ': [2, 1, 3, 1, 2]
}
Orders = pd.DataFrame(orders_data)
products_data = {
    'ProductID': [201, 202, 203, 204],
    'Ապրանք': ['Հեռախոս', 'Համակարգիչ',
               'Ականջակալ', 'Մկնիկ'],
    'Գին': [200000, 500000, 15000, 10000]
}
Products = pd.DataFrame(products_data)

print("Customers՝")
print(Customers)

print("\nOrders՝")
print(Orders)

print("\nProducts՝")
print(Products)

merged_df = Orders.merge(
    Customers, on='CustomerID', how='left'
)

merged_df = merged_df.merge(
    Products, on='ProductID', how='left'
)

merged_df['Ընդհանուր արժեք'] = (
    merged_df['Քանակ'] * merged_df['Գին']
)

print("\nՄիավորված աղյուսակ՝")
print(merged_df)

customers_without_orders = Customers[
    ~Customers['CustomerID'].isin(Orders['CustomerID'])
]

print("\nԳնում չկատարած հաճախորդներ՝")
print(customers_without_orders)

products_not_sold = Products[
    ~Products['ProductID'].isin(Orders['ProductID'])
]

print("\nՉվաճառված ապրանքներ՝")
print(products_not_sold)

customer_total = merged_df.groupby(
    ['CustomerID', 'Անուն']
)['Ընդհանուր արժեք'].sum().reset_index()

print("\nՅուրաքանչյուր հաճախորդի գնումների ընդհանուր արժեքը՝")
print(customer_total)

customer_total = Customers.merge(customer_total, on=['CustomerID', 'Անուն'], how='left')
customer_total['Ընդհանուր արժեք'] = customer_total['Ընդհանուր արժեք'].fillna(0)
print('Բոլոր հաճախորդների ընդհանուր գնումները՝')
print(customer_total)
