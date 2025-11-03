import numpy as np


class ManhattanDistance:
    def compute(self, point1, point2):
        return np.sum(np.abs(point1 - point2))
