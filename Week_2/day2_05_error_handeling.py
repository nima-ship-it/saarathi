"""Day 2 -ty / except / else / finally and arise."""

def price_each (total,qty_text):
    """Show the price of one item."""
    try:                                # risky code
        qty = int(qty_text)
        each = total / qty
    except ValueError:                  # text was not a number
        print("Please type a number.")
    except ZeroDivisionError:
        print("Qantity can't be zero.")
    else:                               # runs only if no error
        print(f"Rs {each:.2f} each")
    finally:                            # always runs
        print("Thank you!")

for q in ["3", "abc", "0"]:
    price_each(1500, q)

# print(vat_inclusive(1000))


# def vat_inclusive(price, rate=0.13):
    # """Raise a clear error instead of returning a wrong number."""
