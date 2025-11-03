import community as community_louvain


class LouvainCommunityDetection:
    def detect(self, network):
        # Get the partition of the network
        partition = community_louvain.best_partition(network.graph)

        # Create a dictionary to hold communities
        communities = {}

        # Group nodes by community
        for node, community_id in partition.items():
            if community_id not in communities:
                communities[community_id] = set()
            communities[community_id].add(node)

        # Convert communities to a list of sets
        community_sets = tuple(communities.values())
        return community_sets
