import numpy as np
import streamlit as st
from PIL import Image

def apply_rescale(ds, pixel_array):
    """
    Convert stored pixel values into modality values.

    CT images usually require:

        Output = Pixel * Slope + Intercept

    If these tags don't exist,
    defaults are used.
    """

    slope = float(ds.get("RescaleSlope", 1))

    intercept = float(ds.get("RescaleIntercept", 0))

    return pixel_array * slope + intercept

def apply_windowing(pixel_array, window_width, window_level):
    """
    Anything below the floor becomes pure black.
    Anything above the ceiling becomes pure white.

    """

    # 1. Calculating the floor (darkest) and ceiling (brightest) values 
    floor_value = window_level - (window_width / 2)
    ceiling_value = window_level + (window_width / 2)

    # 2. Cutting off values outside this range 
    adjusted_pixels = np.clip(pixel_array, floor_value, ceiling_value)

    # 3. normalize and Scale the values to a percentage decimal between 0.0 and 1.0
    adjusted_pixels = (adjusted_pixels - floor_value) / (
        ceiling_value - floor_value
    )

    # 4. Turn that percentage into a regular 0-255 image pixel format
    final_image = (adjusted_pixels * 255.0).astype(np.uint8)

    return final_image

def apply_brightness_contrast(image, brightness, contrast):
    """
    Adjust brightness and contrast of an 8-bit image.

    Parameters
    ----------
    image : np.ndarray
        Image after windowing (0-255).

    brightness : int
        Range: -100 to 100

    contrast : int
        Range: -100 to 100
    """

    image = image.astype(np.float32)

    # Brightness adjustment
    image = image + brightness

    # Contrast adjustment
    contrast_factor = (259 * (contrast + 255)) / (255 * (259 - contrast))
    image = contrast_factor * (image - 128) + 128

    # Keep pixel values within displayable range
    image = np.clip(image, 0, 255)

    return image.astype(np.uint8) 

def apply_zoom(image, zoom_percent):
    """
    Resize the image according to the selected zoom percentage.

    Example:
        100 = Original size
        200 = Double size
        50  = Half size
    """

    if zoom_percent == 100:
        return image

    pil_image = Image.fromarray(image)

    width, height = pil_image.size  #extracts dimension of image and return tuple

    scale = zoom_percent / 100

    new_width = max(1, int(width * scale))  #so that pixels dont drop to zero
    new_height = max(1, int(height * scale))

    resized = pil_image.resize(
        (new_width, new_height),
        Image.Resampling.LANCZOS
    )

    return np.array(resized)