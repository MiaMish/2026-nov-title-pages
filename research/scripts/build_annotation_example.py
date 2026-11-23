"""Render one existing source-reviewed title leaf; does not change release data."""
from pathlib import Path
import hashlib
import json
import os
os.environ.setdefault('MPLCONFIGDIR', '/tmp/euclid-annotation-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'research/results/annotation-example'
SCHEME = ROOT / 'dataset/scripts/inputs/approved_classification_scheme.json'
REVIEW = ROOT / 'dataset/scripts/inputs/semantic_review.json'
review = json.loads(REVIEW.read_text())['items']['London_1678']
labels = {c['category_id']: c['label'] for c in json.loads(SCHEME.read_text())['categories']}
image_path = ROOT / 'dataset' / review['witness']['local_image']
assert hashlib.sha256(image_path.read_bytes()).hexdigest() == review['witness']['image_sha256']
keys = ['euclid_named', 'euclid_relation', 'brevity', 'demonstration', 'institutional_credential', 'correction']
colors = ['#354F78', '#B56612', '#8051A1', '#167C76', '#AD476D', '#3976AF']
for k in keys:
    assert review['decisions'][k]['value'] in ('yes', 'primary_work')
plt.rcParams.update({'font.family':'DejaVu Sans', 'svg.fonttype':'none'})
fig = plt.figure(figsize=(12, 13.2), facecolor='white')
ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,12); ax.set_ylim(0,13.2); ax.axis('off')
def text(x,y,s,size=12,**kw):
    return ax.text(x,y,s,fontsize=size,color=kw.pop('color','#252932'),va=kw.pop('va','center'),**kw)
def box(x,y,w,h,c,lw=1.5,dashed=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.055,rounding_size=0.09',
                 facecolor='none',edgecolor=c,linewidth=lw,linestyle=(0,(5,3)) if dashed else '-'))
def badge(x,y,n,c):
    text(x,y,str(n),10,color='white',ha='center',fontweight='bold',
         bbox=dict(boxstyle='circle,pad=0.25',facecolor=c,edgecolor=c))
text(.35,12.88,'Reading a Euclidean title page',21,fontweight='bold')
text(.35,12.48,'Isaac Barrow · Euclidis Elementorum libri XV · London, 1678',12,color='#656B74')
text(.35,12.05,'A   Title-page facsimile',11,fontweight='bold')
text(6.25,12.05,'B   Annotated title and imprint',11,fontweight='bold')
imgax=fig.add_axes([.028,4.23/13.2,5.53/12,7.58/13.2])
imgax.imshow(Image.open(image_path)); imgax.axis('off')
# Reflowed distributed transcription; exact evidence wording retains its spelling.
center=8.92
text(center,11.38,'EUCLIDIS',24,ha='center',fontfamily='DejaVu Serif')
text(center,10.94,'ELEMENTORUM',20,ha='center',fontfamily='DejaVu Serif')
box(7.02,10.64,3.80,1.02,colors[0]);box(6.92,10.54,4.00,1.22,colors[1])
badge(6.71,11.47,1,colors[0]);badge(6.71,10.83,2,colors[1])
text(center,10.12,'Libri XV.',17,ha='center',fontfamily='DejaVu Serif')
text(center,9.55,'breviter demonstrati,',19,ha='center',fontfamily='DejaVu Serif')
box(7.13,9.31,3.58,.49,colors[2]);box(7.03,9.21,3.78,.69,colors[3])
badge(6.71,9.75,3,colors[2]);badge(6.71,9.25,4,colors[3])
text(center,8.83,'Operâ',14,ha='center',fontfamily='DejaVu Serif',fontstyle='italic')
text(center,8.40,'IS. BARROW, Cantabrigiensis,',15,ha='center',fontfamily='DejaVu Serif')
text(center,7.94,'Coll. TRIN. Soc.',18,ha='center',fontfamily='DejaVu Serif')
box(7.56,7.67,2.72,.53,colors[4]);badge(7.22,7.94,5,colors[4])
text(center,7.28,'Et prioribus',16,ha='center',fontfamily='DejaVu Serif')
text(center,6.73,'mendis typographicis',18,ha='center',fontfamily='DejaVu Serif')
text(center,6.30,'nunc demum purgati.',18,ha='center',fontfamily='DejaVu Serif')
box(7.04,6.03,3.76,.98,colors[5]);badge(6.71,6.52,6,colors[5])
text(center,5.57,'LONDINI,',16,ha='center',fontfamily='DejaVu Serif',fontstyle='italic')
text(center,5.19,'Typis J. Redmayne: Prostant autem apud J.',10.4,ha='center')
text(center,4.96,'Williams ad Insigne Coronæ in Cœmeterio D. Pauli,',10.4,ha='center')
text(center,4.73,'& J. Dunmore ad Insigne Trium Bibliorum in vico',10.4,ha='center')
text(center,4.50,'vulgò vocato Ludgate-street, MDCLXXVIII.',10.4,ha='center')
text(6.25,4.12,'Lineation reflowed; epigraph and device omitted.',9,color='#656B74')
text(.35,3.84,'C   Evidence and current annotation categories',11,fontweight='bold')
rows = [
 ('EUCLIDIS ELEMENTORUM',labels[keys[0]]),
 ('EUCLIDIS ELEMENTORUM',labels[keys[1]]+'\nValue: primary work'),
 ('breviter demonstrati',labels[keys[2]]),
 ('breviter demonstrati',labels[keys[3]]),
 ('Coll. TRIN. Soc.',labels[keys[4]]),
 ('mendis typographicis nunc demum purgati',labels[keys[5]])]
for i,((quote,label),c) in enumerate(zip(rows,colors)):
    y=3.24-i*.47
    box(.40,y,6.10,.33,c);box(6.83,y,4.72,.33,c,dashed=True)
    badge(.61,y+.165,i+1,c)
    text(.85,y+.165,quote,11.4)
    text(7.00,y+.165,label,10.8 if i==1 else 11.4,linespacing=1.1)
text(.40,.72,'Categories overlap: the same wording can support more than one annotation.',10,color='#555C65')
text(.40,.48,'Brevity does not establish selection; a fellowship credential does not establish an institutional audience.',9.1,color='#555C65')
text(.40,.21,'Image: Digital Libraries Connected (Max Planck Society), 880550171, image 7. Public domain.',9,color='#555C65')
OUT.mkdir(parents=True,exist_ok=True)
fig.savefig(OUT/'title_page_annotations.png',dpi=300)
fig.savefig(OUT/'title_page_annotations.svg')
plt.close(fig)
print(OUT/'title_page_annotations.png')
