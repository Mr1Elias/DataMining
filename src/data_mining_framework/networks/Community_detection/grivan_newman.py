from networkx.algorithms.community import girvan_newman


class GirvanNewmanCommunityDetection:
    def detect(self, network):
        comp = girvan_newman(network.graph)
        return next(comp)  # First partition
