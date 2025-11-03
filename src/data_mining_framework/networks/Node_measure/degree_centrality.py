import networkx as nx


class DegreeCentralityMeasure:
    def compute(self, network):
        return nx.degree_centrality(network.graph)
