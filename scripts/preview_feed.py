"""Gera drafts/preview.html: uma prévia local de como os rascunhos apareceriam num feed.

Uso:  python scripts/preview_feed.py [filtro ...]
      (filtros opcionais: só rascunhos cujo nome contém algum dos textos, ex.: impacto engajamento)

Lê a seção "## Post" de cada drafts/*.md e usa o .gif (ou .png) de mesmo nome.
Nada é publicado: é só um arquivo HTML local.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFTS = ROOT / "drafts"
OUT = DRAFTS / "preview.html"
CUT = 210  # caracteres visíveis antes do "...mais" (aprox. 3 linhas no desktop)

AUTHOR = "Nasser Salim"
HEADLINE = "Engenheiro de Dados"


def post_text(md: str) -> str | None:
    m = re.search(r"^## Post\s*\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    if not m:
        return None
    text = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S)
    return text.strip()


def kind(md: str) -> str:
    m = re.search(r"Tipo de conteúdo:\**\s*([A-ZÇÃÉ]+)", md)
    return m.group(1).capitalize() if m else ""


def card(md_path: Path) -> str | None:
    md = md_path.read_text(encoding="utf-8")
    text = post_text(md)
    if not text:
        return None
    media = next((md_path.with_suffix(s) for s in (".gif", ".png") if md_path.with_suffix(s).exists()), None)
    short, rest = text[:CUT], text[CUT:]
    if rest:
        cut = short.rfind(" ")
        short, rest = text[:cut], text[cut:]
    body = html.escape(short)
    if rest:
        body += ('<span class="more">… <a href="#" onclick="this.parentNode.nextSibling.hidden=false;'
                 'this.parentNode.remove();return false">mais</a></span>'
                 f'<span hidden>{html.escape(rest)}</span>')
    img = f'<img src="{media.name}" alt="">' if media else '<div class="noimg">sem visual ainda</div>'
    tag = kind(md)
    return f"""
<article>
  <div class="label">{html.escape(md_path.stem)}{' · ' + tag if tag else ''} · {len(text)} caracteres</div>
  <div class="post">
    <header><div class="av">NS</div><div><b>{AUTHOR}</b><br><span>{HEADLINE}</span><br><span>agora</span></div></header>
    <p class="txt">{body}</p>
    {img}
    <footer><span>Gostei</span><span>Comentar</span><span>Compartilhar</span><span>Enviar</span></footer>
  </div>
</article>"""


def main() -> None:
    filts = sys.argv[1:] or [""]
    paths = [p for p in sorted(DRAFTS.glob("*.md")) if any(f in p.name for f in filts)]
    cards = [c for p in paths if (c := card(p))]
    OUT.write_text(f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Prévia do feed (local, não publicado)</title>
<style>
body{{margin:0;background:#F4F2EE;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#191919}}
.top{{text-align:center;font-size:13px;color:#666;padding:14px}}
main{{display:flex;flex-wrap:wrap;gap:24px;justify-content:center;padding:0 16px 40px}}
article{{width:555px;max-width:100%}}
.label{{font:12px ui-monospace,monospace;color:#666;margin:0 0 6px 4px}}
.post{{background:#fff;border:1px solid #E0DFDC;border-radius:8px;overflow:hidden}}
header{{display:flex;gap:10px;padding:12px 16px 0;font-size:14px;line-height:1.3}}
header span{{color:#666;font-size:12px}}
.av{{width:48px;height:48px;border-radius:50%;background:#26282E;color:#FFE14D;display:flex;align-items:center;justify-content:center;font-weight:600}}
.txt{{white-space:pre-wrap;font-size:14px;line-height:1.45;padding:0 16px;margin:12px 0}}
.more a{{color:#666;text-decoration:none;font-weight:600}}
img{{display:block;width:100%}}
.noimg{{padding:60px;text-align:center;color:#999;background:#fafafa}}
footer{{display:flex;justify-content:space-around;border-top:1px solid #E0DFDC;margin:0 16px;padding:10px 0;font-size:14px;color:#666;font-weight:600}}
</style></head><body>
<div class="top">Prévia local dos rascunhos · nada aqui foi publicado</div>
<main>{''.join(cards)}</main></body></html>""", encoding="utf-8")
    print(f"{len(cards)} post(s) -> {OUT}")


if __name__ == "__main__":
    main()
