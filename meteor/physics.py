"""碰撞与算分——不 import pygame，可以直接做单测。"""

from __future__ import annotations


def distance(ax: float, ay: float, bx: float, by: float) -> float:
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


def circles_hit(ax: float, ay: float, ar: float, bx: float, by: float, br: float) -> bool:
    """两个圆是否相交（圆的碰撞就是比半径和）。"""
    return distance(ax, ay, bx, by) < ar + br


def star_value(radius: float, base: int = 5) -> int:
    """星星越大越值钱：基础分 + 半径取整。"""
    return base + int(radius)


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))
