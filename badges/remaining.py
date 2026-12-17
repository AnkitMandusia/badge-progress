from badges.tiers import TIERS

def remaining(name, count):
    """Count needed for the next tier, or 0 at the top."""
    return next((t - count for t in TIERS[name] if count < t), 0)
