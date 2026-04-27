"""Field of view computation."""
try:
    import numpy as np
except Exception:
    pass

class FieldOfView(object):
    """Compute field of view prefactors.

    The field of view angle twophi is given in degrees.
    out_of_view_factor is C in the paper.
    """

    def __init__(self, phi=None, out_of_view_factor=None):
        pass

    def __call__(self, desired_direction, forces_direction):
        pass
