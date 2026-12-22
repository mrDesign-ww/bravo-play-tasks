#!/usr/bin/env python3
"""Build the front page from tasks.json."""
import html, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATUS = {"review": ("На согласовании", "In review"), "done": ("Готово", "Done")}
tasks = json.loads((ROOT / "tasks.json").read_text(encoding="utf-8"))
rows = []
for t in sorted(tasks, key=lambda x: (x["date"], x["id"]), reverse=True):
    if not (ROOT / f"tw-{t['id']}" / "index.html").is_file():
        sys.exit(f"no page for task {t['id']}")
    ru, en = STATUS[t["status"]]
    d = ".".join(reversed(t["date"].split("-")))
    e = html.escape
    rows.append(f'<a class="task" href="tw-{t["id"]}/"><span class="name"><span class="ru">{e(t["ru"])}</span>'
                f'<span class="en">{e(t["en"])}</span></span><span class="meta">TW {t["id"]} · {d}</span>'
                f'<span class="st {t["status"]}"><span class="ru">{ru}</span><span class="en">{en}</span></span></a>')
page = """<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>BRAVO PLAY · задачи</title><style>
:root { --fg:#141a21; --mut:#5d6775; --line:#e3e7ec; --soft:#f4f6f8; }
* { box-sizing:border-box; } body { margin:0; font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif; color:var(--fg); background:#fff; }
html[lang=ru] .en, html[lang=en] .ru { display:none !important; }
.wrap { max-width:860px; margin:0 auto; padding:28px 20px 64px; }
header { display:flex; justify-content:space-between; gap:16px; align-items:center; margin-bottom:20px; }
h1 { font-size:26px; line-height:1.2; margin:0; }
.lang { display:inline-flex; border:1px solid var(--line); border-radius:999px; padding:4px; background:var(--soft); }
.lang button { border:0; background:none; font:600 13px/1 inherit; font-family:inherit; padding:8px 14px; border-radius:999px; cursor:pointer; color:var(--mut); }
.lang button[aria-pressed=true] { background:#fff; color:var(--fg); box-shadow:0 1px 3px rgba(0,0,0,.12); }
.task { display:grid; grid-template-columns:1fr auto; gap:4px 16px; padding:16px 0; border-top:1px solid var(--line); color:inherit; text-decoration:none; }
.task:hover .name { text-decoration:underline; } .name { font-weight:600; font-size:16px; } .meta { color:var(--mut); font-size:13.5px; grid-row:2; }
.st { align-self:start; font-size:12px; font-weight:650; padding:4px 10px; border-radius:999px; white-space:nowrap; }
.st.done { background:#e3f6ec; color:#0f7a4f; } .st.review { background:#fff1dc; color:#a15c00; }
</style></head><body><div class="wrap"><header><h1><span class="ru">BRAVO PLAY · задачи</span><span class="en">BRAVO PLAY · tasks</span></h1>
<div class="lang" role="group" aria-label="Language"><button type="button" data-l="ru">RU</button><button type="button" data-l="en">EN</button></div></header>
ROWS
</div><script>
const set = l => { document.documentElement.lang = l; try { localStorage.setItem('lang', l); } catch (e) {} document.querySelectorAll('[data-l]').forEach(b => b.setAttribute('aria-pressed', b.dataset.l === l)); };
let s; try { s = localStorage.getItem('lang'); } catch (e) {} set(s === 'en' ? 'en' : 'ru');
document.querySelectorAll('[data-l]').forEach(b => b.addEventListener('click', () => set(b.dataset.l)));
</script></body></html>
"""
(ROOT / "index.html").write_text(page.replace("ROWS", "\n".join(rows)), encoding="utf-8", newline="\n")
print(f"index.html: {len(rows)} tasks")
