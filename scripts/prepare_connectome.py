#!/usr/bin/env python
"""Download / cache and preprocess a public Drosophila connectome subgraph."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=str, default="configs/small_subgraph.yaml")
    args = parser.parse_args()
    print(f"Preparing connectome with config {args.config}")
    print("This script is a scaffold. Implement data download and caching here.")


if __name__ == "__main__":
    main()
