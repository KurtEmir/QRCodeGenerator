import qrcode
userData = input("Enter your website url to generate qr code:")
img = qrcode.make(userData)
type(img)  # qrcode.image.pil.PilImage
img.save("test.png")