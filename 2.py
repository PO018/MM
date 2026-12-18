
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

data = {'Age': [20, 25, 30, 35],
        'Salary': [10000, 20000, 30000, 40000]}

df = pd.DataFrame(data)

# Check missing values
print(df.isnull().sum())

# Normalize data
scaler = MinMaxScaler()
df[['Age', 'Salary']] = scaler.fit_transform(df[['Age', 'Salary']])

print(df)
