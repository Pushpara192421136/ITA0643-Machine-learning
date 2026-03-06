import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

X = np.array([[1],[2],[3],[4],[5]])
y = np.array([1,4,9,16,25])

# Linear
lin_model = LinearRegression()
lin_model.fit(X, y)

# Polynomial
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

poly_model = LinearRegression()
poly_model.fit(X_poly, y)

print("Linear Prediction:", lin_model.predict([[6]]))
print("Polynomial Prediction:", poly_model.predict(poly.transform([[6]])))