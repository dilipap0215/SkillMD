"""Objetos de cena do vidro: o que o kit faz no Blender (cilindros e caixas empilhados) embaixo, e os mesmos
modelados no Sculta (objetos/*.sculta -> .glb) em cima, os dois no estilo do kit (chapado com borda dura e o traço
do Freestyle). Precisa do exemplo do vidro no mesmo projeto (opus_objetos.py).

    blender --factory-startup -b -P comparar_objetos.py -- ../previas/objetos.png [pct]

Para refazer os .glb depois de mudar um .sculta (consulte references/objetos-com-sculta.md):
    "$SCULTA" eval --strict --scene --out objetos/reagente.glb --render objetos/reagente.png objetos/reagente.sculta
"""
import math
import os
import sys

import bpy

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import kit_blender as K  # noqa: E402
import objeto_glb as OG  # noqa: E402
import objetos_levi as OL  # noqa: E402
import objetos_testes as OT  # noqa: E402
import opus_objetos as OO  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SAIDA = os.path.abspath(args[0]) if args else os.path.join(AQUI, "..", "previas", "objetos.png")
PCT = int(args[1]) if len(args) > 1 else 100

CORES = {
    "reagente": {"vidro": ("vidro", "#a8622a", 0.78), "rolha": ("#5a4a50", "#c8a07a"),
                 "rotulo": ("#c9b89a", "#f4e8d0")},
    "balao": {"vidro": ("vidro", "#dfeaf8", 0.15)},     # a casca tem duas faces: metade do alfa
    "martelo": {"madeira": ("#7d5440", "#c08a60"), "ferro": ("#3a4258", "#9aa4ba")},
}
X = {"reagente": -0.26, "balao": 0.0, "martelo": 0.27}
Z_SCULTA = 0.42


def main():
    cena = K.limpar()
    col = cena.collection
    K.fundo(cena, "#efe6d6")
    K.luz_sol(cena, rot=(50, 0, -40), energia=3.0)
    K.tinta(cena, fora=4.0, dentro=2.0)
    K.configurar_render(cena, 1600, 1100, PCT)
    # embaixo: o kit no Blender
    r = OO.frasco_reagente(col, "kit_reagente")
    r["pai"].location = (X["reagente"], 0, 0)
    b = OT.frasco(col, "kit_balao", rachaduras=False)
    b["pai"].location = (X["balao"], 0, b.get("raio", 0.045))
    m = OL.martelo(col, "kit_martelo")
    m["pivo"].rotation_euler = (0, math.radians(90), 0)          # cabo para cima, face para -X
    m["pivo"].location = (X["martelo"] + 0.0, 0, 0.0)
    # em cima: o Sculta
    for nome in ("reagente", "balao", "martelo"):
        s = OG.importar(os.path.join(AQUI, "objetos", f"{nome}.glb"), col, f"sculta_{nome}", CORES[nome])
        s["pai"].location = (X[nome], 0, Z_SCULTA)
        if nome == "martelo":
            s["pai"].rotation_euler = (0, 0, math.radians(180))       # face para -X, como o do kit
    cam = K.camera(cena, alvo=(0.0, 0, 0.36), dist=2.3, lente=50)
    if cam is not None:
        cena.camera = cam
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    K.renderizar(cena, SAIDA)
    print(f"[objetos] {SAIDA}")


main()
