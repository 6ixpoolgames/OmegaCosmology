"""Check the manuscript, navigation, extracted text and numerical examples. Run after compile_book.py."""
from pathlib import Path
from html.parser import HTMLParser
import math, re, sys, os, subprocess, unicodedata
from pypdf import PdfReader
os.chdir(Path(__file__).resolve().parent)
pdf = Path("output/pdf/The_Value_of_What_Follows.pdf")
r = PdfReader(pdf)
files = sorted(Path("chapters").glob("*.md"))
s = [p.read_text(encoding="utf8").strip() for p in files]
assert len(s) == 21
assert all(s[i].startswith('# '+str(i)+'. ') for i in range(1,13))
summary = '> **TL;DR**'
outline = Path('Outline.md').read_text(encoding='utf8')
assert outline.count(summary) == 13
for i,b in enumerate(s):
    assert b.count('TL;DR') == int(0 <= i <= 12)
    if 0 <= i <= 12:
        assert b.split('\n\n')[1] in outline, i
        h = re.findall(r'^## (\d+)\.(\d+) ', b, re.M)
        assert h == [(str(i),str(j+1)) for j in range(len(h))] and h
    for group in b.split('\n\n'):
        if group.startswith('|'):
            assert len(set(row.count('|') for row in group.splitlines())) == 1
    if i<=12:
        for head in re.findall(r'^## (.*)',b,re.M):
            assert '**'+head+'**' in outline,head
source = '\n'.join(s)
assert 'id="c0"' in Path('Read.html').read_text(encoding='utf8')
assert not re.search(r'(?i)C:[\\/]|@|\.codex|TODO|placeholder',source)
assert sum(len(re.findall(r'^## ',b,re.M)) for b in s[:13])==57
assert s[0].split('\n\n')[1] == outline.split('## 0. Overview\n\n')[1].split('\n\n')[0]
assert {i for group in re.findall(r'\[([\d, ]+)\]', '\n'.join(s[:-1])) for i in re.findall(r'\d+',group)} == set(str(i) for i in range(1,13))
assert set(re.findall(r'^\[(\d+)\]', s[-1], re.M)) == set(str(i) for i in range(1,13))
urls = set(re.findall(r'\]\((https://[^)]+)\)',source))
class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.idx = ''
        self.parts = {}
        self.links = set()
    def handle_starttag(self,tag,attrs):
        if tag=='section':
            self.idx = dict(attrs)['id']
            self.parts[self.idx] = ''
        if tag=='a':
            self.links.add(dict(attrs)['href'])
    def handle_endtag(self,tag):
        if tag=='section':
            self.idx = ''
    def handle_data(self,t):
        if self.idx:
            self.parts[self.idx] += t
html = Path('Read.html').read_text(encoding='utf8')
reader = Reader()
reader.feed(html)
assert html.count('<aside>') == 13 and len(reader.parts) == 21
assert 'output/pdf/'+pdf.name in reader.links and urls <= reader.links
assert all(f'c{i}' in reader.parts and f'#c{i}' in reader.links for i in range(21))
for f in ['workshop','compounding']:assert Path('chapters/'+f+'.svg').read_text(encoding='utf8') in html
texts = [p.extract_text() for p in r.pages]
assert 'THIRD DRAFT' in texts[0] and '5.2' in texts[0] and '5.2' in html
assert len(r.pages[1].annotations) == len(s)
assert sum(t.count('TL;DR') for t in texts) == 13
assert all(t.strip() and not any(c in t for c in ['\x00','\ufffd','TODO','TBD','[redacted]','C:\\','@']) for t in texts)
starts = [r.get_page_number(l.get_object()['/Dest'][0].get_object()) for l in r.pages[1].annotations]
assert starts[0] == 2 and sorted(set(starts)) == starts
for pg in r.pages[2:]:
    assert any('/Dest' in link.get_object() and r.get_page_number(link.get_object()['/Dest'][0].get_object())==1 for link in pg.annotations or [])
def clean(t):
    t = re.sub(r'\[([^\]]+)\]\(https[^)]+\)',r'\1',t)
    return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKC',t).lower())
for i,b in enumerate(s):
    title = clean(re.sub(r'^# (?:\d+\. )?','',b.splitlines()[0]))
    assert title in clean(texts[starts[i]]) and title in clean(texts[1]), (i,title)
    pages = texts[starts[i]:(starts+[len(texts)])[i+1]]
    body = clean(''.join('\n'.join(t.splitlines()[:(-3 if j==0 else -4)]) for j,t in enumerate(pages)))
    web = clean(reader.parts[f'c{i}'])
    for line in b.splitlines()[1:]:
        if line.startswith('![') or line.startswith('|--'):
            continue
        z = clean(line)
        if z:
            assert z in web,('html',i,line[:70])
            assert z in body,('pdf',i,line[:90])
