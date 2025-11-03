import numpy as np
from scipy.spatial.distance import pdist, squareform
from sklearn.cluster import SpectralClustering as SklearnSpectralClustering


class SpectralClustering:
    def __init__(self, distance_measure=None, n_clusters=3):
        self.distance_measure = distance_measure
        self.n_clusters = n_clusters

    def set_distance_measure(self, distance_measure):
        self.distance_measure = distance_measure

    def cluster(self, dataset):
        # Get the data points
        data_points = dataset.get_data_points()

        # Create a custom distance function for pdist
        def custom_distance(u, v):
            return self.distance_measure.compute(u, v)

        # Compute the distance matrix
        dist_matrix = pdist(data_points, metric=custom_distance)

        # Convert the distance matrix to a square form for compatibility
        affinity_matrix = np.exp(-squareform(dist_matrix))

        # Perform spectral clustering using the affinity matrix
        model = SklearnSpectralClustering(
            n_clusters=self.n_clusters,
            affinity='precomputed',
            random_state=0
        )

        # Fit the model and return the cluster labels
        return model.fit_predict(affinity_matrix)
