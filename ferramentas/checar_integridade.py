#!/usr/bin/env python3
"""Integrity check for the project: run it BEFORE closing a session and AT THE START of every new session.

Usage:
    python3 ferramentas/checar_integridade.py            # quick (seconds)
    python3 ferramentas/checar_integridade.py --completo  # also reruns the tool calibrations (minutes)

Checks (exit code 0 only if nothing fails; warnings do not block):
  1. Memory files exist and are filled in: CLAUDE.md, docs/PROXIMA_SESSAO.md, docs/DECISOES.md,
     the identity standard, the skill, the 1.1 Bible and its parts.
  2. Git: nothing uncommitted and everything pushed (otherwise the next session does not see it).
  3. Derived files are up to date: the Bible, the measurement annex and the catalog rebuilt here match the saved ones.
  4. Catalog: all 94 items point to a fundamental in the Bible.
  5. Standard: the version in identidade.yaml appears in the CHANGELOG.
  6. State: PROXIMA_SESSAO.md changed in the last 5 commits (warning if it is stale).
  7. Environment: installed tools (warning, with how to reinstall).
  8. --completo: calibrations of the extractor/comparator/identity (39/39), of the image checker (5/5) and the
     known-answer controls of the 21/12 review, including auditar_midia.py and ritmo_texto.py (7/7).
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

R = Path(__file__).resolve().parent.parent
res = []


def chk(nome, ok, det="", aviso=False):
    res.append((nome, bool(ok), det, aviso))


def sh(cmd, **kw):
    return subprocess.run(cmd, cwd=R, capture_output=True, text=True, **kw)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--completo", action="store_true")
    a = ap.parse_args()

    obrig = ["CLAUDE.md", "docs/PROXIMA_SESSAO.md", "docs/DECISOES.md", "padrao/identidade.yaml", "padrao/CHANGELOG.md",
             ".claude/skills/recriar-video-no-padrao/SKILL.md", "producao-visual/referencias/biblia-producao-audiovisual-1.0.md",
             "producao-visual/referencias/biblia-producao-audiovisual-1.1.md", "producao-visual/modelos/checklist.yaml",
             "producao-visual/referencias/estudos/padrao-de-estudo.md", "ferramentas/README.md", "ferramentas/requirements.txt"]
    faltam = [f for f in obrig if not (R / f).exists() or (R / f).stat().st_size < 50]
    chk("1. memory files present and filled in", not faltam, ", ".join(faltam))

    st = sh(["git", "status", "--porcelain"]).stdout.strip()
    chk("2a. nothing uncommitted", not st, f"{len(st.splitlines())} changed file(s)" if st else "")
    sh(["git", "fetch", "-q", "origin"])
    local = sh(["git", "rev-parse", "HEAD"]).stdout.strip()
    up = sh(["git", "rev-parse", "@{u}"])
    chk("2b. everything pushed to GitHub", up.returncode == 0 and up.stdout.strip() == local,
        "no tracking branch" if up.returncode else ("ahead of or behind origin" if up.stdout.strip() != local else ""))

    with tempfile.TemporaryDirectory() as tmp:
        copia = Path(tmp) / "r"
        shutil.copytree(R, copia, ignore=shutil.ignore_patterns(".git", "*.mp4", "pacote*", "__pycache__"))
        sh([sys.executable, str(copia / "producao-visual/modelos/gerar_anexo_biblia.py")])
        sh([sys.executable, str(copia / "producao-visual/referencias/estudos/montar_biblia.py")])
        sh([sys.executable, str(copia / "ferramentas/verificar_ficha.py"), "--catalogo", str(copia / "cat.md")])
        for rel in ("producao-visual/referencias/estudos/anexo-medicao.md", "producao-visual/referencias/biblia-producao-audiovisual-1.1.md"):
            igual = (copia / rel).read_text(encoding="utf-8") == (R / rel).read_text(encoding="utf-8")
            chk(f"3. {Path(rel).name} up to date", igual, "rebuild it with the generator script" if not igual else "")
        cat_novo = (copia / "cat.md").read_text(encoding="utf-8").split("\n", 3)[-1]
        cat_salvo = (R / "producao-visual/referencias/catalogo-de-itens.md").read_text(encoding="utf-8")
        chk("3. catalogo-de-itens.md up to date", cat_novo.strip() in cat_salvo, "run verificar_ficha.py --catalogo" if cat_novo.strip() not in cat_salvo else "")

    import yaml
    cat = yaml.safe_load((R / "producao-visual/modelos/checklist.yaml").read_text(encoding="utf-8"))
    sem = [i["id"] for i in cat["itens"] if not i.get("biblia")]
    chk("4. every catalog item points to the Bible", not sem and len(cat["itens"]) >= 94, ", ".join(sem))

    P = yaml.safe_load((R / "padrao/identidade.yaml").read_text(encoding="utf-8"))
    v = str(P.get("versao"))
    chk("5. standard version recorded in the CHANGELOG", v in (R / "padrao/CHANGELOG.md").read_text(encoding="utf-8"), v)

    log = sh(["git", "log", "-5", "--name-only", "--format="]).stdout
    chk("6. PROXIMA_SESSAO.md updated recently", "docs/PROXIMA_SESSAO.md" in log, "not changed in the last 5 commits", aviso=True)

    falt = [t for t in ("ffmpeg", "ffprobe", "tesseract", "blender") if not shutil.which(t)]
    libs = []
    for m in ("cv2", "librosa", "faster_whisper", "open_clip", "torch", "sklearn", "yaml", "matplotlib"):
        try:
            __import__(m)
        except Exception:
            libs.append(m)
    chk("7. environment tools", not falt and not libs,
        ("missing: " + ", ".join(falt + libs) + " — see 'Ambiente' in docs/PROXIMA_SESSAO.md") if falt or libs else "", aviso=True)

    if a.completo:
        r1 = sh([sys.executable, "ferramentas/teste_calibracao.py", tempfile.mkdtemp(prefix="calib-")], timeout=1800)
        linha = [l for l in r1.stdout.splitlines() if "Calibração" in l]
        chk("8a. calibration of extractor/comparator/identity", r1.returncode == 0, linha[-1] if linha else r1.stderr[-200:])
        r2 = sh([sys.executable, "ferramentas/teste_verificar_imagem.py"], timeout=600)
        chk("8b. image checker calibration", r2.returncode == 0, (r2.stdout.strip().splitlines() or [""])[-1])
        # 8c (21/12/2026): controles de resposta conhecida da revisão do GPT, incluindo as ferramentas novas
        # auditar_midia.py e ritmo_texto.py (regra 3: nenhum método vale sem calibração)
        r3 = sh([sys.executable, "ferramentas/testar_revisao.py"], timeout=600)
        chk("8c. review controls (new tools)", r3.returncode == 0, (r3.stdout.strip().splitlines() or [r3.stderr.strip()[-200:]])[-1])

    falhas = [n for n, ok, _, av in res if not ok and not av]
    for n, ok, d, av in res:
        print(("✅" if ok else ("⚠️ " if av else "❌")), n, ("— " + d) if d else "")
    print(f"\nINTEGRITY {'OK' if not falhas else 'FAILED'}: {len(res) - len(falhas)}/{len(res)}")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
