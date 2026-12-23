"""End-to-end model: English → sensory projection → connectome dynamics → motor readout."""

import torch
import torch.nn as nn
from .interfaces.sensory import SensoryProjection
from .interfaces.motor import MotorReadout
from .connectome.dynamics import ConnectomeDynamics


class DrosophilaWriter(nn.Module):
    def __init__(
        self,
        sensory: SensoryProjection,
        dynamics: ConnectomeDynamics,
        motor: MotorReadout,
        n_steps: int = 8,
    ):
        super().__init__()
        self.sensory = sensory
        self.dynamics = dynamics
        self.motor = motor
        self.n_steps = n_steps

    def forward(self, embeddings: torch.Tensor) -> torch.Tensor:
        """
        embeddings : [batch, embed_dim]
        returns logits : [batch, vocab_size]
        """
        h0 = self.sensory(embeddings)
        hT = self.dynamics(h0, steps=self.n_steps)
        logits = self.motor(hT)
        return logits
