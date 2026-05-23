import streamlit as st

class SidebarUI:

    @staticmethod
    def render():

        with st.sidebar:

            st.header("📄 Upload PDFs")

            uploaded_files = st.file_uploader(
                "Choose PDF files",
                type="pdf",
                accept_multiple_files=True
            )

            st.markdown("---")

            clear_chat = st.button(
                "🗑 Clear Chat"
            )

            return (
                uploaded_files,
                clear_chat
            )