# Shop — задание на написание тестов

Учебный мини-проект интернет-магазина. Логика в `shop.py`, пример запуска в `main.py`, тесты в `test_shop.py`.

## Файлы

| Файл | Назначение |
|---|---|
| `shop.py` | Функции и класс корзины |
| `main.py` | Пример использования |
| `test_shop.py` | Тесты на `unittest` |

## Что внутри `shop.py`

| Имя | Описание |
|---|---|
| `calc_price(price, quantity)` | Считает стоимость позиции (`price * quantity`), округляет до 2 знаков |
| `apply_discount(total, percent)` | Применяет скидку `0..100%` к сумме |
| `is_valid_email(email)` | Простая проверка email (`@` и точка в домене) |
| `Cart` | Корзина: `add`, `remove`, `total_items`, `is_empty` |

## Правила поведения

- `calc_price`: отрицательная цена или `quantity <= 0` → `ValueError`
- `apply_discount`: отрицательная сумма или скидка вне `0..100` → `ValueError`
- `is_valid_email`: пробелы, несколько `@`, пустой local/domain — невалидно
- `Cart.add`: пустое имя или `quantity <= 0` → `ValueError`
- `Cart.remove`: нет товара → `KeyError`; слишком много / `quantity <= 0` → `ValueError`
- при полном удалении позиция исчезает из `items`

## Запуск

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python main.py
python -m unittest
```
