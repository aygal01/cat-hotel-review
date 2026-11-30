"""Cat Hotel Review: One Line, No Mercy.

Prints exactly one merciless one-line review of a cat hotel.
Deterministic: no randomness, no wall-clock, no network, no input,
no file writes -- the same line on every run.
"""

REVIEW = (
    "One star: the 'luxury suite' was a cardboard box, the 'gourmet menu' "
    "was kibble from 2019, and the staff watched me use the litter box "
    "like it was dinner theatre."
)


def review() -> str:
    """Return the review, enforcing the one-line rule before it is printed."""
    line = REVIEW.strip()
    if not line:
        raise ValueError("review must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    return line


def main() -> None:
    print(review())


if __name__ == "__main__":
    main()
