from networkx.algorithms.community import label_propagation_communities


class LabelPropagationCommunityDetection:
    def detect(self, network):
        return list(label_propagation_communities(network.graph))
