import streamlit as st


# =====================================================
# Window Width Callbacks
# =====================================================

def update_ww_from_input():
    st.session_state.ww_slider = st.session_state.ww_input


def update_ww_from_slider():
    st.session_state.ww_input = st.session_state.ww_slider


# =====================================================
# Window Level Callbacks
# =====================================================

def update_wl_from_input():
    st.session_state.wl_slider = st.session_state.wl_input


def update_wl_from_slider():
    st.session_state.wl_input = st.session_state.wl_slider


# =====================================================
# Brightness Callbacks
# =====================================================

def update_brightness_from_input():
    st.session_state.brightness_slider = st.session_state.brightness_input


def update_brightness_from_slider():
    st.session_state.brightness_input = st.session_state.brightness_slider


# =====================================================
# Contrast Callbacks
# =====================================================

def update_contrast_from_input():
    st.session_state.contrast_slider = st.session_state.contrast_input


def update_contrast_from_slider():
    st.session_state.contrast_input = st.session_state.contrast_slider


# =====================================================
# Zoom Callbacks
# =====================================================

def update_zoom_from_input():
    st.session_state.zoom_slider = st.session_state.zoom_input


def update_zoom_from_slider():
    st.session_state.zoom_input = st.session_state.zoom_slider


# =====================================================
# Slice Selector
# =====================================================

def render_slice_selector(num_slices):

    with st.sidebar.expander("🧩 Slice Navigation", expanded=True):

        slice_index = st.slider(
            "Slice",
            min_value=0,
            max_value=num_slices - 1,
            value=0,
            step=1,
        )

        st.caption(f"Showing slice {slice_index + 1} of {num_slices}")

    return slice_index


# =====================================================
# Image Controls
# =====================================================

def render_image_controls():

    with st.sidebar.expander("🖼️ Image Viewer Controls", expanded=True):

        # Window Width
        st.subheader("Window Width")

        st.number_input(
            "Enter Window Width",
            min_value=1,
            max_value=4000,
            key="ww_input",
            on_change=update_ww_from_input,
        )

        st.slider(
            "Adjust Window Width",
            min_value=1,
            max_value=4000,
            key="ww_slider",
            on_change=update_ww_from_slider,
        )

        st.divider()

        # Window Level
        st.subheader("Window Level")

        st.number_input(
            "Enter Window Level",
            min_value=-1000,
            max_value=3000,
            key="wl_input",
            on_change=update_wl_from_input,
        )

        st.slider(
            "Adjust Window Level",
            min_value=-1000,
            max_value=3000,
            key="wl_slider",
            on_change=update_wl_from_slider,
        )

        st.divider()

        # Brightness
        st.subheader("Brightness")

        st.number_input(
            "Enter Brightness",
            min_value=-100,
            max_value=100,
            key="brightness_input",
            on_change=update_brightness_from_input,
        )

        st.slider(
            "Adjust Brightness",
            min_value=-100,
            max_value=100,
            key="brightness_slider",
            on_change=update_brightness_from_slider,
        )

        st.divider()

        # Contrast
        st.subheader("Contrast")

        st.number_input(
            "Enter Contrast",
            min_value=-100,
            max_value=100,
            key="contrast_input",
            on_change=update_contrast_from_input,
        )

        st.slider(
            "Adjust Contrast",
            min_value=-100,
            max_value=100,
            key="contrast_slider",
            on_change=update_contrast_from_slider,
        )

        st.divider()

        # Zoom
        st.subheader("Zoom (%)")

        st.number_input(
            "Enter Zoom",
            min_value=25,
            max_value=400,
            key="zoom_input",
            on_change=update_zoom_from_input,
        )

        st.slider(
            "Adjust Zoom",
            min_value=25,
            max_value=400,
            key="zoom_slider",
            on_change=update_zoom_from_slider,
        )

    return (
        st.session_state.ww_slider,
        st.session_state.wl_slider,
        st.session_state.brightness_slider,
        st.session_state.contrast_slider,
        st.session_state.zoom_slider,
    )


# =====================================================
# Annotation Controls
# =====================================================

def render_annotation_controls():

    with st.sidebar.expander("✏️ Annotation Tools", expanded=True):

        drawing_tool = st.selectbox(
            "Drawing Tool",
            [
                "Rectangle",
                "Circle",
                "Line",
                "Free Draw",
            ],
        )

        stroke_width = st.slider(
            "Stroke Width",
            min_value=1,
            max_value=10,
            value=2,
        )

        stroke_color = st.color_picker(
            "Stroke Color",
            "#FF0000",
        )

        fill_color = st.color_picker(
            "Fill Color",
            "#FFA500",
        )

    return (
        drawing_tool,
        stroke_width,
        stroke_color,
        fill_color,
    )


# =====================================================
# Main Sidebar
# =====================================================

def render_sidebar():

    st.sidebar.title("DICOM Annotation App")

    defaults = {
        "ww_input": 400,
        "ww_slider": 400,
        "wl_input": 40,
        "wl_slider": 40,
        "brightness_input": 0,
        "brightness_slider": 0,
        "contrast_input": 0,
        "contrast_slider": 0,
        "zoom_input": 100,
        "zoom_slider": 100,
    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value

    ww, wl, brightness, contrast, zoom = render_image_controls()

    drawing_tool, stroke_width, stroke_color, fill_color = render_annotation_controls()

    return (
        ww,
        wl,
        brightness,
        contrast,
        zoom,
        drawing_tool,
        stroke_width,
        stroke_color,
        fill_color,
    )