"""
PeachBot BioSentinel
Heterogeneous Synthetic Graph Generator

Builds a heterogeneous biosurveillance graph including:
regions, symptoms, environmental signals, pathogens.

Author: Swapin Vidya
"""

import pandas as pd
import networkx as nx


class SyntheticGraphGenerator:

    def __init__(self):
        self.graph = nx.Graph()

        # synthetic pathogen set
        self.pathogens = [
            "Pathogen_A",
            "Pathogen_B",
            "Pathogen_C"
        ]

    def build_graph(self, df):

        self.graph = nx.Graph()

        regions = df["region"].unique()

        for _, row in df.iterrows():

            region = row["region"]
            day = row["day"]

            infections = row["infections"]
            symptom_signal = row["symptom_signal"]
            wastewater_signal = row["wastewater_signal"]

            region_node = f"{region}_day_{day}"
            symptom_node = f"symptom_{region}_{day}"
            wastewater_node = f"wastewater_{region}_{day}"

            # region node
            self.graph.add_node(
                region_node,
                node_type="region",
                infections=infections,
                day=day
            )

            # symptom node
            self.graph.add_node(
                symptom_node,
                node_type="symptom",
                value=symptom_signal
            )

            # environmental node
            self.graph.add_node(
                wastewater_node,
                node_type="environment",
                value=wastewater_signal
            )

            # connect signals to region
            self.graph.add_edge(region_node, symptom_node, relation="has_symptom_signal")
            self.graph.add_edge(region_node, wastewater_node, relation="has_environment_signal")

            # attach pathogen nodes
            pathogen = self.pathogens[day % len(self.pathogens)]

            self.graph.add_node(
                pathogen,
                node_type="pathogen"
            )

            self.graph.add_edge(region_node, pathogen, relation="possible_pathogen")

        # temporal edges
        for region in regions:

            region_data = df[df["region"] == region].sort_values("day")
            days = region_data["day"].tolist()

            for i in range(len(days) - 1):

                node_t = f"{region}_day_{days[i]}"
                node_t1 = f"{region}_day_{days[i+1]}"

                self.graph.add_edge(node_t, node_t1, relation="temporal")

        return self.graph


def generate_graph():

    df = pd.read_csv("data/simulated/outbreak_simulation.csv")

    generator = SyntheticGraphGenerator()

    graph = generator.build_graph(df)

    return graph


if __name__ == "__main__":

    graph = generate_graph()

    print("\nHeterogeneous Graph Created")

    print("Nodes:", graph.number_of_nodes())
    print("Edges:", graph.number_of_edges())

    # sample debug
    sample_nodes = list(graph.nodes(data=True))[:5]

    print("\nSample nodes:")
    for node in sample_nodes:
        print(node)