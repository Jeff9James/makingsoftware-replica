#!/usr/bin/env python3
"""Voice lint for chapter prose. Fails a chapter that drifts from the measured register.

usage: python3 lint_voice.py [slug ...]      (default: every tools/content/<slug>.md)
"""
import json, os, re, statistics, sys
from pathlib import Path

TOOLS = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(TOOLS, 'content')

BANNED = [
    "now for the clever part", "that's it.", "that is it.", "everything else is details",
    "worth sitting with", "sentence worth adding", "it is tempting to", "it's tempting to",
    "so far we can", "here's the thing", "here is the thing", "let's", "let us",
    "this is why the", "the whole point is", "what this means is", "in this section",
    "as we saw", "as we'll see", "we'll come back to", "before we get into",
    "the first thing to notice", "the key insight", "the interesting part is",
    "what makes this", "this is the part where", "and that's the", "which brings us to",
]
BOX = set('─│┌┐└┘├┤┬┴┼━┃╔╗╚╝║╠╣╦╩╬╭╮╯╰╱╲╳▁▔')

ABBREV = ('e.g.', 'i.e.', 'etc.', 'vs.', 'Mr.', 'Dr.', 'cf.', ' et al.', 'no.', 'Fig.')


def prose_blocks(md):
    """yield prose paragraphs; skip directives, headings, tables and fenced code."""
    md = re.sub(r'```.*?```', '', md, flags=re.S)
    out = []
    for block in re.split(r'\n\s*\n', md.strip()):
        s = block.strip()
        if not s:
            continue
        if s.startswith('::') or s.startswith('<!--'):
            continue
        if re.match(r'^#{1,6} ', s):
            continue
        if s.startswith('|'):
            continue
        if set(s) <= set('-*_ '):
            continue
        out.append(s)
    return out


PREVIEW_DIR = Path(__file__).resolve().parent / 'previews'


def norm_text(t):
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'\{\{[a-z0-9-]+\|(.+?)\}\}', r'\1', t)
    t = t.replace('*', '').replace('`', '').replace('#', '')
    return re.sub(r'\s+', ' ', t).strip().lower()


def credited_lines(slug):
    if not slug:
        return set()
    p = PREVIEW_DIR / f'{slug}.txt'
    if not p.exists():
        return set()
    out = set()
    for line in p.read_text().split('\n'):
        n = norm_text(line)
        if len(n.split()) >= 3:
            out.add(n)
    return out


def credited_opening(md, slug=None):
    """Prose blocks that are Dan's published text rather than ours."""
    if '::banner' not in md or 'Dan Hollick' not in md:
        return set()
    credited = set(prose_blocks(md.split('\n## ', 1)[0]))
    lines = credited_lines(slug)
    if lines:
        for b in prose_blocks(md):
            n = norm_text(b)
            if n in lines or any(l.startswith(' '.join(n.split()[:10])) for l in lines):
                credited.add(b)
    return credited


def our_headings(md, slug=None):
    lines = credited_lines(slug)
    opening_end = md.find('\n## ')
    if opening_end < 0:
        opening_end = 0
    count = 0
    for m in re.finditer(r'^#{1,6} (.+)$', md, flags=re.M):
        if m.start() < opening_end:
            continue
        if norm_text(m.group(1)) in lines:
            continue
        count += 1
    return count


def boxes_outside_credit(md, slug=None):
    lines = credited_lines(slug)
    txt = md
    if lines:
        def repl(m):
            first = norm_text(m.group(1).split('\n')[0])
            return '' if first and first in lines else m.group(0)
        txt = re.sub(r'```\n(.*?)```', repl, txt, flags=re.S)
    return sorted({c for c in txt if c in BOX})


def sentences(text):
    t = text
    for a in ABBREV:
        t = t.replace(a, a.replace('.', '\u0001'))
    t = re.sub(r'\b(\d)\.(\d)', lambda m: m.group(1) + '\u0001' + m.group(2), t)
    parts = re.split(r'(?<=[.!?])\s+', t)
    return [p.replace('\u0001', '.').strip() for p in parts if p.strip()]


