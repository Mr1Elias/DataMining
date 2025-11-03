from scipy.spatial.distance import pdist, squareform
from sklearn.cluster import AgglomerativeClustering as SklearnAgglomerativeClustering


class AgglomerativeClustering:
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

        # Perform Agglomerative Clustering using the custom distance matrix
        model = SklearnAgglomerativeClustering(n_clusters=self.n_clusters, affinity='precomputed', linkage='average')

        # Fit the model using the distance matrix
        return model.fit_predict(squareform(dist_matrix))  # Convert condensed to square form
