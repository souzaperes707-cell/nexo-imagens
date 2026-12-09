#!/usr/bin/env python3
"""Vídeo V4 do NEXO (08/12/2026) — gera vídeos nos 3 modelos novos (lista, mensagem, documento).

Uso:  python3 robo/video-v4/gerar-video-v4.py <id> [<id> ...]     (ou "todos")
Lê robo/video-v4/pautas-v4.json, desenha cada quadro no Chromium (Playwright) com o modelos.html,
junta 2 ou 3 trechos de música do Peres (robo/musicas) e grava:
  AAAA-MM/v4-<id>/video.mp4  (1080x1920, 30 fps, H.264, áudio AAC em -18 LUFS)
  AAAA-MM/v4-<id>/capa.jpg
Precisa: python3 + playwright (chromium), ffmpeg. Não precisa de internet.
Regra: todo texto entre aspas nas pautas é citação idêntica ao livro (conferida antes de entrar no arquivo).
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
MUSICAS = os.path.join(RAIZ, "robo", "musicas")
FPS = 30

def trilha(trechos, dur, saida):
    ins, n = [], len(trechos)
    for t in trechos:
        ins += ["-i", os.path.join(MUSICAS, t)]
    if n == 1:
        cadeia = "[0]"
    else:
        cadeia, ant = "", "[0]"
        for i in range(1, n):
            cadeia += f"{ant}[{i}]acrossfade=d=1[x{i}];"
            ant = f"[x{i}]"
        cadeia = cadeia + ant
    fc = (f"{cadeia}apad=pad_dur=5,atrim=0:{dur},afade=t=in:d=0.3,afade=t=out:st={dur-2.2:.2f}:d=2.2,"
          "loudnorm=I=-18:TP=-2:LRA=11,aresample=44100[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]",
                    "-c:a", "aac", "-b:a", "128k", saida], check=True)

def gerar(p, page):
    pasta = os.path.join(RAIZ, p["data"][:7], "v4-" + p["id"])
    os.makedirs(pasta, exist_ok=True)
    page.add_init_script(f"window.DADOS = {json.dumps(p, ensure_ascii=False)};")
    page.goto("file://" + os.path.join(AQUI, "modelos.html"))
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(300)
    dur = page.evaluate("DUR")
    mudo, som, tmp = os.path.join(pasta, "mudo.mp4"), os.path.join(pasta, "trilha.m4a"), os.path.join(pasta, "tmp.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                           "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", mudo], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        page.evaluate(f"seek({i / FPS})")
        ff.stdin.write(page.screenshot(type="jpeg", quality=90))
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("falha no vídeo de " + p["id"])
    trilha(p["trilha"], dur, som)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mudo, "-i", som, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, os.path.join(pasta, "video.mp4"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(p.get("capa_s", 8)), "-i", os.path.join(pasta, "video.mp4"),
                    "-frames:v", "1", "-q:v", "3", os.path.join(pasta, "capa.jpg")], check=True)
    os.remove(mudo); os.remove(som)
    print(f"OK {p['id']} {dur:.1f}s -> {os.path.relpath(pasta, RAIZ)}")

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    pautas = json.load(open(os.path.join(AQUI, "pautas-v4.json"), encoding="utf8"))
    ids = sys.argv[1:]
    alvo = [p for p in pautas if p["modelo"] != "pronto" and (ids == ["todos"] or p["id"] in ids)]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for p in alvo:
            ctx = b.new_context(viewport={"width": 1080, "height": 1920})
            gerar(p, ctx.new_page())
            ctx.close()
        b.close()
