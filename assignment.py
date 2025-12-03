print("Hi user, below are formulas for 5 physics topics.")
print("Select a formula: a, b, c, d, e")

formselect = input("Choose a formula (a/b/c/d/e): ").lower()

# ---------- FORMULA A: WEIGHT ----------
if formselect == "a":
    print("\nFormula A is for calculating WEIGHT of a body.")
    print("Formula: W = M * G")
    paraselect = input("Which parameter do you want to calculate? (W/M/G): ").upper()

    if paraselect == "W":
        M = float(input("Mass (M): "))
        G = float(input("Gravity (G): "))
        print("Weight (W) =", M * G)

    elif paraselect == "M":
        W = float(input("Weight (W): "))
        G = float(input("Gravity (G): "))
        print("Mass (M) =", W / G)

    elif paraselect == "G":
        W = float(input("Weight (W): "))
        M = float(input("Mass (M): "))
        print("Gravity (G) =", W / M)

    else:
        print("Invalid parameter.")


# ---------- FORMULA B: ACCELERATION ----------
elif formselect == "b":
    print("\nFormula B is for ACCELERATION.")
    print("Formula: A = (V - U) / T")
    paraselect = input("Which parameter do you want to calculate? (A/V/U/T): ").upper()

    if paraselect == "A":
        V = float(input("Final Velocity (V): "))
        U = float(input("Initial Velocity (U): "))
        T = float(input("Time (T): "))
        print("Acceleration (A) =", (V - U) / T)

    elif paraselect == "V":
        A = float(input("Acceleration (A): "))
        U = float(input("Initial Velocity (U): "))
        T = float(input("Time (T): "))
        print("Final Velocity (V) =", A * T + U)

    elif paraselect == "U":
        A = float(input("Acceleration (A): "))
        V = float(input("Final Velocity (V): "))
        T = float(input("Time (T): "))
        print("Initial Velocity (U) =", V - A * T)

    elif paraselect == "T":
        V = float(input("Final Velocity (V): "))
        U = float(input("Initial Velocity (U): "))
        A = float(input("Acceleration (A): "))
        print("Time (T) =", (V - U) / A)

    else:
        print("Invalid parameter.")


# ---------- FORMULA C: OHM'S LAW ----------
elif formselect == "c":
    print("\nFormula C is OHM'S LAW.")
    print("Formula: V = I * R")
    paraselect = input("Which parameter do you want to calculate? (V/I/R): ").upper()

    if paraselect == "V":
        I = float(input("Current (I): "))
        R = float(input("Resistance (R): "))
        print("Voltage (V) =", I * R)

    elif paraselect == "I":
        V = float(input("Voltage (V): "))
        R = float(input("Resistance (R): "))
        print("Current (I) =", V / R)

    elif paraselect == "R":
        V = float(input("Voltage (V): "))
        I = float(input("Current (I): "))
        print("Resistance (R) =", V / I)

    else:
        print("Invalid parameter.")


# ---------- FORMULA D: DENSITY ----------
elif formselect == "d":
    print("\nFormula D is for DENSITY.")
    print("Formula: ρ = M / V")
    paraselect = input("Which parameter do you want to calculate? (P/M/V): ").upper()

    if paraselect == "P":
        M = float(input("Mass (M): "))
        V = float(input("Volume (V): "))
        print("Density (ρ) =", M / V)

    elif paraselect == "M":
        P = float(input("Density (ρ): "))
        V = float(input("Volume (V): "))
        print("Mass (M) =", P * V)

    elif paraselect == "V":
        P = float(input("Density (ρ): "))
        M = float(input("Mass (M): "))
        print("Volume (V) =", M / P)

    else:
        print("Invalid parameter.")


# ---------- FORMULA E: PRESSURE ----------
elif formselect == "e":
    print("\nFormula E is for PRESSURE.")
    print("Formula: P = F / A")
    paraselect = input("Which parameter do you want to calculate? (P/F/A): ").upper()

    if paraselect == "P":
        F = float(input("Force (F): "))
        A = float(input("Area (A): "))
        print("Pressure (P) =", F / A)

    elif paraselect == "F":
        P = float(input("Pressure (P): "))
        A = float(input("Area (A): "))
        print("Force (F) =", P * A)

    elif paraselect == "A":
        P = float(input("Pressure (P): "))
        F = float(input("Force (F): "))
        print("Area (A) =", F / P)

    else:
        print("Invalid parameter.")

else:
    print("Invalid formula choice.")