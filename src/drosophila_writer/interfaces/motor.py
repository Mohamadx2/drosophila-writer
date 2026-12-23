"""Read out from designated output neurons to token logits or continuous latents."""

import torch
import torch.nn as nn


class MotorReadout(nn.Module):
    def __init__(self, n_output_neurons: int, vocab_size: int, hidden: int = 256):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_output_neurons, hidden),
            nn.GELU(),
            nn.Linear(hidden, vocab_size),
        )

    def forward(self, state: torch.Tensor) -> torch.Tensor:
        """
        state : [batch, n_neurons] (or a selected output subpopulation)
        returns logits [batch, vocab_size]
        """
        return self.net(state)
