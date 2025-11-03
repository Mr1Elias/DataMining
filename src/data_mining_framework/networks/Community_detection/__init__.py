from .grivan_newman import GirvanNewmanCommunityDetection
from .label_propagation import LabelPropagationCommunityDetection
from .louvain import LouvainCommunityDetection

__all__ = ['LouvainCommunityDetection', 'GirvanNewmanCommunityDetection', 'LabelPropagationCommunityDetection']
__doc__ = """Community detection algorithms."""
