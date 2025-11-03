from sklearn.metrics import calinski_harabasz_score


class CalinskiHarabaszMeasure:
    def compute(self, dataset, labels):
        return calinski_harabasz_score(dataset.get_data_points(), labels)
