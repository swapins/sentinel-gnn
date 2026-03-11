"""
PeachBot BioSentinel
Environmental Signal Simulator

Simulates environmental biosurveillance signals such as
wastewater pathogen indicators and environmental microbial shifts.

Author: Swapin Vidya
"""

import numpy as np
import pandas as pd


class EnvironmentalSignalSimulator:

    def __init__(self, num_regions=10, num_days=60, seed=42):

        np.random.seed(seed)

        self.num_regions = num_regions
        self.num_days = num_days

        self.regions = [f"Region_{i}" for i in range(num_regions)]

    def simulate(self):

        records = []

        for day in range(self.num_days):

            for region in self.regions:

                wastewater_rna = np.random.normal(5, 2)

                microbial_shift = np.random.normal(0, 1)

                environmental_noise = np.random.normal(0, 0.5)

                records.append(
                    {
                        "day": day,
                        "region": region,
                        "wastewater_rna": float(wastewater_rna),
                        "microbial_shift": float(microbial_shift),
                        "environmental_noise": float(environmental_noise),
                    }
                )

        df = pd.DataFrame(records)

        return df


def generate_environmental_dataset():

    simulator = EnvironmentalSignalSimulator()

    df = simulator.simulate()

    return df


if __name__ == "__main__":

    df = generate_environmental_dataset()

    print(df.head())

    output_path = "data/simulated/environmental_signals.csv"

    df.to_csv(output_path, index=False)

    print(f"\nEnvironmental dataset saved to: {output_path}")