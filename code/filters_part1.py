"""Потокові фільтри SMA, EMA та Median для лабораторної роботи №5."""

from collections import deque
import numpy as np


class SMA:
    """Просте ковзне середнє з кільцевим буфером та O(1) update()."""

    def __init__(self, W):
        if not isinstance(W, int) or isinstance(W, bool) or W < 1:
            raise ValueError("W має бути додатним цілим числом")
        self.W = W
        self.buffer = np.empty(W, dtype=float)
        self.count = 0
        self.index = 0
        self.total = 0.0

    def update(self, x):
        x = float(x)

        if self.count < self.W:
            self.buffer[self.index] = x
            self.total += x
            self.count += 1
            self.index = (self.index + 1) % self.W
            return float(self.total / self.count)

        self.total -= self.buffer[self.index]
        self.buffer[self.index] = x
        self.total += x
        self.index = (self.index + 1) % self.W
        return float(self.total / self.W)


class EMA:
    """Експоненційне ковзне середнє."""

    def __init__(self, alpha):
        if not 0.0 < float(alpha) <= 1.0:
            raise ValueError("alpha має належати інтервалу (0, 1]")
        self.alpha = float(alpha)
        self.value = None

    def update(self, x):
        x = float(x)
        if self.value is None:
            self.value = x
        else:
            self.value = self.alpha * x + (1.0 - self.alpha) * self.value
        return self.value


class Median:
    """Медіанний фільтр на останніх W вимірюваннях."""

    def __init__(self, W):
        if not isinstance(W, int) or isinstance(W, bool) or W < 1:
            raise ValueError("W має бути додатним цілим числом")
        self.W = W
        self.values = deque(maxlen=W)

    def update(self, x):
        self.values.append(float(x))
        return float(np.median(self.values))
