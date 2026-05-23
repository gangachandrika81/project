import streamlit as st

class Styles:

    @staticmethod
    def load_css():

        st.markdown(
            """
<style>

.stApp {
    background: linear-gradient(
        to right,
        #0f172a,
        #1e293b
    );
    color: white;
}

h1 {
    text-align: center;
    color: #38bdf8;
}

.stButton button {
    width: 100%;
    border-radius: 10px;
}

</style>
            """,
            unsafe_allow_html=True
        )