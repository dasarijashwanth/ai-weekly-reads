from scripts.models import Item
from scripts.discovery import dedupe, make_id, discover
from scripts.summarize import extractive_summary
from scripts.digest import build_markdown, build_substack
def test_dedupe():
    a=Item(id="1",title="A",source="s",url="u"); assert len(dedupe([a,a]))==1
def test_id_stable(): assert make_id("https://x.com")==make_id("https://x.com")
def test_summary():
    t="Agents need budgets. Agents need evals. Cooking is fun. Agents need logs."
    assert "Agents" in extractive_summary(t,2)
def test_digest():
    i=Item(id="1",title="Hello",source="Pod",url="https://x",summary="Sum.")
    assert "## Hello" in build_markdown([i]) and "Subscribe" in build_substack([i])
def test_discover_inbox():
    items=discover([], ["https://example.com/a","https://example.com/a"])
    assert len(items)==1