def clean_inline(s):
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
    s = re.sub(r'\{\{[a-z0-9-]+\|(.+?)\}\}', r'\1', s)
    s = s.replace('**', '').replace('`', '')
    return s


def lint(slug, md):
    opening = credited_opening(md, slug)
    blocks = [b for b in prose_blocks(md) if b not in opening]
    prose = []
    italics = bold = 0
    for b in blocks:
        italics += len(re.findall(r'(?<!\*)\*(?!\s)([^*]+?)(?<!\s)\*(?!\*)', b))
        bold += len(re.findall(r'\*\*', b)) // 2
        prose.append(clean_inline(b))

    all_sent = []
    for p in prose:
        all_sent += sentences(p)
    lens = [len(s.split()) for s in all_sent if s.split()]
    plens = [len(p.split()) for p in prose]

    body = '\n'.join(prose).lower()
    banned = [b for b in BANNED if b in body]
    boxes = boxes_outside_credit(md, slug)
    headings = our_headings(md, slug)
    questions = sum(s.count('?') for s in all_sent)

    mean = statistics.mean(lens) if lens else 0
    median = statistics.median(lens) if lens else 0
    short_paras = [n for n in plens if n < 60]
    fails = []
    if not (20 <= mean <= 24):
        fails.append(f'mean sentence {mean:.1f} not in 20-24')
    if lens and max(lens) > 40:
        fails.append(f'longest sentence {max(lens)} > 40')
    if len(short_paras) > 1:
        fails.append(f'{len(short_paras)} paragraphs under 60 words (max 1)')
    if italics:
        fails.append(f'{italics} italic runs')
    if bold:
        fails.append(f'{bold} bold runs')
    if banned:
        fails.append('banned: ' + ', '.join(sorted(set(banned))[:6]))
    if boxes:
        fails.append('box drawing: ' + ''.join(boxes))
    if headings > 4:
        fails.append(f'{headings} headings (max 4)')
    if questions > 1:
        fails.append(f'{questions} questions (max 1)')

    return dict(slug=slug, sentences=len(lens), mean=round(mean, 1), median=median,
                longest=max(lens) if lens else 0, under10=round(100 * sum(1 for n in lens if n < 10) / max(len(lens), 1)),
                over35=round(100 * sum(1 for n in lens if n > 35) / max(len(lens), 1)),
                paragraphs=len(plens), min_para=min(plens) if plens else 0,
                short_paras=len(short_paras), italics=italics, bold=bold,
                headings=headings, questions=questions, banned=len(banned), fails=fails)


def main():
    slugs = sys.argv[1:]
    if not slugs:
        slugs = sorted(f[:-3] for f in os.listdir(CONTENT) if f.endswith('.md'))
    rows = []
    for s in slugs:
        p = os.path.join(CONTENT, s + '.md')
        if not os.path.exists(p):
            print(f'{s}: no composed content (build it first)')
            continue
        rows.append(lint(s, open(p).read()))
    print(f"{'chapter':40}{'sent':>5}{'mean':>6}{'med':>5}{'max':>5}{'<10%':>6}{'>35%':>6}{'paras':>6}{'minp':>5}{'<60':>4}{'ital':>5}{'bold':>5}{'h':>3}{'q':>3}  fails")
    for r in rows:
        print(f"{r['slug']:40}{r['sentences']:5}{r['mean']:6}{r['median']:5}{r['longest']:5}"
              f"{r['under10']:6}{r['over35']:6}{r['paragraphs']:6}{r['min_para']:5}{r['short_paras']:4}"
              f"{r['italics']:5}{r['bold']:5}{r['headings']:3}{r['questions']:3}  {'; '.join(r['fails']) or 'pass'}")
    json.dump(rows, open('/tmp/voice-lint.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
