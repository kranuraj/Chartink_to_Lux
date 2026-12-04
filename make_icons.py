# Generates the extension logo: blue gradient tile with a bold white "L" whose foot rises like a chart.
from PIL import Image, ImageDraw
S = 1024
def logo():
    grad = Image.new("RGBA", (S, S))
    g = ImageDraw.Draw(grad)
    for i in range(S * 2):  # diagonal gradient: #3B82F6 -> #1E3A8A
        t = i / (S * 2)
        c = (int(59 + (30-59)*t), int(130 + (58-130)*t), int(246 + (138-246)*t), 255)
        g.line([(i, 0), (0, i)], fill=c, width=2)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S-1, S-1], radius=230, fill=255)
    img.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(img)
    w = 150
    # vertical stem of the L
    d.rounded_rectangle([300, 210, 300 + w, 800], radius=w//2, fill="white")
    # foot of the L rising to the right, like an uptrend
    d.line([(375, 725), (560, 725), (760, 520)], fill="white", width=w, joint="curve")
    d.ellipse([375 - w//2, 725 - w//2, 375 + w//2, 725 + w//2], fill="white")
    # arrow head
    d.polygon([(840, 420), (660, 470), (800, 610)], fill="white")
    return img
big = logo()
for s in (16, 32, 48, 128, 512):
    big.resize((s, s), Image.LANCZOS).save(f"extension/icons/icon{s}.png")
