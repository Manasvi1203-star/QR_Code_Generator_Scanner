
from generator import generate_qr, save_qr

# Generate QR code
image = generate_qr("Hello World")

# Save QR code
save_qr(image, "generated_qr/test_qr.png")

print("QR Code generated successfully!")
