#!/usr/bin/env python3
"""Cria um projeto de animação cel 3D pronto para a primeira cena.

    python3 novo_projeto.py <pasta_do_projeto> [--exemplo vidro[,objetos_sculta]]

--exemplo vidro  copia também o curta "O vidro que não estilhaça" (código, os dois personagens prontos e as camadas
                 do rosto), para rodar o exemplo do começo ao fim antes de escrever o seu.
--exemplo objetos_sculta   três objetos de cena modelados no Sculta (.sculta e .glb) e o comparar.py, que os põe
                 no estilo do kit ao lado dos mesmos objetos feitos no Blender. Vários: --exemplo vidro,objetos_sculta

O que faz:
  1. copia o kit (blender/, ferramentas/, prompts/ e o som sintetizado) para a pasta;
  2. cria as pastas de dados (personagens, camadas do rosto, renders, referência de estilo, prévias);
  3. cria o catálogo de regras do projeto (regras/catalogo.md), o registro de personagens (blender/elenco.json) e o
     roteiro de etapas (PROJETO.md);
  4. confere o Blender, o Python (numpy, pillow, opencv, scipy) e o ffmpeg, e diz o que falta.
Use uma pasta nova. A criação recusa destinos existentes, mesmo com --forcar.
"""
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
KIT = AQUI.parent / "kit"
EXEMPLOS = AQUI.parent / "exemplos"

PASTAS = [
    "blender/base_anim/desenho",     # personagens (.blend) e texturas chapadas
    "blender/rosto",                 # camadas 2D do rosto de cada personagem
    "blender/render_tripo",          # quadros, medidas e revisões de cada grupo (cena)
    "blender/revisao",
    "referencia/quadros",            # a SUA referência de estilo (quadros PNG), para o juiz de estilo
    "elenco",                        # folhas de personagem, recortes, poses A, GLB do serviço de 3D
    "previas",                       # prévias em mp4 para mostrar ao autor
    "video",                         # o filme montado
    "regras",
]

PROJETO_MD = """# {nome}

Roteiro de etapas (marque ao passar no portão). O método está na skill `animacao-cel-3d` (SKILL.md e references/).

## Antes da produção

- [ ] Roteiro apresentado e aprovado pelo usuário.
- [ ] Direção cinematográfica escolhida ou delegada após a aprovação do roteiro.
- [ ] Narração solicitada após a escolha de direção. Gravação recebida e duração conferida ou vídeo sem voz confirmado.

Aguarde cada resposta antes da próxima etapa. Comece o piloto somente após concluir as três etapas.

## Produção e revisão

- [ ] 1. História, batidas e plano de tomadas (references/historia-e-plano.md) — cada frase tem um plano; fatos checados
- [ ] 2. Personagens: folha, pose A, 3D, rig, mãos, textura chapada (references/personagem.md) — registrados em blender/elenco.json
- [ ] 3. Rosto 2D de cada personagem (references/rosto.md) — camadas conferidas a 4x e no tamanho da tela
- [ ] 4. Cenário e a cena no script (references/molde-do-filme.md) — prévia com os personagens nas marcas
- [ ] 5. Mãos e objetos medidos (references/maos-e-objetos.md) — linhas [medir] sem aviso
- [ ] 6. Atuação e olhar (references/atuacao-e-olhar.md) — rosto_ang.py sem "encarando a lente"
- [ ] 7. Câmera e luz (references/camera-e-luz.md) — conferir_camera.py sem FALHA
- [ ] 8. Piloto (10-15 s): preparar, render, revisor, leitura cega, juiz de estilo (references/revisao.md)
- [ ] 9. O "pode" do autor no piloto
- [ ] 10. O resto do filme, cena a cena, com o mesmo ciclo
- [ ] 11. Montagem e som (references/montagem-e-som.md) — prévia vista; render final a 100%

Regras do projeto: regras/catalogo.md (numere a partir de 1; cada achado de revisão vira uma regra na hora).
"""

CATALOGO_MD = """# Catálogo de regras do projeto

Cada achado de revisão (conferência automática, revisor, leitura cega, juiz de estilo, autor) vira uma regra numerada
aqui, NA HORA, no formato:

N. **A regra, no imperativo.** Caso: o plano e o quadro, o que se viu e como a leitura cega ou o revisor leu. Medida: o
   número. Correção: a função e o valor. (Corrige a regra M, se for o caso.)

As regras gerais do método estão em references/ da skill animacao-cel-3d; aqui ficam as do SEU filme.

## Achados
"""


