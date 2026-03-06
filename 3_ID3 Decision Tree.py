import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn import tree

data = pd.read_csv("playtennis.csv")

X = data.iloc[:, :-1]
y = data.iloc[:, -1]

model = DecisionTreeClassifier(criterion="entropy")
model.fit(X, y)

print("Prediction:", model.predict([X.iloc[0]]))