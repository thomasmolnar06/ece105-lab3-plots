<!-- Create a README.md with these sections:
     1. Project title and one-sentence description
     2. Installation (activate ece105 conda env, pip install numpy matplotlib)
     3. Usage (python generate_plots.py)
     4. Example output (describe the three plots briefly)
     5. AI tools used and disclosure -->

# ECE105 Lab 3: Sensor Data Plots

Generate publication-quality visualizations of synthetic temperature sensor data.

## Installation

1. Activate the `ece105` conda environment:
   ```
   conda activate ece105
   ```

2. Install the required dependencies using conda or mamba:
   ```
   conda install numpy matplotlib
   ```
   or
   ```
   mamba install numpy matplotlib
   ```

## Usage

Run the script from the command line:
```
python generate_plots.py
```

## Output Files

The script generates a single PNG file named `sensor_analysis.png` containing three subplots:

- **Scatter Plot**: Sensor readings over time, with Sensor A in blue and Sensor B in orange.
- **Histogram**: Overlaid distributions of temperature readings for both sensors, including mean lines.
- **Box Plot**: Side-by-side box plots comparing the temperature distributions, with an overall mean line.

The figure is saved at 150 DPI with a tight bounding box for high-quality output.

## AI Tools Used and Disclosure

[Placeholder: Describe any AI tools used in the development of this project, including GitHub Copilot or other assistants, and any relevant disclosures.]