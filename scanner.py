
import cv2

# Try importing pyzbar
try:
    from pyzbar.pyzbar import decode
except Exception:
    decode = None


def scan_image(image_path):
    """
    Scan and decode QR codes from an uploaded image.
    """

    # Read the selected image
    image = cv2.imread(image_path)

    if image is None:
        return "Unable to open the selected image."

    # Try scanning using pyzbar
    if decode is not None:
        try:
            results = decode(image)

            if results:
                scanned_data = []

                for result in results:
                    data = result.data.decode(
                        "utf-8",
                        errors="replace"
                    )

                    scanned_data.append(data)

                return "\n".join(scanned_data)

        except Exception:
            pass

    # Use OpenCV as a fallback
    detector = cv2.QRCodeDetector()

    # Detect multiple QR codes
    success, decoded_info, points, _ = (
        detector.detectAndDecodeMulti(image)
    )

    if success:
        valid_results = [
            data for data in decoded_info if data
        ]

        if valid_results:
            return "\n".join(valid_results)

    # Try detecting a single QR code
    data, points, _ = detector.detectAndDecode(image)

    if data:
        return data

    return "No QR code detected in this image."


def scan_webcam():
    """
    Scan QR codes using the computer webcam.
    """

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        camera.release()
        return "Unable to access the webcam."

    detector = cv2.QRCodeDetector()

    scanned_data = []

    print("Webcam scanner started.")
    print("Press Q to stop scanning.")

    try:
        while True:

            success, frame = camera.read()

            if not success:
                break

            # Detect and decode QR code
            data, points, _ = detector.detectAndDecode(frame)

            if data:

                if data not in scanned_data:
                    scanned_data.append(data)

                cv2.putText(
                    frame,
                    "QR Code Detected",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

            # Display webcam window
            cv2.imshow(
                "QR Code Scanner - Press Q to Exit",
                frame
            )

            # Press Q to exit
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()

    if scanned_data:
        return "\n".join(scanned_data)

    return "No QR code detected."
