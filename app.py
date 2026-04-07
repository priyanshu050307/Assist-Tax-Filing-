import streamlit as st
import joblib
from tax_engine import calculate_tax
from recommendation import recommend

# Load model
model = joblib.load("anomaly_model.pkl")

st.title("💰 AI Tax Assistant")

income = st.number_input("Enter Income", min_value=0)
investment = st.number_input("80C Investment", min_value=0)
rent = st.number_input("Rent", min_value=0)

if st.button("Analyze"):

    # Tax calculation
    taxable_income = income - investment
    tax = calculate_tax(taxable_income)

    st.subheader("📊 Tax Calculation")
    st.write("Taxable Income:", taxable_income)
    st.write("Estimated Tax:", tax)

    # ML Prediction
    prediction = model.predict([[income, investment, rent]])

    st.subheader("🚨 Anomaly Detection")

    if prediction[0] == -1:
        st.error("⚠️ Suspicious Data Detected")
    else:
        st.success("✅ Data Looks Normal")

    # Recommendations
    st.subheader("💡 Recommendations")

    suggestions = recommend(income, investment, rent)

    for s in suggestions:
        st.write("👉", s)