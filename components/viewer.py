import streamlit as st

#This code displays it on a streamlit webpage
def render_image(image):

    st.subheader("DICOM Image")

    st.image(
        image,
        width=950,
        clamp=True
    )
    