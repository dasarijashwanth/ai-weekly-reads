from pathlib import Path
import subprocess, shutil
def build_markdown(items, title="AI Weekly Reads"):
    lines=[f"# {title}", ""]
    for i in items:
        lines += [f"## {i.title}", f"Source: {i.source} | {i.url}", "", i.summary or "_No summary yet._", ""]
    return "\n".join(lines)
def build_substack(items):
    return build_markdown(items, "AI Weekly Reads: this week in AI") + "\nThanks for reading. Subscribe for next week.\n"
def build_epub(markdown_path, epub_path):
    if not shutil.which("pandoc"): return None
    subprocess.run(["pandoc", str(markdown_path), "-o", str(epub_path)], check=True)
    return Path(epub_path)
def write_outputs(items, out="output"):
    out=Path(out); out.mkdir(parents=True, exist_ok=True)
    (out/"latest.md").write_text(build_markdown(items))
    (out/"substack.md").write_text(build_substack(items))
    build_epub(out/"latest.md", out/"latest.epub")
    return out
