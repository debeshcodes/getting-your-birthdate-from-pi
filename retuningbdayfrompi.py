from decimal import Decimal, getcontext
from math import factorial


# Search for a given date pattern inside the digits of pi.
def find_pattern_in_pi(pattern, pi_digits):
    index = pi_digits.find(pattern)
    return index if index >= 0 else None


# Compute pi using the Chudnovsky formula.
def chudnovsky_pi(digit_count):
    getcontext().prec = digit_count + 10  # increase precision for accurate digits
    total = Decimal(0)

    for k in range(digit_count // 14 + 3):
        numerator = factorial(6 * k) * (13591409 + 545140134 * k)
        denominator = factorial(3 * k) * (factorial(k) ** 3) * ((-640320) ** (3 * k))
        total += Decimal(numerator) / Decimal(denominator)

    pi_value = Decimal(426880) * Decimal(10005).sqrt() / total
    return pi_value


# Convert pi to a string of digits.
def get_pi_digits(digit_count):
    pi_value = chudnovsky_pi(digit_count)
    pi_text = format(pi_value, f'.{digit_count + 2}f').replace('.', '')
    return pi_text[:digit_count]


# Keep increasing the number of digits until the pattern is found.
def find_pattern_by_generating_pi(pattern, start_digits=1000, step=1000):
    digit_count = start_digits
    while True:
        pi_digits = get_pi_digits(digit_count)
        position = find_pattern_in_pi(pattern, pi_digits)

        if position is not None:
            return pi_digits, position

        digit_count += step


if __name__ == "__main__":
    pattern = input("Enter day and month digits (DDMM): ").strip()

    if not pattern.isdigit() or len(pattern) != 4:
        print("Please enter exactly 4 digits for DDMM.")
    else:
        _, position = find_pattern_by_generating_pi(pattern)

        if position is not None:
            print(f"{pattern} appears in the digits of pi at position {position + 1}.")
        else:
            print("The pattern was not found.")