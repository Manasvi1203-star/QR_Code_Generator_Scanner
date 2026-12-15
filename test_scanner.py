
from scanner import scan_image

# Scan the previously generated QR image
result = scan_image("generated_qr/test_qr.png")

print("Scanned Result:")
print(result)
