import streamlit as st
import tempfile

from ui.styles import Styles
from ui.sidebar import SidebarUI

from services.rag_service import (
    RAGService
)

from services.chat_service import (
    ChatService
)

# ==================================================
# PAGE CONFIG
# ==================================================
st.set_page_config(
    page_title="AI RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ==================================================
# LOAD CSS
# ==================================================
Styles.load_css()

# ==================================================
# TITLE
# ==================================================
st.title("🤖 AI RAG Chatbot")

st.markdown(
    "Enterprise Modular Hybrid RAG System"
)

# ==================================================
# SESSION STATE
# ==================================================
if "messages" not in st.session_state:

    st.session_state.messages = []

if "vector_db" not in st.session_state:

    st.session_state.vector_db = None

if "documents" not in st.session_state:

    st.session_state.documents = None

# ==================================================
# SIDEBAR
# ==================================================
uploaded_files, clear_chat = (
    SidebarUI.render()
)

# ==================================================
# CLEAR CHAT
# ==================================================
if clear_chat:

    st.session_state.messages = []

    st.session_state.vector_db = None

    st.session_state.documents = None

    st.rerun()

# ==================================================
# DISPLAY CHAT HISTORY
# ==================================================
for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )

# ==================================================
# PROCESS PDFs
# ==================================================
if (
    uploaded_files
    and st.session_state.vector_db is None
):

    with st.spinner(
        "Processing PDFs..."
    ):

        temp_paths = []

        for uploaded_file in uploaded_files:

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as tmp_file:

                tmp_file.write(
                    uploaded_file.read()
                )

                temp_paths.append(
                    tmp_file.name
                )

        # ------------------------------------------
        # PROCESS DOCUMENTS
        # ------------------------------------------
        vector_db, documents = (
            RAGService.process_documents(
                temp_paths
            )
        )

        # ------------------------------------------
        # SAVE SESSION STATE
        # ------------------------------------------
        st.session_state.vector_db = (
            vector_db
        )

        st.session_state.documents = (
            documents
        )

        st.success(
            "PDFs processed successfully"
        )

# ==================================================
# USER INPUT
# ==================================================
question = st.chat_input(
    "Ask something..."
)

# ==================================================
# CHATBOT
# ==================================================
if question:

    # ----------------------------------------------
    # SAVE USER MESSAGE
    # ----------------------------------------------
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # ----------------------------------------------
    # DISPLAY USER MESSAGE
    # ----------------------------------------------
    with st.chat_message("user"):

        st.markdown(question)

    # ----------------------------------------------
    # ASSISTANT RESPONSE
    # ----------------------------------------------
    with st.chat_message("assistant"):

        # ------------------------------------------
        # RAG MODE
        # ------------------------------------------
        if st.session_state.vector_db:

            history = str(
                st.session_state.messages
            )

            stream = (
                ChatService.generate_response(
                    vector_db=(
                        st.session_state.vector_db
                    ),
                    documents=(
                        st.session_state.documents
                    ),
                    question=question,
                    history=history
                )
            )

            response = st.write_stream(
                stream
            )

        # ------------------------------------------
        # NO PDF MODE
        # ------------------------------------------
        else:

            response = (
                "Please upload PDFs first."
            )

            st.markdown(response)

    # ----------------------------------------------
    # SAVE ASSISTANT RESPONSE
    # ----------------------------------------------
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })