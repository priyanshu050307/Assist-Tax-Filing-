def suggest(income, investment):
    if investment < 150000:
        return "Increase 80C investment to save tax"
    elif income > 1000000:
        return "Consider ELSS or tax-saving options"
    else:
        return "Tax planning looks fine"