import streamlit as st
import uuid


if "conversations" not in st.session_state:
    st.session_state.conversations = {}  

if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = None

st.markdown(
        """
        <div style="text-align:center; margin-bottom:1rem;">
            <h3>How can I help you today?</h3>
            <p style="color:#9ca3af;">Start a conversation by asking a question about your documents.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

def start_new_chat():
    chat_id = str(uuid.uuid4())[:8]
    st.session_state.conversations[chat_id] = {
        "title": "New Chat",
        "messages": []
    }
    st.session_state.current_chat_id = chat_id
    return chat_id



if st.session_state.current_chat_id is None:
    start_new_chat()



with st.sidebar:
    
    

    if st.button(" New Conversation", use_container_width=True):
        start_new_chat()
        st.rerun()

    st.markdown("### Recent Chats")

    for cid, chat in st.session_state.conversations.items():
        label = chat["title"]
        if st.button(label, key=cid, use_container_width=True):
            st.session_state.current_chat_id = cid
            st.rerun()




chat_id = st.session_state.current_chat_id
chat_obj = st.session_state.conversations[chat_id]



for msg in chat_obj["messages"]:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])
    else:
        with st.chat_message("assistant"):
            st.write(msg["content"])



user_input = st.chat_input("Type your message...")

if user_input:

    chat_obj["messages"].append({"role": "user", "content": user_input})

    if chat_obj["title"] == "New Chat":
        chat_obj["title"] = user_input[:25] + "..."

    reply = "This is a mock assistant reply. The real LLM will replace this."

    chat_obj["messages"].append({"role": "assistant", "content": reply})

    st.rerun()
