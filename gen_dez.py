import json,re,sys
docx=open(sys.argv[1]).read().split('\n'); shas=dict(l.split('\t')[:2] for l in open(sys.argv[2]).read().strip().split('\n'))
cap={}; cur=None
for line in docx:
    m=re.match(r'^(\d{2})/12 · ',line.strip())
    if m: cur=m.group(1); cap[cur]=[]; continue
    if line.startswith('Semana ') or line.startswith('Legendas 5àsec'): cur=None; continue
    if cur: cap[cur].append(line.strip())
C={k:'\n'.join(l for l in v if l) for k,v in cap.items()}
for k,v in C.items(): assert 'seco' not in v.lower() and 'locker' not in v.lower(), k
def n(d,kind,k,ext):
    return [f'{d}_{kind}.{ext}'] if k==1 else [f'{d}_{kind}_{i}.{ext}' for i in range(1,k+1)]
S=[]
def story(d,k,ext,post=None,slot='story'): S.append({'date':f'{post or d}/12','type':'story','assets':n(d,'story',k,ext),'caption':'','slot':slot})
def feed(d,k,ext,post=None,slot='feed'): S.append({'date':f'{post or d}/12','type':'feed' if k==1 else 'carousel','assets':n(d,'feed',k,ext),'caption':C[d],'slot':slot})
def reel(d): S.append({'date':f'{d}/12','type':'reel','assets':[f'{d}_reel.mp4'],'cover':f'{d}_capa.jpg','caption':C[d],'slot':'reels'})
# 18/12: perdeu 9h e 12h -> sai hoje às 19h. Carrossel PRIMEIRO (Criar carrossel lê a legenda de $('Selecionar post do dia').first())
feed('18',2,'jpg',slot='reels'); story('18',2,'jpg',slot='reels')
story('19',1,'png'); feed('19',1,'png')
feed('04',2,'jpg',post='20')          # atrasado 04/12 -> 20/12
story('21',1,'png'); feed('21',1,'png')
story('22',4,'jpg'); feed('22',4,'jpg')
reel('23')
story('24',1,'png'); feed('24',1,'png')
reel('25')
story('26',4,'png'); feed('26',4,'png')
feed('12',1,'png',post='27')          # atrasado 12/12 -> 27/12
story('28',1,'jpg'); feed('28',1,'jpg')
feed('16',3,'png',post='29')          # atrasado 16/12 -> 29/12
story('30',1,'png'); feed('30',1,'png')
reel('31')
for e in S:
    for a in e['assets']+([e['cover']] if e.get('cover') else []): assert a[:2] in shas, a
json.dump(S,open(sys.argv[3],'w'),ensure_ascii=False,indent=1)
js='const JSD="https://cdn.jsdelivr.net/gh/guilhermemarquesia/5asec-midia-dezembro";\n'
js+='const PAGES="https://guilhermemarquesia.github.io/5asec-midia-dezembro";\n'
js+='// commit isolado por dia (branch dia-DD, < 50MB) -> evita o 403 "Package size exceeded 50 MB" do jsDelivr\n'
js+='const DAY_SHA='+json.dumps(shas)+';\n'
js+='const SCHEDULE='+json.dumps(S,ensure_ascii=False)+';\n'
js+=open(sys.argv[5]).read()
open(sys.argv[4],'w').write(js); print(len(S),'entradas')
