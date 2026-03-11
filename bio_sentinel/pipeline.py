"""
PeachBot BioSentinel
Main Pipeline Orchestrator

Runs the complete biosurveillance workflow:
simulation → graph creation → model training → outbreak detection

Author: Swapin Vidya
"""

import subprocess
import sys


def run_step(step_name, command):

    print(f"\n==============================")
    print(f"Running step: {step_name}")
    print(f"==============================\n")

    result = subprocess.run(command, shell=True)

    if result.returncode != 0:

        print(f"\nError occurred in step: {step_name}")
        sys.exit(1)


def run_pipeline():

    run_step(
        "Outbreak Simulation",
        "python -m simulation.outbreak_simulator"
    )

    run_step(
        "Environmental Signal Simulation",
        "python -m simulation.environmental_signal_sim"
    )

    run_step(
        "Graph Generation",
        "python -m simulation.synthetic_graph_generator"
    )

    run_step(
        "GNN Training",
        "python -m gnn_models.training"
    )

    run_step(
        "Outbreak Detection",
        "python -m gnn_models.inference"
    )

    print("\n=====================================")
    print("BioSentinel pipeline completed")
    print("=====================================")


if __name__ == "__main__":

    run_pipeline()