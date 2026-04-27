"""Utility functions to process state."""

try:
    from typing import Tuple
    import numpy as np
    from numba import njit
except Exception:
    Tuple = tuple
    njit = lambda f=None, **kw: f if f is not None else (lambda f: f)
    np = type("np", (), {"ndarray": object})()


@njit
def vector_angles(vecs: np.ndarray) -> np.ndarray:
    pass


@njit
def left_normal(vecs: np.ndarray) -> np.ndarray:
    pass


@njit
def right_normal(vecs: np.ndarray) -> np.ndarray:
    pass


@njit
def normalize(vecs: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    pass


@njit
def desired_directions(state: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    pass


@njit
def vec_diff(vecs: np.ndarray) -> np.ndarray:
    pass


def each_diff(vecs: np.ndarray, keepdims=False) -> np.ndarray:
    pass


@njit
def speeds(state: np.ndarray) -> np.ndarray:
    pass


@njit
def center_of_mass(vecs: np.ndarray) -> np.ndarray:
    pass


@njit
def minmax(vecs: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    pass
