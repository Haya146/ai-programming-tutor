#app.py
import streamlit as st 
from tutor_chain import ask_ai
import uuid

st.title("AI Programming Tutor 🤖")

if 'messages' not in st.session_state:
    st.session_state.messages= []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# app.py
with st.sidebar:
    st.header("⚙️ Settings")
    
    language = st.selectbox("Language Focus", 
                ["General","Python","JavaScript","SQL"])
    
    st.divider()
    
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())  # reset memory
        st.rerun()
    
    st.divider()
    st.markdown("### 💡 Try asking:")
    st.markdown("- *Explain decorators in Python*")
    st.markdown("- *Quiz me on OOP concepts*")
    st.markdown("- *Review my code*")

user_input = st.chat_input("Ask something...")

if user_input: 
    st.chat_message("user").write(user_input)
    
    st.session_state.messages.append({
        "role":"user",
        "content":user_input
    })
    if 'session_id' not in st.session_state:
        import uuid
        st.session_state.session_id = str(uuid.uuid4())
    response = ask_ai(user_input, session_id=st.session_state.session_id)
    with st.chat_message("assistant"):
        response = st.write_stream(
            ask_ai(user_input,st.session_state.session_id)
        )
    
    
    st.session_state.messages.append({
        "role":"assistant",
        "content":response
    })