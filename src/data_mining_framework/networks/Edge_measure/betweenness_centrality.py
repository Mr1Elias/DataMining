import networkx as nx


class BetweennessCentralityMeasure:

    def compute(self, network):
        return nx.edge_betweenness_centrality(network.graph)
