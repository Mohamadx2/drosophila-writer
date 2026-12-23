"""Sparse recurrent dynamics on the biological graph."""

import torch
import torch.nn as nn
from typing import Optional


class ConnectomeDynamics(nn.Module):
    """
    Rate-based or simplified continuous-time dynamics constrained by a
    fixed (or sparsely plastic) biological adjacency.
    """

    def __init__(
        self,
        adjacency: torch.Tensor,
        tau: float = 1.0,
        nonlinearity: str = "tanh",
        plastic_mask: Optional[torch.Tensor] = None,
    ):
        super().__init__()
        self.register_buffer("adjacency", adjacency)
        self.tau = tau
        self.nonlinearity = nonlinearity
        self.plastic_mask = plastic_mask

        if plastic_mask is not None:
            # learnable residual on a sparse subset of edges
            self.delta_w = nn.Parameter(torch.zeros_like(adjacency))

    def forward(self, x: torch.Tensor, steps: int = 8) -> torch.Tensor:
        """
        x : [batch, n_neurons] initial state (after sensory projection)
        Returns final state after `steps` recurrent updates.
        """
        h = x
        w = self.adjacency
        if self.plastic_mask is not None:
            w = w + self.delta_w * self.plastic_mask

        for _ in range(steps):
            # simple Euler step of rate dynamics
            dh = -h + torch.tanh(h @ w.T)   # placeholder nonlinearity
            h = h + (1.0 / self.tau) * dh
        return h
