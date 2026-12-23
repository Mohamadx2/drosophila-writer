"""Extract multi-region subgraphs (e.g. AL-MB-CX-DN) from the full connectome."""

from typing import List, Optional
import numpy as np


def extract_subgraph(
    adjacency: np.ndarray,
    meta: dict,
    regions: Optional[List[str]] = None,
    max_neurons: int = 4096,
) -> Tuple[np.ndarray, dict]:
    """
    Select a contiguous multi-region subgraph suitable for language experiments.

    Common choices:
    - "al_mb_cx_dn": antennal lobe → mushroom body → central complex → descending
    - "mb_cx": mushroom body + central complex (smaller, faster)
    """
    raise NotImplementedError("Subgraph extraction scaffold.")
