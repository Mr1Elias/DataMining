from sklearn.metrics import silhouette_score


class SilhouetteMeasure:
    def compute(self, dataset, labels):
        return silhouette_score(dataset.get_data_points(), labels)
