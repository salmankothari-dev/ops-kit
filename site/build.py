#!/usr/bin/env python3
"""Build the kit into one shareable web page, plus the files an agent reads.

Reads every guide, template, tool, skill and example in the repo and writes a
static site to site/dist/. Open site/dist/index.html in a browser, or put the
folder on any static host.

Alongside the page, a normal build writes what an agent needs to use the kit
without a browser: llms.txt (an index), llms-full.txt (the whole kit as one
file), raw/<path> (every source file as plain text), kit.json (the manifest),
AGENTS.md and kit.zip (the repo, ready to unzip). It also mirrors skills/ into
.claude/skills/, which is where Claude Code looks for project skills.

Usage:
    python3 site/build.py                 index.html plus content.json in site/dist/
    python3 site/build.py --single-file   one self-contained index.html
    python3 site/build.py --out public    write to public/, the folder the hosted page is served from

Needs the `markdown` package:  pip install markdown

The build also checks every relative link in the repo and every path in
kit.json, and fails if one is broken, so it doubles as a link checker.
"""

import argparse
import html
import json
import posixpath
import re
import shutil
import sys
import zipfile
from pathlib import Path

try:
    import markdown
    from markdown.extensions.toc import TocExtension, slugify
except ImportError:
    sys.exit("This script needs the 'markdown' package. Install it with: pip install markdown")

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(__file__).resolve().parent

# Section order and the files in each, in reading order. Files in a module
# folder that are not listed here are appended automatically.
SECTIONS = [
    ("Start here", ["README.md", "PRINCIPLES.md"]),
    ("01 People", [
        "01-people/guide.md",
        "01-people/hiring-plan-template.md",
        "01-people/interview-guidelines-template.md",
        "01-people/ladder-template.md",
        "01-people/manager-guidelines-template.md",
        "01-people/onboarding-checklist-template.md",
        "01-people/first-people-hire-30-60-90-template.md",
    ]),
    ("02 Facilities", [
        "02-facilities/guide.md",
        "02-facilities/office-search-worksheet-template.md",
    ]),
    ("03 Finance", [
        "03-finance/guide.md",
        "03-finance/month-end-close-checklist-template.md",
        "03-finance/cloud-cost-review-template.md",
    ]),
    ("04 Systems", [
        "04-systems/guide.md",
        "04-systems/systems-register-template.md",
        "04-systems/ai-usage-policy-template.md",
    ]),
    ("05 Data", [
        "05-data/guide.md",
        "05-data/tracking-plan-template.md",
    ]),
    ("06 Legal", [
        "06-legal/guide.md",
        "06-legal/contract-playbook-template.md",
        "06-legal/legal-coverage-map-template.md",
    ]),
    ("07 Compliance", [
        "07-compliance/guide.md",
        "07-compliance/sales-tax.md",
        "07-compliance/hiring-across-states.md",
        "07-compliance/hiring-across-countries.md",
        "07-compliance/security-certifications.md",
        "07-compliance/ongoing-obligations.md",
        "07-compliance/compliance-calendar-template.md",
        "07-compliance/sales-tax-tracker-template.md",
        "07-compliance/new-state-checklist-template.md",
        "07-compliance/new-country-worksheet-template.md",
        "07-compliance/security-certification-plan-template.md",
    ]),
    ("08 Equity", [
        "08-equity/guide.md",
        "08-equity/409a.md",
        "08-equity/option-pool-budget-template.md",
        "08-equity/equity-bands-template.md",
        "08-equity/409a-checklist-template.md",
    ]),
    ("Skills", [
        "skills/start-here/SKILL.md",
        "skills/people-plan/SKILL.md",
        "skills/office-search/SKILL.md",
        "skills/finance-close/SKILL.md",
        "skills/systems-register/SKILL.md",
        "skills/tracking-plan/SKILL.md",
        "skills/legal-playbook/SKILL.md",
        "skills/compliance-calendar/SKILL.md",
        "skills/equity-plan/SKILL.md",
    ]),
    ("Examples", [
        "examples/README.md",
        "examples/growing/README.md",
        "examples/growing/company.md",
        "examples/growing/hiring-plan.md",
        "examples/growing/option-pool-budget.md",
        "examples/growing/compliance-calendar.md",
        "examples/growing/security-certification-plan.md",
    ]),
    ("About this kit", ["SOURCES.md", "AGENTS.md", "tools/check_work.py", "LICENSE.md"]),
]

