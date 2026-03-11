"""
PeachBot BioSentinel
Experiment Evaluation Script

Runs detection experiments and reports basic evaluation metrics.

Author: Swapin Vidya
"""

import torch
import numpy as np

from gnn_models.gnn_architecture import create_model
from simulation.synthetic_graph_generator import generate_graph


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

    features = np.random.rand(num_nodes, 8)

    return torch.tensor(features, dtype=torch.float32), torch.tensor(adjacency, dtype=torch.float32), nodes


def run_experiment():

    print("\nRunning BioSentinel Experiment")

    graph = generate_graph()

    features, adjacency, nodes = graph_to_tensors(graph)

    model = create_model()

    model.load_state_dict(torch.load("models/biosentinel_gnn.pt"))

    model.eval()

    with torch.no_grad():

        output = model(features, adjacency)

        scores = torch.sigmoid(output).numpy().flatten()

    threshold = 0.7

    alerts = scores > threshold

    total_nodes = len(scores)
    alert_count = np.sum(alerts)
    avg_score = np.mean(scores)
    max_score = np.max(scores)

    print("\nExperiment Results")
    print("-------------------")

    print(f"Total nodes analyzed: {total_nodes}")
    print(f"Alert nodes detected: {alert_count}")
    print(f"Average risk score: {avg_score:.4f}")
    print(f"Maximum risk score: {max_score:.4f}")

    print("\nExperiment completed")


if __name__ == "__main__":

    run_experiment()