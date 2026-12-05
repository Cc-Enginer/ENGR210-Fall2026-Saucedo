import pandas as pd

# Read CSV file
data = pd.read_csv(
    r"C:\Users\Cc Saucedo\Downloads\DO vs T and salinity(in) (1).csv"
)

# Extract data
temperature = data["Temp (deg-C)"].tolist()

salinity = [0, 10, 20]

oxygen = data[[
    "DO in mg/L at 0 g/L salinity",
    "DO in mg/L at 10 g/L salinity",
    "DO in mg/L at 20 g/L salinity"
]].values.tolist()


# Find bracketing points
def find_bracket(value, values):

    for i in range(len(values) - 1):

        if values[i] <= value <= values[i + 1]:
            return i

    raise ValueError("Value outside data range")


# Linear interpolation
def interpolate(x, x1, x2, y1, y2):

    return y1 + (x - x1) * (y2 - y1) / (x2 - x1)


# Bi-linear interpolation
def bilinear_interpolation(temp, salt):

    i = find_bracket(temp, temperature)
    j = find_bracket(salt, salinity)

    T1 = temperature[i]
    T2 = temperature[i + 1]

    S1 = salinity[j]
    S2 = salinity[j + 1]

    # Four surrounding points
    Q11 = oxygen[i][j]
    Q21 = oxygen[i + 1][j]

    Q12 = oxygen[i][j + 1]
    Q22 = oxygen[i + 1][j + 1]

    # Interpolate temperature
    R1 = interpolate(temp, T1, T2, Q11, Q21)
    R2 = interpolate(temp, T1, T2, Q12, Q22)

    # Interpolate salinity
    result = interpolate(salt, S1, S2, R1, R2)

    return result


# User inputs
temp = float(input("Enter temperature in Celsius: "))
salt = float(input("Enter salinity in g/L: "))

# Calculate dissolved oxygen
DO = bilinear_interpolation(temp, salt)

print("Dissolved oxygen:", DO, "mg/L")