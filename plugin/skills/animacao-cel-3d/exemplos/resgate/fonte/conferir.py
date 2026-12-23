"""Teste de integração do Farol e provas de câmera das cenas locais. Use -b --factory-startup."""
from pathlib import Path
import sys
import bpy

raiz = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(raiz))
import farol

if not bpy.app.background:
    raise RuntimeError("Execute em segundo plano para não substituir uma cena aberta.")
farol.register()
try:
    bpy.context.scene.farol_elenco.biblioteca = str(raiz / "elenco")
    for ator in ("MARA", "NINA", "BENTO", "CAIO"):
        assert bpy.ops.farol.inserir(ator=ator) == {"FINISHED"}
        assert bpy.context.active_object.get("farol_id") == ator
        assert bpy.ops.farol.pose(nome="Remar") == {"FINISHED"}
        assert bpy.ops.farol.validar() == {"FINISHED"}
finally:
    farol.unregister()

for arquivo in ("Caramelo-V4", "Hibrido"):
    fonte = raiz / "cenas" / (arquivo + ".blend")
    if not fonte.exists():
        continue
    bpy.ops.wm.open_mainfile(filepath=str(fonte))
    cena = bpy.context.scene
    assert len(cena.timeline_markers) == 26
    assert (cena.frame_start, cena.frame_end, cena.render.fps) == (0, 1039, 24)
    assert not [p for p in bpy.utils.blend_paths(absolute=True) if not Path(p).exists()]
    cena.cycles.device = "CPU"
    cena.cycles.samples = 3
    cena.render.resolution_percentage = 30
    cena.render.use_sequencer = False
    for f in (0, 120, 369):
        visiveis = {0: {"Entorno", "Enchente"}, 120: {"Dique"},
                    369: {"Enchente", "FAROL_MARA", "Botes", "Remo"}}
        for c in cena.view_layers[0].layer_collection.children:
            if c.name in ("Entorno", "Dique", "Relógio", "FAROL_MARA", "FAROL_BENTO",
                          "Botes", "Enchente", "Hospital", "Campo", "Reboque", "Remo"):
                c.exclude = c.name not in visiveis[f]
        cena.frame_set(f)
        cena.render.filepath = str(raiz / "provas" / f"{arquivo}-{f:04d}.png")
        bpy.ops.render.render(write_still=True)
print("Farol e cenas locais conferidos")
