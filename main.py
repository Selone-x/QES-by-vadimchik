import sys
from decimal import Decimal, DecimalException, InvalidOperation


def main():
    try:
        a, b, c = (Decimal(input(f"{name}: ")) for name in "abc")
    except (EOFError, InvalidOperation):
        print("Enter a number for each coefficient.", file=sys.stderr)
        return 1

    if not all(value.is_finite() for value in (a, b, c)):
        print("Coefficients must be finite.", file=sys.stderr)
        return 1

    if a == 0:
        print("Not a quadratic equation: a is zero.")
        return 0

    try:
        discriminant = b * b - 4 * a * c
        print(f"Discriminant: {discriminant}")

        if discriminant < 0:
            print("No real roots.")
        elif discriminant == 0:
            print(f"One real root: {-b / (2 * a)}")
        else:
            sqrt_d = discriminant.sqrt()
            x1 = (-b - sqrt_d) / (2 * a)
            x2 = (-b + sqrt_d) / (2 * a)
            print(f"Two real roots: {x1} and {x2}")
    except DecimalException:
        print("Calculation is outside the supported numeric range.", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
