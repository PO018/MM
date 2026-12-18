
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

data = {'Study': [1, 0, 1, 0, 1],
        'Play': [0, 1, 1, 0, 0],
        'Result': ['Pass', 'Fail', 'Pass', 'Fail', 'Pass']}

df = pd.DataFrame(data)

X = df[['Study', 'Play']]
y = df['Result']

model = DecisionTreeClassifier(criterion='entropy')
model.fit(X, y)

print(model.predict([[1, 0]]))

plot_tree(model, feature_names=['Study', 'Play'],
          class_names=['Fail', 'Pass'], filled=True)
plt.show()
