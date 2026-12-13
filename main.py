from shop import Cart, apply_discount, calc_price, is_valid_email


def main() -> None:
    email = "buyer@shop.com"
    print(f"Email валиден: {is_valid_email(email)}")

    cart = Cart()
    cart.add("Хлеб", 2)
    cart.add("Молоко", 1)
    cart.add("Хлеб", 1)

    bread_total = calc_price(40.0, cart.items["Хлеб"])
    milk_total = calc_price(80.0, cart.items["Молоко"])
    subtotal = round(bread_total + milk_total, 2)
    total = apply_discount(subtotal, 10)

    print(f"Товаров в корзине: {cart.total_items()}")
    print(f"Сумма без скидки: {subtotal}")
    print(f"Сумма со скидкой 10%: {total}")

    cart.remove("Хлеб", 1)
    print(f"После удаления 1 хлеба: {cart.items}")


if __name__ == "__main__":
    main()
