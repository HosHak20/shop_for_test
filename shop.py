def calc_price(price: float, quantity: int) -> float:
    if price < 0:
        raise ValueError("цена не может быть отрицательной")
    if quantity <= 0:
        raise ValueError("количество должно быть положительным")
    return round(price * quantity, 2)


def apply_discount(total: float, percent: int) -> float:
    if total < 0:
        raise ValueError("сумма не может быть отрицательной")
    if percent < 0 or percent > 100:
        raise ValueError("скидка должна быть от 0 до 100")
    return round(total * (1 - percent / 100), 2)


def is_valid_email(email: str) -> bool:
    if not isinstance(email, str) or " " in email:
        return False
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    return bool(local) and "." in domain and not domain.startswith(".") and not domain.endswith(".")


class Cart:
    def __init__(self) -> None:
        self.items: dict[str, int] = {}

    def add(self, name: str, quantity: int = 1) -> None:
        if not name.strip():
            raise ValueError("название не может быть пустым")
        if quantity <= 0:
            raise ValueError("количество должно быть положительным")
        self.items[name] = self.items.get(name, 0) + quantity

    def remove(self, name: str, quantity: int = 1) -> None:
        if name not in self.items:
            raise KeyError(f"товара '{name}' нет в корзине")
        if quantity <= 0:
            raise ValueError("количество должно быть положительным")
        if quantity > self.items[name]:
            raise ValueError("нельзя удалить больше, чем есть")
        self.items[name] -= quantity
        if self.items[name] == 0:
            del self.items[name]

    def total_items(self) -> int:
        return sum(self.items.values())

    def is_empty(self) -> bool:
        return len(self.items) == 0
