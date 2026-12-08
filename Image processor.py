from PIL import Image, ImageFilter, ImageEnhance
import os

def process():
    path = input("Image path (ex: photo.jpg): ")
    img = Image.open(path)
    print("\n1. Resize  2. Grayscale  3. Blur  4. Sharpen  5. Brightness  6. Rotate")
    ch = input("Choose: ")

    if ch=="1":
        w=int(input("Width: ")); h=int(input("Height: "))
        img = img.resize((w,h))
    elif ch=="2":
        img = img.convert("L")
    elif ch=="3":
        img = img.filter(ImageFilter.BLUR)
    elif ch=="4":
        img = img.filter(ImageFilter.SHARPEN)
    elif ch=="5":
        img = ImageEnhance.Brightness(img).enhance(1.5)
    elif ch=="6":
        img = img.rotate(90)

    img.save("output.jpg")
    print("Saved as output.jpg")
    img.show()

process()
