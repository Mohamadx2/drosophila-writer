#!/usr/bin/env python
"""Train Drosophila Writer with supervised warm-start + simple-reward REINFORCE."""

import argparse
from pathlib import Path
import yaml


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=str, default="configs/default.yaml")
    args = parser.parse_args()

    with open(args.config) as f:
        config = yaml.safe_load(f)

    print("Training configuration loaded:")
    print(config)
    print("Full training loop is still a scaffold — see src/drosophila_writer/training/")


if __name__ == "__main__":
    main()
