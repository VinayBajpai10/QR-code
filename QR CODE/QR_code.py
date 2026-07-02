import qrcode

data = input("Enter the text or URL: ")
qr = qrcode.QRCode(
    version=1,
    box_size =1,
    border =5

)

qr.add_data(data)
qr.make(fit=True)

image = qr.make_image(fill_color="red", back_color="white")

file_name = input("Enter file name (without extension):")

image.save(file_name + ".png")

print("QR code generated successfully")