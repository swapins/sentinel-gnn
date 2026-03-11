"""
PeachBot BioSentinel
Synthetic Outbreak Simulator

This module generates synthetic outbreak data for research experiments.
It simulates pathogen spread across regions and produces signals that
can later be used for graph construction and outbreak detection.

Author: Swapin Vidya
"""

import random
import pandas as pd
import numpy as np


class OutbreakSimulator:

    def __init__(
        self,
        num_regions=10,
        num_days=60,
        base_infection_rate=0.01,
        outbreak_probability=0.15,
        seed=42
    ):
        """
        Initialize outbreak simulation parameters.
        """

        random.seed(seed)
        np.random.seed(seed)

        self.num_regions = num_regions
        self.num_days = num_days
        self.base_infection_rate = base_infection_rate
        self.outbreak_probability = outbreak_probability

        self.regions = [f"Region_{i}" for i in range(num_regions)]

    def simulate(self):
        """
        Run the outbreak simulation.

        Returns
        -------
        pandas.DataFrame
        """

        records = []

        outbreak_region = None
        outbreak_day = None

        # randomly decide if outbreak occurs
        if random.random() < self.outbreak_probability:

            outbreak_region = random.choice(self.regions)
            outbreak_day = random.randint(10, self.num_days // 2)

        for day in range(self.num_days):

            for region in self.regions:

                infection_rate = self.base_infection_rate

                # outbreak amplification
                if region == outbreak_region and day >= outbreak_day:

                    infection_rate = infection_rate * (1 + (day - outbreak_day) * 0.15)

                infections = np.random.poisson(100 * infection_rate)

                symptom_signal = infections + np.random.normal(0, 2)

                wastewater_signal = infections * np.random.uniform(0.8, 1.5)

                records.append(
                    {
                        "day": day,
                        "region": region,
                        "infections": int(infections),
                        "symptom_signal": float(symptom_signal),
                        "wastewater_signal": float(wastewater_signal),
                    }
                )

        df = pd.DataFrame(records)

        return df


def generate_dataset():

    simulator = OutbreakSimulator()

    df = simulator.simulate()

    return df


if __name__ == "__main__":

    df = generate_dataset()

    print(df.head())

    output_path = "data/simulated/outbreak_simulation.csv"

    df.to_csv(output_path, index=False)

    print(f"\nSynthetic dataset saved to: {output_path}")