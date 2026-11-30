"""Stage 1: Money (solution)"""


def to_pence(text):
    """Return an amount typed in pounds, such as "12.50", as a whole number of pence."""
    # 4.35 * 100 gives 434.99999999999994, so round to the nearest penny
    return round(float(text) * 100)


def format_money(pence):
    """Return an amount in pence as pounds, such as "£12.50" or "-£3.00"."""
    if pence < 0:
        return f"-£{-pence / 100:,.2f}"
    return f"£{pence / 100:,.2f}"


if __name__ == "__main__":
    print(to_pence("12.50") == 1250)
    print(to_pence("-3") == -300)
    print(to_pence("4.35") == 435)
    print(format_money(1250) == "£12.50")
    print(format_money(123456) == "£1,234.56")
    print(format_money(-300) == "-£3.00")
    print(format_money(5) == "£0.05")