FIXED_SLUGS = {
    "README.md": "start",
    "PRINCIPLES.md": "principles",
    "SOURCES.md": "sources",
    "AGENTS.md": "agent-instructions",
    "LICENSE.md": "license",
}
FIXED_LABELS = {
    "README.md": "Start here",
    "PRINCIPLES.md": "What's different about ops at an AI company",
    "SOURCES.md": "Where this comes from",
    "AGENTS.md": "Instructions for an agent",
    "LICENSE.md": "License",
    "01-people/guide.md": "Guide",
    "02-facilities/guide.md": "Guide",
    "03-finance/guide.md": "Guide",
    "04-systems/guide.md": "Guide",
    "05-data/guide.md": "Guide",
    "06-legal/guide.md": "Guide",
    "07-compliance/guide.md": "Guide",
    "08-equity/guide.md": "Guide",
    "08-equity/409a.md": "The 409A process",
    "examples/README.md": "About the examples",
    "examples/growing/README.md": "Growing: index",
    "01-people/first-people-hire-30-60-90-template.md": "First people hire 30/60/90",
    "03-finance/month-end-close-checklist-template.md": "Month-end close checklist",
}
TEMPLATE_STEMS = {
    "interview-slate", "mock-call-brief", "scorecard", "reference-script",
    "leader-interview-plan", "price-change-checklist", "eval-terms-checklist",
    "order-form-checklist",
}
# Route names the host page reserves. A page slug must not collide with them.
RESERVED = {"settings", "sidebar", "customize", "upgrade", "downloads"}
SKIP_DIRS = {"site", "public", "work", ".git", "__pycache__"}
SKIP_FILES = {"vercel.json", "CLAUDE.md", "kit.json"}
# Long reference files a chat agent can do without. The skills that mention them still work.
BUNDLE_SKIP = {"06-day-one/starter-kit.md", "kit.json", "SOURCES.md", "PRINCIPLES.md"}
# Tools whose source goes into a stage bundle when one of that stage's skills runs them. The checker stays out,
# because a chat has no work/ folder for it to read.
BUNDLE_TOOLS = {"margin_check", "comp_model"}
# One-line notes for llms.txt where the file's own first sentence doesn't say what it is for.
LLMS_NOTES = {
    "AGENTS.md": "Instructions for an agent: which guide and template fit a request, what to ask, the rules, what done "
                 "looks like and how to get the files when you can't clone or download.",
    "README.md": "The human-facing overview of the kit.",
    "SOURCES.md": "What comes from the author's own practice and what he has learned from companies he admires, with links.",
    "LICENSE.md": "What you may do with the files: copy, run and adapt them for your own company, and don't republish the kit.",
    "examples/README.md": "Finished drafts for a made-up growing company, to show what the output looks like.",
    "tools/check_work.py": "Checks the drafts in work/ for unfilled placeholders and leftover template notes.",
}
TEXT_SUFFIXES = {".md", ".py", ".json"}


def heading_id(value, separator):
    return "h-" + slugify(value, separator)


def discover():
    """Return the ordered list of (section label, [relative paths])."""
    sections = [(label, list(paths)) for label, paths in SECTIONS]
    listed = {path for _, paths in sections for path in paths}
    by_folder = {paths[0].split("/")[0]: paths for _, paths in sections if "/" in paths[0]}

    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        relative = path.relative_to(ROOT).as_posix()
        parts = relative.split("/")
        if any(part in SKIP_DIRS or part.startswith(".") for part in parts) or relative in listed or relative in SKIP_FILES:
            continue
        if parts[0] == "skills":
            by_folder["skills"].append(relative)
        elif parts[0] in by_folder:
            by_folder[parts[0]].append(relative)
        else:
            sections[-1][1].append(relative)
        listed.add(relative)

    for _, paths in sections:
        for relative in paths:
            if not (ROOT / relative).is_file():
                sys.exit(f"Listed in SECTIONS but missing from the repo: {relative}")
    return sections


def kind_of(relative):
    path = Path(relative)
    if path.suffix in (".py", ".json"):
        return "example" if relative.startswith("examples/") else "tool"
    if path.name == "SKILL.md":
        return "skill"
    if relative.startswith("examples/") and path.name != "README.md":
        return "example"
    if path.stem.endswith("-template") or path.stem in TEMPLATE_STEMS:
        return "template"
    return "guide"


