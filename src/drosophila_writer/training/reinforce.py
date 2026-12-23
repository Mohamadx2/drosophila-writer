"""Simple REINFORCE-style policy gradient update on interface parameters."""

import torch
from typing import Callable


def reinforce_step(
    log_probs: torch.Tensor,
    rewards: torch.Tensor,
    baseline: float = 0.0,
) -> torch.Tensor:
    """
    log_probs : [batch] sum of log probabilities of generated tokens
    rewards   : [batch] scalar rewards (higher better)
    Returns scalar loss to minimize (negative advantage * log_prob).
    """
    advantages = rewards - baseline
    loss = -(advantages.detach() * log_probs).mean()
    return loss
