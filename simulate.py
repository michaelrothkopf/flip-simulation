import argparse

import matplotlib.pyplot as plt
import yaml

from flipsim import SimulatorFactory


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a simulation.")
    parser.add_argument(
        "--config", help="The path to the configuration file", default="config.yaml"
    )
    parser.add_argument(
        "--no-graph", help="Disable the results bar graph", default=False
    )
    args = parser.parse_args()

    with open(args.config, "r") as file:
        config = yaml.safe_load(file)

    simulation_config = config["simulation"]
    num_rounds = int(simulation_config["rounds"])
    players = simulation_config["players"]

    print("Players config:", players)

    simulator = SimulatorFactory.create(players)

    simulator.simulate_n_rounds(num_rounds)
    simulator.display_results()

    if not args.no_graph:
        score_table = simulator.get_score_table()
        player_names, player_scores = zip(*score_table)
        x_positions = range(len(player_names))
        plt.bar(x_positions, player_scores, color="skyblue", edgecolor="black")
        plt.xticks(x_positions, player_names, rotation=45, ha="right")
        plt.xlabel("Player")
        plt.ylabel("Score")
        plt.title(f"Total scores after {num_rounds} rounds")
        plt.tight_layout()
        plt.show()
