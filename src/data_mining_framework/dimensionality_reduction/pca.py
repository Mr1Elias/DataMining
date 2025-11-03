from sklearn.decomposition import PCA


class PCA_DR:
    def __init__(self, n_components=2):
        self.n_components = n_components
        self.pca = PCA(n_components=self.n_components)  # Create a PCA instance
        self.reduced_data = None
        self.original_data_shape = None

    def reduce(self, dataset):
        # Store the shape of the original data
        self.original_data_shape = dataset.get_data_points().shape
        # Fit and transform the dataset
        self.reduced_data = self.pca.fit_transform(dataset.get_data_points())
        return self.reduced_data

    def get_reduced_data(self):
        """Returns the reduced data."""
        return self.reduced_data

    def get_original_dimensions(self):
        """Returns the number of original dimensions."""
        return self.original_data_shape[1] if self.original_data_shape is not None else None

    def get_reduced_dimensions(self):
        """Returns the number of reduced dimensions."""
        return self.n_components
