"""Numerical helpers independent of cameras and face models."""
import numpy as np


def cos(a, b):
    """
    Cosine similarity between two vectors.
    With L2-normalized vectors, this becomes a dot product in [-1, 1].
    Returns 0 if either vector has zero norm.
    """
    a = np.asarray(a).reshape(-1)
    b = np.asarray(b).reshape(-1)
    na = np.linalg.norm(a); nb = np.linalg.norm(b)
    if na == 0 or nb == 0:
        return 0.0
    return float(np.dot(a, b) / (na * nb))


def euclid(p1, p2):
    """Euclidean distance between 2D points"""
    return np.linalg.norm(np.array(p1) - np.array(p2))

def eye_aspect_ratio(pts):
    """EAR function
    it is high when the eye is open and low when it is closed
    """
    p1, p2, p3, p4, p5, p6 = pts
    v1 = euclid(p2, p6)
    v2 = euclid(p3, p5)
    h  = euclid(p1, p4)
    return 0.0 if h == 0 else (v1 + v2) / (2.0 * h)
