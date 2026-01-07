import streamlit as st
from ethics_analyzer import analyze_ethics
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Ethics Violation Detector")

st.title("🧠 AI Ethics Violation Detection System")
st.write("Analyze AI project descriptions for ethical risks.")

user_text = st.text_area(
    "Enter AI Project Description",
    height=200,
    placeholder="Paste AI system description here..."
)

if st.button("Analyze"):
    if user_text.strip() == "":
        st.warning("Please enter some text.")
    else:
        results = analyze_ethics(user_text)

        categories = []
        scores = []

        for category, data in results.items():
            st.subheader(category)
            st.write("Risk Level:", data["level"])
            st.write("Risk Score:", f"{data['score']}%")

            if data["keywords"]:
                st.write("⚠️ Indicators:", ", ".join(data["keywords"]))
            else:
                st.write("✅ No major indicators found")

            categories.append(category)
            scores.append(data["score"])

        st.subheader("📊 Risk Visualization")
        fig, ax = plt.subplots()
        ax.bar(categories, scores)
        ax.set_ylim(0, 100)
        ax.set_ylabel("Risk Score (%)")
        st.pyplot(fig)
# streamlit run app.py for run the project