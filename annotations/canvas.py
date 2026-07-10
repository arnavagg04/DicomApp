from PIL import Image
import numpy as np
from streamlit_drawable_canvas import st_canvas

def render_annotation_canvas(
    image_array,
    drawing_tool,
    stroke_width,
    stroke_color,
    fill_color,
):
    """
    Display the processed DICOM image inside a drawable canvas.

    Parameters
    ----------
    image_array : numpy.ndarray
        Processed DICOM image after windowing.

    drawing_tool : str
        Tool selected from the sidebar.

    stroke_width : int
        Thickness of the annotation border.

    stroke_color : str
        Color of the annotation border.

    fill_color : str
        Fill color of the annotation.
    """

    # -----------------------------------------
    # Convert NumPy array to uint8 if necessary
    # -----------------------------------------

    if image_array.dtype != np.uint8:
        image_array = image_array.astype(np.uint8)

    # -----------------------------------------
    # Convert NumPy image into a PIL Image
    # -----------------------------------------

    background = Image.fromarray(image_array)

    # -----------------------------------------
    # Resize image for better annotation space
    # -----------------------------------------

    original_width, original_height = background.size

    display_width = 950

    scale = display_width / original_width

    display_height = int(original_height * scale)

    background = background.resize(
        (display_width, display_height),
        Image.Resampling.LANCZOS,
    )

    # -----------------------------------------
    # Translate UI names to canvas modes
    # -----------------------------------------

    mode_map = {
        "Rectangle": "rect",
        "Circle": "circle",
        "Line": "line",
        "Free Draw": "freedraw",
    }

    drawing_mode = mode_map[drawing_tool]

    # -----------------------------------------
    # Create drawable canvas
    # -----------------------------------------

    canvas_result = st_canvas(

        background_image=background,

        drawing_mode=drawing_mode,

        stroke_width=stroke_width,

        stroke_color=stroke_color,

        fill_color=fill_color + "55",

        update_streamlit=True,

        width=display_width,

        height=display_height,

        key="annotation_canvas",
    )

    return canvas_result