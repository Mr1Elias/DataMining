import networkx as nx


class PageRankMeasure:
    def compute(self, network):
        return nx.pagerank(network.graph)
