from legacy.pricing import calculate_order_total


def test_empty_order_with_local_delivery_returns_zero():
    result = calculate_order_total([], "other", None, "local")

    assert result == 0


def test_zero_quantity_item_is_ignored():
    items = [{"quantity": 0, "price": 10}]

    result = calculate_order_total(items, "other", None, "local")

    assert result == 0


def test_negative_price_item_is_ignored():
    items = [{"quantity": 1, "price": -10}]

    result = calculate_order_total(items, "other", None, "local")

    assert result == 0


def test_single_item_without_discounts_returns_its_price():
    items = [{"quantity": 1, "price": 100}]

    result = calculate_order_total(items, "other", None, "local")

    assert result == 100


def test_nine_items_do_not_get_bulk_discount():
    items = [{"quantity": 9, "price": 10}]

    result = calculate_order_total(items, "other", None, "local")

    assert result == 90


def test_ten_items_get_bulk_discount():
    items = [{"quantity": 10, "price": 10}]

    result = calculate_order_total(items, "other", None, "local")

    assert result == 95


def test_regular_customer_gets_no_tier_discount_at_500():
    items = [{"quantity": 1, "price": 500}]

    result = calculate_order_total(items, "regular", None, "local")

    assert result == 500


def test_regular_customer_gets_tier_discount_above_500():
    items = [{"quantity": 1, "price": 501}]

    result = calculate_order_total(items, "regular", None, "local")

    assert result == 475.95


def test_regular_discount_above_1000_uses_high_tier():
    items = [{"quantity": 1, "price": 1001}]

    result = calculate_order_total(items, "regular", None, "local")

    assert result == 900.9


def test_vip_discount_above_1000():
    items = [{"quantity": 1, "price": 1001}]

    result = calculate_order_total(items, "vip", None, "local")

    assert result == 850.85


def test_staff_discount_above_1000():
    items = [{"quantity": 1, "price": 1001}]

    result = calculate_order_total(items, "staff", None, "local")

    assert result == 800.8


def test_unknown_customer_type_gets_no_customer_discount():
    items = [{"quantity": 1, "price": 1001}]

    result = calculate_order_total(items, "other", None, "local")

    assert result == 1001


def test_welcome_promo_applies_five_percent_discount():
    items = [{"quantity": 1, "price": 100}]

    result = calculate_order_total(items, "other", "WELCOME", "local")

    assert result == 95


def test_spring_promo_does_not_apply_at_300():
    items = [{"quantity": 1, "price": 300}]

    result = calculate_order_total(items, "other", "SPRING", "local")

    assert result == 300


def test_spring_promo_applies_above_300():
    items = [{"quantity": 1, "price": 301}]

    result = calculate_order_total(items, "other", "SPRING", "local")

    assert result == 251


def test_national_delivery_is_charged_at_800():
    items = [{"quantity": 1, "price": 800}]

    result = calculate_order_total(items, "other", None, "national")

    assert result == 860


def test_national_delivery_is_free_above_800():
    items = [{"quantity": 1, "price": 801}]

    result = calculate_order_total(items, "other", None, "national")

    assert result == 801


def test_other_region_delivery_fee_at_800():
    items = [{"quantity": 1, "price": 800}]

    result = calculate_order_total(items, "other", None, "international")

    assert result == 950