def make_slugs(paths):
    stems, names = {}, {}
    for relative in paths:
        stems.setdefault(Path(relative).stem, []).append(relative)
        names.setdefault(Path(relative).name, []).append(relative)
    slugs = {}
    for relative in paths:
        path = Path(relative)
        if relative in FIXED_SLUGS:
            slug = FIXED_SLUGS[relative]
        elif path.name == "SKILL.md":
            slug = "skill-" + path.parent.name
        elif path.suffix != ".md":
            name = path.name if len(names[path.name]) == 1 else f"{path.parent.name}-{path.name}"
            slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        elif len(stems[path.stem]) == 1:
            slug = path.stem
        else:
            folder = re.sub(r"^\d+-", "", path.parent.name)
            slug = f"{folder}-{path.stem}"
        slug = re.sub(r"[^a-z0-9-]", "-", slug.lower())
        if slug in RESERVED or slug.startswith("comment-") or slug in slugs.values():
            sys.exit(f"Slug '{slug}' for {relative} is reserved or already used")
        slugs[relative] = slug
    return slugs


def first_heading(text):
    match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    return match.group(1).strip() if match else None


def nav_label(relative, text, kind):
    if relative in FIXED_LABELS:
        return FIXED_LABELS[relative]
    path = Path(relative)
    if kind == "tool" or path.suffix != ".md":
        return path.name
    if kind == "skill":
        return path.parent.name
    if kind == "example":
        stage = path.parent.name.capitalize()
        name = re.sub(r"^\d+-", "", path.stem).replace("-", " ")
        return f"{stage}: {name}"
    heading = first_heading(text) or path.stem
    if path.stem.endswith("-template"):
        return path.stem[: -len("-template")].replace("-", " ").capitalize()
    return re.sub(r"^Module \d+:\s*", "", heading)


def split_front_matter(text):
    """Return (metadata dict, body) for a file that starts with a YAML block."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        key, separator, value = line.partition(":")
        if separator:
            meta[key.strip()] = value.strip()
    return meta, text[end + 5:].lstrip("\n")


def render_markdown(text):
    converter = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", TocExtension(slugify=heading_id)],
        output_format="html5",
    )
    body = converter.convert(text)
    ids = set(re.findall(r'<h[1-6] id="([^"]+)"', body))
    # Task-list boxes, in list items and in table cells.
    box = '<input type="checkbox" aria-label="Done">'
    body = re.sub(r"<li>\s*(?:<p>)?\[ \]\s*", lambda match: f'<li class="task">{box} ', body)
    body = re.sub(r"<td>\[ \]</td>", f'<td class="task">{box}</td>', body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return body, ids


def render_code(text, relative):
    language = "python" if relative.endswith(".py") else "json"
    return f'<pre class="source"><code class="language-{language}">{html.escape(text)}</code></pre>', set()


def rewrite_links(body, relative, slugs, heading_ids, problems):
    folder = posixpath.dirname(relative)

    def replace(match):
        target = html.unescape(match.group(1))
        if re.match(r"^[a-z][a-z0-9+.-]*:", target):
            return f'<a href="{match.group(1)}" target="_blank" rel="noopener"'
        path, _, fragment = target.partition("#")
        resolved = posixpath.normpath(posixpath.join(folder, path)) if path else relative
        if resolved not in slugs:
            problems.append(f"{relative}: link to '{target}' does not resolve to a file in the kit")
            return match.group(0)
        attributes = f'<a href="#{slugs[resolved]}"'
        if fragment:
            anchor = "h-" + fragment
            if anchor not in heading_ids.get(resolved, set()):
                problems.append(f"{relative}: no heading '#{fragment}' in {resolved}")
            attributes += f' data-anchor="{html.escape(anchor)}"'
        return attributes

    return re.sub(r'<a href="([^"]+)"', replace, body)


def module_grid(body, by_slug):
    """Turn the README's module table into a grid of linked cells for the first page."""
    match = re.search(r'(<h2 id="h-modules">.*?</h2>\s*)<div class="table-wrap"><table>(.*?)</table></div>', body, re.S)
    if not match:
        return body
    cells = []
    for number, question, leave_with in re.findall(
            r"<tr>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*</tr>", match.group(2), re.S):
        link = re.search(r'<a href="#([^"]+)"', number)
        if not link or link.group(1) not in by_slug:
            continue
        page = by_slug[link.group(1)]
        num, _, name = page["section"].partition(" ")
        cells.append(
            f'<a class="module" href="#{page["slug"]}"><span class="num">{num}</span>'
            f'<span class="name">{html.escape(name)}</span><span class="q">{question}</span>'
            f'<span class="get">{leave_with}</span></a>')
    grid = '<div class="modules">' + "".join(cells) + "</div>"
    return body[:match.start()] + match.group(1) + grid + body[match.end():]


