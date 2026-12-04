"""Decorations shared by the screens: centered text, titles, frame."""

import pygame

from .canvas import Color, draw_circle, draw_line
from .font import draw_text, text_width

FRAME_COLOR: Color = (40, 60, 255)
FRAME_INNER_COLOR: Color = (20, 20, 110)
SHADOW_COLOR: Color = (20, 20, 110)
DOT_COLOR: Color = (255, 200, 150)


def draw_centered(surface: pygame.Surface, y: int, text: str,
                  color: Color, scale: int) -> None:
    """Draw a line of text centered horizontally.

    Args:
        surface: The surface to draw on.
        y: Top of the text, in pixels.
        text: The text to draw.
        color: Color of the text.
        scale: Size of one font dot, in pixels.
    """
    x = (surface.get_width() - text_width(text, scale)) // 2
    draw_text(surface, x, y, text, color, scale)


def draw_title(surface: pygame.Surface, y: int, text: str,
               color: Color, scale: int) -> None:
    """Draw a centered title with a dark shadow below and to the right.

    The shadow is the same text in SHADOW_COLOR, shifted by half a font
    dot, drawn first so the title covers it.

    Args:
        surface: The surface to draw on.
        y: Top of the title, in pixels.
        text: The title to draw.
        color: Color of the title.
        scale: Size of one font dot, in pixels.
    """
    x = (surface.get_width() - text_width(text, scale)) // 2
    offset = max(1, scale // 2)
    draw_text(surface, x + offset, y + offset, text, SHADOW_COLOR, scale)
    draw_text(surface, x, y, text, color, scale)


def _draw_rect(surface: pygame.Surface, offset: int, color: Color) -> None:
    """Draw a one-pixel rectangle at the same distance from each edge.

    Args:
        surface: The surface to draw on.
        offset: Distance from the edges of the surface, in pixels.
        color: Color of the lines.
    """
    right = surface.get_width() - 1 - offset
    bottom = surface.get_height() - 1 - offset
    draw_line(surface, offset, offset, right, offset, color)
    draw_line(surface, offset, bottom, right, bottom, color)
    draw_line(surface, offset, offset, offset, bottom, color)
    draw_line(surface, right, offset, right, bottom, color)


def draw_frame(surface: pygame.Surface, margin: int = 10,
               thickness: int = 4, gap: int = 4) -> None:
    """Draw a thick frame around the surface, with a thin inner line.

    Args:
        surface: The surface to draw on.
        margin: Space between the window edge and the frame, in pixels.
        thickness: Width of the main frame, in pixels.
        gap: Space between the main frame and the inner line, in pixels.
    """
    for i in range(thickness):
        _draw_rect(surface, margin + i, FRAME_COLOR)
    _draw_rect(surface, margin + thickness + gap, FRAME_INNER_COLOR)


def draw_dots(surface: pygame.Surface, y: int, x_start: int, x_end: int,
              step: int = 22, radius: int = 3) -> None:
    """Draw a horizontal row of small dots, used as a separator.

    Args:
        surface: The surface to draw on.
        y: Vertical position of the dot centers, in pixels.
        x_start: Center of the first dot, in pixels.
        x_end: Last possible dot center, in pixels.
        step: Distance between two dot centers, in pixels.
        radius: Radius of each dot, in pixels.
    """
    for x in range(x_start, x_end + 1, step):
        draw_circle(surface, x, y, radius, DOT_COLOR)


def scale_image(image: pygame.Surface, factor: int) -> pygame.Surface:
    """Return a copy of an image made factor times bigger, pixel by pixel.

    Each pixel becomes a factor x factor square (nearest neighbour), so
    pixel art stays sharp. Transparency is kept. This replaces
    pygame.transform, which has no MLX equivalent. It is slow, so call it
    once when loading, not every frame.

    Args:
        image: The image to enlarge.
        factor: How many times bigger the result is, in each direction.

    Returns:
        A new surface of size (width * factor, height * factor).
    """
    width, height = image.get_size()
    result = pygame.Surface((width * factor, height * factor),
                            pygame.SRCALPHA)
    for y in range(height):
        for x in range(width):
            color = image.get_at((x, y))
            for dy in range(factor):
                for dx in range(factor):
                    result.set_at((x * factor + dx, y * factor + dy), color)
    return result


def resize_image(image: pygame.Surface, size: int) -> pygame.Surface:
    """Return a copy of an image resized to size x size, pixel by pixel.

    Each pixel of the result takes the colour of the matching pixel of
    the image (nearest neighbour), so it can enlarge or shrink, and pixel
    art stays sharp. Transparency is kept. Unlike scale_image, the size
    does not have to be a multiple of the image size: it is used to fit
    sprites in maze cells of any size. Like scale_image, it replaces
    pygame.transform and is slow: call it once when loading.

    Args:
        image: The image to resize.
        size: Width and height of the result, in pixels (at least 1).

    Returns:
        A new transparent surface of size (size, size).
    """
    width, height = image.get_size()
    result = pygame.Surface((size, size), pygame.SRCALPHA)
    for y in range(size):
        for x in range(size):
            color = image.get_at((x * width // size, y * height // size))
            result.set_at((x, y), color)
    return result
