import matplotlib.pyplot as plt

def visualize_dual_rail(value: int, show: bool = True):
    """
    Visualize the dual-rail representation of a bit.

    Args:
        value (int): The input bit (0 or 1).
        show (bool): Whether to display the plot (default True).
                     If False, returns the figure for testing.
    """
    if value not in (0, 1):
        raise ValueError("Input must be 0 or 1")

    complement = 1 - value

    fig, ax = plt.subplots()
    ax.set_title("Virtualized Dual-Rail Bit (VDRB)")

    # Input line
    ax.plot([0, 1], [0, 0], "k-", linewidth=2)
    ax.text(-0.6, 0.2, f"Input: {value}", fontsize=12, va="center")

    # Split point
    ax.plot(1, 0, "k>", markersize=10)

    # Rail 1 (b)
    ax.arrow(1, 0, 2, 1, head_width=0.1, head_length=0.2, fc="blue", ec="blue")
    ax.text(3.2, 1, f"Rail 1 = {value}", fontsize=12, color="blue", va="center")

    # Rail 2 (¬b)
    ax.arrow(1, 0, 2, -1, head_width=0.1, head_length=0.2, fc="red", ec="red")
    ax.text(3.2, -1, f"Rail 2 = {complement}", fontsize=12, color="red", va="center")

    # Output labels (moved further out to prevent overlap)
    ax.text(4.2, 1, "Output rail b", fontsize=12, color="blue", va="center")
    ax.text(4.2, -1, "Output rail ¬b", fontsize=12, color="red", va="center")

    # Formatting
    ax.axis("off")
    ax.set_xlim(-0.5, 5)
    ax.set_ylim(-2, 2)

    if show:
        plt.show()
    else:
        plt.close(fig)  # Prevent popup during tests
        return fig
