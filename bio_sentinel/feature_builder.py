"""
PeachBot BioSentinel
Heterogeneous Feature Builder
"""

import torch
import numpy as np


def build_node_features(graph):

    nodes = list(graph.nodes)

    features = []

    for node in nodes:

        data = graph.nodes[node]

        node_type = data.get("node_type", "unknown")

        infections = data.get("infections", 0)
        value = data.get("value", 0)
        day = data.get("day", 0)

        type_encoding = {
            "region": 0,
            "symptom": 1,
            "environment": 2,
            "pathogen": 3
        }

        node_type_id = type_encoding.get(node_type, 0)

        feature_vector = [
            infections,
            value,
            day / 100,
            node_type_id
        ]

        features.append(feature_vector)

    features = np.array(features, dtype=float)

    return torch.tensor(features, dtype=torch.float32)