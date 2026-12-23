#!/usr/bin/env python3
"""Gera exemplos isolados em uma pasta nova. Não modifica a skill instalada."""
import argparse
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import zipfile

BASE = Path(__file__).resolve().parents[1] / "exemplos"
RESGATE = BASE / "resgate"


def blender():
    for p in [os.getenv("BLENDER"), shutil.which("blender"),
              "/Applications/Blender.app/Contents/MacOS/Blender",
              r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"]:
        if p and Path(p).is_file():
            return str(Path(p).resolve())
    raise SystemExit("Defina BLENDER com o caminho do executável do Blender 5.2.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("modo", choices=["elenco", "caramelo", "hibrido", "suez"])
    ap.add_argument("pasta", type=Path, help="diretório novo para o projeto")
    ap.add_argument("--preparar", action="store_true", help="só copiar os fontes e preparar o ZIP")
    a = ap.parse_args()
    dest = a.pasta.expanduser()
    if dest.is_symlink() or dest.resolve().is_relative_to(BASE.parent):
        ap.error('Escolha uma pasta nova fora da instalação, sem link simbólico.')
    dest = dest.resolve()
    if dest.exists():
        ap.error("A pasta já existe. Escolha um destino novo para preservar as cenas anteriores.")
    farol = a.modo != "suez"
    sculta = a.modo in ("hibrido", "suez")
    if not a.preparar:
        if farol:
            exe = blender()
        if sculta and not all(shutil.which(t) for t in ("node", "npm")):
            ap.error("Instale Node.js e npm ou use --preparar.")
    dest.mkdir(mode=0o700, parents=True, exist_ok=False)

    def copiar(src):
        shutil.copytree(src, dest / src.name, ignore=shutil.ignore_patterns(
            "__pycache__", "*.pyc", "node_modules", ".DS_Store"))

    def rodar(*cmd):
        subprocess.run(cmd, cwd=dest, check=True)

    def montar(arquivo):
        rodar(exe, "-b", "--factory-startup", "--disable-autoexec", "--python-exit-code", "3",
              "-P", str(dest / arquivo))

    copiar((RESGATE if farol else BASE / "suez") / "fonte")
    if farol:
        copiar(RESGATE / "farol")
        if a.modo != "elenco":
            shutil.copy2(RESGATE / "Roteiro.md", dest / "Roteiro.md")
        with zipfile.ZipFile(dest / "Farol-Elenco.zip", "x", zipfile.ZIP_DEFLATED) as z:
            for f in sorted((dest / "farol").iterdir()):
                if f.is_file():
                    z.write(f, f.name)
    if sculta:
        copiar(RESGATE / "ferramentas")
    if a.modo == "hibrido":
        copiar(RESGATE / "hibrido")
    for p in (["build"] if not farol else ["elenco", "provas", "cenas", "testes"]):
        (dest / p).mkdir()
    if a.modo == "hibrido":
        for p in ("originais", "reduzidos", "dados"):
            (dest / p).mkdir()
    print("Projeto criado em", dest, flush=True)
    if a.preparar:
        return
    if sculta:
        rodar(shutil.which("npm"), "ci", "--prefix", "ferramentas", "--ignore-scripts",
              "--no-fund", "--no-audit")
    if not farol:
        rodar("node", "fonte/plano.mjs", "render")
        if not all((dest / "build" / f"f{f:04d}.png").is_file() for f in range(72)):
            raise RuntimeError("Sequência incompleta")
        print("72 quadros em build/. Recorte vertical de 720 × 1280 em x=664 e y=395.")
        return
    montar("fonte/gerar.py")
    if a.modo == "elenco":
        return
    montar("fonte/cavalo.py")
    montar("fonte/filme.py")
    montar("fonte/validar_remo.py")
    folgas = json.loads((dest / "cenas/folgas.json").read_text(encoding="utf-8"))["dados"]
    if ([row[0] for row in folgas] != list(range(332, 408)) or
            any(len(row) != 3 or not all(math.isfinite(x) and x > 0 for x in row[1:])
                for row in folgas)):
        raise RuntimeError("Confira a remada em cenas/folgas.json. Há lacunas ou contato.")
    if a.modo == "hibrido":
        montar("hibrido/exportar.py")
        rodar("node", "hibrido/processar.mjs")
        montar("hibrido/hibrido.py")
    print("Cena editável em", dest / "cenas")


if __name__ == "__main__":
    main()
