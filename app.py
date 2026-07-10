import streamlit as st

from components.uploader import render_uploader
from components.metadata import (
    render_patient_metadata,
    render_image_metadata,
)
from annotations.canvas import render_annotation_canvas

from components.sidebar import (
    render_sidebar,
    render_slice_selector,
)

from utils.image_processing import (
    apply_rescale,
    apply_windowing,
    apply_brightness_contrast,
    apply_zoom,
)

from utils.dicom_utils import (
    load_dicom,
    get_pixel_array,
    get_patient_metadata,
    get_image_metadata,
    get_default_window_values,
)

st.set_page_config(
    page_title="DICOM Annotation App",
    layout="wide"
)

st.title("🩻 DICOM / Radiology Annotation Application")

# ----------------------------------------------------
# Sidebar Controls

window_width, window_level, brightness, contrast, zoom, drawing_tool, stroke_width, stroke_color, fill_color = render_sidebar()
    


uploaded_file = render_uploader()

if uploaded_file is not None:

    try:

        # ----------------------------
        # Load DICOM
        # ----------------------------

        ds = load_dicom(uploaded_file)

        default_ww, default_wl = get_default_window_values(ds)

        if st.session_state.ww_input is None:
            st.session_state.ww_input = default_ww
            st.session_state.ww_slider = default_ww

        if st.session_state.wl_input is None:
            st.session_state.wl_input = default_wl
            st.session_state.wl_slider = default_wl

        # ----------------------------
        # Original Pixel Data
        # ----------------------------

        pixel_array = get_pixel_array(ds)

        if pixel_array.ndim == 3:

            num_slices = pixel_array.shape[0]

            slice_index = render_slice_selector(num_slices)

            pixel_array = pixel_array[slice_index]

        # ----------------------------
        # Image Processing
        # ----------------------------

        pixel_array = apply_rescale(ds, pixel_array)

        image = apply_windowing(
            pixel_array,
            window_width,
            window_level,
        )

        image = apply_brightness_contrast(
            image,
            brightness,
            contrast,
        )

        image = apply_zoom(
            image,
            zoom,
        )

        # ----------------------------
        # Metadata
        # ----------------------------

        patient_metadata = get_patient_metadata(ds)
        image_metadata = get_image_metadata(ds)

        # =====================================================
        # Reference Section
        # =====================================================

        st.divider()
        st.header("📄 Reference View")

        image_col, metadata_col = st.columns([3, 2])

        with image_col:

            st.subheader("Original DICOM Image")

            st.image(
                image,
                clamp=True,
                use_container_width=True,
            )

        with metadata_col:

            with st.expander("👤 Patient Information", expanded=True):
                render_patient_metadata(patient_metadata)

            with st.expander("🩻 Image Information", expanded=True):
                render_image_metadata(image_metadata)

        # =====================================================
        # Annotation Workspace
        # =====================================================

        st.divider()

        st.header("✏️ Annotation Workspace")

        canvas_result = render_annotation_canvas(
            image_array=image,
            drawing_tool=drawing_tool,
            stroke_width=stroke_width,
            stroke_color=stroke_color,
            fill_color=fill_color,
        )

        if canvas_result.json_data is not None:

            with st.expander("Annotation JSON", expanded=False):

                st.json(canvas_result.json_data)

    except Exception as error:

        st.error(f"Unable to read DICOM file.\n\n{error}")

else:

    st.info("Please upload a DICOM file to continue.")