# Gera os icones do app a partir de logo.png (raiz do repo)
from PIL import Image, ImageDraw
import os
logo = Image.open("logo.png").convert("RGB")
w, h = logo.size
# recorta a regiao central da logo
crop = logo.crop((int(w*0.05), int(h*0.22), int(w*0.95), int(h*0.68)))
sizes = {"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}
for dens, size in sizes.items():
    d = f"app/res/mipmap-{dens}"; os.makedirs(d, exist_ok=True)
    icon = Image.new("RGB", (size, size), (233,30,99))
    c = crop.copy(); c.thumbnail((size, size))
    icon.paste(c, ((size-c.width)//2, (size-c.height)//2))
    icon.save(f"{d}/ic_launcher.png")
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0,0,size,size), fill=255)
    rnd = Image.new("RGBA", (size, size), (0,0,0,0))
    rnd.paste(icon, (0,0), mask)
    rnd.save(f"{d}/ic_launcher_round.png")
os.makedirs("app/res/drawable", exist_ok=True)
fg = Image.new("RGBA", (432,432), (0,0,0,0))
c = crop.copy(); c.thumbnail((380,380))
fg.paste(c, ((432-c.width)//2, (432-c.height)//2))
fg.save("app/res/drawable/ic_launcher_foreground.png")
print("icones gerados")
