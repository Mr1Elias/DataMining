import numpy as np
import pandas as pd

from data_mining_framework.clustering import KMeansClustering, AgglomerativeClustering, SpectralClustering
from data_mining_framework.datasets import Dataset
from data_mining_framework.distance_measures import EuclideanDistance, ManhattanDistance, CosineDistance
from data_mining_framework.quality_measures_cluster import CalinskiHarabaszMeasure, DaviesBouldinMeasure, \
    SilhouetteMeasure


def run_pipeline(datasets, distance_measures, clustering_techniques, quality_measures):
    results = []

    # Iterate over datasets
    for dataset in datasets:

        # Iterate over distance measures
        for distance_measure in distance_measures:
            # Iterate over clustering techniques
            for clustering_technique in clustering_techniques:
                clustering_technique.set_distance_measure(distance_measure)
                # Perform clustering
                labels = clustering_technique.cluster(dataset)
                # Iterate over quality measures
                clustering_scores = {}
                for quality_measure in quality_measures:
                    print(f"Running on dataset: {type(dataset).__name__}")
                    print(f"Using distance measure: {type(distance_measure).__name__}")
                    print(f"Using clustering technique: {type(clustering_technique).__name__}")
                    print(f"Evaluating using quality measure: {type(quality_measure).__name__}")
                    print(f"Using clustering technique: {type(clustering_technique).__name__}")
                    score = quality_measure.compute(dataset, labels)
                    clustering_scores[type(quality_measure).__name__] = score
                    # Store the result
                    results.append({
                        'dataset': dataset.name,
                        'distance_measure': type(distance_measure).__name__,
                        'clustering_technique': type(clustering_technique).__name__,
                        'quality_measure': type(quality_measure).__name__,
                        'clustering_quality_scores': clustering_scores
                    })
                    print(f"Score: {score}")
                    print("\n\n")

    return results


# We make data1, data2, data3, randomly generated data points  of random dimensions


data1 = np.random.rand(100, 5)
dataset1 = Dataset(data1)
dataset1.set_name("Dataset1")
data2 = np.random.rand(100, 10)
dataset2 = Dataset(data2)
dataset2.set_name("Dataset2")
data3 = np.random.rand(100, 20)
dataset3 = Dataset(data3)
dataset3.set_name("Dataset3")

datasets = [dataset1, dataset2, dataset3]
distance_measures = [EuclideanDistance(), ManhattanDistance(), CosineDistance()]
clustering_techniques = [
    KMeansClustering(n_clusters=2),
    SpectralClustering(EuclideanDistance(), n_clusters=2),
    AgglomerativeClustering(n_clusters=2),
]
quality_measures = [CalinskiHarabaszMeasure(), DaviesBouldinMeasure(), SilhouetteMeasure()]

results = run_pipeline(datasets, distance_measures, clustering_techniques, quality_measures)

# We check how many results we have
print(f"Number of results: {len(results)} which means for each dataset we have {len(results) / 3} reuslts")
print(
    "These results correspond to the different combinations of distance measures, clustering techniques and quality measures.")

# We convert results to a pandas DataFrame and save it to a CSV file

df = pd.DataFrame(results)
df.to_csv("resultsp1.csv", index=False)
