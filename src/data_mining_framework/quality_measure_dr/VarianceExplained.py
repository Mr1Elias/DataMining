import numpy as np
from sklearn.decomposition import PCA


class VarianceExplained:
    def compute(self, original_data, reduced_data):
        """Compute the variance explained by the reduced data."""
        pca = PCA(n_components=reduced_data.shape[1])
        pca.fit(original_data)

        total_variance = np.sum(pca.explained_variance_)
        reduced_variance = np.sum(pca.explained_variance_ratio_[:reduced_data.shape[1]]) * total_variance

        variance_explained_ratio = reduced_variance / total_variance
        return variance_explained_ratio