assert {l.get_object()['/A']['/URI'] for p in r.pages for l in p.annotations or [] if '/A' in l.get_object() and '/URI' in l.get_object()['/A']} == urls
def H(p):
    return -sum(x*math.log2(x) for x in p if x)
def R(p):
    return -math.log2(sum(x*x for x in p))
for p,a,b in [([.97,.01,.01,.01],1.062,1.183),([.965,.035],1.072,1.164)]:
    assert round(2**R(p),3)==a and round(2**H(p),3)==b
assert math.isclose(2**H([.5]+[.5/16]*16),8)
for a,b,c in [([.5,.5],[.5,.25,.25],.415),([.5,.25,.25],[.25]*4,.585),([.25]*4,[.25,.25]+[.125]*4,.415)]:
    assert math.isclose(H(b)-H(a),.5) and round(R(b)-R(a),3)==c
assert [3*max(t-4,0)-2*t for t in [4,12,24]]==[-8,0,12]
def D(t, d=.5, cost=3, r=.02):
    return d*(1-r)*(1-H([.99,.01]))*(1-(1-r)**t)/(2*r)-cost
assert [round(D(t),4) for t in (15,16,math.inf)] == [-.0562,.1101,8.2603]
cost = math.log2(3)-H([.9,.05,.05])
assert round(D(math.inf,cost=1),4)==10.2603 and round(D(math.inf,.9-1/3,cost),4)==11.7457
assert round(D(math.inf,.9-1/3,cost,.5),3)==-.756
from itertools import product
def h(p):
    return H([p,1-p])
g,c=1-h(1/16),1+h(1/16)-2*h(1/64)
gain=[0.]*16
for word in product((0,1),repeat=16):
    made=0
    for j,x in enumerate(word):
        gain[j]+=(max(0,made-1)*g-(x*c if made>0 else 0))/65536
        made+=x
for t,v in enumerate(gain,1):
    assert abs(v-g*((t-1)/2-1+2**(1-t))+c*(.5-2**(-t)))<1e-9
assert [round(sum(gain[:n]),3) for n in (5,6,16)]==[-.408,.071,22.749]
base=16*(17*(1+h(1/16))+16)
assert round(base+76*g-8*c,4)==661.2684 and round(base+48*g,4)==651.553
assert 9.715<28*g-8*c<9.716
assert 12**12*3**6==9**9*8**8
bp,cp=[H([i/18 for i in x]) for x in [(9,8,1),(10,4,4)]]
assert 3/18<cp-bp<4/18
assert [round(bp+2,6),round(cp+16/9,6)]==[3.251629,3.213298]
def sites(a,b):
    vals=[0.]
    for n in range(1,101):
        p=math.sin(n*math.pi/400)**2
        vals.append(a*H([math.comb(n,j)/2**n for j in range(n+1)])+h(p)+p*b)
    v=[0.]
    for m in range(1,101):
        v.append(max(v[m-i]+vals[i] for i in range(1,m+1)))
    assert math.isclose(v[-1],max(100*vals[1],vals[100]))
    return vals[100]>100*vals[1]
for a,b in [(1,192),(100,19364)]:assert not sites(a,b-1) and sites(a,b)
print(len(texts),'pages.',len(s),'sections.',len(urls),'external links. Text, contents, summaries, links and arithmetic passed.')
if '--render' in sys.argv:
    from PIL import Image, ImageChops
    tmp = Path(os.environ.get('OMEGA_PREVIEW','tmp/pdfs'))
    tmp.mkdir(exist_ok=True,parents=True)
    subprocess.run([os.environ.get('PDFTOPPM','pdftoppm'),'-scale-to','570','-png',str(pdf),str(tmp/'all')],check=True)
    im = Image.new('RGB',(11*112,math.ceil(len(texts)/11)*164),'#ccd4d6')
    for n in range(len(texts)):
        path=tmp/('all-'+str(n+1).zfill(len(str(len(texts))))+'.png')
        page=Image.open(path).convert('RGB')
        if n:
            rect=ImageChops.difference(page,Image.new('RGB',page.size,'white')).getbbox()
            assert rect and rect[0]>=25 and rect[2]<=page.width-25, (n+1,rect)
        page.thumbnail((109,161))
        im.paste(page,(n%11*112,n//11*164))
    im.save(tmp/'review.png')
