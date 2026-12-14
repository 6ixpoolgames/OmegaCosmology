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
assert len(s) == 22
assert all(s[i].startswith('# '+str(i-1)+'. ') for i in range(2,16))
summary = '> **TL;DR**'
outline = Path('Outline.md').read_text(encoding='utf8')
assert outline.count(summary) == 15
for i,b in enumerate(s):
    assert b.count('TL;DR') == int(1 <= i <= 15)
    if 1 <= i <= 15:
        assert b.split('\n\n')[1] in outline, i
        h = re.findall(r'^## (\d+)\.(\d+) ', b, re.M)
        assert h == [(str(i-1),str(j+1)) for j in range(len(h))] and h
    for group in b.split('\n\n'):
        if group.startswith('|'):
            assert len(set(row.count('|') for row in group.splitlines())) == 1
source = '\n'.join(s)
assert {i for group in re.findall(r'\[([\d, ]+)\]', '\n'.join(s[:-1])) for i in re.findall(r'\d+',group)} == set(str(i) for i in range(1,15))
assert set(re.findall(r'^\[(\d+)\]', s[-1], re.M)) == set(str(i) for i in range(1,15))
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
assert html.count('<aside>') == 15 and len(reader.parts) == 22
assert 'output/pdf/'+pdf.name in reader.links and urls <= reader.links
assert all(f'c{i}' in reader.parts and f'#c{i}' in reader.links for i in range(22))
assert Path('chapters/workshop.svg').read_text(encoding='utf8') in html
texts = [p.extract_text() for p in r.pages]
assert 'SECOND DRAFT' in texts[0] and '5.1' in texts[0] and '5.1' in html
assert len(r.pages[1].annotations) == len(s)
assert sum(t.count('TL;DR') for t in texts) == 15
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
def gate(p,n):
    return H([p/n]*n+[1-p])
for p,collision,effective in [([.991]+[.001]*9,1.018,1.074),([.97,.03],1.062,1.144)]:
    assert round(2**R(p),3)==collision and round(2**H(p),3)==effective
assert 2**R([.99,.01]) > 1.019 and 2**H([.99,.01]) < 1.06
for a,b,c in [([.5,.5],[.5,.25,.25],.415),([.5,.25,.25],[.25]*4,.585),([.25]*4,[.25,.25]+[.125]*4,.415)]:
    assert math.isclose(H(b)-H(a),.5) and round(R(b)-R(a),3)==c
assert [round(2**gate(.5,n)) for n in [1,4,64]]==[2,4,16]
assert round(gate(.99,64),5)==6.02079 and math.isclose(2**gate(64/65,64),65)
assert math.isclose(gate(.75,8)-gate(.25,8),1.5) and round(H([.75,.25]),3)==.811
assert [3*max(t-4,0)-2*t for t in [2,4,8,12,16,22,24]]==[-4,-8,-4,0,4,10,12]
for plan,goal in [([0]*4,[4,8,12,16]),([2,2,0,0],[2,6,14,22]),([2,3,0,0],[2,5,14,23])]:
    n,total=4,0
    for builders,target in zip(plan,goal):
        total += n-builders
        n += builders
        assert total == target
def D(t, d=.5, cost=3, r=.02):
    return d*(1-r)*(1-H([.99,.01]))*(1-(1-r)**t)/(2*r)-cost
assert [round(D(t),4) for t in (15,16,math.inf)] == [-.0562,.1101,8.2603]
cost = math.log2(3)-H([.9,.05,.05])
assert round(D(math.inf,cost=1),4)==10.2603 and round(D(math.inf,.9-1/3,cost),4)==11.7457
assert round(D(math.inf,.9-1/3,cost,.5),3)==-.756
front = [1.]
for m in range(1,1025):
    a=front.pop(0)
    front.extend([a/2,a/2])
    k=m.bit_length()-1
    assert math.isclose(H(front),k+(m-2**k+1)/2**k)
print(len(texts),'pages.',len(s),'sections.',len(urls),'external links. Text, contents, summaries, links and arithmetic passed.')
if '--render' in sys.argv:
    from PIL import Image, ImageChops
    tmp = Path('tmp/pdfs')
    tmp.mkdir(exist_ok=True,parents=True)
    subprocess.run(['pdftoppm','-scale-to','570','-png',str(pdf),str(tmp/'all')],check=True)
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
