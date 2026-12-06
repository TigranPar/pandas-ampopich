# 29. Ժամանակային շարքերի վերլուծություն (Time Series Analysis)

import pandas as pd

df = pd.DataFrame({
    'Date': pd.date_range(start='2024-01-01', periods=60, freq='D'),
    'Sales': [
        100, 120, 110, 130, 140, 150, 160, 120, 130, 140,
        150, 160, 170, 180, 140, 150, 160, 170, 180, 190,
        200, 150, 160, 170, 180, 190, 200, 210, 160, 170,
        180, 190, 200, 210, 220, 170, 180, 190, 200, 210,
        220, 230, 180, 190, 200, 210, 220, 230, 240, 190,
        200, 210, 220, 230, 240, 250, 200, 210, 220, 230
    ]
})

df['Date'] = pd.to_datetime(df['Date'])
df = df.set_index('Date')

print("Օրական վաճառքներ՝")
print(df['Sales'])

print("\nՇաբաթական վաճառքներ՝")
print(df['Sales'].resample('W').sum())

print("\nԱմսական վաճառքներ՝")
print(df['Sales'].resample('ME').sum())

df['7 օրվա միջին'] = df['Sales'].rolling(window=7).mean()
df['30 օրվա միջին'] = df['Sales'].rolling(window=30).mean()

print("\n7 և 30 օրվա շարժական միջիններ՝")
print(df)

df['Month'] = df.index.month

print("\nՎաճառքների միջինը ըստ ամիսների՝")
print(df.groupby('Month')['Sales'].mean())

print('Միջին վաճառքները ըստ շաբաթվա օրերի՝')
print(df.groupby(df.index.dayofweek)['Sales'].mean())
# 60 օրը բավարար չէ տարեկան սեզոնայնության մասին եզրակացության համար։
