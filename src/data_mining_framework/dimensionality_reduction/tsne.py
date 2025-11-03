from sklearn.manifold import TSNE


class TSNE_DR:
    def __init__(self, n_components=2, perplexity=30):
        self.n_components = n_components
        self.perplexity = perplexity

    def reduce(self, dataset):
        tsne = TSNE(n_components=self.n_components, perplexity=self.perplexity)
        reduced_data = tsne.fit_transform(dataset.get_data_points())
        return reduced_data
