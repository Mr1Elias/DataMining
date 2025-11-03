import numpy as np


class Dataset:
    def __init__(self, data):
        self.data = np.array(data)
        # we generate a random name for the dataset
        self.name = "Dataset" + str(np.random.randint(1000))

    def set_name(self, name):
        self.name = name

    def get_data_points(self):
        return self.data

    def get_features(self):
        return self.data.T
