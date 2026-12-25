"""Draws the mat. What all duels share is in arena.py."""
import pygame

from arena import Arena, two_figures
from panel import WHITE, YELLOW


class Mat(Arena):
    CASE, TRIM = (30, 84, 72), (240, 225, 180)
    wide, high = 90, 82


def draw_icon(big: pygame.Surface) -> None:
    two_figures(big, (30, 84, 72))
    pygame.draw.line(big, YELLOW, (180, 330), (844, 330), 60)   # a belt
    pygame.draw.line(big, WHITE, (512, 330), (440, 440), 40)
    pygame.draw.line(big, WHITE, (512, 330), (584, 440), 40)
