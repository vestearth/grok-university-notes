#!/usr/bin/env python3
"""Build human HTML pages and machine-readable JSON from the markdown notes."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://vestearth.github.io/grok-university-notes"
SNAPSHOT = "2026-12-13"

TRACKS = [
    (
        "AI Fluency",
        [
            "ai-adoption-maturity-model",
            "ai-durable-skills-framework",
            "ai-foundations",
        ],
    ),
    (
        "Grok Build",
        [
            "coding-agents",
            "directing-agents",
            "getting-started-with-grok-build",
            "cloud-agents-and-automations",
            "grok-build-for-admins",
            "model-selection-and-token-efficiency",
            "rules-skills-and-mcps",
        ],
    ),
    (
        "Grok Bot",
        [
            "getting-started-with-grok-bot-in-5-steps",
            "grok-bot-best-practices",
            "introduction-to-grok-bot",
            "meet-grok-bot",
            "grok-bot-for-admins",
            "grok-bot-for-enterprise-teams",
            "ship-code-at-scale",
            "grok-bot-for-customer-support",
            "grok-bot-for-financial-services",
            "grok-bot-for-gtm",
            "grok-bot-for-marketing",
            "spacexsi-for-higher-education",
        ],
    ),
]


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{m.group(1)}</a>',
        text,
    )
    return text


def md_to_html(markdown: str) -> str:
    lines = markdown.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("# "):
            out.append(f"<h1>{inline(line[2:].strip())}</h1>")
            i += 1
            continue
        if line.startswith("## "):
            out.append(f"<h2>{inline(line[3:].strip())}</h2>")
            i += 1
            continue
        if line.startswith("### "):
            out.append(f"<h3>{inline(line[4:].strip())}</h3>")
            i += 1
            continue
        if line.strip() == "---":
            out.append("<hr>")
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            body_rows = [r for r in rows if not re.match(r"^\|\s*-+", r)]
            table = ["<table>"]
            for idx, row in enumerate(body_rows):
                cells = [c.strip() for c in row.strip("|").split("|")]
                tag = "th" if idx == 0 else "td"
                table.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cells) + "</tr>")
            table.append("</table>")
            out.append("".join(table))
            continue
        if re.match(r"^[-*] ", line) or re.match(r"^\d+\. ", line):
            ordered = bool(re.match(r"^\d+\. ", line))
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines):
                if not lines[i].strip():
                    look = i + 1
                    while look < len(lines) and not lines[look].strip():
                        look += 1
                    if look < len(lines) and (
                        re.match(r"^[-*] ", lines[look]) or re.match(r"^\d+\. ", lines[look])
                    ):
                        i = look
                        continue
                    break
                if not (re.match(r"^[-*] ", lines[i]) or re.match(r"^\d+\. ", lines[i])):
                    break
                item = re.sub(r"^([-*] |\d+\. )", "", lines[i])
                items.append(f"<li>{inline(item)}</li>")
                i += 1
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
            continue
        para = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "-", "*")) and not re.match(r"^\d+\. ", lines[i]) and lines[i].strip() != "---":
            para.append(lines[i])
            i += 1
        out.append(f"<p>{inline(' '.join(p.strip() for p in para))}</p>")
    return "\n".join(out)


def parse_note(path: Path) -> dict:
    text = path.read_text()
    title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
    track = re.search(r"\*\*สาย:\*\*\s*(.+)", text)
    scope = re.search(r"\*\*ขอบเขตที่อ่าน:\*\*\s*(.+)", text)
    sources = re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", text.split("## Sources", 1)[-1] if "## Sources" in text else "")
    points = []
    if "## สาระสำคัญ" in text:
        block = text.split("## สาระสำคัญ", 1)[1]
        block = block.split("## ", 1)[0]
        points = [re.sub(r"^[-*] ", "", line).strip() for line in block.splitlines() if line.startswith("- ")]
    return {
        "id": path.stem,
        "title": title,
        "track": track.group(1).strip() if track else "",
        "reading_scope": scope.group(1).strip() if scope else "",
        "key_points": points,
        "markdown": text,
        "sources": [{"label": label, "url": url} for label, url in sources],
        "html_path": f"notes/{path.stem}.html",
        "markdown_path": f"notes/{path.stem}.md",
    }


def page(title: str, body: str, current: str = "") -> str:
    nav = [
        ("index.html", "หน้าแรก"),
        ("overview.html", "สรุปที่ใช้กับงานจริง"),
        ("catalog.html", "สารบัญ"),
        ("connect.html", "ต่อ UI ของคุณเอง"),
    ]
    links = []
    for href, label in nav:
        current_attr = ' aria-current="page"' if href == current else ""
        links.append(f'<a href="{href}"{current_attr}>{label}</a>')
    return f"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="โน้ตสรุป Grok University สำหรับคนอ่าน และสำหรับ UI ที่ดึงข้อมูลไปแสดงเอง">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Thai:wght@400;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/site.css">
  <link rel="alternate" type="application/json" href="data/catalog.json" title="Catalog JSON">
  <link rel="alternate" type="text/plain" href="llms.txt" title="llms.txt">
</head>
<body>
  <a class="skip" href="#main">ข้ามไปเนื้อหา</a>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="index.html">Grok University Notes</a>
      <nav class="nav" aria-label="หลัก">{''.join(links)}</nav>
    </div>
  </header>
  <main id="main" class="wrap">
    {body}
  </main>
  <footer class="site-footer">
    <div class="wrap muted">
      โน้ตส่วนตัวเพื่อการแบ่งปัน ไม่ใช่คอร์สทางการ · อ่านต้นทางที่ <a href="https://learn.grok.com/catalog">learn.grok.com/catalog</a>
    </div>
  </footer>
</body>
</html>
"""


