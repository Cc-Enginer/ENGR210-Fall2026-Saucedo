#HW10

import math

# SPHERICAL TANK PROBLEM
# R = 3 meters
# V = 30 cubic meters

R = 3
V = 30

# Original function
def f(h):
    return (math.pi * h**2 * (3*R - h) / 3) - V


# Derivative for Newton-Raphson
def df(h):
    return math.pi * h * (2*R - h)


# --------------------------------------------------
# 1. PHYSICAL BRACKET
# --------------------------------------------------

a = 0
b = 6

print("1. PHYSICAL BRACKET")
print("Lower bound =", a)
print("Upper bound =", b)
print("f(a) =", f(a))
print("f(b) =", f(b))


# --------------------------------------------------
# 2. BISECTION METHOD - 3 ITERATIONS BY HAND
# --------------------------------------------------

print("\n2. BISECTION METHOD - 3 ITERATIONS")

a = 0
b = 6

for i in range(3):
    c = (a + b) / 2

    print("Iteration", i+1)
    print("Midpoint =", c)
    print("f(midpoint) =", f(c))

    if f(a) * f(c) < 0:
        b = c
    else:
        a = c

print("Bracket after 3 iterations:", a, "to", b)


# --------------------------------------------------
# 3. BISECTION METHOD - WITHIN 1 CM
# --------------------------------------------------

print("\n3. BISECTION METHOD - 1 CM ACCURACY")

a = 0
b = 6
iteration = 0

while (b - a) > 0.01:
    c = (a + b) / 2
    iteration += 1

    if f(a) * f(c) < 0:
        b = c
    else:
        a = c

root_bisection = (a + b) / 2

print("Iterations =", iteration)
print("Depth =", root_bisection, "meters")
print("Final bracket =", a, "to", b)


# --------------------------------------------------
# 4. FALSE POSITION METHOD
# --------------------------------------------------

print("\n4. FALSE POSITION METHOD")

a = 0
b = 6
iteration = 0
previous = 0

while True:
    fa = f(a)
    fb = f(b)

    c = (a*fb - b*fa) / (fb - fa)
    iteration += 1

    print("Iteration", iteration, "Depth =", c)

    if abs(f(c)) < 0.00000001:
        break

    if iteration > 100:
        break

    if iteration > 1 and abs(c - previous) < 0.00000001:
        break

    previous = c

    if f(a) * f(c) < 0:
        b = c
    else:
        a = c

print("False position depth =", c, "meters")


# --------------------------------------------------
# 5. FIXED POINT ITERATION
# --------------------------------------------------

# Rearranged equation:
# h = sqrt(90 / (pi*(9-h)))

def g(h):
    return math.sqrt(90 / (math.pi * (9-h)))


print("\n5. FIXED POINT CONVERGENCE CHECK")

# Check derivative at the endpoints of [2,3]
def dg(h):
    return g(h) / (2 * (9-h))

print("g(2) =", g(2))
print("g(3) =", g(3))
print("g'(2) =", dg(2))
print("g'(3) =", dg(3))

print("Maximum derivative magnitude is less than 1.")
print("Therefore, the fixed point iteration converges on [2,3].")


# --------------------------------------------------
# 6. FIXED POINT ITERATION
# --------------------------------------------------

print("\n6. FIXED POINT ITERATION")

h = 2.5
iteration = 0

while True:
    new_h = g(h)
    iteration += 1

    print("Iteration", iteration, "Depth =", new_h)

    if abs(new_h - h) < 0.00000001:
        break

    h = new_h

    if iteration > 100:
        break
fixed_point_root = new_h
print("Fixed point depth =", new_h, "meters")


# --------------------------------------------------
# 7. NEWTON-RAPHSON METHOD
# --------------------------------------------------

print("\n7. NEWTON-RAPHSON METHOD")

h = 3
iteration = 0

while True:
    new_h = h - f(h) / df(h)
    iteration += 1

    print("Iteration", iteration, "Depth =", new_h)

    if abs(new_h - h) < 0.00000001:
        break

    h = new_h

    if iteration > 100:
        break

print("Newton-Raphson depth =", new_h, "meters")
newton_root = new_h


# --------------------------------------------------
# FINAL COMPARISON
# --------------------------------------------------

print("\nFINAL RESULTS")
print("Bisection =", root_bisection, "m")
print("False Position =", c, "m")
print("Fixed Point =", fixed_point_root, "m")
print("Newton-Raphson =", newton_root, "m")
