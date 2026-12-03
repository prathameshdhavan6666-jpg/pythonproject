from sklearn import linear_model
import pandas as pd

df = pd. read_csv("main.csv")
x = df[["marks","cgpa"]]
y = df["pass/fail"]

model = linear_model.LogisticRegression()
model.fit(x, y)
print(model.predict([[20,3]]))