def note_page(note: dict, prev_note: dict | None, next_note: dict | None) -> str:
    body_md = note["markdown"]
    # Point in-note navigation at human pages.
    body_md = body_md.replace("](../catalog.md)", "](../catalog.html)")
    body_md = body_md.replace("](../README.md)", "](../index.html)")
    body_md = body_md.replace("](../catalog.html)", "](../catalog.html)")
    content = md_to_html(body_md)
    # The converter already emits h1 from markdown.
    pager = ['<nav class="pager" aria-label="โน้ตก่อนหน้าและถัดไป">']
    if prev_note:
        pager.append(f'<a href="{prev_note["id"]}.html">ก่อนหน้า: {html.escape(prev_note["title"])}</a>')
    else:
        pager.append("<span></span>")
    if next_note:
        pager.append(f'<a href="{next_note["id"]}.html">ถัดไป: {html.escape(next_note["title"])}</a>')
    pager.append("</nav>")
    machine = (
        f'<p class="muted">ไฟล์สำหรับเครื่องอ่าน: '
        f'<a href="{note["id"]}.md">Markdown</a> · '
        f'<a href="../data/notes.json">notes.json</a></p>'
    )
    html_page = page(f'{note["title"]} · Grok University Notes', content + machine + "".join(pager))
    return html_page.replace('href="assets/', 'href="../assets/').replace('href="index.html"', 'href="../index.html"').replace('href="overview.html"', 'href="../overview.html"').replace('href="catalog.html"', 'href="../catalog.html"').replace('href="connect.html"', 'href="../connect.html"').replace('href="data/', 'href="../data/').replace('href="llms.txt"', 'href="../llms.txt"')


def catalog_cards(notes: list[dict]) -> str:
    chunks = []
    by_id = {n["id"]: n for n in notes}
    for track, ids in TRACKS:
        anchor = {"AI Fluency": "ai-fluency", "Grok Build": "grok-build", "Grok Bot": "grok-bot"}[track]
        chunks.append(f'<section class="track" data-track>')
        chunks.append(f'<h2 id="{anchor}">{html.escape(track)}</h2>')
        chunks.append('<ul class="card-list">')
        for note_id in ids:
            note = by_id[note_id]
            chunks.append(
                "<li data-search=\"{search}\">"
                "<a class=\"title\" href=\"notes/{id}.html\">{title}</a>"
                "<span class=\"scope\">{scope}</span>"
                "</li>".format(
                    search=html.escape(f'{note["title"]} {note["track"]} {note["reading_scope"]}'.lower(), quote=True),
                    id=note["id"],
                    title=html.escape(note["title"]),
                    scope=html.escape(note["reading_scope"]),
                )
            )
        chunks.append("</ul>")
        chunks.append("</section>")
    return "\n".join(chunks)


