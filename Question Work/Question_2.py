## Question 2: How does field position affect the probability of having a successful fourth down conversion?
## import pd for data analysis, np for number arrays and calculations,
import pandas as pd
import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

## print(...) our Question 2 in the terminal then skip a line
print("Question 2: How does field position affect the probability of having a successful fourth down conversion?")
print()

# this program is intended to be run from the Question Work folder
## path is our variable for our relative path to the csv data file
# ../ goes up one folder
path = "../play_by_play_2025.csv"

## data is our variable for our stored csv data in pd DataFrame format
# pd.read_csv achieves this using our path
data = pd.read_csv(path)

# Keep all plays that are a successful or unsuccessful fourth down attempts from our dataset.
attempts = data[
    (data["fourth_down_converted"] + data["fourth_down_failed"]) == 1
].copy()

# Create a seperate column for successful fourth downs.
attempts["success"] = attempts["fourth_down_converted"]

# Define the distance intervals using bins given the intervals from our Github
bins = [0.1, 1.1, 4, 9, 16, 25, 36, 49, 64, 81, 101]

# Create names for each bin
labels = [
    "0-1",
    "1-4",
    "4-9",
    "9-16",
    "16-25",
    "25-36",
    "36-49",
    "49-64",
    "64-81",
    "81-100"
]

# assign each fourth down to an interval
attempts["distance_group"] = pd.cut(
    attempts["yardline_100"],
    bins=bins,
    labels=labels,
    right=False
)

# Group the data by distance interval
position_data = attempts.groupby(
    "distance_group", observed=False
).agg(
    total_attempts=("success", "count"),
    successful_conversions=("success", "sum")
).reset_index()

# Calculate conversion success probability
position_data["success_rate"] = (
    position_data["successful_conversions"] /
    position_data["total_attempts"]
)

# Convert probability into a percentage
position_data["success_percentage"] = (
    position_data["success_rate"] * 100
)

# Calculate the 95% confidence interval
z = norm.ppf(0.975)

n = position_data["total_attempts"]
p = position_data["success_rate"]

# Wilson confidence interval calculations
denominator = 1 + (z**2 / n)

center = (
    p + (z**2 / (2 * n))
) / denominator

margin = (
    z * np.sqrt(
        (p * (1 - p) / n) +
        (z**2 / (4 * n**2))
    )
) / denominator

# Lower and upper confidence limits
position_data["lower_CI"] = (center - margin) * 100
position_data["upper_CI"] = (center + margin) * 100

# Print the findings so far.
print("\nFourth Down Conversion Results:\n")

print(position_data[
    [
        "distance_group",
        "total_attempts",
        "successful_conversions",
        "success_percentage",
        "lower_CI",
        "upper_CI"
    ]
].round(2).to_string(index=False))

# Midpoints of each distance interval
midpoints = np.array([
    0.5, 2.5, 6.5, 12.5, 20.5,
    30.5, 42.5, 56.5, 72.5, 90.5
])

# Only use intervals with recorded attempts
valid = position_data["total_attempts"] > 0

x = midpoints[valid.to_numpy()]
y = position_data.loc[valid, "success_percentage"].to_numpy()

lower = position_data.loc[valid, "lower_CI"].to_numpy()
upper = position_data.loc[valid, "upper_CI"].to_numpy()

# Calculate error bar distances
lower_error = y - lower
upper_error = upper - y

# Fit a first-degree polynomial (linear trendline) to the data
coefficients = np.polyfit(x, y, 1)

linear = np.poly1d(coefficients)

# Get Slope and y-intercept for trendline equation
m, b= coefficients

# Create equation text
equation = f"y = {m:.4f}x + {b:.4f}"

# Generate x values for a smooth trendline
trend_x = np.linspace(x.min(), x.max(), 200)

trend_y = linear(trend_x)


# Plot Findings
plt.figure(figsize=(12, 7))

# Plot conversion success rates and 95% confidence intervals
plt.errorbar(
    x,
    y,
    yerr=[lower_error, upper_error],
    fmt="o",
    capsize=5,
    label="Conversion Success Rate (95% CI)"
)

# Plot linear trendline
plt.plot(
    trend_x,
    trend_y,
    linestyle="--",
    label="Linear Trendline"
)

# Graph labels and formatting
plt.xlabel("Distance from Goal Line (yards)")
plt.ylabel("Fourth Down Conversion Success Rate (%)")

# Display linear equation on graph
plt.text(
    0.05,0.95,
    equation,
    transform=plt.gca().transAxes,
    fontsize=12,
    verticalalignment="top"
)

# Display title of the graph
plt.title(
    "Effect of Field Position on Fourth Down Conversion Success"
)

plt.xticks(midpoints, labels, rotation=45)
plt.ylim(0, 105)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()