# Simulation

The simulator is written as a package `flipsim`, which the command-line utility calls.

The public API is the `SimulatorFactory` under [flipsim/simulator.py](flipsim/simulator.py). It accepts configuration similar to the `config.yaml` file.

## Design

I designed the simulator to use an extensible framework. `common.py` defines structures (dataclasses) used throughout the simulator and player class.

The `simulator.py` file contains relatively simple composition code that puts players in a game-accurate environment (as defined in the [solution](solution.md)) to test the formulae.

The `player.py` file contains all agent code. Each agent extends `BasePlayer` and implements the `choose_action` method, which decides whether to hit or go out on each turn.

Agents are fully extensible, and new agents can be added to the factory to create more complex simulations.
