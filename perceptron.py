import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model

model = linear_model.Perceptron()
df = pd.read_csv("1_main.csv")
x = df [["S_marks","Cgpa","Iq"]]
y = df ["Pf"]
model.fit(x,y)
print(model.predict([[85,8,90]]))
plt.hist2d(df["S_marks"],y)
plt.show()