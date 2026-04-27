"""Config"""
try:
    from pathlib import Path
    from typing import Dict
    import toml
except Exception:
    Dict = dict

class Config:
    """Config loading and updating
    Attribute
    -------------
    config: dict

    Methods
    -------------
    from_dict: update from a dict
    load_config: update from file
    sub_config: return a sub dict wrapped in Config()
    """

    def __init__(self, config=None) -> None:
        pass

    def from_dict(self, config: Dict) -> None:
        pass

    def load_config(self, filename: str) -> None:
        pass

    def sub_config(self, field_name: str) -> 'Config':
        pass

    def __call__(self, entry: str, default=None):
        pass

class DefaultConfig(Config):
    """Default configs"""
    CONFIG = '\n    title = "Social Force Default Config File"\n\n    [scene]\n    enable_group = true\n    agent_radius = 0.35\n    step_width = 1.0\n    max_speed_multiplier = 1.3\n    tau = 0.5\n    resolution = 10\n\n    [goal_attractive_force]\n    factor = 1\n\n    [ped_repulsive_force]\n    factor = 1.5\n    v0 = 2.1\n    sigma = 0.3\n    # fov params\n    fov_phi = 100.0\n    fov_factor = 0.5 # out of view factor\n\n    [space_repulsive_force]\n    factor = 1\n    u0 = 10\n    r = 0.2\n\n    [group_coherence_force]\n    factor = 3.0\n\n    [group_repulsive_force]\n    factor = 1.0\n    threshold = 0.55\n\n    [group_gaze_force]\n    factor = 4.0\n    # fov params\n    fov_phi = 90.0\n\n    [desired_force]\n    factor = 1.0\n    relaxation_time = 0.5\n    goal_threshold = 0.2\n\n    [social_force]\n    factor = 5.1\n    lambda_importance = 2.0\n    gamma = 0.35\n    n = 2\n    n_prime = 3\n\n    [obstacle_force]\n    factor = 10.0\n    sigma = 0.2\n    threshold = 3.0\n\n    [along_wall_force]\n    '

    def __init__(self):
        pass
