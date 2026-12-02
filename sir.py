import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

N = 1000
I0 = 1
R0 = 0
S0 = N - I0 - R0
BETA = 0.9
GAMMA = 0.1
DAYS = 160
STEPS_PER_DAY = 10


def simulate(beta=BETA, gamma=GAMMA):
    dt = 1 / STEPS_PER_DAY
    steps = DAYS * STEPS_PER_DAY
    s, i, r = float(S0), float(I0), float(R0)
    out = [(s, i, r)]
    for _ in range(steps):
        new_inf = beta * s * i / N * dt
        new_rec = gamma * i * dt
        s -= new_inf
        i += new_inf - new_rec
        r += new_rec * dt
        out.append((s, i, r))
    t = np.linspace(0, DAYS, steps + 1)
    return t, np.array(out).T


def main():
    t, (s, i, r) = simulate()
    r_naught = BETA / GAMMA
    peak = np.argmax(i)
    peak_day, peak_infected = t[peak], i[peak]

    plt.figure(figsize=(8, 5))
    plt.plot(t, s, label="Susceptible")
    plt.plot(t, i, label="Infected")
    plt.plot(t, r, label="Recovered")
    plt.axvline(peak_day, color="gray", linestyle="--", linewidth=1)
    plt.annotate(
        f"Peak: day {peak_day:.0f}\n{peak_infected:.0f} infected",
        xy=(peak_day, peak_infected),
        xytext=(6, 0),
        textcoords="offset points",
        va="center",
        fontsize=9,
    )
    plt.xlabel("Days")
    plt.ylabel("People")
    plt.title(f"SIR epidemic model ($R_0$ = {r_naught:.1f})")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("sir.png", dpi=120)


if __name__ == "__main__":
    main()
