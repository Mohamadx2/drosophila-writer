"""Utility to combine multiple reward terms with configurable weights."""

from typing import Dict
import torch


def combine_rewards(terms: Dict[str, torch.Tensor], weights: Dict[str, float]) -> torch.Tensor:
    total = None
    for name, value in terms.items():
        w = weights.get(name, 1.0)
        if total is None:
            total = w * value
        else:
            total = total + w * value
    return total
