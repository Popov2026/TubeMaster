# Dessine tubemaster.ico (Pillow) : carré rouge, triangle de lecture, pastille « télécharger ».
import os
from PIL import Image, ImageDraw

def draw(size):
    n = size * 8
    u = n / 256
    mask = Image.new("L", (n, n), 0)
    ImageDraw.Draw(mask).rounded_rectangle([8*u, 8*u, 248*u, 248*u], radius=54*u, fill=255)
    grad = Image.new("RGBA", (1, n))
    for y in range(n):
        t = y / n
        grad.putpixel((0, y), (int(255 - 50*t), int(78 - 56*t), int(78 - 44*t), 255))
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    im.paste(grad.resize((n, n)), (0, 0), mask)
    d = ImageDraw.Draw(im)
    small = size <= 24                       # trop petit pour la pastille
    dx, dy = (0, 0) if small else (-14, -14)
    k = 1.15 if small else 1.0
    d.polygon([((128 + dx + x*k)*u, (128 + dy + y*k)*u) for x, y in ((-42, -66), (-42, 66), (70, 0))], fill="white")
    if not small:
        c = 190
        d.ellipse([(c-60)*u, (c-60)*u, (c+60)*u, (c+60)*u], fill="white")
        d.ellipse([(c-51)*u, (c-51)*u, (c+51)*u, (c+51)*u], fill=(30, 136, 229, 255))
        d.rectangle([(c-9)*u, (c-31)*u, (c+9)*u, (c+4)*u], fill="white")
        d.polygon([((c-27)*u, (c-1)*u), ((c+27)*u, (c-1)*u), (c*u, (c+30)*u)], fill="white")
    return im.resize((size, size), Image.LANCZOS)

sizes = [16, 20, 24, 32, 40, 48, 64, 128, 256]
ims = [draw(s) for s in sizes]
here = os.path.dirname(os.path.abspath(__file__))
ims[-1].save(os.path.join(here, "tubemaster.ico"), sizes=[(s, s) for s in sizes], append_images=ims[:-1])
