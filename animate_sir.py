import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

import sir


def animation_frames():
    # One frame per hundredth, without repeating either turning point.
    return list(range(101)) + list(range(99, 0, -1))


def frame_duration(beta_percent):
    distance = min(beta_percent, 100 - beta_percent)
    slowdown = max(0, 1 - distance / 15)
    return round((40 + 100 * slowdown**2) / 10) * 10


def create_figure():
    fig, ax = plt.subplots(figsize=(8, 5))
    lines = [
        ax.plot([], [], label=label)[0]
        for label in ("Susceptible", "Infected", "Recovered")
    ]
    peak_line = ax.axvline(0, color="gray", linestyle="--", linewidth=1)
    peak_label = ax.annotate(
        "",
        xy=(0, 0),
        xytext=(6, 8),
        textcoords="offset points",
        va="bottom",
        fontsize=9,
    )
    ax.set(xlim=(0, sir.DAYS), ylim=(0, sir.N), xlabel="Days", ylabel="People")
    ax.set_title("SIR epidemic model ($\\beta$ = 1.00, $R_0$ = 10.0)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()

    def update(beta):
        t, populations = sir.simulate(beta=beta)
        for line, population in zip(lines, populations):
            line.set_data(t, population)
        peak = np.argmax(populations[1])
        peak_day, peak_infected = t[peak], populations[1, peak]
        peak_line.set_xdata([peak_day, peak_day])
        peak_label.xy = (peak_day, peak_infected)
        peak_label.set_text(f"Peak: day {peak_day:.0f}")
        on_right = peak_day > sir.DAYS / 2
        peak_label.set_position((-6 if on_right else 6, 8))
        peak_label.set_ha("right" if on_right else "left")
        ax.set_title(f"SIR epidemic model ($\\beta$ = {beta:.2f}, $R_0$ = {beta / sir.GAMMA:.1f})")

    return fig, update


def main():
    fig, update = create_figure()
    images = []
    frames = animation_frames()
    for beta_percent in frames:
        update(beta_percent / 100)
        fig.canvas.draw()
        image = Image.frombuffer(
            "RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()
        )
        images.append(image.convert("RGB").quantize(colors=128))
    plt.close(fig)
    images[0].save(
        "sir.gif",
        save_all=True,
        append_images=images[1:],
        duration=[frame_duration(frame) for frame in frames],
        loop=0,
        disposal=2,
    )


if __name__ == "__main__":
    main()
