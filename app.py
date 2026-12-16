
import streamlit as st
from groq import Groq

st.set_page_config(page_title="ai_interview_assist")

st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Shivadharshini")

role = st.selectbox(
    "Job role",
    ["Python developer", "Data Analyst", "Full stack developer"]
)

key = st.secrets["GROQ_API_KEY"]

client = Groq(api_key=key)

prompt = "Generate 5 interview questions for the role of " + role

if st.button("Generate response"):

    with st.spinner("Generating interview questions..."):

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a technical interviewer with 10 years of experience."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        output = response.choices[0].message.content

        st.write(output)

 
      
                  
                     
                     
