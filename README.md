# Flip 7 Simulation

This project is a mathematical derivation and programmed simulation for the optimal strategy in the card game Flip 7.

I derive the optimal strategy explicitly in [solution.md](solution.md).

For information about developing the simulation, see [simulation.md](simulation.md).

## Usage

I created a command line utility `simulate.py` that allows you to run your own simulations using my solution.

Begin by creating a virtual environment with `venv`
1. Run `python -m venv .venv` in the project directory.
2. Activate the virtual environment with `source .venv/bin/activate` (or your platform's equivalent)
3. Install the dependencies with `pip install -r requirements.txt`
4. Copy the `config.example.yaml` into `config.yaml`
4. Run the simulator with `python simulate.py`

Available options:
- `--config <location>` changes the path of the configuration file. Defaults to `config.yaml`
- `--no-graph` disables the Matplotlib graph at the end of the simulation showing the results for each agent

### Configuration

Note that the default simulation will run with sample size `n=10` rounds and a mixture of 7 nodes.

The simulation parameters can be configured in `config.yaml`.

To do this, copy the `config.example.yaml` file to `config.yaml`.

The configuration file has two options:
- `rounds` controls how many rounds of simulation there are
- `players` controls which agents are present in the simulation:
    - Each subitem under `players` is the title of an agent
    - The number next to each agent is the number of that agent present in the simulated game
        - Note: creating many agents may result in the deck being reshuffled during the round, which may affect results

Available agents:
- `random` randomly chooses whether to take a card (hit) or go out of the round on each turn
- `deep.N` uses an `N`-depth approximation (see [simulation.md](simulation.md)) to choose whether to hit or go out
    - For example, `deep.3` will look 3 rounds into the future
- `single` is equivalent to `deep.1`, but is derived differently (see [simulation.md](simulation.md))
