import os
import random
import contextlib
from typing import Generator

import numpy as np
import torch

_GLOBAL_SEED = 42

def set_seed(seed: int = 42) -> None:
    """Set seeds for deterministic behavior across random, numpy, and torch."""
    global _GLOBAL_SEED
    _GLOBAL_SEED = seed
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False

def get_seed() -> int:
    """Get the currently set global seed."""
    return _GLOBAL_SEED

@contextlib.contextmanager
def seed_context(seed: int) -> Generator[None, None, None]:
    """Context manager to temporarily override the global seed."""
    current_seed = get_seed()
    try:
        set_seed(seed)
        yield
    finally:
        set_seed(current_seed)
