# Generates the extension icons: dark rounded tile, gold candlesticks and a rising line.
from PIL import Image, ImageDraw
S = 512
def tile(size):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # vertical gradient background
    grad = Image.new("RGBA", (S, S))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        t = y / S
        gd.line([(0, y), (S, y)], fill=(int(20 + 10*t), int(24 + 6*t), int(48 - 14*t), 255))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S-1, S-1], radius=112, fill=255)
    img.paste(grad, (0, 0), mask)
    gold, green, red = (245, 184, 46), (34, 197, 94), (239, 68, 68)
    # candles: (x, wick_top, wick_bot, body_top, body_bot, color)
    candles = [(130, 300, 420, 330, 395, red), (230, 220, 380, 250, 345, green), (330, 150, 320, 180, 280, green)]
    for x, wt, wb, bt, bb, c in candles:
        d.line([(x, wt), (x, wb)], fill=c, width=14)
        d.rounded_rectangle([x-34, bt, x+34, bb], radius=10, fill=c)
    # rising gold arrow line
    pts = [(80, 380), (190, 290), (280, 320), (420, 130)]
    d.line(pts, fill=gold, width=30, joint="curve")
    d.polygon([(440, 100), (370, 125), (430, 185)], fill=gold)
    return img.resize((size, size), Image.LANCZOS)
for s in (16, 32, 48, 128):
    tile(s).save(f"extension/icons/icon{s}.png")
tile(512).save("extension/icons/icon512.png")
