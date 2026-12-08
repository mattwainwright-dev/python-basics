from rich.console import Console

console = Console(highlight=False)

colors = {
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "orange": (255, 165, 0),
    "purple": (128, 0, 128),
    "teal": (0, 128, 128),
    "coral": (255, 127, 80),
    "cyan": (0, 255, 255),
}


# Monochromatic palette using one blue hue.
colors2 = {
    "dark blue": (0, 0, 128),
    "medium blue": (0, 0, 192),
    "blue": (0, 0, 255),
    "light blue": (128, 128, 255),
    "pale blue": (192, 192, 255),
}


# Tertiary colors between adjacent primary and secondary hues on the RGB wheel.
colors3 = {
    "red-orange": (255, 128, 0),
    "yellow-green": (128, 255, 0),
    "green-cyan": (0, 255, 128),
    "blue-cyan": (0, 128, 255),
    "blue-magenta": (128, 0, 255),
    "red-magenta": (255, 0, 128),
}


def show(name, color):
    """Print a color's name and channels in its color."""
    r, g, b = color
    style = f"rgb({r},{g},{b})"
    console.print(f"{name} {color}", style=style)
