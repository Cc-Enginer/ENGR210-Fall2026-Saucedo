import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_csv(
    r"C:\Users\Cc Saucedo\Downloads\Density of water vs temperature(in) (1).csv"
)

# Extract columns
temperature = data["Temp (deg-C)"].tolist()
density = data["Density (kg/m3)"].tolist()


# Calculate quadratic spline coefficients
def quadratic_spline(x, y):

    n = len(x)

    b = [0] * (n - 1)
    c = [0] * (n - 1)

    # Starting condition
    b[0] = (y[1] - y[0]) / (x[1] - x[0])

    for i in range(n - 1):

        h = x[i + 1] - x[i]

        slope = (y[i + 1] - y[i]) / h

        c[i] = (slope - b[i]) / h

        # Derivative continuity
        if i < n - 2:

            b[i + 1] = b[i] + 2 * c[i] * h

    return b, c


# Evaluate spline
def spline_value(temp, x, y, b, c):

    for i in range(len(x) - 1):

        if x[i] <= temp <= x[i + 1]:

            dx = temp - x[i]

            result = (
                y[i]
                + b[i] * dx
                + c[i] * dx**2
            )

            return result

    raise ValueError("Temperature outside data range")


# Calculate coefficients
b, c = quadratic_spline(temperature, density)


# Create temperature grid
temp_grid = list(range(0, 101))

density_grid = []

for temp in temp_grid:

    density_grid.append(
        spline_value(temp, temperature, density, b, c)
    )


# Plot
plt.plot(temp_grid, density_grid, label="Quadratic Spline")
plt.plot(temperature, density, "ro", label="Original Data")

plt.xlabel("Temperature (C)")
plt.ylabel("Density (kg/m^3)")
plt.title("Quadratic Spline Interpolation")

plt.grid()
plt.legend()
plt.show()