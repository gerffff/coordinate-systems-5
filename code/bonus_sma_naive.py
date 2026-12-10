"""Клас для бонусного завдання про наївну реалізацію SMA."""

from collections import deque
import numpy as np


class SMANaive:
    def __init__(self, W):
        if not isinstance(W, int) or isinstance(W, bool) or W < 1:
            raise ValueError("W має бути додатним цілим числом")
        self.values = deque(maxlen=W)

    def update(self, x):
        self.values.append(float(x))
        return float(np.mean(self.values))