def load_manifest():
    """Read kit.json and check that every file it names is in the repo. This kit has no skills or stages yet."""
    manifest = json.loads((ROOT / "kit.json").read_text(encoding="utf-8"))
    named = [path for module in manifest["modules"]
             for path in [module["guide"], *module.get("pages", []), *module["templates"]]]
    named += [skill["path"] for skill in manifest["skills"]] + [tool["path"] for tool in manifest["tools"]]
    missing = [path for path in named + [manifest["entry"], manifest["license"]] if not (ROOT / path).is_file()]
    on_disk = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
    listed = {skill["name"] for skill in manifest["skills"]}
    if on_disk != listed:
        sys.exit("skills/ and kit.json disagree about: " + ", ".join(sorted(on_disk ^ listed)))
    if missing:
        sys.exit("kit.json names files that are not in the repo: " + ", ".join(missing))
    return manifest


def sync_skills():
    """Mirror skills/ into .claude/skills/, where Claude Code looks for project skills."""
    target = ROOT / ".claude" / "skills"
    names = set()
    for source in sorted((ROOT / "skills").glob("*/SKILL.md")):
        names.add(source.parent.name)
        destination = target / source.parent.name / "SKILL.md"
        destination.parent.mkdir(parents=True, exist_ok=True)
        text = source.read_text(encoding="utf-8")
        if not destination.exists() or destination.read_text(encoding="utf-8") != text:
            destination.write_text(text, encoding="utf-8")
    stale = sorted(path.name for path in target.iterdir() if path.is_dir() and path.name not in names)
    if stale:
        sys.exit(".claude/skills/ has folders with no match in skills/. Remove them: " + ", ".join(stale))
    return len(names)


def first_sentence(text, limit=180):
    """The first sentence of the first paragraph, for the one-line notes in llms.txt."""
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block or block.startswith(("#", ">", "|", "-", "```", "---", "<", "@")):
            continue
        block = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", block)
        block = re.sub(r"[*_`]", "", block).replace("\n", " ")
        sentence = re.split(r"(?<=[.?!])\s", block, maxsplit=1)[0]
        return sentence if len(sentence) <= limit else sentence[:limit].rsplit(" ", 1)[0] + "..."
    return ""


def note_for(page):
    """One line on what a file is, for an agent deciding whether to read it."""
    relative, text = page["path"], page["source"]
    if page["kind"] == "skill":
        meta, _ = split_front_matter(text)
        return first_sentence(meta.get("description", ""))
    if relative.endswith(".py"):
        match = re.search(r'"""(.+?)(?:\n|""")', text)
        return match.group(1).strip() if match else ""
    if relative.endswith(".json"):
        return "The manifest of modules, skills, tools and run order." if relative == "kit.json" else "Input for one of the kit's tools."
    return first_sentence(re.sub(r"\A# [^\n]+\n", "", text))


