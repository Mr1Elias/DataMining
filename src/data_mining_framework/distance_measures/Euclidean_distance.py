import numpy as np


class EuclideanDistance:
    def compute(self, point1, point2):
        return np.linalg.norm(point1 - point2)
