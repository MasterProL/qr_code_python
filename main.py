# Import the necessary libraries For QR CODE


import qrcode



# Create a QR Code object

url = input("Enter the URL or text to generate QR Code: ").strip()
file_path = "\\Desktop\\qr_code\\qrcode.png"                        # Specify the file path to save the QR code image. That was the for Linux system. For Windows, you can use the following path: "C:\\Users\\YourUsername\\Desktop\\qr_code\\qrcode.png"


qr = qrcode.QRCode()

qr.add_data(url)


img = qr.make_image()

img.save(file_path)

print(f"QR Code generated and saved at: {file_path}")

