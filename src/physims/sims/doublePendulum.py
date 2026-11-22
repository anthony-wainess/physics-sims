import numpy as np
from scipy.integrate import solve_ivp

G = 9.81  # gravity (m/s^2)
L1, L2 = 1.0, 1.0  # rod lengths (m)
M1, M2 = 1.0, 1.0  # bob masses (kg)


def deriv(t, state):
    """Time derivative of state = [theta1, omega1, theta2, omega2]."""
    th1, w1, th2, w2 = state
    d = th2 - th1
    den1 = (M1 + M2) * L1 - M2 * L1 * np.cos(d) ** 2
    den2 = (L2 / L1) * den1
    dw1 = (
        M2 * L1 * w1**2 * np.sin(d) * np.cos(d)
        + M2 * G * np.sin(th2) * np.cos(d)
        + M2 * L2 * w2**2 * np.sin(d)
        - (M1 + M2) * G * np.sin(th1)
    ) / den1
    dw2 = (
        -M2 * L2 * w2**2 * np.sin(d) * np.cos(d)
        + (M1 + M2) * (G * np.sin(th1) * np.cos(d) - L1 * w1**2 * np.sin(d) - G * np.sin(th2))
    ) / den2
    return [w1, dw1, w2, dw2]


def energy(state):
    """Total mechanical energy (J). Accepts one state or an array of shape (4, N)."""
    th1, w1, th2, w2 = state
    kinetic = 0.5 * M1 * (L1 * w1) ** 2 + 0.5 * M2 * (
        (L1 * w1) ** 2 + (L2 * w2) ** 2 + 2 * L1 * L2 * w1 * w2 * np.cos(th1 - th2)
    )
    potential = -(M1 + M2) * G * L1 * np.cos(th1) - M2 * G * L2 * np.cos(th2)
    return kinetic + potential


def simulate(t_max=15.0, fps=30):
    """Integrate from a fixed starting point. Returns times and states (4, N)."""
    t = np.arange(0, t_max, 1 / fps)
    y0 = [np.radians(120), 0.0, np.radians(-10), 0.0]
    sol = solve_ivp(deriv, (0, t_max), y0, t_eval=t, rtol=1e-9, atol=1e-9)
    return sol.t, sol.y


if __name__ == "__main__":
    import matplotlib.pyplot as plt  # plotting lives here, not at the top: physics stays pure

    t, y = simulate()
    e = energy(y)

    fig, ax = plt.subplots()
    ax.plot(t, e - e[0])
    ax.set(xlabel="time (s)", ylabel="energy drift (J)", title="Double pendulum energy drift")
    plt.show()
