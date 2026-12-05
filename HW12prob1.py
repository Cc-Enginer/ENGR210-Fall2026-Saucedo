import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_csv(
    r"C:\Users\Cc Saucedo\Downloads\Density of water vs temperature(in) (1).csv"
)

# Extract columns
temperature = data["Temp (deg-C)"].tolist()
density = data["Density (kg/m3)"].tolist()


# Find bracketing points
def find_bracket(temp):

    for i in range(len(temperature) - 1):

        if temperature[i] <= temp <= temperature[i + 1]:
            return i

    raise ValueError("Temperature outside data range")


# Linear interpolation
def linear_interpolation(temp):

    i = find_bracket(temp)

    T1 = temperature[i]
    T2 = temperature[i + 1]

    D1 = density[i]
    D2 = density[i + 1]

    result = D1 + (temp - T1) * (D2 - D1) / (T2 - T1)

    return result


# User input
temp = float(input("Enter temperature in Celsius: "))

result = linear_interpolation(temp)

print("Estimated density:", result, "kg/m^3")


# Create temperature grid
temp_grid = list(range(0, 101))

density_grid = []

for temp in temp_grid:
    density_grid.append(linear_interpolation(temp))


# Plot
plt.plot(temp_grid, density_grid, label="Linear Interpolation")
plt.plot(temperature, density, "ro", label="Original Data")

plt.xlabel("Temperature (C)")
plt.ylabel("Density (kg/m^3)")
plt.title("Water Density vs Temperature")

plt.grid()
plt.legend()
plt.show()