def main() -> None:
    notes = [parse_note(ROOT / "notes" / f"{note_id}.md") for _, ids in TRACKS for note_id in ids]
    if len(notes) != 22:
        raise SystemExit(f"expected 22 notes, found {len(notes)}")

    catalog = {
        "title": "Grok University Notes",
        "unofficial": True,
        "snapshot_date": SNAPSHOT,
        "language": "th",
        "source_catalog": "https://learn.grok.com/catalog",
        "human": {
            "home": f"{SITE}/",
            "overview": f"{SITE}/overview.html",
            "catalog": f"{SITE}/catalog.html",
        },
        "machine": {
            "catalog_json": f"{SITE}/data/catalog.json",
            "notes_json": f"{SITE}/data/notes.json",
            "llms_txt": f"{SITE}/llms.txt",
            "markdown_example": f"{SITE}/notes/ai-foundations.md",
        },
        "tracks": [{"name": name, "ids": ids} for name, ids in TRACKS],
        "items": [
            {
                "id": n["id"],
                "title": n["title"],
                "track": n["track"],
                "reading_scope": n["reading_scope"],
                "html_url": f"{SITE}/{n['html_path']}",
                "markdown_url": f"{SITE}/{n['markdown_path']}",
                "sources": n["sources"],
            }
            for n in notes
        ],
    }
    notes_payload = {
        "title": "Grok University Notes",
        "snapshot_date": SNAPSHOT,
        "items": [
            {
                "id": n["id"],
                "title": n["title"],
                "track": n["track"],
                "reading_scope": n["reading_scope"],
                "key_points": n["key_points"],
                "markdown": n["markdown"],
                "html_url": f"{SITE}/{n['html_path']}",
                "markdown_url": f"{SITE}/{n['markdown_path']}",
                "sources": n["sources"],
            }
            for n in notes
        ],
    }

    data_dir = ROOT / "data"
    data_dir.mkdir(exist_ok=True)
    (data_dir / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    (data_dir / "notes.json").write_text(json.dumps(notes_payload, ensure_ascii=False, indent=2) + "\n")

    llms = [
        "# Grok University Notes",
        "",
        "> Unofficial personal study notes from Grok University. Not official course material.",
        "",
        f"- Snapshot date: {SNAPSHOT}",
        f"- Human site: {SITE}/",
        f"- Catalog JSON: {SITE}/data/catalog.json",
        f"- Full notes JSON: {SITE}/data/notes.json",
        f"- Source catalog: https://learn.grok.com/catalog",
        "",
        "## Notes",
    ]
    for n in notes:
        llms.append(f"- [{n['title']}]({SITE}/{n['markdown_path']}): {n['reading_scope']}")
    (ROOT / "llms.txt").write_text("\n".join(llms) + "\n")

    home_body = f"""
    <h1>อ่านโน้ต Grok University ได้ทันที</h1>
    <p class="lede">สรุป 22 รายการ สำหรับคนที่อยากใช้ AI ทำงานจริง อ่านเมื่อ 13 ธันวาคม 2026 จากบทความ บทเรียนข้อความ หรือ Session notes ของผู้สอน</p>
    <p class="muted">ไม่ได้ดูบันทึกวิดีโอเต็ม ไม่ได้ทำแบบทดสอบ และไม่ได้ขอ badge</p>
    <p><a href="overview.html">เริ่มจากสรุปที่ใช้กับงานจริง</a> · <a href="catalog.html">เปิดสารบัญ 22 รายการ</a></p>
    <h2>เลือกตามสาย</h2>
    <ul class="card-list">
      <li><a class="title" href="catalog.html#ai-fluency">AI Fluency</a><span class="scope">พื้นฐานโมเดล ทักษะที่ใช้ข้ามเครื่องมือ และระดับการมอบหมายงาน</span></li>
      <li><a class="title" href="catalog.html#grok-build">Grok Build</a><span class="scope">สั่งงานเอเจนต์ ตรวจโค้ด เลือกโมเดล และตั้งค่าทีม</span></li>
      <li><a class="title" href="catalog.html#grok-bot">Grok Bot</a><span class="scope">ตั้งบอทประจำ งานทีม และงานเฉพาะทาง เช่น support หรือ GTM</span></li>
    </ul>
    <h2>ถ้าจะใช้ UI ของคุณเอง</h2>
    <p>ดึง <a href="data/catalog.json">catalog.json</a> หรือ <a href="data/notes.json">notes.json</a> ไปแสดงในแอปหรือเอเจนต์ได้ รายละเอียดอยู่ที่หน้า <a href="connect.html">ต่อ UI ของคุณเอง</a></p>
    """
    (ROOT / "index.html").write_text(page("Grok University Notes", home_body, "index.html"))

    overview_html = md_to_html((ROOT / "overview.md").read_text().replace("](catalog.md)", "](catalog.html)"))
    (ROOT / "overview.html").write_text(page("สรุปที่ใช้กับงานจริง · Grok University Notes", overview_html, "overview.html"))

    catalog_body = f"""
    <h1>สารบัญ 22 รายการ</h1>
    <p>แต่ละรายการมีขอบเขตที่อ่านกำกับไว้ ค้นชื่อคอร์สหรือสายได้จากช่องด้านล่าง</p>
    <label for="q">ค้นโน้ต</label>
    <input class="search" id="q" type="search" placeholder="เช่น context, MCP, Grok Bot" autocomplete="off">
    <p class="muted" id="search-status" hidden></p>
    {catalog_cards(notes)}
    <script>
      const input = document.getElementById('q');
      const status = document.getElementById('search-status');
      const items = [...document.querySelectorAll('[data-search]')];
      input.addEventListener('input', () => {{
        const q = input.value.trim().toLowerCase();
        let shown = 0;
        for (const item of items) {{
          const match = !q || item.dataset.search.includes(q);
          item.hidden = !match;
          if (match) shown += 1;
        }}
        for (const track of document.querySelectorAll('[data-track]')) {{
          track.hidden = ![...track.querySelectorAll('[data-search]')].some(item => !item.hidden);
        }}
        status.hidden = false;
        status.textContent = q ? ('พบ ' + shown + ' รายการ') : '';
      }});
    </script>
    """
    (ROOT / "catalog.html").write_text(page("สารบัญ · Grok University Notes", catalog_body, "catalog.html"))

    connect_body = f"""
    <h1>ต่อ UI ของคุณเอง</h1>
    <p>ถ้าไม่ต้องการใช้หน้าอ่านนี้ ให้ดึงไฟล์ด้านล่างไปแสดงในแอป เว็บ หรือเอเจนต์ของคุณเองได้ GitHub Pages ส่ง <code>Access-Control-Allow-Origin: *</code> สำหรับไฟล์สาธารณะชุดนี้</p>
    <ul class="machine">
      <li>สารบัญแบบย่อ: <a href="data/catalog.json">{SITE}/data/catalog.json</a></li>
      <li>โน้ตเต็มพร้อมสาระสำคัญ: <a href="data/notes.json">{SITE}/data/notes.json</a></li>
      <li>รายการสำหรับเอเจนต์: <a href="llms.txt">{SITE}/llms.txt</a></li>
      <li>Markdown รายไฟล์ เช่น <a href="notes/ai-foundations.md">{SITE}/notes/ai-foundations.md</a></li>
    </ul>
    <h2>ลำดับที่แนะนำ</h2>
    <ol>
      <li>อ่าน <code>catalog.json</code> เพื่อได้ชื่อ ขอบเขต และลิงก์</li>
      <li>ถ้าต้องการเนื้อหาทั้งชุด ให้ใช้ <code>notes.json</code></li>
      <li>ถ้าต้องการทีละเรื่อง ให้ดึงไฟล์ Markdown ของรายการนั้น</li>
    </ol>
    <p>ชุดนี้ยังไม่ใช่ MCP server เพราะหน้านี้เป็นไฟล์นิ่งบน GitHub Pages ผู้ใช้ที่ต้องการต่อแบบ MCP ต้องมีเซิร์ฟเวอร์แยกในภายหลัง</p>
    """
    (ROOT / "connect.html").write_text(page("ต่อ UI ของคุณเอง · Grok University Notes", connect_body, "connect.html"))

    for idx, note in enumerate(notes):
        prev_note = notes[idx - 1] if idx else None
        next_note = notes[idx + 1] if idx + 1 < len(notes) else None
        (ROOT / "notes" / f"{note['id']}.html").write_text(note_page(note, prev_note, next_note))

    not_found = page(
        "ไม่พบหน้านี้ · Grok University Notes",
        "<h1>ไม่พบหน้านี้</h1><p>ลองกลับไปที่ <a href=\"index.html\">หน้าแรก</a> หรือ <a href=\"catalog.html\">สารบัญ</a></p>",
    )
    (ROOT / "404.html").write_text(not_found)
    print(f"built {len(notes)} notes")


if __name__ == "__main__":
    main()
