import streamlit as st
from recommender import recommend_safe

# ADD HERE (top only)
st.set_page_config(page_title="Recommendation System", page_icon="🛒", layout="wide")

# Title (custom)
st.markdown("<h1 style='font-size:36px;'>🛒 Smart Product Recommendation System</h1>", unsafe_allow_html=True)

# Rest of your code
st.markdown("Get personalized product suggestions instantly")

st.markdown("### 🔍 Enter User ID")
user_id = st.number_input("User ID", step=1, min_value=1)

if st.button("✨ Get Recommendations"):
    with st.spinner("Generating recommendations..."):
        results = recommend_safe(user_id)

    if len(results) == 0:
        st.warning("⚠️ No recommendations found for this user")
    else:
        st.success("✅ Recommendations generated successfully!")

        st.markdown("### 🎯 Recommended Products")

        cols = st.columns(2)

        for i, item in enumerate(results):
            with cols[i % 2]:
                st.info(f"🛍️ Product ID: {item}")