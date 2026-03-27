import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def train_lstm():
    X = np.random.rand(50,5,4)
    y = np.random.rand(50)

    model = Sequential([
        LSTM(32, input_shape=(5,4)),
        Dense(1)
    ])
    model.compile("adam","mse")
    model.fit(X,y,epochs=3)
    model.save("models/lstm.h5")
