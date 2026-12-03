import numpy as np
import pandas as pd 
import tensorflow
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM, Input

x = np.array([
    [[0], [1], [2]],
    [[1], [2], [3]],
    [[2], [3], [4]],
    [[3], [4], [5]]
])

print(x.shape)
fsdf


y = np.array([3, 4, 5, 6])

model = Sequential([
    Input(shape=(3, 1)),
    LSTM(35, activation='relu'),
    Dense(17, activation='relu'),
    Dense(1)
])

model.compile(optimizer='adam', loss='mse', metrics=['accuracy'])
h = model.fit(x, y, epochs=100)
print(model.summary())
print(h.history['loss'], h.history['accuracy'])

import matplotlib.pyplot as plt
plt.plot(h.history['loss'], h.history['accuracy'])
plt.show()

print(model.predict(x))