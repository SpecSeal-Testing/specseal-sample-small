"""The calculations on a bill. Every amount is a whole number of cents."""

MAX_TIP_PERCENT = 50
MAX_GUESTS = 20


def _check(name: str, value: int, low: int, high: int | None = None) -> None:
    """Raise ValueError unless value is a whole number from low to high."""
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{name} must be a whole number")
    if value < low or (high is not None and value > high):
        limit = f"from {low} to {high}" if high is not None else f"{low} or more"
        raise ValueError(f"{name} must be {limit}")


def tip(subtotal: int, percent: int) -> int:
    """The tip in cents. Half a cent rounds up."""
    _check("subtotal", subtotal, 0)
    _check("percent", percent, 0, MAX_TIP_PERCENT)
    return (subtotal * percent + 500) // 100


def total(subtotal: int, percent: int) -> int:
    """The subtotal plus the tip."""
    return subtotal + tip(subtotal, percent)


def split(amount: int, guests: int) -> list[int]:
    """One share per guest, adding up to the amount. The first guests pay the leftover cents."""
    _check("amount", amount, 0)
    _check("guests", guests, 1, MAX_GUESTS)
    share, left = divmod(amount, guests)
    return [share + 1] * left + [share] * (guests - left)
