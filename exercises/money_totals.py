"""Sum exact decimal amounts and round once at the reporting boundary."""

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, localcontext


def total_amount(amounts, places=2):
    if type(places) is not int or not 0 <= places <= 6:
        raise ValueError("places must be an integer from 0 to 6")
    parsed = []
    for amount in amounts:
        if not isinstance(amount, (str, Decimal, int)) or isinstance(amount, bool):
            raise ValueError("Use decimal strings, integers, or Decimal amounts")
        try:
            value = Decimal(amount)
        except InvalidOperation as error:
            raise ValueError("Invalid decimal amount") from error
        if not value.is_finite() or value.copy_abs() > Decimal("1e12") or value.as_tuple().exponent < -6:
            raise ValueError("Amounts must be finite, at most 1e12 in magnitude, with at most 6 fractional places")
        parsed.append(value)
    with localcontext() as context:
        context.prec = 24 + len(str(len(parsed)))
        total = sum(parsed, Decimal(0))
        return total.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
