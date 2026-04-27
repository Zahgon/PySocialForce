"""Interaction potentials."""
try:
    import numpy as np
    from pysocialforce.utils import stateutils
except Exception:
    pass

class PedPedPotential(object):
    """Ped-ped interaction potential.

    v0 is in m^2 / s^2.
    sigma is in m.
    """

    def __init__(self, delta_t, v0=None, sigma=None):
        pass

    def b(self, r_ab, speeds, desired_directions):
        pass

    def value_r_ab(self, r_ab, speeds, desired_directions):
        pass

    @staticmethod
    def r_ab(state):
        pass

    def __call__(self, state):
        pass

    def grad_r_ab(self, state, delta=0.001):
        pass

class PedSpacePotential(object):
    """Pedestrian-obstacles interaction potential.

    obstacles is a list of numpy arrays containing points of boundaries.

    u0 is in m^2 / s^2.
    r is in m
    """

    def __init__(self, obstacles, u0=None, r=None):
        pass

    def value_r_aB(self, r_aB):
        pass

    def r_aB(self, state):
        pass

    def __call__(self, state):
        pass

    def grad_r_aB(self, state, delta=0.001):
        pass
