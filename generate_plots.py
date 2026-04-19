"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""

import numpy as np
import matplotlib.pyplot as plt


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

# Create plot_histogram(sensor_a, sensor_b, ax) that draws the overlaid
# histogram from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.

def plot_histogram(sensor_a, sensor_b, ax):
    """Draw an overlaid histogram of two sensor temperature distributions.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Sensor A temperature readings, shape (200,).
    sensor_b : numpy.ndarray
        Sensor B temperature readings, shape (200,).
    ax : matplotlib.axes.Axes
        Matplotlib Axes object to draw the histogram on.

    Returns
    -------
    None
        The function modifies the provided Axes object in place.
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, label='Sensor A', color='blue', edgecolor='black')
    ax.hist(sensor_b, bins=30, alpha=0.5, label='Sensor B', color='orange', edgecolor='black')

    mean_a = np.mean(sensor_a)
    mean_b = np.mean(sensor_b)
    ax.axvline(mean_a, color='blue', linestyle='--', linewidth=2,
               label=f'Sensor A mean ({mean_a:.2f} °C)')
    ax.axvline(mean_b, color='orange', linestyle='--', linewidth=2,
               label=f'Sensor B mean ({mean_b:.2f} °C)')

    ax.set_title('Temperature Distribution of Sensor A and Sensor B')
    ax.set_xlabel('Temperature (°C)')
    ax.set_ylabel('Count')
    ax.legend()
    ax.grid(axis='y', alpha=0.7)
    return None

# Create plot_boxplot(sensor_a, sensor_b, ax) that draws the
# boxplot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.

def plot_boxplot(sensor_a, sensor_b, ax):
    """Draw side-by-side box plots for two sensor temperature distributions.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Sensor A temperature readings, shape (200,).
    sensor_b : numpy.ndarray
        Sensor B temperature readings, shape (200,).
    ax : matplotlib.axes.Axes
        Matplotlib Axes object to draw the box plot on.

    Returns
    -------
    None
        The function modifies the provided Axes object in place.
    """
    boxprops = dict(facecolor='lightblue', color='blue')
    medianprops = dict(color='red')
    ax.boxplot([sensor_a, sensor_b], labels=['Sensor A', 'Sensor B'], patch_artist=True,
               boxprops=boxprops, medianprops=medianprops)

    overall_mean = np.mean(np.concatenate([sensor_a, sensor_b]))
    ax.axhline(overall_mean, color='gray', linestyle='--', linewidth=2,
               label=f'Overall mean ({overall_mean:.2f} °C)')
    ax.set_title('Sensor Temperature Distributions')
    ax.set_ylabel('Temperature (°C)')
    ax.legend()
    ax.grid(axis='y', alpha=0.6)
    return None

# Create main() that generates data, creates a 1x3 subplot figure,
# calls each plot function, adjusts layout, and saves as sensor_analysis.png
# at 150 DPI with tight bounding box.

def main():
    """Generate data, create sensor visualizations, and save the figure.

    The function generates synthetic sensor readings using a fixed seed,
    creates a 2x2 subplot figure, draws the scatter, histogram, and
    boxplot visualizations on the provided Axes objects, and saves the
    resulting figure to disk.

    Returns
    -------
    None
        The function saves the figure to a PNG file and does not return a value.
    """
    sensor_a, sensor_b, timestamps = generate_data(seed=7974)

    fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 10))
    plot_scatter(sensor_a, sensor_b, timestamps, axes[0, 0])
    plot_histogram(sensor_a, sensor_b, axes[0, 1])
    plot_boxplot(sensor_a, sensor_b, axes[1, 0])

    fig.tight_layout()
    fig.savefig('sensor_analysis.png', dpi=150, bbox_inches='tight')
    plt.close(fig)
    return None


if __name__ == '__main__':
    main()