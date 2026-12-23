#!/usr/bin/env python
"""Generate English text / ideas from a trained (or randomly initialized) model."""

import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", type=str, required=True)
    parser.add_argument("--checkpoint", type=str, default=None)
    args = parser.parse_args()

    print(f"Prompt: {args.prompt}")
    print("Generation pipeline is a scaffold. Load model and decode here.")


if __name__ == "__main__":
    main()
