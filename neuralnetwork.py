from tensorflow import keras


class NeuralNtwork():
    def __init__(self) -> None:
        self.model = keras.Sequential()
        self.model.add(keras.layers.Dense(4, input_shape=(4,)))
        self.model.add(keras.layers.Dense(1))
        self.model.compile(optimizer='sgd', loss='mse')
        
        
    def predict(self, input):
        return self.model.predict([input])[0]
        