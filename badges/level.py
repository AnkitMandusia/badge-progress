from badges.tiers import TIERS

def level(name, count):
    """Number of tiers reached."""
    return sum(count >= t for t in TIERS[name])
