# Design Notes

## Hypothesis

A sparse recurrent network whose connectivity is taken from a real biological connectome can serve as a useful inductive bias for English language generation when equipped with trainable sensory and motor interfaces and optimized under a simple scalar reward.

## Controls

Every serious experiment should include:

- Degree-matched random rewirings of the same graph.
- A pure dense linear or small MLP baseline of comparable parameter count.
- Ablation of Dale polarity (signed vs unsigned edges).

## Limitations

- The fly brain did not evolve for language. Any generative capacity is scaffolded by the interfaces and the reward signal.
- Current dynamics are deliberately simplified (rate-based). Full spiking LIF simulations remain future work.
- Reward design is intentionally crude so that results remain interpretable.
