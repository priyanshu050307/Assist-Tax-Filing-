def recommend(income, investment, rent):

    suggestions = []

    # Investment suggestion
    if investment < 150000:
        suggestions.append("Increase 80C investment to reduce tax")

    # Rent suggestion
    if rent < income * 0.1:
        suggestions.append("You may not be utilizing HRA benefits")

    # High income suggestion
    if income > 1000000:
        suggestions.append("Consider ELSS or tax-saving mutual funds")

    if not suggestions:
        return ["Your tax planning looks good"]

    return suggestions