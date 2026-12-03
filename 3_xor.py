import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import Perceptron

xor_data = pd.DataFrame()
or_data = pd.DataFrame()
and_data = pd.DataFrame()

xor_data["input1"] = [0,0,1,1]
xor_data["input2"] = [0,1,0,1]
xor_data["output"] = [0,1,1,0]

sns.scatterplot(data=xor_data, x="input1", y="input2", hue="output", s=200)
plt.show()

x = xor_data[["input1", "input2"]]
y = xor_data["output"]

clf = Perceptron()
clf.fit(x, y)

print(f"{clf.coef_},{clf.intercept_}")
print(clf.predict([[0, 0]]))