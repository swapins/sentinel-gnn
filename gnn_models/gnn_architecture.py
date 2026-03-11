"""
PeachBot BioSentinel
Graph Neural Network Architecture

This module defines a simple GNN model used for
early outbreak signal detection on biological graphs.

Author: Swapin Vidya
"""

"""
PeachBot BioSentinel
Temporal Graph Neural Network (T-GNN)

Combines spatial graph learning with temporal evolution.

Author: Swapin Vidya
"""

import torch
import torch.nn as nn
import torch.nn.functional as F


class BioSentinelTGNN(nn.Module):

    def __init__(self, input_dim=4, hidden_dim=32):

        super(BioSentinelTGNN, self).__init__()

        # spatial graph layers
        self.graph_layer1 = nn.Linear(input_dim, hidden_dim)
        self.graph_layer2 = nn.Linear(hidden_dim, hidden_dim)

        # temporal memory
        self.temporal_model = nn.GRU(hidden_dim, hidden_dim, batch_first=True)

        # outbreak prediction
        self.output_layer = nn.Linear(hidden_dim, 1)

    def spatial_step(self, x, adjacency):

        x = torch.matmul(adjacency, x)

        x = self.graph_layer1(x)
        x = F.relu(x)

        x = torch.matmul(adjacency, x)

        x = self.graph_layer2(x)
        x = F.relu(x)

        return x

    def forward(self, x_seq, adjacency):

        """
        x_seq shape:
        [time_steps, nodes, features]
        """

        spatial_embeddings = []

        for t in range(x_seq.shape[0]):

            x = x_seq[t]

            embedding = self.spatial_step(x, adjacency)

            spatial_embeddings.append(embedding)

        spatial_embeddings = torch.stack(spatial_embeddings)

        spatial_embeddings = spatial_embeddings.transpose(0, 1)

        temporal_out, _ = self.temporal_model(spatial_embeddings)

        final_state = temporal_out[:, -1, :]

        output = self.output_layer(final_state)

        return output


def create_model():

    return BioSentinelTGNN(
        input_dim=4,
        hidden_dim=32
    )


if __name__ == "__main__":

    model = create_model()

    print(model)