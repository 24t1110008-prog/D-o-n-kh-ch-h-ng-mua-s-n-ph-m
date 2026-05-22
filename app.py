import streamlit as st

# Title

st.title("🛒 Customer Purchase Prediction")

st.write(
    "Ứng dụng AI dự đoán khách hàng có mua sản phẩm hay không"
)

# Inputs

age = st.slider("Age", 18, 60, 25)

income = st.slider("Income (million)", 5, 50, 15)

online_time = st.slider("Online Time (hours)", 0.5, 8.0, 2.0)

product_views = st.slider("Product Views", 1, 20, 5)

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

# Predict

if st.button("🔍 Predict"):

    score = (
        income * 0.3
        + online_time * 2
        + product_views * 0.8
    )

    st.subheader("Prediction Result")

    if score >= 18:
        st.success("✅ Customer Will Buy")
    else:
        st.error("❌ Customer Will Not Buy")