#!/usr/bin/env python3
"""Gera as páginas de Termos de Uso e Política de Privacidade nas três línguas.

Os textos ficam em tools/legal_pt.py, legal_en.py e legal_es.py. Depois de
mudar um deles, rode:  python3 tools/build_legal.py
Trechos como [CNPJ] são dados a preencher e aparecem destacados na página.
"""
import html, importlib.util, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'

PATHS = {
    'pt': {'home': '/', 'terms': '/termos/', 'privacy': '/privacidade/'},
    'en': {'home': '/en/', 'terms': '/en/terms/', 'privacy': '/en/privacy/'},
    'es': {'home': '/es/', 'terms': '/es/terminos/', 'privacy': '/es/privacidad/'},
}
HTML_LANG = {'pt': 'pt-BR', 'en': 'en', 'es': 'es'}
UI = {
    'pt': {'back': 'Voltar ao site', 'lang': 'Idioma', 'see': {'terms': 'Política de Privacidade', 'privacy': 'Termos de Uso'}, 'rights': 'Todos os direitos reservados.', 'toc': 'Nesta página'},
    'en': {'back': 'Back to site', 'lang': 'Language', 'see': {'terms': 'Privacy Policy', 'privacy': 'Terms of Use'}, 'rights': 'All rights reserved.', 'toc': 'On this page'},
    'es': {'back': 'Volver al sitio', 'lang': 'Idioma', 'see': {'terms': 'Política de Privacidad', 'privacy': 'Términos de Uso'}, 'rights': 'Todos los derechos reservados.', 'toc': 'En esta página'},
}


