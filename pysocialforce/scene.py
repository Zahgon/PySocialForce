"""This module tracks the state odf scene and scen elements like pedestrians, groups and obstacles"""

try:
    from typing import List
    import numpy as np
    from pysocialforce.utils import stateutils
except Exception:
    List = list
    np = type("np", (), {"ndarray": object})()


class PedState:
    """Tracks the state of pedstrains and social groups"""

    def __init__(self, state, groups, config):
        pass

    def update(self, state, groups):
        pass

    @property
    def state(self):
        pass

    @state.setter
    def state(self, state):
        pass

    def get_states(self):
        pass

    def size(self) -> int:
        pass

    def pos(self) -> np.ndarray:
        pass

    def vel(self) -> np.ndarray:
        pass

    def goal(self) -> np.ndarray:
        pass

    def tau(self):
        pass

    def speeds(self):
        pass

    def step(self, force, groups=None):
        pass

    def desired_directions(self):
        pass

    @staticmethod
    def capped_velocity(desired_velocity, max_velocity):
        pass

    @property
    def groups(self) -> List[List]:
        pass

    @groups.setter
    def groups(self, groups: List[List]):
        pass

    def has_group(self):
        pass

    def which_group(self, index: int) -> int:
        pass


class EnvState:
    """State of the environment obstacles"""

    def __init__(self, obstacles, resolution=10):
        pass

    @property
    def obstacles(self) -> List[np.ndarray]:
        pass

    @obstacles.setter
    def obstacles(self, obstacles):
        pass
