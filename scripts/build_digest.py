import argparse
from .models import Item
from .discovery import load_sources, load_inbox, discover
from .transcript import get_transcript
from .summarize import Summarizer
from .digest import write_outputs
SAMPLE=[Item(id="demo1", title="Agents in production", source="Demo Podcast", url="https://example.com/ep1", transcript="Agents need budgets and approval gates. Evals catch regressions before users do. Teams that log every tool call debug faster and ship safer systems."), Item(id="demo2", title="RAG that works", source="Demo Channel", url="https://example.com/v1", transcript="Good retrieval beats a bigger model. Chunking, citations, and test sets matter. Measure answer quality weekly and fix the worst failures first.")]
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--sample", action="store_true"); ap.add_argument("--out", default="output")
    a=ap.parse_args()
    items=SAMPLE if a.sample else discover(load_sources(), load_inbox())
    s=Summarizer()
    for i in items:
        i.transcript=get_transcript(i) or i.transcript
        i.summary=s.summarize(i)
    write_outputs(items, a.out)
    print(f"Wrote {len(items)} items to {a.out}/")
if __name__=="__main__": main()
