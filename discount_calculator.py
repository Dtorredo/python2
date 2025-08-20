def calculate_discount(price, discount_percent):
    """
    Return the final price after applying a discount only if the
    discount_percent is 20% or greater. Otherwise return the original price.

    """
    try:
        price = float(price)
        discount_percent = float(discount_percent)
    except (TypeError, ValueError):
        raise ValueError("price and discount_percent must be numbers")

    if discount_percent >= 20:
        discounted = price * (1 - discount_percent / 100)
        return round(discounted, 2)
    return round(price, 2)


if __name__ == "__main__":
    # user is asked input
    try:
        orig = input("Enter the original price: ").strip()
        disc = input("Enter the discount percentage: ").strip()

        final_price = calculate_discount(orig, disc)

        # Was there a discount or not 
        if float(disc) >= 20:
            print(f"Final price after discount: Ksh{final_price:.2f}")
        else:
            print(f"No discount applied. Original price: Ksh{final_price:.2f}")
    except ValueError as e:
        print(f"Invalid input: {e}")