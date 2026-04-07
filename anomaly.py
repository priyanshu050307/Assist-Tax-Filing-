def rule_based_anomaly(income, investment, rent):
    if investment > income * 0.8:
        return "Suspicious: Investment too high"

    if rent > income * 0.6:
        return "Suspicious: Rent unusually high"

    if income < 300000 and investment > 100000:
        return "Suspicious: Low income but high investment"

    return "Looks Normal"