def _rodar(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return (r.stdout or r.stderr).strip().splitlines()[0] if (r.stdout or r.stderr) else ""
    except Exception:
        return ""


def achar_blender():
    for c in [os.environ.get("BLENDER"), shutil.which("blender"),
              "/Applications/Blender.app/Contents/MacOS/Blender",
              r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe",
              r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"]:
        if c and Path(c).exists():
            return c
    return None


def conferir_ambiente():
    faltas = []
    b = achar_blender()
    if b:
        print(f"[ok] Blender: {b} ({_rodar([b, '--version']) or 'versão não lida'})")
    else:
        faltas.append("Blender 5.2 (instale e/ou defina BLENDER=/caminho/do/blender)")
    for mod, pip in (("numpy", "numpy"), ("PIL", "pillow"), ("cv2", "opencv-python"), ("scipy", "scipy")):
        try:
            __import__(mod)
            print(f"[ok] python: {mod}")
        except ImportError:
            faltas.append(f"python: pip install {pip}")
    if shutil.which("ffmpeg"):
        print("[ok] ffmpeg")
    else:
        faltas.append("ffmpeg (para montar as prévias e o vídeo)")
    if faltas:
        print("\nFalta instalar:")
        for f in faltas:
            print("  -", f)
    else:
        print("\nAmbiente pronto.")
    return faltas


def copiar_arquivo(origem, destino):
    """Cria apenas arquivos novos, sem seguir links no destino final."""
    with origem.open("rb") as entrada, destino.open("xb") as saida:
        shutil.copyfileobj(entrada, saida)
    if origem.stat().st_mode & 0o111:
        destino.chmod(0o700)
    return str(destino)


def restaurar_modelos(origem, destino):
    """Reúna as partes do repositório só na nova cópia do projeto."""
    modelos = {
        "opus_edouard.blend": "baaaa1d6326339914594258f67285c70f17931dac15ef8eb748516d20d323c84",
        "opus_henri.blend": "7876a2f4d5ff8dca4b2cdc6a3fe074e5b8871789155c7e9dcb5a5bc657943ba4",
    }
    for nome, esperado in modelos.items():
        partes = [origem / f"{nome}.part{i:02d}" for i in range(1, 5)]
        if any(p.is_symlink() or not p.is_file() for p in partes):
            raise ValueError(f"Faltam partes de {nome}. Baixe a pasta completa do repositório.")
        dados = b"".join(p.read_bytes() for p in partes)
        if hashlib.sha256(dados).hexdigest() != esperado:
            raise ValueError(f"Dados inválidos em {nome}. Confira a cópia do repositório.")
        with (destino / nome).open("xb") as saida:
            saida.write(dados)


def copiar_exemplo(nome, bl):
    ex = EXEMPLOS / nome
    for f in sorted(ex.iterdir()):
        if f.suffix in (".py", ".sh"):
            copiar_arquivo(f, bl / f.name)
        elif f.suffix == ".md":
            copiar_arquivo(f, bl.parent / f"exemplo_{nome}_{f.name}")
    dados = ex / "dados"
    if dados.is_dir():
        shutil.copytree(dados, bl, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("*.blend.part*"),
                        copy_function=lambda a,b: copiar_arquivo(Path(a), Path(b)))
    if nome == "vidro":
        restaurar_modelos(dados / "base_anim", bl / "base_anim")
    print(f"[+] exemplo '{nome}' em {bl}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("pasta", type=Path)
    parser.add_argument("--exemplo", nargs="?", const="vidro", default="")
    args = parser.parse_args()
    exemplos = list(dict.fromkeys(n.strip() for n in args.exemplo.split(","))) if args.exemplo else []
    for nome in exemplos:
        if nome not in ("vidro", "objetos_sculta"):
            parser.error("Escolha vidro ou objetos_sculta. Para resgate e suez, use laboratorio.py.")
    proj = args.pasta.expanduser()
    if proj.resolve().is_relative_to(AQUI.parent):
        parser.error("Crie o projeto fora da instalação.")
    try:
        proj.mkdir(mode=0o700, parents=True, exist_ok=False)
    except FileExistsError:
        parser.error("Destino já existente. Escolha uma pasta nova. Nenhum arquivo foi alterado.")
    bl = proj / "blender"
    for nome in ("blender", "ferramentas", "prompts"):
        shutil.copytree(KIT / nome, proj / nome)
    (proj / "kit").mkdir()
    copiar_arquivo(KIT / "som" / "som.py", proj / "kit" / "som.py")
    copiar_arquivo(KIT / "LEIAME.md", proj / "LEIAME_KIT.md")
    for nome in exemplos:
        copiar_exemplo(nome, bl)
    for pasta in PASTAS + ["blender/tripo_recebidos", "blender/base_anim/volume"]:
        (proj / pasta).mkdir(parents=True, exist_ok=True)
    for nome, texto in [("blender/elenco.json", "{}\n"), ("regras/catalogo.md", CATALOGO_MD),
                        ("PROJETO.md", PROJETO_MD.format(nome=proj.name))]:
        destino = proj / nome
        if not destino.exists():
            with destino.open("x", encoding="utf-8") as f:
                f.write(texto)
    print(f"Projeto criado em {proj}")
    conferir_ambiente()
    if "vidro" in exemplos:
        print("Os personagens do Vidro foram salvos no Blender 5.2. Use essa versão para abri-los.")


if __name__ == "__main__":
    main()
