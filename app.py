import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="AI Research Proposal Generator",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI Research Title, Abstract & Keyword Generator")
st.write("Enter a rough project idea and domain to generate a structured academic research proposal.")

# Load API key from Streamlit Secrets if deployed, otherwise ask in sidebar
api_key = st.secrets.get("GEMINI_API_KEY") if "GEMINI_API_KEY" in st.secrets else None
if not api_key:
    api_key = st.sidebar.text_input("Enter your Gemini API Key:", type="password")

# User Inputs
idea = st.text_area(
    "Project Idea (2–3 lines):",
    placeholder="e.g., Detect fake news articles on social media using machine learning and natural language processing."
)

domain = st.selectbox(
    "Select Domain:",
    ["AI / Machine Learning", "IoT", "Web Development", "Cybersecurity", "Data Science", "Other"]
)

# Generate Button
if st.button("Generate Research Proposal", type="primary"):
    if not api_key:
        st.error("Please add your Gemini API Key in the sidebar or Streamlit Secrets.")
    elif not idea.strip():
        st.warning("Please enter a short project idea first.")
    else:
        with st.spinner("Generating your research proposal..."):
            try:
                client = genai.Client(api_key=api_key)
                prompt = f"""
                Act as an academic research advisor. Convert the following rough project idea into a structured research proposal.

                Project Idea: {idea}
                Domain: {domain}

                Format the response strictly with these 5 Markdown headings:

                ### 1. Title Options
                Provide 3 formal academic title options as a numbered list.

                ### 2. Abstract
                Write a 150–200 word academic abstract covering the background, proposed methodology, and expected impact.

                ### 3. Keywords
                Provide 5 relevant research keywords separated by commas.

                ### 4. Objectives
                Provide 3 clear research objectives as bullet points.

                ### 5. Future Enhancements
                Provide 3 possible future enhancements as bullet points.
                """

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                st.success("Generated successfully!")
                st.markdown(response.text)

            except Exception as e:
                st.error(f"Error: {e}")