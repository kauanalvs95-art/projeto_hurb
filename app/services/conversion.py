from decimal import Decimal

def convert(amount: Decimal, from_rate: Decimal, to_rate: Decimal) -> Decimal:
    """
    Convert an amount from one currency to another using the provided exchange rates.

    :param amount: The amount of money to convert.
    :param from_rate: The exchange rate of the original currency.
    :param to_rate: The exchange rate of the target currency.
    :return: The converted amount in the target currency.
    """
    if from_rate == 0:
        raise ValueError("from_rate cannot be zero.")
    
    # Convert the amount to a base currency (e.g., USD) and then to the target currency
    base_amount = amount / from_rate
    converted_amount = base_amount * to_rate
    
    return converted_amount