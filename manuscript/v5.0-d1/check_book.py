"""Check arithmetic, chapter structure, reading files and full PDF after compilation."""
from pathlib import Path
import math, re, sys, os, subprocess
from pypdf import PdfReader
from PIL import Image,ImageDraw
os.chdir(Path(__file__).resolve().parent)
pdf=next(Path("output/pdf").glob("The_Value*.pdf"))
r=PdfReader(pdf)
files=sorted(Path("chapters").glob("*.md"))
s=[p.read_text(encoding='utf8') for p in files]
assert len(s)==19
assert all(s[i].startswith('# '+str(i-1)+'. ') for i in range(2,14))
for i,b in enumerate(s):
    assert b.count('TL;DR')==int(1<=i<=13)
    if 1<=i<=13:
        h=re.findall(r'^## (\d+)\.(\d+) ',b,re.M)
        assert h==[(str(i-1),str(j+1)) for j in range(len(h))] and h
a=Path('Read.html').read_text(encoding='utf8')
assert a.count('<aside>')==13 and a.count('<section id=')==19
assert all(f'id="c{i}"' in a and f'href="#c{i}"' in a for i in range(19))
texts=[p.extract_text() for p in r.pages]
assert len(r.pages[1].annotations)==19
assert sum(t.count('TL;DR') for t in texts)==13
assert all(t.strip() and not any(c in t for c in ['\x00','\ufffd','TODO','TBD','[redacted]','C:\\','@']) for t in texts)
starts=[r.get_page_number(l.get_object()['/Dest'][0].get_object()) for l in r.pages[1].annotations]
def clean(t):return re.sub('[^a-z0-9]','',t.lower().replace('ﬁ','fi').replace('ﬂ','fl'))
for i,b in enumerate(s):
    assert clean(re.sub(r'^# (?:\d+\. )?','',b.splitlines()[0])) in clean(texts[starts[i]])
    for x in [b.splitlines()[-1]]:
        assert clean(x[-48:]) in clean(''.join(texts[starts[i]:(starts+[len(texts)])[i+1]])),(i,x)
assert len({l.get_object()['/A']['/URI'] for p in r.pages for l in p.annotations or [] if '/A' in l.get_object() and '/URI' in l.get_object()['/A']})==11
def H(p):return -sum(x*math.log2(x) for x in p if x)
for p,target in [([.25]*4,4),([.5,.25,.125,.125],3.36),([.97,.01,.01,.01],1.18),([.98,.01,.01],1.12)]:
    assert round(2**H(p),2)==target
def gate(p,n):return H([p/n]*n+[1-p])
assert [round(2**gate(.5,n)) for n in [1,4,64]]==[2,4,16]
assert round(gate(.99,64),5)==6.02079 and math.isclose(2**gate(64/65,64),65)
assert [3*max(t-4,0)-2*t for t in [2,4,8,12,16,22,24]]==[-4,-8,-4,0,4,10,12]
for plan,goal in [([0]*4,[4,8,12,16]),([2,2,0,0],[2,6,14,22]),([2,3,0,0],[2,5,14,23])]:
    n,h=4,0
    for b,g in zip(plan,goal):
        h+=n-b;n+=b
        assert h==g
print(len(texts),'pages. Contents destinations, PDF text, chapters, summary sequence, 11 external links, numerical checks passed.')
if '--render' in sys.argv:
    tmp=Path('tmp/pdfs')
    subprocess.run(['pdftoppm','-scale-to','462','-png',str(pdf),str(tmp/'all')],check=True)
    im=Image.new('RGB',(13*98,((len(r.pages)+12)//13)*144),'#ccd4d6')
    for n,path in enumerate(sorted(tmp.glob('all-*.png'))):
        page=Image.open(path).convert('RGB')
        if n:
            import PIL.ImageChops as ic
            rect=ic.difference(page,Image.new('RGB',page.size,'white')).getbbox()
            if rect[0]<25 or rect[2]>page.width-25:print(n+1,rect)
        page.thumbnail((96,142))
        im.paste(page,(n%13*98,n//13*144))
    im.save(tmp/'review.png')
