"""Utility functions for plots and animations."""

try:
    from contextlib import contextmanager
    import numpy as np
except Exception:
    contextmanager = lambda f: f
try:
    import matplotlib.pyplot as plt
    import matplotlib.animation as mpl_animation
    from matplotlib.patches import Circle, Polygon
    from matplotlib.collections import PatchCollection
except ImportError:
    plt = None
    mpl_animation = None
from .logging import logger
from .stateutils import minmax


@contextmanager
def canvas(image_file=None, **kwargs):
    pass


@contextmanager
def animation(length: int, movie_file=None, writer=None, **kwargs):
    pass


class SceneVisualizer:
    """Context for social nav vidualization"""

    def __init__(
        self,
        scene,
        output=None,
        writer="imagemagick",
        cmap="viridis",
        agent_colors=None,
        **kwargs,
    ):
        pass

    def plot(self):
        pass

    def animate(self):
        pass

    def __enter__(self):
        pass

    def __exit__(self, exception_type, exception_value, traceback):
        pass

    def plot_human(self, step=-1):
        pass

    def plot_groups(self, step=-1):
        pass

    def plot_obstacles(self):
        pass

    def animation_init(self):
        pass

    def animation_update(self, i):
        pass
