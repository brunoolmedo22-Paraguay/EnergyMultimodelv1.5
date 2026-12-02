"""Evita a franja cinza nas bordas das imagens transparentes ao serem reescaladas (PowerPoint/LibreOffice):
os pixels 100 % transparentes recebem a cor do vizinho opaco mais próximo (dilatação), sem mudar a transparência.
Uso: python3 sangrar_png.py <pasta>"""
import sys, glob
import numpy as np
from PIL import Image

for f in glob.glob(sys.argv[1] + "/" + (sys.argv[2] if len(sys.argv) > 2 else "") + "*.png"):
    if f.endswith("_fundo.png"):
        continue
    im = Image.open(f)
    if im.mode != "RGBA":
        continue
    a = np.array(im)
    alpha = a[..., 3]
    vazio = alpha == 0
    if not vazio.any() or vazio.all():
        continue
    rgb = a[..., :3].astype(np.float32)
    ok = ~vazio
    for _ in range(6):
        if ok.all():
            break
        soma = np.zeros_like(rgb); cont = np.zeros(ok.shape, np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                m = np.roll(np.roll(ok, dy, 0), dx, 1)
                soma += np.roll(np.roll(rgb, dy, 0), dx, 1) * m[..., None]; cont += m
        novo = (~ok) & (cont > 0)
        rgb[novo] = soma[novo] / cont[novo][:, None]
        ok = ok | novo
    a[..., :3] = np.where(vazio[..., None], rgb.round().astype(np.uint8), a[..., :3])
    Image.fromarray(a, "RGBA").save(f)