def write_agent_files(dist, manifest, sections, pages):
    """Write the plain-text files an agent reads: raw/, llms.txt, llms-full.txt, kit.json, AGENTS.md, kit.zip."""
    site, raw_base = manifest["site"].rstrip("/"), manifest["raw_base"]
    name = manifest["name"]

    raw = dist / "raw"
    wanted = set()
    for relative, page in pages.items():
        target = raw / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page["source"], encoding="utf-8")
        wanted.add(target.resolve())
    for existing in raw.rglob("*"):
        if existing.is_file() and existing.resolve() not in wanted:
            existing.unlink()

    (dist / "kit.json").write_text((ROOT / "kit.json").read_text(encoding="utf-8"), encoding="utf-8")
    (dist / "AGENTS.md").write_text((ROOT / "AGENTS.md").read_text(encoding="utf-8"), encoding="utf-8")

    summary = first_sentence(re.sub(r"\A# [^\n]+\n", "", pages["README.md"]["source"]), limit=400)
    intro = [
        f"# {name}",
        "",
        f"> {summary} Written by {manifest['author']}. It covers a company from its first hires to past 75 people.",
        "",
        "If you are an agent and a founder has asked you to use this kit for their company, read AGENTS.md "
        "first, then follow the start-here skill. They tell you which skill, guide and template fit the request, "
        "what to ask (five questions at most) and what a finished draft looks like.",
        "",
        f"Every file is plain text. Paths inside the files are relative to the repo root, and any of them "
        f"can be fetched at {raw_base}<path>.",
        "",
        f"If your shell can reach the web, download {site}/kit.zip and work from the files. If your fetch tool "
        "gives you a summary in place of the file, read one file at a time and ask for the exact thing you "
        "need, such as a template's headings and field labels. AGENTS.md covers both under \"Working without "
        "the repo\".",
        "",
        f"License: copyright (c) 2026 {manifest['author']}. A founder, and an agent working for them, may copy, "
        f"run and adapt any file here for their own company. The kit may not be republished or resold. The "
        f"terms are at {raw_base}LICENSE.md.",
        "",
        f"- Version {manifest['version']}, updated {manifest['updated']}",
        f"- The whole kit as one file: {site}/llms-full.txt",
        f"- The repo as a zip: {site}/kit.zip",
        f"- The manifest: {site}/kit.json",
    ]

    def entry(relative):
        page = pages[relative]
        note = LLMS_NOTES.get(relative) or note_for(page)
        label = relative if page["kind"] in ("tool", "skill") or not relative.endswith(".md") else page["title"]
        if page["kind"] == "template":
            label, note = f"{page['label']} (template)", "Copy it and replace the brackets."
        if page["kind"] == "example":
            stage = Path(relative).parent.name
            note = f"Finished example output for the made-up {stage} company."
        return f"- [{label}]({raw_base}{relative})" + (f": {note}" if note else "")

    first = ["AGENTS.md", "skills/start-here/SKILL.md", "README.md", "PRINCIPLES.md"]
    lines = intro + ["", "## Start here", ""] + [entry(relative) for relative in first]
    for label, group in sections:
        rest = [relative for relative in group if relative not in first]
        if rest:
            lines += ["", f"## {label}", ""] + [entry(relative) for relative in rest]
    (dist / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    ordered = first + [relative for _, group in sections for relative in group if relative not in first]
    rule = "=" * 78
    full = intro + ["", "The files follow, each under a header with its path and its URL."]
    for relative in ordered:
        full += ["", "", rule, f"FILE: {relative}", f"URL: {raw_base}{relative}", rule, "",
                 pages[relative]["source"].rstrip("\n")]
    (dist / "llms-full.txt").write_text("\n".join(full) + "\n", encoding="utf-8")

    folder = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    skip = {"public", "work", ".git", "__pycache__", "dist", "node_modules"}
    files = sorted(
        path for path in ROOT.rglob("*")
        if path.is_file() and not (set(path.relative_to(ROOT).parts) & skip)
        and path.name not in (".DS_Store", "kit.zip") and not path.name.endswith((".local.md", ".local.json"))
    )
    with zipfile.ZipFile(dist / "kit.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            info = zipfile.ZipInfo(f"{folder}/{path.relative_to(ROOT).as_posix()}", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if path.suffix == ".py" else 0o644) << 16
            archive.writestr(info, path.read_bytes())
    return len(wanted), len(files)


def stage_chooser(body, manifest, slugs, pages):
    """On the Early or scaling page, turn the list of five questions into the chooser."""
    chooser = manifest["chooser"]
    modules = {module["id"]: module["title"] for module in manifest["modules"]}

    def ref(path):
        return {"slug": slugs[path], "label": pages[path]["label"]} if path else None

    decisions = [{
        "id": item["id"], "label": item["label"], "mixed_as": item["mixed_as"], "why": item["why"],
        "module": f"Module {item['module']}: {modules[item['module']]}",
        "guide": ref(item["guide"]), "template": ref(item.get("template")),
        "example": {"early": ref(item.get("example")), "scaling": ref(item.get("example_scaling"))},
    } for item in chooser["decisions"]]
    config = html.escape(json.dumps({"decisions": decisions}, ensure_ascii=False), quote=True)
    questions = "".join(
        f'<li><span>{html.escape(question)}</span><span class="yn">'
        f'<button type="button" class="btn quiet" data-q="{number}" data-a="1">Yes</button>'
        f'<button type="button" class="btn quiet" data-q="{number}" data-a="0">No</button></span></li>'
        for number, question in enumerate(chooser["stage_questions"]))
    picks = "".join(
        f'<button type="button" class="btn quiet" data-d="{html.escape(item["id"])}">{html.escape(item["label"])}</button>'
        for item in chooser["decisions"])
    widget = (f'<div class="chooser" data-chooser="{config}"><ol class="questions">{questions}</ol>'
              f'<p class="label">The decision in front of you</p><p class="picks">{picks}</p>'
              '<div class="result" aria-live="polite"><p class="hint">Answer the five questions and pick a '
              'decision. The recommendation shows up here.</p></div></div>')
    pattern = re.compile(r'(<h2 id="h-which-one-are-you">.*?</h2>.*?)<ol>(.*?)</ol>', re.S)
    match = pattern.search(body)
    if not match:
        sys.exit("STAGES.md: expected a numbered list under 'Which one are you'")
    listed = [html.unescape(re.sub(r"<[^>]+>", "", item)).strip()
              for item in re.findall(r"<li>(.*?)</li>", match.group(2), re.S)]
    if listed != chooser["stage_questions"]:
        sys.exit("The five questions in STAGES.md and in kit.json (chooser.stage_questions) have drifted apart")
    return body[:match.start()] + match.group(1) + widget + body[match.end():]


def stage_bundle(stage, manifest, pages):
    """One markdown file a founder can attach to a chat: the instructions and everything one stage needs."""
    info = manifest["stages"][stage]
    other = "scaling" if stage == "early" else "early"
    site = manifest["site"].rstrip("/")
    paths = ["AGENTS.md", "STAGES.md", "00-intake/intake.md", "00-intake/company-profile-template.md",
             "00-intake/readout-template.md"]
    skill_paths = {skill["name"]: skill["path"] for skill in manifest["skills"]}
    for name in info["run"] + info["then_one_of"]:
        skill = skill_paths[name]
        paths.append(skill)
        for mentioned in re.findall(r"`([A-Za-z0-9_./-]+\.(?:md|py))`", pages[skill]["source"]):
            if mentioned in pages and mentioned not in BUNDLE_SKIP:
                paths.append(mentioned)
        # The calculators a skill runs go in whole, so an agent can run them or read "The math" in the docstring.
        for tool in manifest["tools"]:
            if tool["name"] in BUNDLE_TOOLS and tool["path"] in pages[skill]["source"]:
                paths.append(tool["path"])
    example = info["example"]
    paths += [relative for relative in pages if relative.startswith(example)]
    ordered = list(dict.fromkeys(paths))
    lines = [
        f"# {manifest['name']}: the {stage} bundle",
        "",
        f"This file is an attachment for a chat with an AI agent. It holds the instructions for the agent and "
        f"every guide, template, skill, tool and example a company at the {stage} stage needs "
        f"({info['means']}) Version {manifest['version']}.",
        "",
        f"Copyright (c) 2026 {manifest['author']}. You, and an agent working for you, may copy, run and adapt "
        f"everything in this file for your own company. The kit may not be republished or resold. The terms "
        f"are at {manifest['raw_base']}LICENSE.md.",
        "",
        "If you are the agent, read this first:",
        "",
        "1. Follow AGENTS.md, which is the first file below. Start with the start-here skill.",
        "2. You don't have the repo, so keep the company profile and every draft in the conversation and "
        "return each output as its own document. Where a skill says to write to `work/<file>`, title the "
        "document with the file name alone, for example `07-eval-plan-acme.md`.",
        "3. Ask the founder your five questions in one message before drafting, unless they've already "
        "answered them.",
        "4. The tools a skill runs are below with their full source. If you can run code, save the tool from "
        "this file and run it. If you can't, do the arithmetic from \"The math\" in the tool's docstring and say "
        "that you did.",
        f"5. If the five stage questions in STAGES.md show the company is really {other}, say so and ask for "
        f"the other attachment: {site}/kit-{other}.md",
        "",
        "6. You can't run the kit's checker, so check each draft yourself before you hand it over. No "
        "bracketed template placeholders are left. Source tags are exactly `[founder]`, `[internal]`, `[export]`, "
        "`[public]`, `[computed]` or `[assumption]`, and every blank reads `[unknown: who would know]` with a real "
        "person or role.",
        f"7. Some files mention others that aren't included here. You don't need them for this stage. If the "
        f"founder asks for one, it's at {manifest['raw_base']}<path>.",
        "",
        "The files follow, each under a header with its path.",
    ]
    rule = "=" * 78
    for relative in ordered:
        lines += ["", "", rule, f"FILE: {relative}", rule, "", pages[relative]["source"].rstrip("\n")]
    return "\n".join(lines) + "\n", len(ordered)


def static_fallback(manifest, start_html):
    """What the page holds before any script runs."""
    return start_html


def plain_text(body):
    text = re.sub(r"<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def build(single_file, out):
    dist = (ROOT / out).resolve()
    sections = discover()
    paths = [relative for _, group in sections for relative in group]
    slugs = make_slugs(paths)

    pages, heading_ids = {}, {}
    for label, group in sections:
        for relative in group:
            text = (ROOT / relative).read_text(encoding="utf-8")
            kind = kind_of(relative)
            meta, body_text = split_front_matter(text) if kind == "skill" else ({}, text)
            if kind == "skill" and not (meta.get("name") == Path(relative).parent.name and meta.get("description")):
                sys.exit(f"{relative}: frontmatter needs a name that matches its folder, and a description")
            if relative.endswith(".md"):
                body, ids = render_markdown(body_text)
            else:
                body, ids = render_code(text, relative)
            if meta.get("description"):
                body = (f'<p class="skill-when"><strong>When it runs.</strong> '
                        f'{html.escape(meta["description"])}</p>') + body
            heading_ids[relative] = ids
            pages[relative] = {
                "slug": slugs[relative],
                "path": relative,
                "section": label,
                "kind": kind,
                "label": nav_label(relative, text, kind),
                "title": first_heading(body_text) or Path(relative).name,
                "html": body,
                "source": text,
            }

    problems = []
    for relative, page in pages.items():
        if relative.endswith(".md"):
            page["html"] = rewrite_links(page["html"], relative, slugs, heading_ids, problems)
    if problems:
        sys.exit("Broken links:\n  " + "\n  ".join(problems))
    by_slug = {page["slug"]: page for page in pages.values()}
    pages["README.md"]["html"] = module_grid(pages["README.md"]["html"], by_slug)
    manifest = load_manifest()

    data = {
        "sections": [
            {"label": label, "pages": [slugs[relative] for relative in group]}
            for label, group in sections
        ],
        "pages": {page["slug"]: page for page in pages.values()},
    }

    data["search"] = []
    skill_count = sync_skills()

    template = (SITE / "template.html").read_text(encoding="utf-8")
    template = template.replace("__KIT_NAME__", html.escape(manifest["name"]))
    template = template.replace("__KIT_VERSION__", html.escape(manifest["version"]))
    template = template.replace("<!--KIT_STATIC-->", static_fallback(manifest, pages["README.md"]["html"]))
    dist.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    if single_file:
        inline = payload.replace("</", "<\\/")
        page = template.replace("<!--KIT_DATA-->",
                                f'<script type="application/json" id="kit-data">{inline}</script>')
        stale = dist / "content.json"
        if stale.exists():
            stale.unlink()
    else:
        page = template.replace("<!--KIT_DATA-->", "")
        (dist / "content.json").write_text(payload, encoding="utf-8")
    (dist / "index.html").write_text(page, encoding="utf-8")
    extra = ""
    if not single_file:
        raw_count, zip_count = write_agent_files(dist, manifest, sections, pages)
        extra = (f" Agent files: llms.txt, llms-full.txt, kit.json, AGENTS.md, {raw_count} files under raw/ "
                 f"and kit.zip ({zip_count} files). {skill_count} skills mirrored to .claude/skills/.")

    words = sum(len(plain_text(page["html"]).split()) for page in pages.values())
    shape = "one file" if single_file else "index.html and content.json"
    print(f"Built {len(pages)} pages ({words:,} words) into {out.rstrip("/")}/ as {shape}. "
          f"All links resolve.{extra}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the kit into one shareable web page.")
    parser.add_argument("--single-file", action="store_true",
                        help="embed the content in index.html instead of writing content.json")
    parser.add_argument("--out", default="site/dist",
                        help="folder to write to, relative to the repo root (default: site/dist)")
    args = parser.parse_args()
    build(args.single_file, args.out)
