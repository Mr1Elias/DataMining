import os

from data_mining_framework.networks import Network
from data_mining_framework.networks.Community_detection import GirvanNewmanCommunityDetection, \
    LabelPropagationCommunityDetection, LouvainCommunityDetection
from data_mining_framework.networks.Edge_measure import BetweennessCentralityMeasure, EdgeDegreeMeasure, \
    EdgeClosenessCentrality
from data_mining_framework.networks.Node_measure import ClosenessCentralityMeasure, DegreeCentralityMeasure, \
    PageRankMeasure


# The pipeline function
def pipeline_three(network_files, community_detection_methods, node_measure_methods, edge_measure_methods):
    results = {}

    for network_file in network_files:
        # Create a network instance from the edge list
        network = Network(network_file)

        # Store results for the current network
        network_results = {
            "communities": {},
            "node_measures": {},
            "edge_measures": {}
        }

        # Apply each community detection method
        for community_method in community_detection_methods:
            method_instance = community_method()
            communities = method_instance.detect(network)
            network_results["communities"][community_method.__name__] = communities

            # For each community method, test all node measures
        for node_measure in node_measure_methods:
            measure_instance = node_measure()
            measure_values = measure_instance.compute(network)
            file = open(network_file, 'r')
            network_results["node_measures"].setdefault(file.name, {})[
                node_measure.__name__] = measure_values
            file.close()

        # For each combination of community and node measure, test all edge measures
        for edge_measure in edge_measure_methods:
            measure_instance = edge_measure()
            measure_values = measure_instance.compute(network)
            file = open(network_file, 'r')
            network_results["edge_measures"].setdefault(file.name, {})[
                edge_measure.__name__] = measure_values
            file.close()

        # Store results for the network
        results[os.path.basename(network_file)] = network_results

    return results


# Network files
network_files = [
    'edge_list_1.edgelist',
    'edge_list_2.edgelist',
    'edge_list_3.edgelist'
]

# Community detection methods
community_detection_methods = [
    GirvanNewmanCommunityDetection,
    LabelPropagationCommunityDetection,
    LouvainCommunityDetection
]

# Edge measure methods
edge_measure_methods = [
    BetweennessCentralityMeasure,
    EdgeClosenessCentrality,
    EdgeDegreeMeasure
]

# Node measure methods
node_measure_methods = [
    ClosenessCentralityMeasure,
    DegreeCentralityMeasure,
    PageRankMeasure
]

# Run the pipeline
results = pipeline_three(network_files, community_detection_methods, node_measure_methods, edge_measure_methods)

for network, metrics in results.items():
    print(f"Results for {network}:")
    print("Communities:")

    for method, communities in metrics["communities"].items():
        print(f"  {method}: {communities}")
    print("Node Measures:")
    for community_method, measures in metrics["node_measures"].items():
        for measure, values in measures.items():
            print(f"    {measure}: {values}")
    print("Edge Measures:")
    for community_method, measures in metrics["edge_measures"].items():
        for measure, values in measures.items():
            print(f"    {measure}: {values}")
    print("\n")
