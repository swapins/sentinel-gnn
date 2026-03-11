"""
PeachBot BioSentinel
GNN Training Pipeline

This module trains the BioSentinel GNN using
the synthetic graph generated from simulation data.

Author: Swapin Vidya
"""

"""
PeachBot BioSentinel
HGNN Training Pipeline
"""
"""
PeachBot BioSentinel
Temporal GNN Training
"""

import torch
import torch.optim as optim
import torch.nn.functional as F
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

    return features, adjacency


def create_temporal_sequence(features, time_steps=5):

    seq = []

    for _ in range(time_steps):

        noise = torch.randn_like(features) * 0.01

        seq.append(features + noise)

    return torch.stack(seq)


def train():

    print("Generating graph...")

    graph = generate_graph()

    features, adjacency = graph_to_tensors(graph)

    x_seq = create_temporal_sequence(features)

    model = create_model()

    optimizer = optim.Adam(model.parameters(), lr=0.001)

    labels = torch.rand(features.shape[0], 1)

    epochs = 50

    for epoch in range(epochs):

        optimizer.zero_grad()

        output = model(x_seq, adjacency)

        loss = F.mse_loss(output, labels)

        loss.backward()

        optimizer.step()

        if epoch % 10 == 0:

            print(f"Epoch {epoch} | Loss: {loss.item():.4f}")

    print("\nTraining complete")

    torch.save(model.state_dict(), "models/biosentinel_gnn.pt")

    print("Model saved to models/biosentinel_gnn.pt")


if __name__ == "__main__":

    train()