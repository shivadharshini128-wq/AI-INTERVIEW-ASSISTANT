
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎯",
    layout="wide"
)

# Title
st.title("🎯 AI INTERVIEW ASSISTANT")
st.caption("Created by Shivadharshini")

st.markdown("---")

# API Key
try:
    client = Groq(
        api_key=st.secrets["GROQ_API_KEY"]
    )
except Exception:
    st.error("Groq API key is missing. Check Streamlit Secrets.")
    st.stop()

# Sidebar
st.sidebar.title("Interview Settings")

role = st.sidebar.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Data Analyst",
        "Full Stack Developer",
        "Java Developer",
        "Software Engineer"
    ]
)

level = st.sidebar.selectbox(
    "Experience Level",
    ["Fresher", "Intermediate", "Experienced"]
)

# Tabs
tab1, tab2, tab3 = st.tabs([
    "Interview Questions",
    "AI Answers",
    "Extra Interview Tips"
])

# AI function
def generate_response(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are an experienced technical interviewer with 10 years of experience. Give clear, accurate and helpful answers."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content


# Tab 1
with tab1:

    st.header("📝 Interview Questions")

    if st.button("Generate Interview Questions"):

        with st.spinner("Generating questions..."):

            prompt = f"""
            Generate 5 important technical interview
            questions for a {role} with {level} level experience.
            Include beginner to advanced questions.
            """

            result = generate_response(prompt)

            st.success("Questions Generated!")
            st.write(result)


# Tab 2
with tab2:

    st.header("💡 AI Interview Answers")

    question = st.text_area(
        "Enter your interview question"
    )

    if st.button("Generate Answer"):

        if question.strip():

            with st.spinner("Generating answer..."):

                prompt = f"""
                Provide a detailed interview answer
                for a {role} position.

                Experience level: {level}

                Question: {question}

                Give an easy-to-understand answer
                with an example.
                """

                result = generate_response(prompt)

                st.write(result)

        else:
            st.warning("Please enter a question.")


# Tab 3
with tab3:

    st.header("⭐ Extra Interview Tips")

    if st.button("Generate Interview Tips"):

        with st.spinner("Generating tips..."):

            prompt = f"""
            Give 10 useful interview preparation tips
            for a {role} candidate with {level} experience.
            Include communication, technical preparation,
            confidence and HR interview tips.
            """

            result = generate_response(prompt)

            st.write(result)

st.markdown("---")

st.caption("AI Interview Assistant | Created by Shivadharshini")





        
      
                  
                     
                     
