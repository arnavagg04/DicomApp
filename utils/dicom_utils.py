import numpy as np
import pydicom as dicom


def load_dicom(uploaded_file):
    
    ds = dicom.dcmread(uploaded_file)

    return ds


def get_pixel_array(ds):
    """
    STEP 1: Extract the image pixels from the DICOM object.

    """

    pixel_array = ds.pixel_array.astype(np.float32)
    return pixel_array
   

def get_patient_metadata(ds):
    """
    Extract important patient information from the DICOM dataset.
    """

    return {
        "Patient Name": str(ds.get("PatientName", "Unknown")),
        "Patient ID": str(ds.get("PatientID", "Unknown")),
        "Patient Sex": str(ds.get("PatientSex", "Unknown")),
        "Patient Age": str(ds.get("PatientAge", "Unknown")),
    }


def get_image_metadata(ds):
    """
    Extract important image-related information from the DICOM dataset.
    """

    return {
        "Rows": ds.get("Rows", ""),
        "Columns": ds.get("Columns", ""),
        "Modality": ds.get("Modality", ""),
        "Study Date": ds.get("StudyDate", ""),
        "Manufacturer": ds.get("Manufacturer", ""),
        "Window Width": ds.get("WindowWidth", "Not Available"),
        "Window Center": ds.get("WindowCenter", "Not Available"),
        "Rescale Slope": ds.get("RescaleSlope", 1),
        "Rescale Intercept": ds.get("RescaleIntercept", 0),
    }

def get_default_window_values(ds):
    """
    Read the recommended Window Width and Window Level
    from the DICOM file.

    If they are not present,
    return sensible defaults.
    """

    window_width = ds.get("WindowWidth", 400)
    window_level = ds.get("WindowCenter", 40)

    # Some DICOM files store these values as MultiValue.
    if isinstance(window_width, dicom.multival.MultiValue):
        window_width = window_width[0]

    if isinstance(window_level, dicom.multival.MultiValue):
        window_level = window_level[0]

    return int(float(window_width)), int(float(window_level))    