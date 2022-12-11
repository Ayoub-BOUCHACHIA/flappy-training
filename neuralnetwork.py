import os

os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
from tensorflow import keras
import numpy as np
import random


class NeuralNtwork():

    def __init__(self, model=None, weights=None) -> None:
        if not model:
            self.model = keras.Sequential()
            self.model.add(keras.layers.Dense(4, input_shape=(4, )))
            self.model.add(keras.layers.Dense(1))
            self.model.compile(optimizer='sgd', loss='mse')
        else:
            self.model = model

        if weights is not None:
            self.model.set_weights(weights)

    def predict(self, input):
        return self.model.predict([input])[0]

    def copy(self):
        return NeuralNtwork(keras.models.clone_model(self.model))

    def mutate(self, rate):

        def mutate_function(val):
            if random.random() < rate:
                return val + np.random.normal(loc=0, scale=0.1)
            else:
                return val

        weights = np.array(self.model.get_weights())
        mutated_weights = list(map(mutate_function, weights))
        self.model.set_weights(mutated_weights)

    def get_adn(self):
        weights = self.model.get_weights()
        demi = int(len(weights) / 2)
        a = np.array(weights)[:demi]
        b = np.array(weights)[demi:]

        return a, b
