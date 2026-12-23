"""Simple scalar rewards: fluency, coherence, length and repetition penalties."""

from typing import List, Optional
import torch


class SimpleReward:
    """
    Minimal, transparent reward for early experiments.

    Components
    ----------
    fluency      : negative log-perplexity under a frozen LM (or n-gram)
    coherence    : embedding cosine between prompt and generation
    length_pen   : soft penalty for too short / too long outputs
    repetition   : penalty for repeated n-grams
    """

    def __init__(
        self,
        fluency_weight: float = 1.0,
        coherence_weight: float = 0.5,
        length_penalty: float = 0.1,
        repetition_penalty: float = 0.2,
    ):
        self.fluency_weight = fluency_weight
        self.coherence_weight = coherence_weight
        self.length_penalty = length_penalty
        self.repetition_penalty = repetition_penalty

    def __call__(
        self,
        prompts: List[str],
        generations: List[str],
        fluency_scores: Optional[torch.Tensor] = None,
        coherence_scores: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """
        Returns a scalar reward tensor of shape [batch].
        Higher is better.
        """
        # Placeholder implementation — real scores come from external models.
        batch = len(generations)
        reward = torch.zeros(batch)

        if fluency_scores is not None:
            reward = reward + self.fluency_weight * fluency_scores
        if coherence_scores is not None:
            reward = reward + self.coherence_weight * coherence_scores

        # simple length heuristic
        lengths = torch.tensor([len(g.split()) for g in generations], dtype=torch.float)
        ideal = 20.0
        reward = reward - self.length_penalty * (lengths - ideal).abs() / ideal

        return reward
