def calculate_fee(amount):
    fee = amount * 0.03
    if fee < 2.00:
        fee = 2.00
    return round(fee, 2)