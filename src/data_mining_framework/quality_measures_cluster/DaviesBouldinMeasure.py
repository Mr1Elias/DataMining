from sklearn.metrics import davies_bouldin_score


# Davies-Bouldin Index Measure
class DaviesBouldinMeasure:
    def compute(self, dataset, labels):
        return davies_bouldin_score(dataset.get_data_points(), labels)
