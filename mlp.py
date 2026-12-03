import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

x = np.array([
    [0, 0],
    [1, 1],
    [1, 0],
    [0, 1]
])

y = np.array([0, 1, 1, 1])

model = keras.Sequential([
    layers.Input(shape = (2,)),
    layers.Dense(33, activation='relu'),
    layers.Dense(32, activation='relu'),
    layers.Dense(1, activation='sigmoid')
])

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

model.fit(x, y,)
model.predict(x)

for i in range (0, len(x)):

    print(f"{x[i]}, {y[i]}, {model.predict(x)[i]}")