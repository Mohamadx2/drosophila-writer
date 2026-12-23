"""Project English embeddings into designated input neurons of the connectome."""

import torch
import torch.nn as nn


class SensoryProjection(nn.Module):
    def __init__(self, embed_dim: int, n_input_neurons: int):
        super().__init__()
        self.proj = nn.Linear(embed_dim, n_input_neurons)

    def forward(self, embeddings: torch.Tensor) -> torch.Tensor:
        """
        embeddings : [batch, embed_dim]
        returns    : [batch, n_neurons] with activity only on input population
        """
        return self.proj(embeddings)
