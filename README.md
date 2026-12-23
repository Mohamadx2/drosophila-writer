# Drosophila Writer

**A connectome-grounded English generative system** that uses the adult fruit-fly (*Drosophila melanogaster*) brain wiring diagram as a sparse recurrent substrate for language generation and idea production. The biological topology supplies inductive bias; trainable sensory and motor interfaces, guided by a simple reward strategy, enable the system to process English text and produce coherent continuations or original short writings.

This is an experimental research prototype exploring whether a real biological connectome can support generative language behavior beyond the fly’s native repertoire.

## Scientific Motivation

The complete adult fruit-fly brain connectome (FlyWire, ~140 000 neurons, >50 million synapses) and the male central-nervous-system reconstruction provide the first fully mapped, publicly available complex nervous systems that can be simulated at scale. Recent work has shown that these graphs can serve as fixed or sparsely plastic reservoirs for cognitive tasks, including grounded relational language. This repository tests a minimal, reproducible pipeline:

- Map English embeddings into designated input populations of the biological graph.
- Run sparse recurrent dynamics (rate-based or simplified LIF).
- Read out from designated output populations to produce next-token distributions or continuous latents.
- Optimize the interfaces (and optionally a limited set of plastic synapses) with a deliberately simple scalar reward combining fluency, coherence, and length/repetition penalties.

The goal is not to claim that the fly “understands” language, but to measure whether the measured topology contributes measurable inductive bias relative to degree-matched random rewirings and pure dense baselines.

## Repository Structure

```
drosophila-writer/
├── LICENSE
├── README.md
├── pyproject.toml
├── requirements.txt
├── configs/
│   ├── default.yaml
│   └── small_subgraph.yaml
├── data/
│   ├── connectome/          # place / cache FlyWire or MaleCNS data
│   └── english/             # training text, prompts
├── src/
│   └── drosophila_writer/
│       ├── connectome/        # loader, subgraph extraction, dynamics
│       ├── interfaces/        # sensory projection, motor readout
│       ├── rewards/           # simple fluency + coherence rewards
│       ├── training/          # supervised warm-start + REINFORCE
│       └── model.py
├── scripts/
│   ├── prepare_connectome.py
│   ├── train.py
│   └── generate.py
├── notebooks/
├── tests/
└── docs/
```

## Simple Reward Strategy

The current reward is intentionally minimal and transparent:

- **Fluency**: negative log-perplexity under a small frozen English language model (or n-gram baseline).
- **Coherence**: embedding cosine similarity between prompt and generated continuation, or keyword/topic match.
- **Length & repetition penalties** to discourage collapse.

These terms are combined with configurable weights. Training uses a straightforward REINFORCE-style policy gradient on the trainable interface parameters (and, optionally, a small subset of plastic synapses inside mushroom-body-like regions). A supervised next-token warm-start phase is provided so the system does not start from pure noise.

This design prioritizes interpretability and easy ablation over maximum performance. More elaborate preference models can be added later without changing the overall architecture.

## Quick Start (planned)

```bash
# clone
git clone https://github.com/Mohamadx2/drosophila-writer.git
cd drosophila-writer

# install
pip install -e .

# prepare a small subgraph (requires downloading public connectome data)
python scripts/prepare_connectome.py --config configs/small_subgraph.yaml

# train with simple rewards
python scripts/train.py --config configs/default.yaml

# generate
python scripts/generate.py --prompt "The idea of a fly that writes is"
```

Detailed data provenance, download instructions for the public FlyWire / MaleCNS resources, and exact hyper-parameters will be filled in as the implementation matures.

## Design Principles

- Biological topology is treated as a first-class inductive bias, not merely as inspiration.
- Interfaces and the reward function remain simple and fully inspectable.
- Every experiment is expected to include degree-matched rewired controls.
- The project stays within the resource envelope of a single GPU or strong CPU for the smaller subgraphs, enabling independent research.

## Status

This is an early scaffold. Core modules (connectome loader, sparse dynamics, sensory/motor interfaces, simple reward functions, and the REINFORCE training loop) are being implemented. Contributions, issue reports, and experimental results are welcome.

## License

MIT License — see [LICENSE](LICENSE).

## Acknowledgments

This work builds on the public FlyWire and MaleCNS connectome releases and on recent experimental literature that couples biological wiring diagrams to language and cognitive tasks. The scientific question remains open and empirical: how much of generative language performance can be attributed to measured biological topology versus learned interface weights?
