#!/usr/bin/env python3
"""md -> chunk splice. usage: gen.py build SLUG   (content/SLUG.md, diagrams/SLUG.py)"""
import re, json, os, sys, struct, importlib.util, shutil
HOME=os.path.expanduser('~'); REPO=HOME+'/ms'; SITE=REPO+'/site'; CH=SITE+'/_next/static/chunks'
TOOLS=HOME+'/ms-tools'
# slug -> (chunk prefix, route dir, metadata slug)
CHAPTERS=json.load(open(TOOLS+'/chapters.json'))
BANNER_STYLE='{backgroundColor:"#FFF8E6",border:"1px solid #E3B341",borderRadius:"10px",padding:"14px 18px",marginBottom:"28px",fontSize:"16px",fontWeight:"500",lineHeight:"1.6",color:"#3F2C00"}'
def js(s): return json.dumps(s,ensure_ascii=False).replace('\u2028','\\u2028').replace('\u2029','\\u2029')
X='__X';F='__F';G='__G';L='__L'
def inline(s):
    """inline markup -> JS expression list items"""
    out=[];i=0;buf=''
    def flush():
        nonlocal buf
        if buf: out.append(js(buf)); buf=''
    pat=re.compile(r'\*\*(.+?)\*\*|(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])|`([^`]+)`|\{\{([a-z0-9-]+)\|(.+?)\}\}|\[([^\]]+)\]\(([^)]+)\)')
    pos=0
    for m in pat.finditer(s):
        buf+=s[pos:m.start()]; flush(); pos=m.end()
        if m.group(1) is not None: out.append(f'({X}.jsx)("strong",{{children:{inline_one(m.group(1))}}})')
        elif m.group(2) is not None: out.append(f'({X}.jsx)("em",{{children:{inline_one(m.group(2))}}})')
        elif m.group(3) is not None: out.append(f'({X}.jsx)("code",{{children:{js(m.group(3))}}})')
        elif m.group(4) is not None: out.append(f'({X}.jsx)({G}.A,{{id:{js(m.group(4))},children:{inline_one(m.group(5))}}})')
        else: out.append(f'({X}.jsx)({L}.i,{{href:{js(m.group(7))},children:{inline_one(m.group(6))}}})')
    buf+=s[pos:]; flush()
    return out
def inline_one(s):
    parts=inline(s)
    return parts[0] if len(parts)==1 else '['+','.join(parts)+']'
def pngsize(p):
    d=open(p,'rb').read(32); return struct.unpack('>II',d[16:24])
