"""Synthetic pedestrian behavior with social groups simulation according to the Extended Social Force model.

See Helbing and Molnár 1998 and Moussaïd et al. 2010
"""
try:
    from pysocialforce.utils import DefaultConfig
    from pysocialforce.scene import PedState, EnvState
    from pysocialforce import forces
except Exception:
    pass

class Simulator:
    """Simulate social force model.

    ...

    Attributes
    ----------
    state : np.ndarray [n, 6] or [n, 7]
       Each entry represents a pedestrian state, (x, y, v_x, v_y, d_x, d_y, [tau])
    obstacles : np.ndarray
        Environmental obstacles
    groups : List of Lists
        Group members are denoted by their indices in the state
    config : Dict
        Loaded from a toml config file
    max_speeds : np.ndarray
        Maximum speed of pedestrians
    forces : List
        Forces to factor in during navigation

    Methods
    ---------
    capped_velocity(desired_velcity)
        Scale down a desired velocity to its capped speed
    step()
        Make one step
    """

    def __init__(self, state, groups=None, obstacles=None, config_file=None):
        pass

    def make_forces(self, force_configs):
        pass

    def compute_forces(self):
        pass

    def get_states(self):
        pass

    def get_length(self):
        pass

    def get_obstacles(self):
        pass

    def step_once(self):
        pass

    def step(self, n=1):
        pass
