"""Functions for drawing lines connecting 2 points"""

import math
import typing as t

import numpy as np
from numpy.typing import NDArray

# TODO: I think most of the inputs on these modules are actually just point-tuples, not a proper array
#   Investigate their usages and check in more detail
type theta_flag = t.Optional[t.Literal["Full"]]


def centre_circle(p: NDArray, q: NDArray, thetas: theta_flag = None) -> tuple:
    """draw connecting circles between two lines with the centre being the average of the two points"""

    x1 = p[0]
    y1 = p[1]
    x2 = q[0]
    y2 = q[1]
    a = (x1 + x2) / 2
    b = (y1 + y2) / 2
    r = np.sqrt((a - x1) ** 2 + (b - y1) ** 2)

    # TODO: Replace thetas with an boolean flag, pending finding it's references
    if thetas == "Full":
        theta = np.linspace(0, 2 * np.pi, 150)
    else:
        theta0 = math.atan2(y1 - b, x1 - a)
        theta1 = math.atan2(y2 - b, x2 - a)
        if y2 < y1:
            theta0, theta1 = theta1 + np.pi, theta0 + np.pi
        theta = np.linspace(theta0, theta1, 150)
    x2 = r * np.cos(theta) + a
    y2 = r * np.sin(theta) + b
    return x2, y2


def non_centre_circle(p: NDArray, q: NDArray, b, thetas: theta_flag = None):
    """
    Draw a connecting circle between two points with a centre defined by `b` away from the average.
    Always chooses the small arc.
    """
    x1 = p[0]
    y1 = p[1]
    x2 = q[0]
    y2 = q[1]
    b2 = -b

    delta = x1**2 - x2**2 + y1**2 - y2**2
    a = (delta - 2 * (y1 - y2) * b) / (2 * (x1 - x2))
    a2 = (delta - 2 * (y1 - y2) * b2) / (2 * (x1 - x2))
    r = np.sqrt((x1 - a) ** 2 + (y1 - b) ** 2)
    r2 = np.sqrt((x1 - a2) ** 2 + (y1 - b2) ** 2)
    if r2 <= r:
        a = a2
        b = b2
        r = r2

    if thetas == "Full":
        theta = np.linspace(0, 2 * np.pi, 150)

    else:
        theta0 = math.atan2(y1 - b, x1 - a)
        theta1 = math.atan2(y2 - b, x2 - a)
        theta02 = theta0
        theta12 = theta1
        while theta1 < theta0:
            theta0 -= 2 * np.pi
        while theta02 < theta12:
            theta12 -= 2 * np.pi
        arc1 = r * (theta1 - theta0)
        arc2 = r * (theta02 - theta12)
        if arc1 < arc2 or np.sqrt(b**2) < 1:
            theta = np.linspace(theta1, theta0, 150)
        else:
            theta = np.linspace(theta02, theta12, 150)

    x = r * np.cos(theta) + a
    y = r * np.sin(theta) + b
    return x, y


def straight(p: NDArray, q: NDArray) -> tuple:
    """A straight line between two points"""
    x = [p[0], q[0]]
    y = [p[1], q[1]]
    return x, y
