# 20. Anomaly Detection՝ անսովոր գործարքների հայտնաբերում

import pandas as pd
data = {
    'Գործարքի ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Գործարքի արժեք': [
        1000, 1200, 1100, 1300, 900,
        1500, 1100, 1250, 10000, 1150
    ]
}
df = pd.DataFrame(data)

print("Գործարքներ՝")
print(df)

mean_value = df['Գործարքի արժեք'].mean()

std_value = df['Գործարքի արժեք'].std()

print("\nԳործարքների միջին արժեքը՝", mean_value)
print("Ստանդարտ շեղումը՝", std_value)

df['Z-score'] = (
    (df['Գործարքի արժեք'] - mean_value) / std_value
)

print("\nZ-score-ները՝")
print(df)

anomalies = df[abs(df['Z-score']) > 3]

print("\nԿասկածելի գործարքներ՝")
print(anomalies)

if anomalies.empty:
    print("Կասկածելի գործարքներ չեն հայտնաբերվել։")
else:
    print("\nԿասկածելի գործարքների մանրամասն տվյալներ՝")
    print(anomalies[['Գործարքի ID', 'Գործարքի արժեք', 'Z-score']])

# Այս փոքր օրինակում 10000 արժեքի Z-score-ը նույնպես 3-ից փոքր է։
