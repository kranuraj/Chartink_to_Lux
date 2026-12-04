# Generates the extension logo: a white four-pointed spark on a purple gradient tile.
from PIL import Image, ImageDraw
S = 1024
def logo():
    grad = Image.new("RGBA", (S, S))
    g = ImageDraw.Draw(grad)
    for i in range(S * 2):  # diagonal gradient: #8B5CF6 -> #4C1D95
        t = i / (S * 2)
        c = tuple(int(a + (b - a) * t) for a, b in zip((139, 92, 246), (76, 29, 149))) + (255,)
        g.line([(i, 0), (0, i)], fill=c, width=2)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S-1, S-1], radius=230, fill=255)
    img.paste(grad, (0, 0), mask)
    ImageDraw.Draw(img).polygon([(512, 180), (620, 404), (844, 512), (620, 620),
                                 (512, 844), (404, 620), (180, 512), (404, 404)], fill="white")
    return img
big = logo()
for s in (16, 32, 48, 128, 512):
    big.resize((s, s), Image.LANCZOS).save(f"extension/icons/icon{s}.png")
