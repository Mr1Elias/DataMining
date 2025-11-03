from sklearn.manifold import trustworthiness


# for non-linear methods like t-SNE
class TrustworthinessMeasure:
    def compute(self, dataset, reduced_data):
        return trustworthiness(dataset, reduced_data)
