# 27. E-commerce Funnel Analysis

import pandas as pd

df = pd.DataFrame({
    'User': [
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        1, 2, 3, 4, 5, 6,
        1, 2, 3, 4,
        1, 2
    ],
    'Event': [
        'Visit', 'Visit', 'Visit', 'Visit', 'Visit',
        'Visit', 'Visit', 'Visit', 'Visit', 'Visit',
        'View', 'View', 'View', 'View', 'View', 'View',
        'Add to Cart', 'Add to Cart', 'Add to Cart', 'Add to Cart',
        'Purchase', 'Purchase'
    ]
})

visits = df[df['Event'] == 'Visit']['User'].nunique()
views = df[df['Event'] == 'View']['User'].nunique()
cart = df[df['Event'] == 'Add to Cart']['User'].nunique()
purchases = df[df['Event'] == 'Purchase']['User'].nunique()

print("Այցելությունների քանակը՝", visits)
print("Ապրանք դիտած օգտատերերը՝", views)
print("Զամբյուղ ավելացրած օգտատերերը՝", cart)
print("Գնում կատարած օգտատերերը՝", purchases)

print("\nConversion Rate՝")

print("Visit to View:", views / visits * 100, "%")
print("View to Cart:", cart / views * 100, "%")
print("Cart to Purchase:", purchases / cart * 100, "%")
print("Overall Conversion Rate:", purchases / visits * 100, "%")
