"""Recorta as moedas dos prints e gera o index.html do gerenciador de talentos.

Uso: python talentos/gerar.py
Lê talentos/prints/*.png + celulas.json, injeta os sprites em template.html
e escreve talentos/index.html.
"""
import base64, io, json, os
from PIL import Image, ImageEnhance

AQUI = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(AQUI, "prints")
S = 31  # tamanho da moeda em pixels nos prints

cel = json.load(open(os.path.join(P, "celulas.json")))
# t1..t3 = talentos 1..3 (shiny respawn); a lista t2 do json é o 2º talento etc.

# moeda -> de onde recortar ("inv12" = inventário, "t4.1" = talento 4, posição 1)
# Inventário vem com brilho normal; os talentos bloqueados vêm escurecidos e levam realce.
FONTE = {
    "beedrill": "t2.0", "rhyhorn": "t2.1", "kangaskhan": "t2.2", "clefairy": "inv23",
    "golduck": "t1.4", "graveler": "t1.5", "jolteon": "t1.6", "item_verde": "t1.7",
    "pidgey": "inv40", "chansey": "t4.1", "tangela": "t4.2", "eevee": "inv26",
    "kakuna": "t4.4", "nidoran_m": "t4.5", "persian": "t4.6", "psyduck": "t4.7",
    "geodude": "t4.8", "nidorino": "inv43", "tentacool": "t5.6", "haunter": "t5.7",
    "gengar": "inv15", "vaporeon": "t5.9",
    "bulbasaur": "t6.0", "spearow": "inv31", "magnemite": "t6.2", "exeggcute": "inv3",
    "starmie": "inv29", "mr_mime": "inv13", "pidgeotto": "inv10", "seadra": "inv41",
    "poliwhirl": "t6.8", "ivysaur": "inv12", "gosma": "t6.10", "espinho": "t6.11",
    "golbat": "t7.4", "poliwrath": "t7.5", "magneton": "t7.6", "electrode": "t7.7",
    "raichu": "t7.8", "aerodactyl": "t7.9", "graveto": "t7.11",
}


def recorte(ref):
    lista, idx = (ref.split(".") if "." in ref else ("inv", ref[3:]))
    f, x, y = cel[lista][int(idx)]
    im = Image.open(os.path.join(P, f)).convert("RGB").crop((x, y, x + S, y + S))
    if lista != "inv":
        im = ImageEnhance.Brightness(im).enhance(1.8)
        im = ImageEnhance.Contrast(im).enhance(1.5)
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


sprites = {k: recorte(v) for k, v in FONTE.items()}
tpl = open(os.path.join(AQUI, "template.html"), encoding="utf-8").read()
out = tpl.replace("/*SPRITES*/{}", json.dumps(sprites))
open(os.path.join(AQUI, "index.html"), "w", encoding="utf-8").write(out)
print("ok:", len(sprites), "sprites,", len(out) // 1024, "KB")