def load(lang):
    spec = importlib.util.spec_from_file_location(f'legal_{lang}', TOOLS / f'legal_{lang}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def inline(text):
    t = html.escape(text, quote=False)
    return re.sub(r'\[([A-ZÀ-Ý0-9 ./\-]+)\]', r'<mark>[\1]</mark>', t)


def slug(title):
    s = re.sub(r'^\d+\.\s*', '', title).lower()
    s = re.sub(r'[^\w]+', '-', s, flags=re.UNICODE).strip('-')
    return s


def body(items):
    out, ul = [], []
    def flush():
        if ul:
            out.append('<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in ul) + '</ul>')
            ul.clear()
    for it in items:
        if it.startswith('- '):
            ul.append(it[2:])
        else:
            flush()
            out.append(f'<p>{inline(it)}</p>')
    flush()
    return '\n'.join(out)


CSS = '''
:root{--bg:#000;--fg:#fafafa;--muted:#a1a1aa;--dim:#71717a;--line:rgba(255,255,255,.1);--accent:#30d158;
 --font:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;color-scheme:dark}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--fg);font-family:var(--font);-webkit-font-smoothing:antialiased;line-height:1.65}
a{color:inherit;text-decoration:none}
header{position:sticky;top:0;z-index:10;background:rgba(0,0,0,.72);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;justify-content:space-between;height:56px;gap:12px}
.wrap{max-width:760px;margin:0 auto;padding:0 24px}
@media(max-width:640px){.wrap{padding:0 16px}}
.logo{display:flex;align-items:center;gap:10px;font-weight:600;font-size:18px}
.logo img{width:26px;height:26px;border-radius:7px}
.right{display:flex;align-items:center;gap:10px}
.back{font-size:14px;color:var(--muted)}.back:hover{color:var(--fg)}
@media(max-width:480px){.back{display:none}}
.lang{display:flex;gap:2px;padding:3px;border:1px solid rgba(255,255,255,.12);border-radius:999px}
.lang a{font-size:12px;font-weight:600;letter-spacing:.02em;padding:4px 8px;border-radius:999px;color:var(--muted)}
.lang a:hover{color:var(--fg)}
.lang a[aria-current="true"]{background:rgba(255,255,255,.12);color:var(--fg)}
main{padding:56px 0 40px}
h1{font-size:clamp(32px,6vw,44px);font-weight:700;letter-spacing:-.03em;line-height:1.15}
.upd{margin-top:10px;color:var(--dim);font-size:14px}
.note{margin-top:6px;color:var(--dim);font-size:13px;font-style:italic}
.intro{margin-top:28px;font-size:17px;color:#d4d4d8}
nav.toc{margin-top:32px;padding:18px 20px;border:1px solid var(--line);border-radius:14px;background:#0a0a0a}
nav.toc strong{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--dim);margin-bottom:8px}
nav.toc ol{list-style:none;columns:2;column-gap:24px;font-size:14px}
@media(max-width:560px){nav.toc ol{columns:1}}
nav.toc li{padding:3px 0;break-inside:avoid}
nav.toc a{color:var(--muted)}nav.toc a:hover{color:var(--fg)}
section{margin-top:40px;scroll-margin-top:72px}
h2{font-size:20px;font-weight:600;letter-spacing:-.01em;margin-bottom:10px}
p{color:#d4d4d8;margin-top:10px}
ul{margin:10px 0 0 20px;color:#d4d4d8}
li{margin-top:6px}
li::marker{color:var(--accent)}
mark{background:rgba(255,214,10,.16);color:#ffd60a;border-radius:4px;padding:0 4px}
.other{margin-top:56px;padding-top:24px;border-top:1px solid var(--line);font-size:15px}
.other a{color:var(--accent)}
footer{padding:28px 0 44px;color:var(--dim);font-size:13px}
'''


def page(lang, kind, doc, mod):
    ui = UI[lang]
    p = PATHS[lang]
    others = ''.join(
        f'<a href="{PATHS[l][kind]}" hreflang="{HTML_LANG[l]}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>'
        for l in ('pt', 'en', 'es'))
    alts = ''.join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="https://nenu-site.vercel.app{PATHS[l][kind]}">\n' for l in ('pt', 'en', 'es'))
    secs = '\n'.join(f'<section id="{slug(h)}"><h2>{inline(h)}</h2>\n{body(items)}</section>' for h, items in doc['sections'])
    toc = ''.join(f'<li><a href="#{slug(h)}">{inline(h)}</a></li>' for h, _ in doc['sections'])
    note = f'<p class="note">{inline(mod.NOTE)}</p>' if hasattr(mod, 'NOTE') else ''
    other_kind = 'privacy' if kind == 'terms' else 'terms'
    return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{doc['title']} · Nenu</title>
<meta name="description" content="{html.escape(doc['title'])} · Nenu, Rabbit Developers">
<link rel="icon" type="image/png" href="/favicon.png">
{alts}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap">
 <a class="logo" href="{p['home']}"><img src="/icon.png" alt="">Nenu</a>
 <div class="right"><a class="back" href="{p['home']}">{ui['back']}</a>
  <div class="lang" role="group" aria-label="{ui['lang']}">{others}</div></div>
</div></header>
<main><div class="wrap">
 <h1>{doc['title']}</h1>
 <p class="upd">{mod.UPDATED}</p>
 {note}
 <p class="intro">{inline(doc['intro'])}</p>
 <nav class="toc" aria-label="{ui['toc']}"><strong>{ui['toc']}</strong><ol>{toc}</ol></nav>
{secs}
 <p class="other"><a href="{p[other_kind]}">{ui['see'][kind]} →</a></p>
</div></main>
<footer><div class="wrap">Copyright © 2026 Rabbit Developers. {ui['rights']}</div></footer>
<script>
document.querySelectorAll('.lang a').forEach(a=>a.addEventListener('click',()=>{{try{{localStorage.setItem('nenu.lang',a.textContent.toLowerCase())}}catch(e){{}}}}));
</script>
</body>
</html>
'''


for lang in ('pt', 'en', 'es'):
    mod = load(lang)
    for kind, doc in (('terms', mod.TERMS), ('privacy', mod.PRIVACY)):
        out = ROOT / PATHS[lang][kind].strip('/') / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang, kind, doc, mod), encoding='utf-8')
        print('ok', out.relative_to(ROOT))
