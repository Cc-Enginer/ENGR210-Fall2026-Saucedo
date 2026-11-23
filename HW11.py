import math

# ==========================================
# PROBLEM 2: GOLDEN SECTION SEARCH
# ==========================================

def golden_section(f, a, b, tolerance=0.000001):

    R = (math.sqrt(5) - 1) / 2

    x1 = b - R * (b - a)
    x2 = a + R * (b - a)

    f1 = f(x1)
    f2 = f(x2)

    while abs(b - a) > tolerance:

        if f1 < f2:
            a = x1
            x1 = x2
            f1 = f2

            x2 = a + R * (b - a)
            f2 = f(x2)

        else:
            b = x2
            x2 = x1
            f2 = f1

            x1 = b - R * (b - a)
            f1 = f(x1)

    optimum_x = (a + b) / 2
    optimum_y = f(optimum_x)

    return optimum_x, optimum_y


# ==========================================
# PROBLEM 3A: PARABOLA TEST
# ==========================================

def parabola(x):
    return -(x - 3)**2 + 10

x_parabola, y_parabola = golden_section(
    parabola, 0, 10
)

print("\nPROBLEM 3A: PARABOLA")
print("Optimum x =", x_parabola)
print("Maximum y =", y_parabola)


# ==========================================
# PROBLEM 3B: SINE CURVE TEST
# ==========================================

def sine_curve(x):
    return math.sin(x)

x_sine, y_sine = golden_section(
    sine_curve, 0, math.pi
)

print("\nPROBLEM 3B: SINE CURVE")
print("Optimum x =", x_sine)
print("Maximum y =", y_sine)
print("Expected x =", math.pi / 2)


# ==========================================
# PROBLEM 4: CHEMICAL REACTION OPTIMIZATION
# ==========================================

K = 2.0
B0 = 100.0

# Find equilibrium concentration of C
# using bisection.

def equilibrium_C(A0):

    if A0 <= 0:
        return 0.0

    low = 0.0
    high = min(A0 / 2, B0)

    for i in range(200):

        C = (low + high) / 2

        # Equilibrium equation:
        # K = C / ((A0 - 2C)^2 * (B0 - C))

        equation = C - K * (A0 - 2*C)**2 * (B0 - C)

        if equation > 0:
            high = C
        else:
            low = C

    return (low + high) / 2


# Calculate profit
# Revenue = $10 per M of C
# Cost = $1 per M of initial A

def profit(A0):

    C = equilibrium_C(A0)

    return 10 * C - A0


# Optimize initial concentration of A

A_opt, max_profit = golden_section(
    profit, 0, 400
)

C_opt = equilibrium_C(A_opt)

print("\nPROBLEM 4: CHEMICAL REACTION")
print("Optimal initial A =", A_opt, "M")
print("Optimal initial A =", A_opt * 1000, "mM")
print("Equilibrium C =", C_opt, "M")
print("Maximum profit =", max_profit)


# ==========================================
# PROBLEM 5: BEAM DEFLECTION OPTIMIZATION
# ==========================================

L = 400.0
E = 52000.0
I = 32000.0
w = 4.0

# Beam deflection equation

def beam_deflection(x):

    y = (w / (48 * E * I)) * (
        2*x**4 - 3*L*x**3 + L**3*x
    )

    return y


# Find maximum deflection between 0 and L

x_beam, y_beam = golden_section(
    beam_deflection, 0, L
)

print("\nPROBLEM 5: BEAM DEFLECTION")
print("Location of maximum deflection =", x_beam, "cm")
print("Maximum deflection =", y_beam, "cm")

print("\nALL PROBLEMS COMPLETED!")
