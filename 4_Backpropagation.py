import numpy as np
from sklearn.neural_network import MLPClassifier

X = np.array([[0,0],[0,1],[1,0],[1,1]])
y = np.array([0,1,1,0])  # XOR

model = MLPClassifier(hidden_layer_sizes=(4,), max_iter=1000)
model.fit(X, y)

print("Predictions:", model.predict(X))