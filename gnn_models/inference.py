"""
PeachBot BioSentinel
Temporal GNN Inference
"""

import torch
import numpy as np

from gnn_models.gnn_architecture import create_model
from simulation.synthetic_graph_generator import generate_graph
from bio_sentinel.feature_builder import build_node_features


def graph_to_tensors(graph):

    nodes = list(graph.nodes)

    node_index = {node: i for i, node in enumerate(nodes)}

    num_nodes = len(nodes)

    adjacency = np.zeros((num_nodes, num_nodes))

    for edge in graph.edges:

        i = node_index[edge[0]]
        j = node_index[edge[1]]

        adjacency[i][j] = 1
        adjacency[j][i] = 1

    adjacency = torch.from_numpy(adjacency).float()

    features = build_node_features(graph)

    return features, adjacency, nodes


def create_temporal_sequence(features, time_steps=5):

    seq = []

    for _ in range(time_steps):

        noise = torch.randn_like(features) * 0.01

        seq.append(features + noise)

    return torch.stack(seq)


def detect_outbreak(threshold=0.7):

    print("Loading graph...")

    graph = generate_graph()

    features, adjacency, nodes = graph_to_tensors(graph)

    x_seq = create_temporal_sequence(features)

    model = create_model()

    model.load_state_dict(torch.load("models/biosentinel_gnn.pt"))

    model.eval()

    with torch.no_grad():

        output = model(x_seq, adjacency)

        predictions = torch.sigmoid(output)

    alerts = []

    for i, score in enumerate(predictions):

        if score.item() > threshold:

            alerts.append((nodes[i], score.item()))

    print("\nDetection complete")

    if alerts:

        print("\n⚠ Potential outbreak signals detected:\n")

        for node, score in alerts[:10]:

            print(f"{node} | risk score: {score:.3f}")

    else:

        print("\nNo significant anomaly detected")


if __name__ == "__main__":

    detect_outbreak()