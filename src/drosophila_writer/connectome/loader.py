"""Load and cache public Drosophila connectome data (FlyWire / MaleCNS)."""

from pathlib import Path
from typing import Optional, Tuple
import numpy as np


def load_connectome(
    source: str = "flywire",
    data_dir: Optional[Path] = None,
    respect_dale: bool = True,
) -> Tuple[np.ndarray, dict]:
    """
    Load a sparse adjacency representation of the chosen connectome.

    Returns
    -------
    adjacency : np.ndarray
        Sparse or dense signed adjacency (shape [N, N]). Positive = excitatory,
        negative = inhibitory when respect_dale=True and neurotransmitter
        annotations are available.
    meta : dict
        Neuron ids, cell types, region labels, and source provenance.
    """
    # Placeholder: real implementation will download / parse public FlyWire
    # or MaleCNS releases and construct a signed sparse matrix.
    raise NotImplementedError(
        "Connectome loader is a scaffold. "
        "Implement download + parsing of public FlyWire / MaleCNS data here."
    )
