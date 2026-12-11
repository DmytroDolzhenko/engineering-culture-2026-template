"""Розрахунок вартості замовлення.

Модуль дістався разом із проєктом від попередньої команди. Він працює: тести
в `tests/legacy/` фіксують його поточну поведінку. Рефакторити цей модуль ви
будете на ЛР3, і ті самі тести мають лишитись зеленими без жодної правки.
"""

FIVE_PERCENT_DISCOUNT_RATE = 0.05
MEDIUM_ORDER_THRESHOLD = 500
HIGH_ORDER_THRESHOLD = 1000
FREE_DELIVERY_THRESHOLD = 800
OTHER_REGION_DELIVERY_FEE = 150

CUSTOMER_DISCOUNTS = {
    "regular": (
        (HIGH_ORDER_THRESHOLD, 0.1),
        (MEDIUM_ORDER_THRESHOLD, FIVE_PERCENT_DISCOUNT_RATE),
    ),
    "vip": (
        (HIGH_ORDER_THRESHOLD, 0.15),
        (MEDIUM_ORDER_THRESHOLD, 0.1),
    ),
    "staff": (
        (HIGH_ORDER_THRESHOLD, 0.2),
        (MEDIUM_ORDER_THRESHOLD, 0.15),
    ),
}


def calculate_order_total(items, customer_type, promo_code, region):
    total = 0

    for item in items:
        quantity = item["quantity"]
        price = item["price"]

        if quantity <= 0 or price <= 0:
            continue

        line = price * quantity
        if quantity >= 10:
            line = line - line * FIVE_PERCENT_DISCOUNT_RATE

        total = total + line

    for threshold, discount_rate in CUSTOMER_DISCOUNTS.get(customer_type, ()):
        if total > threshold:
            total = total - total * discount_rate
            break

    if promo_code == "WELCOME":
        total = total - total * FIVE_PERCENT_DISCOUNT_RATE

    if promo_code == "SPRING" and total > 300:
        total = total - 50

    if region == "local":
        delivery = 0
    elif region == "national":
        delivery = 0 if total > FREE_DELIVERY_THRESHOLD else 60
    else:
        delivery = 100 if total > FREE_DELIVERY_THRESHOLD else OTHER_REGION_DELIVERY_FEE

    total = total + delivery
    if total < 0:
        total = 0

    return round(total, 2)
