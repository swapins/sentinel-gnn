"""
PeachBot BioSentinel
Graph Neural Network Architecture

This module defines a simple GNN model used for
early outbreak signal detection on biological graphs.

Author: Swapin Vidya
"""

"""
PeachBot BioSentinel
Heterogeneous Graph Neural Network
"""

import torch
import torch.nn as nn
import torch.nn.functional as F


class BioSentinelHGNN(nn.Module):

    def __init__(self, input_dim=4, hidden_dim=32, output_dim=1):

        super(BioSentinelHGNN, self).__init__()

        self.conv1 = nn.Linear(input_dim, hidden_dim)
        self.conv2 = nn.Linear(hidden_dim, hidden_dim)

        self.out = nn.Linear(hidden_dim, output_dim)

    def forward(self, x, adjacency):

        x = torch.matmul(adjacency, x)

        x = self.conv1(x)
        x = F.relu(x)

        x = torch.matmul(adjacency, x)

        x = self.conv2(x)
        x = F.relu(x)

        out = self.out(x)

        return out


def create_model():

    model = BioSentinelHGNN(
        input_dim=4,
        hidden_dim=32,
        output_dim=1
    )

    return model


if __name__ == "__main__":

    model = create_model()

    print(model)