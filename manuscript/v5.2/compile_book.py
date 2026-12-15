"""Build the review edition from the individual chapters. Windows, Python 3, ReportLab."""
from pathlib import Path
import re, math, html, io, os
from reportlab import rl_config
rl_config.invariant = 1
os.environ.setdefault("SOURCE_DATE_EPOCH","1797292800")
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor as color
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Flowable, Paragraph, PageBreak,
                                Spacer, Table, TableStyle, KeepTogether)
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.utils import simpleSplit
root=Path(__file__).resolve().parent
os.chdir(root)
pdfpath=Path("output/pdf/The_Value_of_What_Follows.pdf")
pdfpath.parent.mkdir(exist_ok=True,parents=True)
title='The Value of What Follows'
files=sorted(Path('chapters').glob('*.md'))
assert len(files)==21
md=[f.read_text(encoding='utf-8-sig').strip() for f in files]
titles=[re.sub(r'^# (?:\d+\. )?','',s.splitlines()[0]) for s in md]
parts={1:'I    From value to Omega',5:'II    Measuring what can follow',9:'III    What the measure commits us to'}
def tag(i):
    if i==0:return 'Book I'
    if i<=12:return 'Chapter '+str(i)
    return ['Appendix '+x for x in 'ABCDEF'][i-13] if i<19 else ['Glossary','References'][i-19]
def part(i):
    if i==0:return 'Omega Cosmology'
    if i>12:return 'Book I'
    return 'Part '+parts[max(k for k in parts if k<=i)]
def blocks(s):
    for b in s.split('\n\n')[1:]:
        if b.startswith('> **TL;DR'):
            yield 'summary',[re.sub(r'^> (?:- )?','',x) for x in b.splitlines() if x.startswith('> ')][1:]
        elif b.startswith('## '):yield 'head',b[3:]
        elif b.startswith('|'):yield 'table',[[c.strip() for c in x.strip('|').split('|')] for x in b.splitlines() if '--' not in x]
        elif b.startswith('![Figure'):yield 'figure',b.split('![',1)[1].split('](')[0]
        elif b.startswith('> '):yield 'eq',b[2:]
        else:yield 'text',b
