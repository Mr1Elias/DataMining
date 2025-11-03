import networkx as nx


class ClosenessCentralityMeasure:
    def compute(self, network):
        return nx.closeness_centrality(network.graph)
