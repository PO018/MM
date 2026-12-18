
import pandas as pd
import matplotlib.pyplot as plt

data = {'Name': ['Rahul', 'Priya', 'Amit'],
        'Marks': [80, 90, 60]}

df = pd.DataFrame(data)

print(df)
print(df.describe())

plt.bar(df['Name'], df['Marks'])
plt.show()
