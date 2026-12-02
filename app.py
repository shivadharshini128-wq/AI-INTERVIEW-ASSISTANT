import streamlit as st
from groq import Groq
st.set_page_config(page_title = "ai_interview_assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by shivadharshini")
role = st.selectbox("Job role",["Python developer","Data Analyst","Full stack developer"])
key = st.secrets["GROOQ_API_KEY"]
client = Groq(api_key = key)
prompt = "Generate 5 interview questions for the role of"+ role      
if st.button("Generate response"):
      response = client.chat.completions.create(
        model ="openai/gpt-oss-20b",
        messages = [{"role":"system",
                     "content":"you are a 10 years experinced technical interview"},
                    {"role":"user","content":prompt}],
                     temperature =0.7)
                     output = response.choices[0].message.content
                     st.write(output)
                     
                     
