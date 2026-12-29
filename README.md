# Flappy Bird: NEAT AI Training

An academic AI project that trains autonomous agents to play **Flappy Bird** from scratch using **NEAT (NeuroEvolution of Augmenting Topologies)** in Python and Pygame.

<p align="center">
  <img src="assets/demo.gif" alt="NEAT AI training on Flappy Bird" width="280" />
</p>

## How It Works

Each generation spawns a population of birds, where every bird is controlled by its own evolving feed-forward neural network (`neat-python`):

- **Inputs (3):**
  1. Bird vertical position (`bird.y`)
  2. Vertical distance to the top edge of the next pipe gap
  3. Vertical distance to the bottom edge of the next pipe gap
- **Output (1, `tanh` activation):** Jump when the network output is `> 0.5`
- **Fitness function:**
  - `+0.1` for every frame survived
  - `+5.0` for each pipe pair cleared
  - `-1.0` penalty upon colliding with a pipe or the ground
- **Evolution (`assets/conf-flappy.txt`):** Population size of `20`, elitism (`2`), speciation, and weight/topology mutations. Agents typically learn to pass pipes reliably within **5–10 generations** and reach the fitness threshold (`250`), saving the winning genome to `winner.pkl`.

## Getting Started

### Prerequisites

- Python 3.9+

### Installation

```bash
git clone https://github.com/Ayoub-BOUCHACHIA/flappy-training.git
cd flappy-training
pip install -r requirements.txt
```

### Usage

Train a new NEAT population (displays live generation, score, and surviving birds):

```bash
python flappy.py
```

Replay the best saved genome (`winner.pkl`):

```bash
python flappy.py --play
```

Optional flags:

```bash
python flappy.py --generations 50 --fps 30
```

Press `Esc` or close the window to stop at any time.

## Project Structure

```text
flappy-training/
├── flappy.py                # CLI entry point (training & replay)
├── game_app.py              # NEAT evaluation loop, HUD rendering, winner replay
├── conf_game.py             # Game constants, Pygame initialization, asset paths
├── bird.py                  # Bird sprite and physics
├── pipe.py                  # Pipe obstacles and gap positioning
├── ground.py                # Scrolling ground sprite
├── utils.py                 # Pipe generation and off-screen helpers
├── requirements.txt         # Python dependencies
└── assets/
    ├── conf-flappy.txt      # NEAT hyperparameters
    ├── demo.gif             # Training demo capture
    ├── sprites/             # Flappy Bird sprites
    └── audio/               # Sound effects
```

## Academic Progression & Branches

This repository preserves the iterative experiments explored during the project:

| Branch | Approach | Notes |
| --- | --- | --- |
| **`master`** *(default)* | **NEAT (`neat-python`)** | Final, fast, and modular implementation (merged from `new-AI-flappy`). |
| `AI-Flappy` | Custom Genetic Algorithm + Keras | Initial prototype with a small TensorFlow/Keras MLP. |
| `AI-Flappy-crossover` | Custom GA + Crossover + Keras | Added weight crossover & top-50% selection across 50 birds; CPU bottleneck from per-frame Keras `.predict()`. |
| `AI-Flappy-crossover-opt` | Custom GA + Simplified Rendering | Attempted rendering optimization before switching to NEAT for lightweight inference. |

## Credits & License

- Base Pygame Flappy Bird mechanics adapted from [LeonMarqs/Flappy-bird-python](https://github.com/LeonMarqs/Flappy-bird-python).
- Game sprites and audio assets from [zhaolingzhi/FlapPyBird-master](https://github.com/zhaolingzhi/FlapPyBird-master).
- Released under the [MIT License](LICENSE).
