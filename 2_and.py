import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import Perceptron

and_data = pd.DataFrame()
or_data = pd.DataFrame()
xor_data = pd.DataFrame()

and_data["input1"] = [0,0,1,1]
and_data["input2"] = [0,1,0,1]
and_data["output"] = [0,0,0,1]

sns.scatterplot(data=and_data, x="input1", y="input2", hue="output", s=200)
plt.show()

x = and_data[["input1","input2"]]
y = and_data["output"]

clf = Perceptron()
clf.fit(x,y)

print(f"{clf.coef_},{clf.intercept_}")
print(clf.predict([[0,0]]))
