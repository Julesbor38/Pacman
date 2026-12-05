"""Pixel drawing helpers, built only on Surface.set_at (MLX-style)."""

import pygame

Color = tuple[int, int, int]


def put_pixel(surface: pygame.Surface, x: int, y: int, color: Color) -> None:
    """Set one pixel, ignoring coordinates outside the surface.

    Args:
        surface: The surface to draw on.
        x: Column of the pixel.
        y: Row of the pixel.
        color: RGB colour of the pixel.
    """
    if 0 <= x < surface.get_width() and 0 <= y < surface.get_height():
        surface.set_at((x, y), color)


def draw_line(
    surface: pygame.Surface,
    x0: int,
    y0: int,
    x1: int,
    y1: int,
    color: Color,
) -> None:
    """Draw a one-pixel line between two points, both ends included.

    Uses Bresenham's algorithm, so only whole pixels are set, one by one.

    Args:
        surface: The surface to draw on.
        x0: x of the first point.
        y0: y of the first point.
        x1: x of the last point.
        y1: y of the last point.
        color: RGB colour of the line.
    """
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    step_x = 1 if x0 < x1 else -1
    step_y = 1 if y0 < y1 else -1
    error = dx + dy
    while True:
        put_pixel(surface, x0, y0, color)
        if x0 == x1 and y0 == y1:
            return
        double = 2 * error
        if double >= dy:
            error += dy
            x0 += step_x
        if double <= dx:
            error += dx
            y0 += step_y


def draw_circle(
    surface: pygame.Surface, cx: int, cy: int, radius: int, color: Color
) -> None:
    """Fill a circle, pixel by pixel.

    Args:
        surface: The surface to draw on.
        cx: x of the centre.
        cy: y of the centre.
        radius: Radius of the circle, in pixels.
        color: RGB colour of the circle.
    """
    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            if dx * dx + dy * dy <= radius * radius:
                put_pixel(surface, cx + dx, cy + dy, color)


def fill_rect(surface: pygame.Surface,
              x: int,
              y: int,
              width: int,
              height: int,
              color: Color) -> None:
    """Fill a rectangle, pixel by pixel.

    A width or height of 0 draws nothing.

    Args:
        surface: The surface to draw on.
        x: x of the top-left corner.
        y: y of the top-left corner.
        width: Width of the rectangle, in pixels.
        height: Height of the rectangle, in pixels.
        color: RGB colour of the rectangle.
    """
    for py in range(y, y + height):
        for px in range(x, x + width):
            put_pixel(surface, px, py, color)
