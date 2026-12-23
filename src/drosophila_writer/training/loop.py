"""Main training loop skeleton: optional supervised warm-start then REINFORCE."""

from typing import Any, Dict
import torch


def train(config: Dict[str, Any], model: torch.nn.Module, reward_fn: Any) -> None:
    """
    High-level training procedure.

    1. Supervised next-token warm-start on plain English (optional).
    2. Policy-gradient phase using the simple reward function.
    """
    raise NotImplementedError(
        "Full training loop is a scaffold. "
        "Wire supervised warm-start + REINFORCE using the components in this package."
    )
