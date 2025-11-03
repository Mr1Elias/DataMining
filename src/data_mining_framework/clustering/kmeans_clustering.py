import numpy as np


class KMeansClustering:
    def __init__(self, distance_measure=None, n_clusters=3):
        self.distance_measure = distance_measure
        self.n_clusters = n_clusters

    def set_distance_measure(self, distance_measure):
        self.distance_measure = distance_measure

    def cluster(self, dataset):
        # Get the data points
        data_points = dataset.get_data_points()
        # Initialize centroids randomly
        centroids = data_points[np.random.choice(data_points.shape[0], self.n_clusters, replace=False)]
        # Store previous centroids for convergence check
        previous_centroids = np.zeros(centroids.shape)

        # KMeans clustering algorithm
        while not np.all(centroids == previous_centroids):
            # Assign clusters
            distances = np.array([[self.distance_measure.compute(point, centroid) for centroid in centroids]
                                  for point in data_points])
            labels = np.argmin(distances, axis=1)

            # Update centroids
            previous_centroids = centroids.copy()
            for i in range(self.n_clusters):
                if np.any(labels == i):
                    centroids[i] = np.mean(data_points[labels == i], axis=0)

        return labels
