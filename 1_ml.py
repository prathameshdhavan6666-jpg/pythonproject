from sklearn import linear_model
import numpy as np
x = np.array([[1,2,3,4,5,6,7,8,9,10]]).reshape(-1,1)
y = np.array([1,2,3,4,5,6,7,8,9,10])
for i,j in enumerate(y):
    y[i] = j*2
print(x,y)
model = linear_model.LinearRegression().fit(x,y)
print(model.predict([[30]]))   