def parse(md, slug):
    media_map=json.load(open(SITE+'/_data/media_map.json'))
    lines=md.split('\n'); blocks=[]; i=0; fig=0; words=0; imgs=0
    while i<len(lines):
        l=lines[i]
        if not l.strip() or l.startswith('<!--'): i+=1; continue
        if l.startswith('```'):
            j=i+1; code=[]
            while not lines[j].startswith('```'): code.append(lines[j]); j+=1
            blocks.append(f'({X}.jsx)("pre",{{children:({X}.jsx)("code",{{children:{js(chr(10).join(code)+chr(10))}}})}})'); i=j+1; continue
        if l.startswith('::banner '):
            blocks.append(f'({X}.jsx)("div",{{style:{BANNER_STYLE},children:{js(l[9:])}}})'); i+=1; continue
        if l.startswith('::interactive '):
            nm=l[14:].strip(); fp=os.path.join(TOOLS,'interactives',slug,nm+'.js')
            blocks.append(open(fp).read().strip()); i+=1; continue
        if l.startswith('::fig '):
            fig+=1; body=l[6:]
            m=re.search(r' \| (\d+)x(\d+)$',body); w=h=None
            if m: w,h=int(m.group(1)),int(m.group(2)); body=body[:m.start()]
            ims=[]
            for part in body.split(' ;; '):
                src,alt=part.split(' | ',1); ims.append((src.strip(),alt.strip()))
            if (not w) and ims[0][0].startswith('/diagrams/'):
                fp=SITE+media_map[ims[0][0]]; ww,hh=pngsize(fp); w,h=ww,hh
            imgs+=len(ims)
            arr='['+','.join(f'{{src:{js(s)},alt:{js(a)}}}' for s,a in ims)+']'
            blocks.append(f'({X}.jsx)({F}.D,{{figureNumber:{fig},images:{arr},width:{w or 2400},height:{h or 1200}}})'); i+=1; continue
        if l.startswith('::table '):
            rows=json.loads(l[8:])
            def cell(tag,c): return f'({X}.jsx)(@T.{tag},{{children:{inline_one(c)}}})'
            head=f'({X}.jsx)(@T.thead,{{children:({X}.jsx)(@T.tr,{{children:[{",".join(cell("th",c) for c in rows[0])}]}})}})'
            body_=f'({X}.jsx)(@T.tbody,{{children:[{",".join(f"({X}.jsx)(@T.tr,{{children:[{chr(44).join(cell(chr(116)+chr(100),c) for c in r)}]}})" for r in rows[1:])}]}})'
            blocks.append(f'({X}.jsxs)(@T.table,{{children:[{head},{body_}]}})'); i+=1; continue
        if l.startswith('## '): blocks.append(f'({X}.jsx)(@T.h2,{{children:{inline_one(l[3:])}}})'); words+=len(l.split())-1; i+=1; continue
        if l.startswith('### '): blocks.append(f'({X}.jsx)(@T.h3,{{children:{inline_one(l[4:])}}})'); words+=len(l.split())-1; i+=1; continue
        if l.strip()=='---': blocks.append(f'({X}.jsx)(@T.hr,{{}})'); i+=1; continue
        m=re.match(r'^(\d+\. |- )',l)
        if m:
            ordered=l[0].isdigit(); items=[]
            while i<len(lines) and re.match(r'^(\d+\. |- )',lines[i]):
                items.append(re.sub(r'^(\d+\. |- )','',lines[i])); i+=1
            lis=','.join(f'({X}.jsx)(@T.li,{{children:{inline_one(x)}}})' for x in items); words+=sum(len(x.split()) for x in items)
            blocks.append(f'({X}.jsx)(@T.{"ol" if ordered else "ul"},{{children:[{lis}]}})'); continue
        # paragraph (may span lines until blank)
        para=[l]; i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(```|::|## |### |---$|\d+\. |- )',lines[i]): para.append(lines[i]); i+=1
        txt=' '.join(p.strip() for p in para); words+=len(txt.split())
        blocks.append(f'({X}.jsx)(@T.p,{{children:{inline_one(txt)}}})')
    return blocks, fig, imgs, words
TAGS='p,strong,em,hr,h3,h2,ol,li,code,ul,table,thead,tr,th,tbody,td,sup,caption,pre'.split(',')
def splice(slug, blocks):
    info=CHAPTERS[slug]; fn=[f for f in os.listdir(CH) if f.startswith(info['chunk']+'.') and f.endswith('.js')][0]
    p=CH+'/'+fn; s=open(p).read()
    m=re.search(r'return\(0,(\w+)\.jsxs\)\(\1\.Fragment,\{children:\[',s); assert m, 'no fragment'
    start=m.end()-1; depth=0; k=start; instr=False
    while True:
        c=s[k]
        if instr:
            if c=='\\': k+=1
            elif c=='"': instr=False
        else:
            if c=='"': instr=True
            elif c=='[': depth+=1
            elif c==']':
                depth-=1
                if depth==0: break
        k+=1
    T=re.search(r'let (\w+)=Object\.assign\(\{',s).group(1)
    blocks=[b.replace('@T.',T+'.') for b in blocks]
    children='['+',"\\n",'.join(blocks)+']'
    s=s[:start]+children+s[k+1:]
    # tag map
    s=re.sub(r'let '+T+r'=Object\.assign\(\{[^}]*\},',lambda mm:'let '+T+'=Object.assign({'+','.join(f'{x}:"{x}"' for x in TAGS)+'},',s,count=1)
    # runtime aliases
    if '__X=' not in s:
        mm=re.search(r'\w+\.d\(\w+,\{default:\(\)=>\w+\}\);',s)
        req=re.search(r'(\w+)\.r\(\w+\)',s).group(1)
        decl=f'var __X={req}(95155),__F={req}(9642),__G={req}(71221),__L={req}(66781),__R={req}(12115);'
        s=s[:mm.end()]+decl+s[mm.end():]
    if '__R=' not in s:
        req=re.search(r'(\w+)\.r\(\w+\)',s).group(1)
        s=s.replace('var __X=',f'var __R={req}(12115),__X=',1)
    # ensure link module present
    if '66781:(e,t,n)=>' not in s:
        src=open(CH+'/'+[f for f in os.listdir(CH) if f.startswith('524.')][0]).read()
        i=src.index('66781:(e,t,n)=>{'); mod=src[i:-len('}]);')]
        assert s.endswith('}]);'); s=s[:-len('}]);')]+','+mod+'}]);'
    open(p,'w').write(s)
    return fn
def finalize(slug, words, imgs):
    info=CHAPTERS[slug]; route=info['route']
    ip=SITE+route+'/index.html'; h=open(ip).read()
    h2=re.sub(r'>\d+<!-- --> words <span',f'>{words}<!-- --> words <span',h,count=1); open(ip,'w').write(h2)
    mp=[f for f in os.listdir(CH) if f.startswith('7213-')][0]; ms=open(CH+'/'+mp).read()
    pat=re.compile(r'(slug:"'+re.escape(info['meta'])+r'",wordCount:)\d+(,imageCount:)\d+')
    ms,n=pat.subn(lambda m:f'{m.group(1)}{words}{m.group(2)}{imgs}',ms); assert n==1,('meta',n)
    open(CH+'/'+mp,'w').write(ms)
    rp=SITE+'/_data/routes.json'; r=json.load(open(rp))
    for x in r:
        if x['route']==route: x['words_in_html']=words
    json.dump(r,open(rp,'w'),indent=1,ensure_ascii=False)
def blocks_of(md):
    return [b for b in re.split(r'\n\s*\n',md.strip('\n')) ]
def compose(slug):
    # base + patch. patch: '@@ anchor' lines then content inserted after first block containing anchor
    base=open(TOOLS+'/base/'+slug+'.md').read()
    # protect code fences (blank lines inside) by simple block split on blank lines outside fences
    blocks=[];cur=[];fence=False
    for l in base.split('\n'):
        if l.startswith('```'): fence=not fence
        if not l.strip() and not fence:
            if cur: blocks.append('\n'.join(cur)); cur=[]
        else: cur.append(l)
    if cur: blocks.append('\n'.join(cur))
    pp=TOOLS+'/patch/'+slug+'.md'
    if os.path.exists(pp):
        ptxt=open(pp).read(); parts=re.split(r'^@@ ?(.*)$',ptxt,flags=re.M)
        # parts: [pre, anchor1, content1, anchor2, content2...]
        for k in range(1,len(parts),2):
            anchor=parts[k].strip(); content=parts[k+1].strip('\n')
            content=re.sub(r'^::dg (\S+) \| (.*)$',lambda m:f'::fig /diagrams/{slug}/{m.group(1)}.png | {m.group(2)}',content,flags=re.M)
            if anchor=='END': blocks.append(content); continue
            if anchor=='START': blocks.insert(1,content); continue
            idx=[i for i,b in enumerate(blocks) if anchor in b]
            assert idx, ('anchor not found',anchor)
            i=idx[0]
            # keep insertion order stable for repeated anchors: insert after any previously inserted blocks
            j=i+1
            while j<len(blocks) and blocks[j].startswith('\x00'): j+=1
            blocks.insert(j,'\x00'+content)
        blocks=[b.lstrip('\x00') for b in blocks]
    out='\n\n'.join(blocks)
    out=re.sub(r'^::dg (\S+) \| (.*)$',lambda m:f'::fig /diagrams/{slug}/{m.group(1)}.png | {m.group(2)}',out,flags=re.M)
    # split multi-block content back into standalone blocks harmlessly
    open(TOOLS+'/content/'+slug+'.md','w').write(out+'\n')
    return out
def build(slug):
    sys.path.insert(0,TOOLS)
    dp=TOOLS+'/diagrams/'+slug+'.py'
    if os.path.exists(dp):
        spec=importlib.util.spec_from_file_location('dgm_'+slug.replace('-','_'),dp); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        figs=mod.figs(); import dg
        out='/tmp/dgout/'+slug; (None if os.environ.get("RESUME") or os.environ.get("ONLY") else shutil.rmtree(out,ignore_errors=True))
        dg.render_many(list(figs.items()),out)
        mp=json.load(open(SITE+'/_data/media_map.json'))
        for name in figs:
            dst=f'/media/dg-{slug}-{name}.png'; shutil.copy(f'{out}/{name}.png',SITE+dst); mp[f'/diagrams/{slug}/{name}.png']=dst
        json.dump(mp,open(SITE+'/_data/media_map.json','w'),indent=1)
    md=compose(slug)
    blocks,fig,imgs,words=parse(md,slug)
    fn=splice(slug,blocks); finalize(slug,words,imgs)
    print(slug,'chunk',fn,'figs',fig,'words',words)
if __name__=='__main__':
    if sys.argv[1]=='build': build(sys.argv[2])
