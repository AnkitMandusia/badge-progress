def bar(done, total, width=20):
    filled = width if total <= 0 else min(width, width * done // total)
    return '#' * filled + '-' * (width - filled)
