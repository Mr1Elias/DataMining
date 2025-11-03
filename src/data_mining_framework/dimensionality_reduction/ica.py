from sklearn.decomposition import FastICA


class ICA_DR:
    def __init__(self, n_components=2):
        self.n_components = n_components

    def reduce(self, dataset):
        ica = FastICA(n_components=self.n_components)
        reduced_data = ica.fit_transform(dataset.get_data_points())
        return reduced_data
