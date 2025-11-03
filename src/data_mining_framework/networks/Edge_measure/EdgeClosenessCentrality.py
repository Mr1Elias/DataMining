import networkx as nx


class EdgeClosenessCentrality:
    def __init__(self):
        """
        Initializes the EdgeClosenessCentrality class.
        """
        pass

    def compute(self, network):
        """
        Computes the closeness centrality for each edge in the network.

        Args:
            network (Network): The network instance containing the graph.

        Returns:
            dict: A dictionary with edges as keys and their closeness centrality as values.
        """
        # Ensure we are using the graph attribute of the network
        graph = network.graph

        # Calculate the closeness centrality for each node
        closeness = nx.closeness_centrality(graph)

        # Initialize a dictionary to hold the closeness centrality for edges
        edge_closeness = {}

        for edge in graph.edges():
            u, v = edge

            # The closeness centrality of the edge is the average of the nodes it connects
            edge_closeness[edge] = (closeness[u] + closeness[v]) / 2

        # Return the dictionary of edge closeness centrality values
        return edge_closeness
