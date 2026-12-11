import numpy as np

# Physical constants
g = 9.81  # Acceleration due to gravity (m/s^2)
R = 2.0  # Radius of the oscillator (m)
mu = 0.1  # Coefficient of friction (dimensionless)
theta_0 = np.pi / 3  # Initial angle (radians) = 60 degrees
theta_dot_0 = 0.0  # Initial angular velocity (radians/s)


# Define the differential equation for the harmonic oscillator
def theta_double_dot(theta, theta_dot):
    return -mu * theta_dot - (g / R) * np.sin(theta)


# Solution to ODE
def theta(t):
    # Initial conditions
    theta = theta_0
    theta_dot = theta_dot_0
    delta_t = 0.01  # Time step (s)
    for time in np.arange(0, t, delta_t):
        theta_double_dot_value = theta_double_dot(
            theta, theta_dot
        )  # Calculate the second derivative of theta
        theta += theta_dot * delta_t
        theta_dot += theta_double_dot_value * delta_t
    return theta


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    # Time array
    t = np.linspace(0, 10, 1000)  # 10 seconds, 1000 points
    theta_values = [theta(time) for time in t]

    # Plotting the results
    plt.figure(figsize=(10, 5))
    plt.plot(t, theta_values)
    plt.title("Damped Harmonic Oscillator")
    plt.xlabel("Time (s)")
    plt.ylabel("Angle (radians)")
    plt.grid()
    plt.show()
