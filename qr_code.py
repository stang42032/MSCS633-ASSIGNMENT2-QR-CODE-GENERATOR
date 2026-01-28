# qr_code.py
import qrcode
import os
import platform
import subprocess

def generate_qr_code(url):
    # Create QR code object
    qr = qrcode.QRCode(
        version=1,  # controls the size of the QR code
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    # Create an image from the QR Code instance
    img = qr.make_image(fill_color="black", back_color="white")

    # Ensure 'output' folder exists
    output_folder = "output"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Save the QR code image
    filename = os.path.join(output_folder, "qr_code.png")
    img.save(filename)
    print(f"QR code saved as {filename}")

    # Automatically open the QR code image
    try:
        if platform.system() == "Windows":
            os.startfile(filename)  # Windows
        elif platform.system() == "Darwin":
            subprocess.run(["open", filename])  # macOS
        else:
            subprocess.run(["xdg-open", filename])  # Linux
    except Exception as e:
        print(f"Could not open the image automatically: {e}")

def main():
    print("=== QR Code Generator ===")
    url = input("Enter a URL: ")
    generate_qr_code(url)

if __name__ == "__main__":
    main()
