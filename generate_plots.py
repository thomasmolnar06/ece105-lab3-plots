"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""

import numpy as np


def generate_data(seed):
    """Generate synthetic temperature sensor data.

    Parameters
    ----------
    seed : int
        Seed value for NumPy random generator to ensure reproducible data.

    Returns
    -------
    sensor_a : numpy.ndarray
        Temperature readings from Sensor A, shape (200,), mean 25 °C, std 3 °C.
    sensor_b : numpy.ndarray
        Temperature readings from Sensor B, shape (200,), mean 27 °C, std 4.5 °C.
    timestamps : numpy.ndarray
        Time values from 0 to 10 seconds, shape (200,).
    """
    rng = np.random.default_rng(seed)
    timestamps = np.linspace(0, 10, 200)
    sensor_a = rng.normal(loc=25.0, scale=3.0, size=200)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=200)
    return sensor_a, sensor_b, timestamps

# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.

# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.

def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """Draw the sensor scatter plot on an existing Axes object.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Sensor A temperature readings, shape (200,).
    sensor_b : numpy.ndarray
        Sensor B temperature readings, shape (200,).
    timestamps : numpy.ndarray
        Time values from 0 to 10 seconds, shape (200,).
    ax : matplotlib.axes.Axes
        Matplotlib Axes object to draw the scatter plot on.

    Returns
    -------
    None
        The function modifies the provided Axes object in place.
    """
    ax.scatter(timestamps, sensor_a, color='blue', label='Sensor A', alpha=0.7)
    ax.scatter(timestamps, sensor_b, color='orange', label='Sensor B', alpha=0.7)
    ax.set_title('Sensor Readings Over Time')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Temperature (°C)')
    ax.legend()
    ax.grid(True)
    return None