"""Validate the exported reference and render every PDF page for review."""
from pathlib import Path
from html.parser import HTMLParser
import json
import pymupdf as fitz
from PIL import Image, ImageDraw

root=Path(__file__).resolve().parents[2]
out=root/'output/pdf'
tmp=root/'tmp/pdfs/manual-completo'
tmp.mkdir(parents=True,exist_ok=True)

class ReferenceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.entries=0
        self.external=[]
        self.in_summary=False
        self.titles=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='details' and attrs.get('class')=='entry': self.entries+=1
        if tag=='summary': self.in_summary=True
        for key in ('src','href'):
            if attrs.get(key,'').startswith(('http:','https:','//')): self.external.append(attrs[key])
    def handle_endtag(self,tag):
        if tag=='summary': self.in_summary=False
    def handle_data(self,data):
        if self.in_summary: self.titles.append(data)

parser=ReferenceParser()
html=(out/'MELISA-Catalogo-completo.html').read_text(encoding='utf-8')
parser.feed(html)
assert parser.entries==1315,parser.entries
assert len(parser.titles)==1315
assert not parser.external,parser.external
assert 'contraseña de Administrator' not in html

doc=fitz.open(out/'MELISA-Manual-de-uso.pdf')
overflow=[]
empty=[]
for i,page in enumerate(doc):
    blocks=page.get_text('dict')['blocks']
    body=[]
    for b in blocks:
        if 'lines' not in b: continue
        for line in b['lines']:
            for span in line['spans']:
                x0,y0,x1,y1=span['bbox']
                if y0<32 or y0>795: continue
                body.append(span['text'])
                if x0<43 or x1>550 or y1>791: overflow.append({'page':i+1,'bbox':span['bbox'],'text':span['text'][:80]})
    if not body: empty.append(i+1)
    pix=page.get_pixmap(matrix=fitz.Matrix(0.62,0.62),alpha=False)
    pix.save(tmp/f'page-{i+1:03}.png')
assert not empty,empty
assert not overflow,overflow[:8]

font=__import__('PIL.ImageFont',fromlist=['truetype']).truetype('C:/Windows/Fonts/arial.ttf',15)
for start in range(0,len(doc),12):
    canvas=Image.new('RGB',(3*390,4*565),'#dfe5eb')
    draw=ImageDraw.Draw(canvas)
    for j in range(12):
        i=start+j
        if i>=len(doc):break
        im=Image.open(tmp/f'page-{i+1:03}.png').convert('RGB')
        x=(j%3)*390+10;y=(j//3)*565+24
        draw.text((x,y-20),f'Página {i+1}',fill='black',font=font)
        canvas.paste(im,(x,y))
    canvas.save(tmp/f'revision-{start//12+1:02}.png')

for n in sorted(set((1,2,3,5,8,14,17,20,22,32,40,45,46,51,68,80,94,106,119,128,len(doc)))):
    doc[n-1].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save(tmp/f'detalle-{n:03}.png')
validation={'pdf_pages':len(doc),'html_entries':parser.entries,'external_resources':parser.external,'out_of_bounds':overflow,'empty_pages':empty,'review_sheets':(len(doc)+11)//12}
(tmp/'validacion-visual.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(validation,ensure_ascii=False))
