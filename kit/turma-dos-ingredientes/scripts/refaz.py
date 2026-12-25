"""Refaz os episódios da fila no padrão v2: gancho curto e GRANDE, abertura mais rápida, final curto."""
import os, re, subprocess, sys

S = "/home/claude/turma-dos-ingredientes-videos/kit/turma-dos-ingredientes/scripts"
EP = [
    # n, script, pasta original, gancho novo, pergunta final, arquivo de saída, (clipe, segundos a pular)
    (1, "compose_esquadrao", "/home/claude/esq", "QUEM FUROU O QUEIJO?", "Quem foi o culpado?", "esquadrao_hortifruti.mp4", None),
    (2, "compose_casal", "/home/claude/casal", "QUAL É A MELHOR?", "Qual foi a melhor?", "casal_obvio.mp4", None),
    (3, "compose_vorica", "/home/claude/reel", "A VÓ FICOU RICA?!", "Você colocava os óculos?", "vo_rica.mp4", None),
    (4, "compose_cafe", "/home/claude/cafe", "SURPRESA OU DESASTRE?", "Isso é amor ou não é?", "cafe_surpresa.mp4", ("M1", 2.0)),
    (5, "compose_faxina", "/home/claude/limp", "FAXINA OU DESASTRE?", "Marca quem faz isso!", "faxina_sonho.mp4", None),
    (6, "compose_faxina2", "/home/claude/limp/f", "QUE CARINHO É ESSE?!", "Marca quem faz isso!", "faxina_fiel.mp4", ("FA", 1.0)),
    (7, "compose_prato", "/home/claude/prato", "ELE COMEU O QUÊ?!", "Marca quem come sem perguntar!", "prato_mascara.mp4", None),
    (8, "compose_chumbo", "/home/claude/chumbo", "CHUMBO TROCADO!", "Marca quem se vinga assim!", "chumbo_trocado.mp4", None),
    (9, "compose_amor", "/home/claude/amor", "ELA ACREDITOU NELE", "Quem acreditou em você?", "guarda_chuva.mp4", None),
]

def make(n, script, src, hook, q, out, skip):
    code = open(f"{S}/{script}.py").read()
    code = code.replace("f = font(58, True); lines = wrap(d, text, f, 880); lh = 74",
                        "f = font(84, True); lines = wrap(d, text, f, 920); lh = 100")
    code = re.sub(r'^HOOK = ".*"$', f'HOOK = "{hook}"', code, count=1, flags=re.M)
    code = re.sub(r'(overlay\("Q",[^\n]*?hook_text=)"[^"]*"', lambda m: m.group(1) + f'"{q}"', code)
    code = code.replace('"-t", "3", "-i", "last.png"', '"-t", "1.8", "-i", "last.png"')
    code = code.replace('"-t", "3", "-i", "anullsrc', '"-t", "1.8", "-i", "anullsrc')
    code = code.replace('"-t", "2.8", "-i", "last.png"', '"-t", "1.8", "-i", "last.png"')
    code = code.replace('"-t", "2.8", "-i", "anullsrc', '"-t", "1.8", "-i", "anullsrc')
    assert 'font(84, True)' in code and f'HOOK = "{hook}"' in code, script
    w = f"/home/claude/fix/{n}"
    os.makedirs(f"{w}/v", exist_ok=True)
    for f in os.listdir(f"{src}/v"):
        if f.endswith(".mp4") and not os.path.exists(f"{w}/v/{f}"):
            os.symlink(f"{src}/v/{f}", f"{w}/v/{f}")
    for extra in ["narr.mp3"]:
        if os.path.exists(f"{src}/{extra}") and not os.path.exists(f"{w}/{extra}"):
            os.symlink(f"{src}/{extra}", f"{w}/{extra}")
    if skip:
        clip, ss = skip
        dst = f"{w}/v/{clip}.mp4"
        if os.path.islink(dst): os.remove(dst)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", f"{src}/v/{clip}.mp4", "-c:v", "libx264",
                        "-preset", "slow", "-crf", "14", "-c:a", "aac", "-b:a", "256k", dst], check=True)
    open(f"{w}/compose_v2.py", "w").write(code)
    subprocess.run(["rm", "-rf", f"{w}/seg", f"{w}/ov"]); os.makedirs(f"{w}/seg"); os.makedirs(f"{w}/ov")
    subprocess.run([sys.executable, "compose_v2.py"], cwd=w, check=True)
    os.replace(f"{w}/{out}", f"/home/claude/fix/ep{n}.mp4")
    print("feito", n, flush=True)

only = [int(x) for x in sys.argv[1:]] or [e[0] for e in EP]
for e in EP:
    if e[0] in only: make(*e)
