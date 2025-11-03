class EdgeDegreeMeasure:
    def compute(self, network):
        """
        Computes the degree of each edge in the network.
        Degree is defined as the number of edges connected to each node.

        Args:
            network (Network): The network instance.

        Returns:
            dict: A dictionary with edges as keys and their degree as values.
        """
        # Initialize a dictionary to hold degree counts for each edge
        edge_degrees = {}

        # Iterate through the edges in the network
        for edge in network.graph.edges():
            # Get the nodes connected by the edge
            node_a, node_b = edge

            # Calculate the degree of each node
            degree_a = len(list(network.graph.adj[node_a]))  # Count edges for node_a
            degree_b = len(list(network.graph.adj[node_b]))  # Count edges for node_b

            # The edge degree can be the sum of the degrees of the two nodes
            edge_degrees[edge] = degree_a + degree_b

        return edge_degrees
