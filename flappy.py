import argparse


def main():
    parser = argparse.ArgumentParser(
        description="Train or replay a NEAT AI agent playing Flappy Bird."
    )
    parser.add_argument(
        "--generations",
        type=int,
        default=50,
        help="Maximum number of NEAT generations to train (default: 50).",
    )
    parser.add_argument(
        "--fps",
        type=int,
        default=30,
        help="Simulation frame rate (default: 30).",
    )
    parser.add_argument(
        "--play",
        action="store_true",
        help="Replay the saved best genome (winner.pkl) instead of training.",
    )
    args = parser.parse_args()

    from conf_game import config_path, winner_path
    from game_app import play_winner, run

    if args.play:
        play_winner(config_file=config_path, model_file=winner_path, fps=args.fps)
    else:
        run(config_file=config_path, generations=args.generations, fps=args.fps)


if __name__ == "__main__":
    main()
