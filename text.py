import streamlit as st
from streamlit_drawable_canvas import st_canvas
from PIL import Image
import numpy as np

st.title("Image Annotation App")

# 1. Upload or load a background image
uploaded_file = st.file_uploader("Upload a background image (JPG/PNG)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # Open the image using Pillow
    bg_image = Image.open(uploaded_file)
    
    # Extract dimensions so the canvas matches the image perfectly
    img_width, img_height = bg_image.size
    
    st.write(f"Image loaded: {img_width}x{img_height} pixels")
    
    # 2. Render the canvas with the background image
    canvas_result = st_canvas(
        fill_color="rgba(255, 165, 0, 0.3)",  # Transparent orange for bounding boxes/highlights
        stroke_width=3,
        stroke_color="#FF0000",              # Red brush color
        background_image=bg_image,            # Pass the PIL Image directly here
        width=img_width,
        height=img_height,
        drawing_mode="rect",                  # Defaulting to rectangle boxes; change to "freedraw" if preferred
        update_streamlit=True,                # Set to True so data streams back to Python when the mouse is released
        key="annotation_canvas",
    )

    # 3. Save the canvas drawing combined with the background image
    if canvas_result.image_data is not None:
        # Check if the user has actually drawn any annotations
        if np.any(canvas_result.image_data[:, :, 3] > 0): 
            # Convert canvas overlay to a PIL Image
            annotation_layer = Image.fromarray(canvas_result.image_data.astype('uint8'), 'RGBA')
            
            # Ensure the original image is in RGBA format to allow alpha compositing
            base_image = bg_image.convert("RGBA")
            
            # Composite (merge) the background image and the drawings together
            final_image = Image.alpha_composite(base_image, annotation_layer)
            
            # Convert back to RGB to drop the alpha channel for saving as JPEG/PNG cleanly
            final_image = final_image.convert("RGB")
            final_image.save("annotated_dicom_slice.png")
            
            st.success("Annotated image compiled and saved successfully as 'annotated_dicom_slice.png'!")