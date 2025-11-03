from .AgglomerativeClustering import AgglomerativeClustering
from .kmeans_clustering import KMeansClustering
from .spectral_clustering import SpectralClustering

# This is a list of all the modules that should be imported when using the form <module> import * syntax.
__all__ = ['SpectralClustering', 'KMeansClustering', 'SpectralClustering']
__doc__ = ('This package contains classes for different clustering techniques.'
           'DBSCANClustering: A class for DBSCAN clustering technique.'
           'KMeansClustering: A class for KMeans clustering technique.'
           'HierarchicalClustering: A class for Hierarchical clustering technique.')
