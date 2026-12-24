"""soft lamp light picture, lm_beam3.png (blender python)"""
import numpy as np
from lm_lib import png
y = np.linspace(-1, 1, 256)[:, None]; a = np.exp(-(y / .40) ** 2) * np.clip((1 - abs(y)) / .25, 0, 1) * np.ones((1, 64)); png(np.dstack([np.full((64, 256, 3), 255.), a.T * 255]), "lm_beam3"); print("beam")
