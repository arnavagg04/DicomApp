import pandas as pd
import streamlit as st


def render_patient_metadata(patient_data):
    """
    Display patient-related metadata.
    """

    patient_df = pd.DataFrame(
        patient_data.items(),
        columns=["Field", "Value"]
    )

    st.table(patient_df)


def render_image_metadata(image_data):
    """
    Display image-related metadata.
    """

    image_df = pd.DataFrame(
        image_data.items(),
        columns=["Field", "Value"]
    )

    st.table(image_df)