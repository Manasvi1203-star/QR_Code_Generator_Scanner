
import qrcode
from PIL import Image


def generate_qr(data):
    """
    Generate a QR code using the given text or URL.
    """

    # Check whether input is empty
    if not data.strip():
        raise ValueError("Please enter some text or URL.")

    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )

    # Add information to QR code
    qr.add_data(data)

    # Automatically adjust QR code size
    qr.make(fit=True)

    # Generate QR image
    qr_image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    return qr_image


def save_qr(qr_image, filename):
    """
    Save the generated QR code as a PNG image.
    """

    qr_image.save(filename)

    return filename
