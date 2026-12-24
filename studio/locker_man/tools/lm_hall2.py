"""big hall surfaces: python lm_hall2.py (blender python)"""
import numpy as np
from lm_lib import *
def quad(name, w, h, tile, mat):
    m = Mesh(); a, b = np.meshgrid(np.linspace(-w / 2, w / 2, 17), np.linspace(-h / 2, h / 2, 17)); P = np.c_[a.ravel(), 0 * a.ravel(), b.ravel()]; m.add(P, np.tile([0, 1., 0], (289, 1)), np.c_[P[:, 0], P[:, 2]] / tile, grid(17, 17)); m.save(name, mat)
quad("hall2_floor", 80, 96, 5, "floor"); quad("hall2_side", 96, 36, 9, "plaster"); quad("hall2_back", 80, 36, 9, "plaster"); print("ok")
