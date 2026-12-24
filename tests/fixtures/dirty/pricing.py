"""FLAG Pricing helpers."""

RATE = 0.2  # FLAG the tax rate


class Price:
    """FLAG A price.

    With a second paragraph.
    """

    def total(self, amount):
        """FLAG Returns the total."""
        # FLAG add the tax
        # on top of the amount
        label = "# not a comment"
        "FLAG a bare string used as a comment"
        return amount * (1 + RATE) if label else 0
