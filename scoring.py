def score(subdomains, wayback, dorks=None):
    risk = 0

    # subdomains weight
    risk += min(len(subdomains) * 4, 40)

    # wayback weight
    risk += min(len(wayback) * 1, 30)

    # bonus signals
    if len(subdomains) > 10:
        risk += 10

    if len(wayback) > 50:
        risk += 10

    if len(subdomains) <= 1:
        risk += 15  # low visibility warning

    # cap
    if risk > 100:
        risk = 100

    return risk
