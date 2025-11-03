import networkx as nx


class Network:
    def __init__(self, file_path):
        self.graph = nx.read_edgelist(file_path)

    def get_nodes(self):
        return list(self.graph.nodes)

    def get_edges(self):
        return list(self.graph.edges)

    def graph(self):
        return self.graph
