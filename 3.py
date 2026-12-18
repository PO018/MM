
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

data = {'Hours': [1, 2, 3, 4, 5],
        'Sleep': [8, 7, 8, 6, 7],
        'Marks': [40, 50, 60, 70, 80]}

df = pd.DataFrame(data)

# Simple Linear Regression
model = LinearRegression()
model.fit(df[['Hours']], df['Marks'])

pred = model.predict(df[['Hours']])
print("Simple Accuracy:", r2_score(df['Marks'], pred))

# Multiple Linear Regression
model.fit(df[['Hours', 'Sleep']], df['Marks'])

pred = model.predict(df[['Hours', 'Sleep']])
print("Multiple Accuracy:", r2_score(df['Marks'], pred))

plt.scatter(df['Hours'], df['Marks'])
plt.plot(df['Hours'], model.predict(df[['Hours', 'Sleep']]))
plt.show()
