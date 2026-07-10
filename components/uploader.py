import streamlit as st


def render_uploader():

    uploaded_file = st.file_uploader("Upload DICOM File",type=["dcm"])

    return uploaded_file