import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

N = 1000
I0 = 1
R0 = 0
S0 = N - I0 - R0
BETA = 0.3
GAMMA = 0.1
DAYS = 160
STEPS_PER_DAY = 10


def simulate():
    dt = 1 / STEPS_PER_DAY
    steps = DAYS * STEPS_PER_DAY
    s, i, r = float(S0), float(I0), float(R0)
    out = [(s, i, r)]
    for _ in range(steps):
        new_inf = BETA * s * i / N * dt
        new_rec = GAMMA * i * dt
        s -= new_inf
        i += new_inf - new_rec
        r += new_rec
        out.append((s, i, r))
    t = np.linspace(0, DAYS, steps + 1)
    return t, np.array(out).T


def main():
    t, (s, i, r) = simulate()
    plt.figure(figsize=(8, 5))
    plt.plot(t, s, label="Susceptible")
    plt.plot(t, i, label="Infected")
    plt.plot(t, r, label="Recovered")
    plt.xlabel("Days")
    plt.ylabel("People")
    plt.title("SIR epidemic model")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("sir.png", dpi=120)


if __name__ == "__main__":
    main()
