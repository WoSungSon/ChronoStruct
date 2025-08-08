
"""
ChronoStruct - Temporal Data Dependency Framework

This project provides a framework for analyzing and visualizing complex data structures with time-evolving relationships.
"""

import networkx as nx
import matplotlib.pyplot as plt
import datetime
from typing import List, Tuple, Dict, Optional


class TemporalNode:
    def __init__(self, node_id: str, timestamp: datetime.datetime, data: dict):
        self.node_id = node_id
        self.timestamp = timestamp
        self.data = data


class ChronoStruct:
    def __init__(self):
        self.graph = nx.DiGraph()

    def add_node(self, node: TemporalNode):
        self.graph.add_node(node.node_id, timestamp=node.timestamp, data=node.data)

    def add_edge(self, source_id: str, target_id: str, relation: str):
        self.graph.add_edge(source_id, target_id, relation=relation)

    def filter_by_time_range(self, start: datetime.datetime, end: datetime.datetime):
        subgraph = self.graph.copy()
        for node in list(subgraph.nodes):
            ts = subgraph.nodes[node]["timestamp"]
            if ts < start or ts > end:
                subgraph.remove_node(node)
        return subgraph

    def visualize(self, graph=None, title="ChronoStruct Network"):
        if graph is None:
            graph = self.graph
        pos = nx.spring_layout(graph)
        labels = nx.get_edge_attributes(graph, 'relation')
        nx.draw(graph, pos, with_labels=True, node_color='lightblue', node_size=1500)
        nx.draw_networkx_edge_labels(graph, pos, edge_labels=labels)
        plt.title(title)
        plt.show()
