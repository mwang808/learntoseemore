# Local V6.0 RC dist QA: compares dist/ against the V5.3 reference at ../v53/dist.
# Run after `npm run build`: python3 scripts/qa-dist.py
import os,re,html,json,sys
ROOT=os.path.expanduser('~/workspace/louvre')
NEW=f'{ROOT}/v6-isolated/learntoseemore-astro/dist'
REF=f'{ROOT}/v6-isolated/v53/dist'
fails=[]; notes=[]
def check(cond,msg):
    if not cond: fails.append(msg)
    return cond
def pages(base):
    out=[]
    for dp,_,fs in os.walk(base):
        for f in fs:
            if f.endswith('.html'): out.append(os.path.relpath(os.path.join(dp,f),base))
    return sorted(out)
new=pages(NEW); ref=pages(REF)
stubs=['louvre/index.html','louvre.html/index.html']
content=[p for p in new if p not in stubs]
check(len(content)==54,f'content pages {len(content)} != 54')
check(content==ref,f'route set differs from v53: {set(content)^set(ref)}')
check(all(os.path.exists(os.path.join(NEW,s)) for s in stubs),'redirect stubs missing')
def route(p): return '/'+p.replace('index.html','')
def text(h):
    h=re.sub(r'<script.*?</script>','',h,flags=re.S); h=re.sub(r'<style.*?</style>','',h,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h))).strip()
vid_new={}; titles={}
for p in content:
    h=open(os.path.join(NEW,p)).read(); r=route(p)
    t=re.findall(r'<title>(.*?)</title>',h); titles[p]=t[0] if t else ''
    check(len(t)==1 and t[0].strip(),f'{p}: title count {len(t)}')
    lang='zh' if p.startswith('zh/') else 'en'
    check(f'<html lang="{lang}"' in h,f'{p}: html lang')
    check('content="noindex,nofollow"' in h,f'{p}: noindex missing')
    # canonical/hreflang/OG absolute + correct
    en_r='/'+p[3:].replace('index.html','') if lang=='zh' else r
    zh_r='/zh'+en_r if en_r!='/' else '/zh/'
    for pat,exp in [(r'<link rel="canonical" href="([^"]+)"',f'https://learntoseemore.com{r}'),
                    (r'hreflang="en" href="([^"]+)"',f'https://learntoseemore.com{en_r}'),
                    (r'hreflang="zh" href="([^"]+)"',f'https://learntoseemore.com{zh_r}'),
                    (r'property="og:url" content="([^"]+)"',f'https://learntoseemore.com{r}')]:
        m=re.search(pat,h); check(m and m.group(1)==exp,f'{p}: {pat[:30]} = {m.group(1) if m else None} != {exp}')
    m=re.search(r'property="og:image" content="([^"]+)"',h)
    check(m and m.group(1).startswith('https://learntoseemore.com/images/'),f'{p}: og:image {m.group(1) if m else None}')
    # language switch reciprocal: hrefs to en_r and zh_r present
    check(f'href="{en_r}"' in h and f'href="{zh_r}"' in h,f'{p}: language switch hrefs')
    # internal links/assets resolve
    for u in re.findall(r'(?:href|src)="([^"]+)"',h):
        if u.startswith(('http://','https://','#','mailto:')): continue
        path=u.split('#')[0]
        if not path: continue
        check(path.startswith('/'),f'{p}: non-root internal {u}')
        fp=os.path.join(NEW,path.lstrip('/'))
        ok=os.path.isfile(fp) or os.path.isfile(os.path.join(fp,'index.html'))
        check(ok,f'{p}: broken internal {u}')
    # placeholders / removed sections
    low=h.lower()
    for bad in ['ltsm:','placeholder','story &amp; context','故事与背景','challenge','takeaway','<h2>what to look for</h2>','<h2>看什么</h2>','关于这件作品','unverified','尚未核实','needs-review','image pending','图片待补充']:
        check(bad not in low,f'{p}: forbidden text {bad!r}')
    if '/artworks/' in '/'+p:
        ids=re.findall(r'youtube-nocookie\.com/embed/([\w-]{11})',h)
        check(len(ids)==1,f'{p}: embed count {len(ids)}')
        vid_new[p]=ids[0] if ids else None
        check(h.count('data-video-lang=')==2,f'{p}: video buttons')
        check('data-video-link' in h and 'youtube.com/watch?v=' in h,f'{p}: watch fallback')
        for head in (['作品简介','细节赏析','基本信息','相关作品','图片署名与来源','观看视频'] if lang=='zh' else ['About the Artwork','A Closer Look','Key facts','Related works','Image credits','Watch the video']):
            check(head in h,f'{p}: missing heading {head}')
# video IDs vs v53 (embed + script records)
ref_ids={}
for p in ref:
    if '/artworks/' in '/'+p:
        h=open(os.path.join(REF,p)).read()
        ref_ids[p]=re.search(r'youtube-nocookie\.com/embed/([\w-]{11})',h).group(1)
check(vid_new==ref_ids,'embed video IDs differ from v53')
allids=set()
for p in content:
    if '/artworks/' in '/'+p:
        h=open(os.path.join(NEW,p)).read()
        allids.update(re.findall(r'"id":"([\w-]{11})"',h))
check(len(allids)==46,f'distinct video IDs in records {len(allids)} != 46')
# titles parity vs v53
for p in content:
    rt=re.search(r'<title>(.*?)</title>',open(os.path.join(REF,p)).read()).group(1)
    check(html.unescape(titles[p])==html.unescape(rt),f'{p}: title {titles[p]!r} != v53 {rt!r}')
# sitemap
sm=open(os.path.join(NEW,'sitemap-0.xml')).read()
locs=re.findall(r'<loc>([^<]+)</loc>',sm)
check(len(locs)==54,f'sitemap locs {len(locs)}')
check(all(l.startswith('https://learntoseemore.com/') for l in locs),'sitemap absolute')
check(not any('/louvre/' in l or 'louvre.html' in l for l in locs),'sitemap contains redirect stub')
# rendered text parity: every v53 visible text token chunk should appear in new (spot: full text containment per page, normalized)
diff_pages=[]
for p in content:
    rt=text(open(os.path.join(REF,p)).read()); nt=text(open(os.path.join(NEW,p)).read())
    # v53 nav/footer same; check sentence-level: split ref into chunks by ' . ' won't work zh. Use word-set containment for en, char 8-gram for zh
    if p.startswith('zh/'):
        grams={rt[i:i+8] for i in range(0,len(rt)-8,4)}
        miss=[g for g in grams if g not in nt]
        ratio=1-len(miss)/max(len(grams),1)
    else:
        words=set(rt.split()); miss=[w for w in words if w not in nt]; ratio=1-len(miss)/max(len(words),1)
    if ratio<0.98: diff_pages.append((p,round(ratio,3),miss[:5]))
check(not diff_pages,f'text parity <98%: {diff_pages[:6]}')
notes.append(f'text parity pages below 98%: {len(diff_pages)}')
print('FAILURES',len(fails))
for f in fails[:40]: print(' -',f)
print('notes',notes)
print('content pages',len(content),'stubs',len(new)-len(content),'video ids',len(allids),'sitemap',len(locs))
json.dump({'fails':fails,'notes':notes},open('/tmp/qa-results.json','w'))
sys.exit(1 if fails else 0)
