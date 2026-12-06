import streamlit as st
import pandas as pd
import joblib

# Load trained model and feature names
model = joblib.load("best_churn_model.pkl")
features = joblib.load("model_features.pkl")

st.title("Customer Churn Prediction")
st.write("Predict whether a telecom customer will leave.")

st.subheader("Customer Details")

# Numerical inputs
tenure = st.number_input("Tenure (months)", 0, 72, 12)
monthly_charges = st.number_input("Monthly Charges", 0.0, 200.0, 70.0)
total_charges = st.number_input("Total Charges", 0.0, 10000.0, 840.0)
senior_citizen = st.selectbox("Senior Citizen", [0, 1])

# Customer information
gender = st.selectbox("Gender", ["Female", "Male"])
partner = st.selectbox("Partner", ["No", "Yes"])
dependents = st.selectbox("Dependents", ["No", "Yes"])

# Phone services
phone_service = st.selectbox("Phone Service", ["No", "Yes"])

multiple_lines = "No phone service"
if phone_service == "Yes":
    multiple_lines = st.selectbox(
        "Multiple Lines", ["No", "Yes"]
    )

# Internet services
internet_service = st.selectbox(
    "Internet Service", ["DSL", "Fiber optic", "No"]
)

online_security = "No internet service"
online_backup = "No internet service"
device_protection = "No internet service"
tech_support = "No internet service"
streaming_tv = "No internet service"
streaming_movies = "No internet service"

if internet_service != "No":
    online_security = st.selectbox(
        "Online Security", ["No", "Yes"]
    )
    online_backup = st.selectbox(
        "Online Backup", ["No", "Yes"]
    )
    device_protection = st.selectbox(
        "Device Protection", ["No", "Yes"]
    )
    tech_support = st.selectbox(
        "Tech Support", ["No", "Yes"]
    )
    streaming_tv = st.selectbox(
        "Streaming TV", ["No", "Yes"]
    )
    streaming_movies = st.selectbox(
        "Streaming Movies", ["No", "Yes"]
    )

# Contract and payment
contract = st.selectbox(
    "Contract", ["Month-to-month", "One year", "Two year"]
)

paperless_billing = st.selectbox(
    "Paperless Billing", ["No", "Yes"]
)

payment_method = st.selectbox(
    "Payment Method",
    [
        "Bank transfer (automatic)",
        "Credit card (automatic)",
        "Electronic check",
        "Mailed check"
    ]
)

# Create feature dictionary
data = {
    "SeniorCitizen": senior_citizen,
    "tenure": tenure,
    "MonthlyCharges": monthly_charges,
    "TotalCharges": total_charges,

    "gender_Male": int(gender == "Male"),
    "Partner_Yes": int(partner == "Yes"),
    "Dependents_Yes": int(dependents == "Yes"),

    "PhoneService_Yes": int(phone_service == "Yes"),

    "MultipleLines_No phone service":
        int(multiple_lines == "No phone service"),
    "MultipleLines_Yes":
        int(multiple_lines == "Yes"),

    "InternetService_Fiber optic":
        int(internet_service == "Fiber optic"),
    "InternetService_No":
        int(internet_service == "No"),

    "OnlineSecurity_No internet service":
        int(online_security == "No internet service"),
    "OnlineSecurity_Yes":
        int(online_security == "Yes"),

    "OnlineBackup_No internet service":
        int(online_backup == "No internet service"),
    "OnlineBackup_Yes":
        int(online_backup == "Yes"),

    "DeviceProtection_No internet service":
        int(device_protection == "No internet service"),
    "DeviceProtection_Yes":
        int(device_protection == "Yes"),

    "TechSupport_No internet service":
        int(tech_support == "No internet service"),
    "TechSupport_Yes":
        int(tech_support == "Yes"),

    "StreamingTV_No internet service":
        int(streaming_tv == "No internet service"),
    "StreamingTV_Yes":
        int(streaming_tv == "Yes"),

    "StreamingMovies_No internet service":
        int(streaming_movies == "No internet service"),
    "StreamingMovies_Yes":
        int(streaming_movies == "Yes"),

    "Contract_One year":
        int(contract == "One year"),
    "Contract_Two year":
        int(contract == "Two year"),

    "PaperlessBilling_Yes":
        int(paperless_billing == "Yes"),

    "PaymentMethod_Credit card (automatic)":
        int(payment_method == "Credit card (automatic)"),
    "PaymentMethod_Electronic check":
        int(payment_method == "Electronic check"),
    "PaymentMethod_Mailed check":
        int(payment_method == "Mailed check"),

    "TenureGroup_13-24 months":
        int(13 <= tenure <= 24),
    "TenureGroup_25-48 months":
        int(25 <= tenure <= 48),
    "TenureGroup_49-72 months":
        int(49 <= tenure <= 72)
}

# Arrange features in the exact training order
input_data = pd.DataFrame([data])
input_data = input_data.reindex(
    columns=features, fill_value=0
)

# Prediction
if st.button("Predict Churn"):

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("Customer is likely to Churn!")
    else:
        st.success("Customer is likely to Stay!")

    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(input_data)[0][1]
        st.write(
            f"Churn Probability: {probability * 100:.2f}%"
        )
        st.progress(float(probability))

# Dashboard Section

st.divider()

st.title("Customer Churn Analytics Dashboard")

st.subheader("Customer Information")

# Load customer dataset
df = pd.read_csv("Data/cleaned_customer_churn.csv")

# Key Performance Indicators
col1, col2, col3 = st.columns(3)

total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()
retained_customers = total_customers - churned_customers

with col1:
    st.metric("Total Customers", total_customers)

with col2:
    st.metric("Churned Customers", churned_customers)

with col3:
    st.metric("Retained Customers", retained_customers)

# Churn distribution
st.subheader("Customer Churn Distribution")

churn_counts = df["Churn"].value_counts()

st.bar_chart(churn_counts)

# Churn by Contract
st.subheader("Churn by Contract Type")

contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"]
)

st.bar_chart(contract_churn)

# Monthly Charges Analysis
st.subheader("Monthly Charges Analysis")

st.line_chart(
    df.groupby("Churn")["MonthlyCharges"].mean()
)