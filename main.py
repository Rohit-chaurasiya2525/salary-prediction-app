import streamlit as st
import pickle

# Page config
st.set_page_config(page_title="Salary Predictor", page_icon="💰", layout="wide")

# Load model
model = pickle.load(open("salary_model.pkl", "rb"))

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f4f6f9;
}
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #2c3e50;
}
.card {
    padding: 20px;
    border-radius: 15px;
    background-color: white;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">💰 Smart Salary Predictor</div>', unsafe_allow_html=True)
st.write("")

# Layout
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    cgpa = st.slider("📘 CGPA", 5.0, 10.0, 7.0)
    internships = st.slider("💼 Internships", 0, 5, 1)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    communication = st.slider("🗣️ Communication Skills", 1, 10, 5)
    st.markdown('</div>', unsafe_allow_html=True)

st.write("")

# Predict
if st.button("🚀 Predict Salary"):
    result = model.predict([[cgpa, internships, communication]])
    salary = result[0]

    st.subheader("📊 Salary Meter")
    progress = min(int(salary * 10), 100)
    st.progress(progress)

    st.success(f"💸 Estimated Salary: {salary:.2f} LPA")

    # Smart feedback
    if salary > 9:
        st.balloons()
        st.success("🔥 Excellent! Top Tier Candidate")
    elif salary > 6:
        st.info("👍 Good Profile! Keep improving")
    else:
        st.warning("⚠️ Improve skills for better salary")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit")