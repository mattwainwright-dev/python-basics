from palette import colors, show
from plots import plot_colors

print(colors["orange"])
print(colors["teal"])
print(len(colors))

for name in colors:
    print(name)

for name, color in colors.items():
    show(name, color)

def high_red(color_dict):
    """Return the names of colors whose red channel is above 200."""
    names = []
    for name, color in color_dict.items():
        if color[0] > 200:
            names.append(name)
    return names

def high_green(color_dict):
    """Return the names of colors whose green channel is at least 128."""
    names = []
    for name, color in color_dict.items():
        if color[1] >= 128:
            names.append(name)
    return names

def dark_colors(color_dict):
    """Return the names of colors whose total brightness is below 300."""
    names = []
    for name, color in color_dict.items():
        if sum(color) < 300:
            names.append(name)
    return names

def high_red_short(color_dict):
    """Return the names of colors whose red channel is above 200."""
    return [name for name, color in color_dict.items() if color[0] > 200]

def high_green_short(color_dict):
    """Return the names of colors whose green channel is at least 128."""
    return [name for name, color in color_dict.items() if color[1] >= 128]

print(high_red(colors))
print(high_green(colors))
print(dark_colors(colors))
print(high_red_short(colors) == high_red(colors))
print(high_green_short(colors) == high_green(colors))

plot_colors(colors, "colors3d.png")