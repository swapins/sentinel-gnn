"""
PeachBot BioSentinel
Dynamic Graph Event Stream Processor

Processes incoming biosurveillance events and updates the graph.

Author: Swapin Vidya
"""

import networkx as nx
import random


class EventStreamProcessor:

    def __init__(self):

        self.graph = nx.Graph()

    def process_event(self, event):

        """
        Process incoming biosurveillance event.
        """

        event_type = event["type"]

        if event_type == "symptom_report":

            region = event["region"]
            day = event["day"]
            value = event["value"]

            region_node = f"{region}_day_{day}"
            symptom_node = f"symptom_{region}_{day}"

            self.graph.add_node(region_node, node_type="region", day=day)
            self.graph.add_node(symptom_node, node_type="symptom", value=value)

            self.graph.add_edge(region_node, symptom_node, relation="symptom_signal")

        elif event_type == "wastewater_signal":

            region = event["region"]
            day = event["day"]
            value = event["value"]

            region_node = f"{region}_day_{day}"
            env_node = f"wastewater_{region}_{day}"

            self.graph.add_node(region_node, node_type="region", day=day)
            self.graph.add_node(env_node, node_type="environment", value=value)

            self.graph.add_edge(region_node, env_node, relation="environment_signal")

        elif event_type == "pathogen_detected":

            region = event["region"]
            pathogen = event["pathogen"]
            day = event["day"]

            region_node = f"{region}_day_{day}"

            self.graph.add_node(region_node, node_type="region", day=day)
            self.graph.add_node(pathogen, node_type="pathogen")

            self.graph.add_edge(region_node, pathogen, relation="pathogen_presence")

    def get_graph(self):

        return self.graph


def generate_random_event():

    regions = [f"Region_{i}" for i in range(5)]

    event_types = [
        "symptom_report",
        "wastewater_signal",
        "pathogen_detected"
    ]

    event_type = random.choice(event_types)

    region = random.choice(regions)

    day = random.randint(0, 30)

    if event_type == "pathogen_detected":

        pathogen = random.choice(["Pathogen_A", "Pathogen_B"])

        return {
            "type": event_type,
            "region": region,
            "day": day,
            "pathogen": pathogen
        }

    else:

        value = random.uniform(0, 10)

        return {
            "type": event_type,
            "region": region,
            "day": day,
            "value": value
        }


if __name__ == "__main__":

    processor = EventStreamProcessor()

    for _ in range(20):

        event = generate_random_event()

        processor.process_event(event)

        print("Processed event:", event)

    graph = processor.get_graph()

    print("\nDynamic Graph Created")

    print("Nodes:", graph.number_of_nodes())
    print("Edges:", graph.number_of_edges())