import numpy as np
import pandas as pd

from data_mining_framework.clustering import KMeansClustering, AgglomerativeClustering, SpectralClustering
from data_mining_framework.datasets import Dataset
from data_mining_framework.dimensionality_reduction import PCA_DR, ICA_DR, TSNE_DR
from data_mining_framework.distance_measures import EuclideanDistance, ManhattanDistance, CosineDistance
from data_mining_framework.quality_measure_dr import KLDivergence, VarianceExplained, TrustworthinessMeasure
from data_mining_framework.quality_measures_cluster import CalinskiHarabaszMeasure, DaviesBouldinMeasure, \
    SilhouetteMeasure


def run_pipeline_two(datasets, distance_measures, dimensionality_reduction, clustering_techniques,
                     quality_measures_cluster, quality_measures_dr):
    results = []

    # Iterate over datasets
    for dataset in datasets:
        print(f"Dataset: {type(dataset).__name__}")

        # Iterate over distance measures
        for distance_measure in distance_measures:
            print(f"Distance measure: {type(distance_measure).__name__}")

            for dimensionality_reduction_technique in dimensionality_reduction:
                print(f"Dimensionality reduction technique: {type(dimensionality_reduction_technique).__name__}")

                # Perform dimensionality reduction
                reduced_data = Dataset(dimensionality_reduction_technique.reduce(dataset))

                # Iterate over clustering techniques
                for clustering_technique in clustering_techniques:
                    print(f"Clustering technique: {type(clustering_technique).__name__}")
                    print(f"dimesionality reduction technique: {type(dimensionality_reduction_technique).__name__}")
                    print(f"distance measure: {type(distance_measure).__name__}")
                    clustering_technique.set_distance_measure(distance_measure)

                    # Perform clustering
                    labels = clustering_technique.cluster(reduced_data)

                    # Initialize scores for quality measures
                    clustering_scores = {}
                    dr_scores = {}

                    # Compute clustering quality measures
                    for quality_measure in quality_measures_cluster:
                        score = quality_measure.compute(reduced_data, labels)
                        clustering_scores[type(quality_measure).__name__] = score

                    # Compute dimensionality reduction quality measures
                    for quality_measure in quality_measures_dr:
                        score = quality_measure.compute(dataset.get_data_points(),
                                                        reduced_data.get_data_points())  # Use dataset.get_data_points()
                        dr_scores[type(quality_measure).__name__] = score

                    # Store the result
                    results.append({
                        'dataset': dataset.name,
                        'distance_measure': type(distance_measure).__name__,
                        'dimensionality_reduction': type(dimensionality_reduction_technique).__name__,
                        'clustering_technique': type(clustering_technique).__name__,
                        'clustering_quality_scores': clustering_scores,
                        'dimensionality_reduction_quality_scores': dr_scores,
                    })
                    print("\n\n")

    return results


# We create random datasets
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
dimensionality_reduction_techniques = [PCA_DR(n_components=2), TSNE_DR(n_components=2), ICA_DR(n_components=2)]
# KLDivergence(), VarianceExplained(), TrustworthinessMeasure()
quality_measures_dr = [KLDivergence(), VarianceExplained(), TrustworthinessMeasure()]
clustering_techniques = [
    KMeansClustering(n_clusters=2),
    SpectralClustering(EuclideanDistance(), n_clusters=2),
    AgglomerativeClustering(n_clusters=2),
]
quality_measures_cluster = [CalinskiHarabaszMeasure(), DaviesBouldinMeasure(), SilhouetteMeasure()]
# Run the pipeline
results = run_pipeline_two(datasets, distance_measures, dimensionality_reduction_techniques, clustering_techniques,
                           quality_measures_cluster, quality_measures_dr)

# We check how many results we have
print(f"Number of results: {len(results)} which means for each dataset we have {len(results) / len(datasets)} results")
print(
    "These results correspond to the different combinations of distance measures, clustering techniques, and quality measures.")

# We convert the results to a pandas DataFrame and save it to a CSV file


df = pd.DataFrame(results)
df.to_csv('resultsp2.csv', index=False)
