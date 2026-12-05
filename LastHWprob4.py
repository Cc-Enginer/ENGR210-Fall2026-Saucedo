import pandas as pd
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

# Read CSV file
data = pd.read_csv(
    r"C:\Users\Cc Saucedo\Downloads\Density of water vs temperature(in) (1).csv"
)

# Extract columns
temperature = data["Temp (deg-C)"].tolist()
density = data["Density (kg/m3)"].tolist()


# Create temperature grid
temp_grid = list(range(0, 101))


# Not-a-knot spline
spline1 = CubicSpline(
    temperature,
    density,
    bc_type="not-a-knot"
)


# Natural spline
spline2 = CubicSpline(
    temperature,
    density,
    bc_type="natural"
)


# Clamped spline
spline3 = CubicSpline(
    temperature,
    density,
    bc_type="clamped"
)


# Calculate density values
density1 = spline1(temp_grid)
density2 = spline2(temp_grid)
density3 = spline3(temp_grid)


# Plot all three splines
plt.plot(temp_grid, density1, label="Not-a-knot")

plt.plot(temp_grid, density2, label="Natural")

plt.plot(temp_grid, density3, label="Clamped")

plt.plot(temperature, density, "ko", label="Original Data")


# Graph labels
plt.xlabel("Temperature (C)")
plt.ylabel("Density (kg/m^3)")

plt.title("Comparison of Cubic Spline Methods")

plt.grid()
plt.legend()
plt.show()


# Print comparison
print("Temperature | Not-a-knot | Natural | Clamped")

for temp in [0, 10, 20, 50, 80, 100]:

    print(
        temp,
        round(float(spline1(temp)), 4),
        round(float(spline2(temp)), 4),
        round(float(spline3(temp)), 4)
    )