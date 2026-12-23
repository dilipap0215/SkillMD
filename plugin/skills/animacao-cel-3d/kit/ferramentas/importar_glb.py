"""Importa somente modelos GLB locais novos no projeto."""
from pathlib import Path
import json
import os
import re
import shutil
import struct
import sys


def importar(nome, tipo, arquivo):
    if tipo not in ("rig", "h31") or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", nome):
        raise SystemExit("Nome ou tipo inválido.")
    origem = Path(arquivo).expanduser()
    if origem.suffix.lower() != ".glb" or origem.is_symlink() or not origem.is_file():
        raise SystemExit("Forneça um arquivo .glb local.")
    pasta = Path("tripo_recebidos")
    if pasta.is_symlink():
        raise SystemExit("A pasta de destino não pode ser um link.")
    pasta.mkdir(exist_ok=True)
    destino = pasta / f"{nome}_{tipo}.glb"
    with origem.open("rb") as entrada:
        dados = entrada.read(20)
        if len(dados) != 20:
            raise SystemExit("Cabeçalho GLB incompleto.")
        magic, versao, total, tamanho, bloco = struct.unpack("<4sIII4s", dados)
        if (magic != b"glTF" or versao != 2 or total != os.fstat(entrada.fileno()).st_size
                or bloco != b"JSON" or not 0 < tamanho <= min(total - 20, 32 * 1024**2)):
            raise SystemExit("Cabeçalho GLB inválido.")
        meta = json.loads(entrada.read(tamanho))
        for grupo in ("buffers", "images"):
            if any("uri" in item for item in meta.get(grupo, [])):
                raise SystemExit("Exporte um GLB com recursos incorporados.")
        entrada.seek(0)
        with destino.open("xb") as saida:
            shutil.copyfileobj(entrada, saida)


if __name__ == "__main__":
    importar(*sys.argv[1:])