urlpat=r'\[([^\]]+)\]\((https[^)]+)\)'
def render(s,web=False):
    s=html.escape(s,quote=False)
    s=re.sub(urlpat, r'<a href="\2">\1</a>' if web else r'<link color="#146458" href="\2"><u>\1</u></link>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'\*([^*]+)\*',r'<i>\1</i>',s)
    s=re.sub(r'\^(\([^)]+\)|H\(p\)|[a-zA-Z0-9]+)',r'<sup>\1</sup>',s)
    if not web:
        s=re.sub(r"([ᵢ₁₂√≥≤ΣχΔπ′])",r'<font name="Sans">\1</font>',s).replace(' ','&nbsp;&nbsp;&nbsp;')
        s=s.replace('<sup>','<sup rise="4" size="7.6">')
    return s
def graphsvg():
    return """<svg viewBox="0 0 340 159" role="img" aria-label="Cumulative breadth in bits. The two workshops tie at shift 12 and 24 bits." xmlns="http://www.w3.org/2000/svg"><g font-family="Arial" font-size="9" fill="#203747"><path d="M28 7V127H320" fill="none" stroke="#96a5aa"/><path d="M28 127L316 31" stroke="#a45230" stroke-width="2"/><path d="M28 127H76L316 7" fill="none" stroke="#126756" stroke-width="2"/><path d="M172 79V127" stroke="#666" stroke-dasharray="2 2"/><circle cx="172" cy="79" r="3"/><text x="30" y="17">Bits</text><text x="116" y="31" fill="#126756">Installation first</text><text x="225" y="72" fill="#a45230">Immediate work</text><text x="162" y="141">12</text><text x="303" y="141">24</text><text x="24" y="141">0</text><text x="218" y="141">Shift</text><text x="8" y="12">60</text></g></svg>"""

def gains():
    def h(x):
        return -x*math.log2(x)-(1-x)*math.log2(1-x)
    g=1-h(1/16)
    c=1+h(1/16)-2*h(1/64)
    return [g*((t-1)/2-1+2**(1-t))-c*(.5-2**(-t)) for t in range(1,17)]

def barsvg():
    chunks=['<svg viewBox="0 0 360 174" role="img" aria-label="The net gain in fresh bits rises after round two, turning positive at round five." xmlns="http://www.w3.org/2000/svg"><g font-family="Arial" font-size="9" fill="#203747"><text x="0" y="10">Extra bits per round</text>']
    for j in range(5):
        y=138-29*j
        chunks.append(f'<path d="M19 {y}H358" stroke="#bccfca"/><text x="6" y="{y+3}">{j}</text>')
    for i,v in enumerate(gains()):
        x=23+21*i
        fill="#146458" if v>=0 else "#934521"
        chunks.append(f'<rect x="{x}" width="13" y="{138-max(0,v)*29:.2f}" height="{abs(v)*29:.2f}" fill="{fill}"/><text x="{x+6.5}" y="161" text-anchor="middle">{i+1}</text>')
    return ''.join(chunks)+ '<text text-anchor="end" x="356" y="10">Round</text></g></svg>'

def htmlbook():
    out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Value of What Follows | Book I · 5.2 | S. Poole</title>
<style>body{margin:0;background:#faf9f4;color:#1e2d36}main,nav{max-width:680px;margin:auto;padding:1em 6%}body{font:19px/1.6 Georgia,serif}h1,h2,h3{line-height:1.17;font-weight:normal}h1{font-size:2.6em}h2{font-size:2.1em;margin:.35em 0 1em}h3{font-size:1.45em;margin-top:1.6em}a{color:#106555;text-underline-offset:3px}small,button,header{font:600 14px/1.6 Calibri,Arial,sans-serif;letter-spacing:.07em;text-transform:uppercase}small{color:#945330}section{border-top:1px solid #b8bdbd;padding:3em 0;scroll-margin-top:2.5em}sup,sub{line-height:0}aside{background:#e8efec;padding:1em 1.4em;border-left:3px solid #146458;font:17px/1.45 Calibri,Arial,sans-serif}aside p{margin-top:.4em}li{margin:.38em 0}header{position:sticky;top:0;background:#162e3a;text-align:center;padding:.85em 0}header a,button{color:white;margin:0 .7em}button{background:none;border:1px solid;cursor:pointer}table{width:100%;font:15px/1.3 Calibri,Arial,sans-serif;border-collapse:collapse}td,th{border-bottom:1px solid #acc;text-align:right;padding:7px 3px}th:first-child,td:first-child{text-align:left}th{background:#174651;color:white}.eq{font-family:Calibri,Arial,sans-serif;background:#e8efec;padding:1em;text-align:center}body.quick section:not(:has(aside)),body.quick article{display:none}svg{max-width:100%}nav div{padding:.25em}nav small{display:block;margin:1em 0 .4em}figure{margin:1.6em 0}figcaption{font-size:.85em}@media(max-width:520px){body{font-size:17px}header,button{font-size:11px}table{font-size:12px;overflow-wrap:anywhere}h1{font-size:2em}}@media print{header,nav{display:none}section{break-before:page}}</style>
<header><a href="#contents">Contents</a> <button onclick="document.body.classList.toggle('quick');this.textContent=document.body.classList.contains('quick')?'Full book':'TL;DRs only';document.getElementById('c0').scrollIntoView()">TL;DRs only</button> <a href="output/pdf/The_Value_of_What_Follows.pdf">PDF</a></header>
<nav id="contents"><small>Omega Cosmology &nbsp; / &nbsp; Book I</small><h1>The Value of What Follows</h1><p>S. Poole &nbsp; · &nbsp; Third draft 5.2 &nbsp; · &nbsp; 15 December 2026</p>''']
    book=[]
    for i,s in enumerate(md):
        if i in parts:out.append('<small>'+part(i)+'</small>')
        if i==13:out.append('<small>Appendices and references</small>')
        out.append(f'<div><a href="#c{i}" onclick="if(!document.getElementById(\'c{i}\').querySelector(\'aside\')){{document.body.classList.remove(\'quick\');document.querySelector(\'button\').textContent=\'TL;DRs only\'}}">'+(str(i)+'. ' if 1<=i<=12 else tag(i)+' · ' if 13<=i<=18 else '')+titles[i]+'</a></div>')
        book.append(f'<section id="c{i}"><small>{part(i)} &nbsp; / &nbsp; {tag(i)}</small><h2>{titles[i]}</h2>')
        start=True
        for k,v in blocks(s):
            if k=='summary':
                book.append('<aside><small>TL;DR</small><p>'+render(v[0],True)+'</p><ul>'+''.join('<li>'+render(t,True)+'</li>' for t in v[1:])+'</ul></aside>')
                continue
            if start:book.append('<article>');start=False
            if k=='table':
                book.append('<table>'+''.join('<tr>'+''.join(f'<{x}>{c}</{x}>' for c in row)+'</tr>' for row,x in [(v[0],'th')]+[(r,'td') for r in v[1:]])+'</table>')
            elif k=='figure':book.append('<figure>'+(barsvg() if '9.1.' in v else graphsvg())+'<figcaption>'+html.escape(v)+'</figcaption></figure>')
            elif k=='head':book.append('<h3>'+render(v,True)+'</h3>')
            elif k=='eq':book.append('<p class="eq">'+render(v,True)+'</p>')
            else:book.append('<p>'+render(v,True)+'</p>')
        book.append('</article></section>')
    Path('Read.html').write_text('\n'.join(out+['</nav><main>']+book+['</main></html>']),encoding='utf8')
htmlbook()
Path("chapters/compounding.svg").write_text(barsvg(),encoding="utf8")
Path("chapters/workshop.svg").write_text(graphsvg(),encoding="utf8")
for prefix,base in [('Book','constan'),('Sans','calibri')]:
    for suffix,fileend in [('', ''),('B','b'),('I','i'),('BI','z')]:
        pm.registerFont(TTFont(prefix+suffix,str(Path(os.environ.get('OMEGA_FONTS','C:/Windows/Fonts'))/(base+fileend+'.ttf'))))
    pm.registerFontFamily(prefix,normal=prefix,bold=prefix+'B',italic=prefix+'I',boldItalic=prefix+'BI')
W,H=468,684
M=51
w=W-2*M
ink='#162F3A'; black='#1C2A30';muted='#516873'; copper='#934521';teal='#146458';pale='#EAF1EE';rule='#BDD0CB'
def line(c,x,y,x2,y2,col=rule,lw=.6):
    c.setStrokeColor(color(col));c.setLineWidth(lw);c.line(x,y,x2,y2)
def label(c,x,y,s,f='Sans',z=10,col=ink,align='left'):
    c.setFont(f,z);c.setFillColor(color(col))
    {'left':c.drawString,'right':c.drawRightString,'centre':c.drawCentredString}[align](x,y,s)
def cover(c):
    c.setFillColor(color('#102C38'));c.rect(0,0,W,H,stroke=0,fill=1)
    label(c,M,617,'O M E G A    C O S M O L O G Y','SansB',10,'#B1DCD0')
    label(c,W-M,617,'BOOK   I','SansB',10,'#B1DCD0','right')
    line(c,M,601,W-M,601,'#4C7979')
    label(c,M,521,'The Value of','Book',45,'#FFF7E8')
    label(c,M,466,'What Follows','Book',45,'#FFF7E8')
    label(c,M+1,415,'S. Poole','BookI',19,'#CFE3DF')
    # The same set of weighted branches is drawn throughout the cover.
    import random
    r=random.Random(22)
    def fork(x,y,h,level,hot):
        if level==6:
            c.setFillColor(color('#F2B177' if hot else '#85BCB4'));c.circle(x,y,1.7 if hot else .9,fill=1,stroke=0);return
        dx=[50,52,58,53,57,55][level]
        for j in [-1,1]:
            yy=y+j*h/4; a=x+dx*r.uniform(.26,.69)
            hi=hot and (level>=4 or j==[1,-1,-1,1][level])
            c.setStrokeColor(color('#F2B177' if hi else '#508F89' if level<4 else '#437776'))
            c.setLineWidth(1.25 if hi else .45)
            c.bezier(x,y,a,y,a,yy,x+dx,yy);fork(x+dx,yy,h/2,level+1,hi)
    line(c,M,236,M+39,236,'#F2B177',1.2);fork(M+39,236,247,0,True)
    line(c,M,79,W-M,79,'#4C7979')
    label(c,M,55,'THIRD DRAFT     /     5.2','SansB',9,'#B1DCD0')
    label(c,W-M,55,'15 DECEMBER 2026','Sans',9,'#B1DCD0','right')
def toc(c,starts):
    label(c,M,619,'Contents','Book',30)
    label(c,W-M,619,'BOOK   I','SansB',10,teal,'right')
    y=585
    for i,t in enumerate(titles):
        if i in parts or i==13:
            y-=8
            label(c,M,y,part(i).upper() if i!=13 else 'APPENDICES AND REFERENCES','SansB',9.6,copper)
            line(c,M,y-5,W-M,y-5);y-=20
        if 1<=i<=12:label(c,M+14,y,str(i),'SansB',10,teal,'right')
        if 13<=i<=18:label(c,M+14,y,chr(65+i-13),'SansB',10,teal,'right')
        label(c,M+(26 if 1<=i<=18 else 0),y,t,'Book',11.3)
        label(c,W-M,y,str(starts.get(i,'')),'SansB',10.7,teal,'right')
        c.linkRect('',f'c{i}',(M,y-3.3,W-M,y+12),relative=1,thickness=0);y-=18.8
    label(c,M,43,'Select any entry. Each running head returns to the contents.','Sans',9,muted)
def sty(font,size,lead,col=black,**kwargs):
    return ParagraphStyle('s',fontName=font,fontSize=size,leading=lead,textColor=color(col),
        allowWidows=0,allowOrphans=0,splitLongWords=0,**kwargs)
def para(s,style):return Paragraph(render(s),style)
class Banner(Flowable):
    def __init__(self,i):
        super().__init__();self.i=i;self.keepWithNext=1;self.width=w
        self.rows=simpleSplit(titles[i],'Book',26,w);self.height=51+len(self.rows)*31
    def draw(self):
        c=self.canv;y=self.height-18
        label(c,0,y,tag(self.i).upper(),'SansB',10,copper)
        if self.i in parts:label(c,w,y,part(self.i).upper(),'SansB',9,teal,'right')
        for row in self.rows:
            y-=37 if y==self.height-18 else 31;label(c,0,y,row,'Book',26)
        line(c,0,15,w,15)
class Graph(Flowable):
    def __init__(self):super().__init__();self.width=w;self.height=201
    def draw(self):
        c=self.canv
        def xy(t,h):return (29+13.35*t,45+2*h)
        for b in range(0,61,12):
            x,y=xy(0,b);line(c,x,y,xy(24,b)[0],y);label(c,21,y-3,str(b),'Sans',8,muted,'right')
        for t in range(0,25,4):
            x,y=xy(t,0);label(c,x,y-13,str(t),'Sans',8,muted,'centre')
        label(c,2,178,'BITS','SansB',8,teal);label(c,w,20,'SHIFT','SansB',8,teal,'right')
        line(c,*xy(0,0),*xy(24,48),copper,1.6)
        line(c,*xy(0,0),*xy(4,0),teal,1.6);line(c,*xy(4,0),*xy(24,60),teal,1.6)
        x,y=xy(12,24);c.setFillColor(color(ink));c.circle(x,y,2.7,fill=1,stroke=0)
        label(c,184,134,'Installation first','SansB',10,teal)
        label(c,261,85,'Immediate work','SansB',10,copper)
        label(c,0,7,'FIGURE   7.1','SansB',8,teal)
        label(c,57,7,'The installation earns back its cost at the end of shift twelve.','Sans',9,muted)
class Growth(Flowable):
    def __init__(self):super().__init__();self.width=w;self.height=202
    def draw(self):
        c=self.canv
        label(c,1,185,'EXTRA BITS PER ROUND','SansB',8.4,teal)
        label(c,w,185,'SUCCESSORS CAN BUILD    /    ONLY THE FOUNDER CAN BUILD','SansB',7.7,muted,'right')
        for j in range(5):
            y=43+31*j
            line(c,20,y,w,y,rule if j else muted)
            label(c,12,y-3,str(j),'Sans',8.5,muted,'right')
        for i,v in enumerate(gains()):
            x=20+(w-20)*(i+.5)/16
            c.setFillColor(color(teal if v>=0 else copper))
            c.rect(x-7,43+min(0,31*v),14,abs(v)*31,fill=1,stroke=0)
            if not v:c.circle(x,43,1.3,fill=1,stroke=0)
            label(c,x,23,str(i+1),'Sans',8.7,muted,'centre')
        label(c,0,5,'FIGURE   9.1','SansB',8,teal)
        label(c,57,5,'The gain turns positive in round five. The cumulative lead follows in round six.','Sans',8.8,muted)
class Book(BaseDocTemplate):
    def afterFlowable(self,f):
        if isinstance(f,Banner):
            i=f.i;self.indexno=i;self.starts[i]=self.page
            self.canv.bookmarkPage(f'c{i}')
            if i in parts:
                self.canv.bookmarkPage('p'+str(i));self.canv.addOutlineEntry(part(i),'p'+str(i),0)
            self.canv.addOutlineEntry((tag(i)+'   ' if 1<=i<=12 or 13<=i<=18 else '')+titles[i],f'c{i}',1 if 1<=i<=12 else 0)
        if isinstance(f,Paragraph) and getattr(f,'subhead',False):
            dest='h'+str(self.nhead); self.nhead+=1
            self.canv.bookmarkPage(dest);self.canv.addOutlineEntry(f.getPlainText(),dest,2 if 1<=self.indexno<=12 else 1)
def summary(items):
    p=[para('TL;DR',sty('SansB',9.4,12,teal,spaceAfter=4)),
        para(items[0],sty('SansB',11.75,14.5,ink,spaceAfter=3.7))]
    for s in items[1:]:
        p.append(Paragraph(render(s),sty('Sans',10.6,13.4,ink,leftIndent=12,bulletIndent=0,bulletFontName='SansB',bulletFontSize=10,bulletColor=color(teal),spaceBefore=3.2),bulletText='•'))
    return Table([[p]],colWidths=[w],spaceAfter=15,style=TableStyle([('BACKGROUND',(0,0),(-1,-1),color(pale)),('LINEBEFORE',(0,0),(0,-1),2,color(teal)),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),12),('LEFTPADDING',(0,0),(-1,-1),13),('RIGHTPADDING',(0,0),(-1,-1),12)]))
def tab(rows):
    colws={3:[.35,.32,.33],4:[.24,.25,.25,.26],5:[.32,.17,.17,.17,.17]}[len(rows[0])]
    if rows[0][0]=='Launch relative to its rival':colws=[.40,.18,.18,.24]
    if rows[0][0]=='Who can build':colws=[.24,.20,.18,.19,.19]
    if rows[0][0]=='Setting' and len(colws)==3:colws=[.25,.56,.19]
    if rows[0][0]=='Effective number':colws=[.32,.17,.17,.17,.17]
    if rows[0][0]=='Page':colws=[.28,.26,.24,.22]
    args=[('BACKGROUND',(0,0),(-1,0),color(ink)),('ROWBACKGROUNDS',(0,1),(-1,-1),[color('#EDF3F1'),color('#F7F8F5')]),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]
    items=[[para(t,sty('Sans' if i else 'SansB',9.6,11.6,ink if i else '#ffffff',alignment=2 if j else 0)) for j,t in enumerate(row)] for i,row in enumerate(rows)]
    return Table(items,colWidths=[cw*w for cw in colws],style=TableStyle(args),spaceBefore=3,spaceAfter=11,splitByRow=0)
def build(starts,factors,path):
    book=Book(path,pagesize=(W,H),title=title,author='S. Poole',subject='Omega Cosmology, Book I. Third draft 5.2',pageCompression=1,allowSplitting=1)
    book.starts={};book.nhead=0;book.indexno=0
    def on(c,doc):
        if doc.page==1:cover(c);return
        if doc.page==2:
            c.bookmarkPage('toc');c.addOutlineEntry('Contents','toc',0);toc(c,starts);return
    def end(c,doc):
        if doc.page<=2:return
        i=doc.indexno;odd=doc.page%2
        if doc.starts[i]!=doc.page:
            label(c,M,H-33,(titles[i] if odd else title).upper(),'SansB',8.4,muted)
            label(c,W-M,H-33,(tag(i) if odd else 'OMEGA COSMOLOGY').upper(),'Sans',8.4,muted,'right')
            line(c,M,H-41,W-M,H-41)
        else:label(c,W-M,H-33,'CONTENTS','Sans',8,muted,'right')
        c.linkRect('Contents','toc',(M,H-46,W-M,H-15),relative=1,thickness=0)
        label(c,W-M if odd else M,30,str(doc.page),'Book',10,teal,'right' if odd else 'left')
        label(c,M if odd else W-M,30,part(i).upper(),'Sans',8.1,muted,'left' if odd else 'right')
    frame=Frame(M,52,w,H-109,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='text')
    book.addPageTemplates(PageTemplate(id='book',frames=[frame],onPage=on,onPageEnd=end))
    story=[Spacer(1,1),PageBreak(),Spacer(1,1),PageBreak()]
    for i,s in enumerate(md):
        if i:story.append(PageBreak())
        story.append(Banner(i));factor=factors.get(i,1)
        z=(11.35 if i<13 else 10.9)*factor**.39
        normal=sty('Book',z,z*1.375*factor**.61,spaceAfter=(7.9 if i<13 else 7.2)*factor)
        for k,v in blocks(s):
            if k=='text':story.append(para(v,normal))
            if k=='summary':story.append(summary(v))
            if k=='head':
                a=para(v,sty('Book',15.1,19.1,teal,spaceBefore=9,spaceAfter=6.7,keepWithNext=1));a.subhead=True;story.append(a)
            if k=='table':story.append(tab(v))
            if k=='figure':story.append(Growth() if '9.1.' in v else Graph())
            if k=='eq':story.append(para(v,sty('Sans',12.4,17.4,ink,backColor=color(pale),borderPadding=5,leftIndent=5,rightIndent=5,spaceBefore=5,spaceAfter=14,alignment=TA_CENTER)))
    book.build(story)
    return book.starts,book.page
if __name__=='__main__':
    factors={0:0.965,1:1.036,2:1.022,6:1.03,7:1.04,8:0.965,10:0.965,12:0.968,13:0.97,14:1.02,16:0.963,18:1.024}
    starts,total=build({},factors,io.BytesIO())
    starts2,total2=build(starts,factors,str(pdfpath))
    assert (starts,total)==(starts2,total2)
    print(starts,total)
    import pypdf
    pdf=pypdf.PdfReader(pdfpath)
    for i,t in enumerate(titles):
        pages=pdf.pages[starts[i]-1:starts.get(i+1,total+1)-1]
        print(i,t,[len(pg.extract_text()) for pg in pages])
