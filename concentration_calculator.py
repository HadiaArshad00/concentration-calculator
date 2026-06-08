def concentration_calculator():
    print("Dilution Formula: C1V1 = C2V2")
    print("Enter 0 for the unknown value\n")

    c1 = float(input("Enter C1 (mol/L): "))
    v1 = float(input("Enter V1 (L): "))
    c2 = float(input("Enter C2 (mol/L): "))
    v2 = float(input("Enter V2 (L): "))

    if c1 == 0:
        result = (c2 * v2) / v1
        print(f"\nC1 = {round(result, 4)} mol/L")
    elif v1 == 0:
        result = (c2 * v2) / c1
        print(f"\nV1 = {round(result, 4)} L")
    elif c2 == 0:
        result = (c1 * v1) / v2
        print(f"\nC2 = {round(result, 4)} mol/L")
    elif v2 == 0:
        result = (c1 * v1) / c2
        print(f"\nV2 = {round(result, 4)} L")
    else:
        print("\nPlease enter 0 for the unknown value.")

concentration_calculator()
