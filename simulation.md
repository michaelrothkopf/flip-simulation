# Simulation

The simulator is written as a package `flipsim`, which the command-line utility calls.

The public API is the `SimulatorFactory` under [flipsim/simulator.py](flipsim/simulator.py). It accepts configuration in the format of `config.example.yaml`.

## Usage

To use the simulator, run `python3 simulate.py`.

By default, the simulator looks for configuration in `config.yaml`. You may use the `--config <path>` flag to set a different path for the configuration file.

You may also disable the graph with the command line flag `--no-graph`.

The configuration file expects the following format:
```yaml
# Wrapper for configuration
simulation:
    # Number of rounds of the simulation to run. Scores are totaled across runs
    rounds: 1000

    # Players in the simulation
    players:
        # Number of random agents (players who choose whether to draw or stop randomly)
        random: 2

        # Number of single agents (players who choose whether to draw or stop based on a single-turn heuristic; equivalent to deep.1)
        single: 2

        # Number of deep agents with depth 2 (players who choose whether to draw or stop based on a 2-deep search)
        deep.2: 2

        # Same as deep.2 but with depth 4
        deep.4: 2

        # Additional "deep" agents may be created in the format "deep.N", with any depth.
        # You may remove a type of agent from the simulation by setting its count to 0.
```

## Design

I designed the simulator to use an extensible framework. `common.py` defines structures (dataclasses) used throughout the simulator and player class.

The `simulator.py` file contains relatively simple composition code that puts players in a game-accurate environment (as defined in the [solution](solution.md)) to test the formulae.

The `player.py` file contains all agent code. Each agent extends `BasePlayer` and implements the `choose_action` method, which decides whether to hit or go out on each turn.

Agents are fully extensible, and new agents can be added to the factory to create more complex simulations.

## Results

### Isolation Testing

The first simulations I ran were isolation tests for deep nodes. Each was placed in a "1v1" situation with the following configuration:
```yaml
simulation:
  rounds: 10000
  players:
    random: 1
    deep.N: 1
```

The results for each different `N` were as follows:
#### 1v1; 1x Deep.N vs. 1x Random Agent
| Depth | Random Score | Deep Score | Wall run time (ms) |
| ----- | ------------ | ---------- | ------------ |
| 1     | 58706        | 183726     | 323          |
| 2     | 57664        | 185039     | 2381         |
| 3     | 59203        | 185376     | 21206        |
| 4     | 59149        | 186069     | 185178       |
| 5     | 57663        | 186113     | 1464032      |

![Chart for deep score](assets/Graph_DeepScore_Depth-vs-Random-Agent_rounds1000.png)

![Chart for random score](assets/Graph_RandomScore_Depth-vs-Random-Agent_rounds1000.png)

### Group Testing

I then ran a simulation with deep nodes `n=1` through `n=4` and one random node:
```yaml
simulation:
  rounds: 10000
  players:
    random: 1
    deep.1: 1
    deep.2: 1
    deep.3: 1
    deep.4: 1
```

The results were as follows:
#### Arena; 1x Deep.N for all integers N in [1, 4] vs. 1x Random Agent (rounds=1000)
Wall time: 206503 ms
| Depth | Score  |
| ----- | ------ |
| 0     | 59208  |
| 1     | 184983 |
| 2     | 186635 |
| 3     | 184496 |
| 4     | 186585 |

![Full scale score chart](assets/Graph_Scores_Arena_FullVertical.png)

![Upper range score chart](assets/Graph_Scores_Arena_UpperVertical.png)

### Analysis

Individually, nodes with higher depth seem to do better, although this result may be statistically insignificant depending on the trend analysis method.

When pitted against each other, however, arena tests reveal that nodes `n=2` and `n=4` receive higher scores than `n=1` and `n=3`. Again, depending on analysis, this may or may not be statistically significant, and all heuristic levels perform significantly better (average of `3.14` times better) than the random agent.

The minimal gains from additional depth therefore likely do not offset the additional computational resources beyond `n=1` or `n=2`. 
