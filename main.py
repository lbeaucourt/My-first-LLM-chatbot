from src.crew import MyCrew
import os 
import tempfile

from src.utils import get_vectorstore_retriever, read_pdf

import streamlit as st

os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ['CREWAI_DISABLE_TELEMETRY'] = "true"

st.set_page_config(
    page_title="My first chatbot",
    page_icon="asset/logo.png",
    layout="wide"
)

if 'messages' not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "type": "text", "content": "Hello! How can I help you?"}]
if 'retriever' not in st.session_state:
    st.session_state.retriever = None

my_crew = MyCrew()

def main():
    # App header
    col1, col2, col3 = st.columns([5,1,5])
    with col2:
        st.image("asset/robot.png")#, width=True)        

    with col1:
        uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

    if uploaded_file is not None:
        # Save the uploaded file to a temp location on disk
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name

        st.success(f"'{uploaded_file.name}' uploaded successfully!")

        # Pass tmp_path to your existing document pipeline
        st.session_state.retriever = get_vectorstore_retriever(read_pdf(tmp_path))

        # Clean up the temp file when done
        os.unlink(tmp_path)

    # Display message history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"], text_alignment=("right" if message["role"] == "user" else "left"))

    # User input
    user_input = st.chat_input("Type your message here...")
    if user_input:
        # Write user_input
        with st.chat_message("user"):
            st.markdown(user_input, text_alignment="right")
        st.session_state.messages.append({"role": "user", "type": "text", "content": user_input})

        # Get info from documents
        context = "No document provided."
        if st.session_state.retriever is not None:
            documents = st.session_state.retriever.invoke(user_input)
            context = "\n\n".join(doc.page_content for doc in documents)

        # Run crew
        response_content = my_crew.crew().kickoff(
            inputs={
                "user_input": user_input,
                "discussion_history": "\n".join([f"{message['role']}: {message['content']}" for message in st.session_state.messages]),
                "context": context
                }
        )

        # Write llm answer
        with st.chat_message("assistant"):
            st.markdown(response_content.raw)
        st.session_state.messages.append({"role": "assistant", "type": "text", "content": response_content.raw})

if __name__ == "__main__":
    main()
