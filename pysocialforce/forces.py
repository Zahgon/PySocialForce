"""Calculate forces for individuals and groups"""

try:
    import re
    from abc import ABC, abstractmethod
    import numpy as np
    from pysocialforce.potentials import PedPedPotential, PedSpacePotential
    from pysocialforce.fieldofview import FieldOfView
    from pysocialforce.utils import Config, stateutils, logger
except Exception:
    ABC = type("ABC", (object,), {})
    abstractmethod = lambda f: f
    np = type("np", (), {"ndarray": object})()


def camel_to_snake(camel_case_string):
    pass


class Force(ABC):
    """Force base class"""

    def __init__(self):
        pass

    def init(self, scene, config):
        pass

    @abstractmethod
    def _get_force(self) -> np.ndarray:
        pass

    def get_force(self, debug=False):
        pass


class GoalAttractiveForce(Force):
    """accelerate to desired velocity"""

    def _get_force(self):
        pass


class PedRepulsiveForce(Force):
    """Ped to ped repulsive force"""

    def _get_force(self):
        pass


class SpaceRepulsiveForce(Force):
    """obstacles to ped repulsive force"""

    def _get_force(self):
        pass


class GroupCoherenceForce(Force):
    """Group coherence force, paper version"""

    def _get_force(self):
        pass


class GroupCoherenceForceAlt(Force):
    """Alternative group coherence force as specified in pedsim_ros"""

    def _get_force(self):
        pass


class GroupRepulsiveForce(Force):
    """Group repulsive force"""

    def _get_force(self):
        pass


class GroupGazeForce(Force):
    """Group gaze force"""

    def _get_force(self):
        pass


class GroupGazeForceAlt(Force):
    """Group gaze force"""

    def _get_force(self):
        pass


class DesiredForce(Force):
    """Calculates the force between this agent and the next assigned waypoint.
    If the waypoint has been reached, the next waypoint in the list will be
    selected.
    :return: the calculated force
    """

    def _get_force(self):
        pass


class SocialForce(Force):
    """Calculates the social force between this agent and all the other agents
    belonging to the same scene.
    It iterates over all agents inside the scene, has therefore the complexity
    O(N^2). A better
    agent storing structure in Tscene would fix this. But for small (less than
    10000 agents) scenarios, this is just
    fine.
    :return:  nx2 ndarray the calculated force
    """

    def _get_force(self):
        pass


class ObstacleForce(Force):
    """Calculates the force between this agent and the nearest obstacle in this
    scene.
    :return:  the calculated force
    """

    def _get_force(self):
        pass
