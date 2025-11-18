import matplotlib.pyplot as plt
import matplotlib.patches as patches


def draw():
    shapes = [
        {
            'type': 'circle',
            'center': (3, 6.5),
            'radius': 1.8,
            'color': '#FF6B6B',
            'edge_color': 'darkred',
            'name': 'RED_CIRCLE',
        },
        {
            'type': 'rectangle',
            'corner': (3.8, 5.5),
            'width': 2.5,
            'height': 2.5,
            'color': '#FFD93D',
            'edge_color': '#FFA500',
            'name': 'YELLOW_SQUARE',
        },
        {
            'type': 'polygon',
            'vertices': [(2.5, 3.5), (5.5, 3.5), (4, 6)],
            'color': '#6BCF7F',
            'edge_color': 'darkgreen',
            'name': 'GREEN_TRIANGLE',
        },
        {
            'type': 'rectangle',
            'corner': (5.5, 4.5),
            'width': 3,
            'height': 1.5,
            'color': '#4ECDC4',
            'edge_color': 'darkblue',
            'name': 'BLUE_RECTANGLE',
        },
        {
            'type': 'circle',
            'center': (7, 7.5),
            'radius': 0.8,
            'color': '#FF9F45',
            'edge_color': '#D35400',
            'name': 'ORANGE_CIRCLE',
        },
        {
            'type': 'polygon',
            'vertices': [(7, 2), (9, 2), (8, 3.5)],
            'color': '#A78BFA',
            'edge_color': 'purple',
            'name': 'VIOLET_TRIANGLE',
        },
        {
            'type': 'rectangle',
            'corner': (0.5, 3.5),
            'width': 1.2,
            'height': 1.2,
            'color': '#FFC0CB',
            'edge_color': '#FF69B4',
            'name': 'PINK_SQUARE',
        }
    ]

    fig, ax = plt.subplots(1, 1, figsize=(10, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.set_title('Algorithmic Execution of Version 3 Instructions',
                 fontsize=14, fontweight='bold')

    for i, shape in enumerate(shapes, 1):
        if shape['type'] == 'circle':
            patch = patches.Circle(
                xy=shape['center'],
                radius=shape['radius'],
                facecolor=shape['color'],
                edgecolor=shape['edge_color'],
                linewidth=2,
                alpha=0.8,
            )
        elif shape['type'] == 'rectangle':
            patch = patches.Rectangle(
                xy=shape['corner'],
                width=shape['width'],
                height=shape['height'],
                facecolor=shape['color'],
                edgecolor=shape['edge_color'],
                linewidth=2,
                alpha=0.8,
            )
        elif shape['type'] == 'polygon':
            patch = patches.Polygon(
                xy=shape['vertices'],
                closed=True,
                facecolor=shape['color'],
                edgecolor=shape['edge_color'],
                linewidth=2,
                alpha=0.8,
            )
        else:
            continue

        ax.add_patch(patch)
        print(f"{i}. {shape['name']} drawn")

    return fig, ax

if __name__ == "__main__":
    fig2, ax2 = draw()
    plt.savefig('figure.png', dpi=150, bbox_inches='tight')
    plt.show()
