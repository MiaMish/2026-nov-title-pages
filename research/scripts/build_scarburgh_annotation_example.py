"""Illustrate existing Oxford_1705 readings; export both items' current decisions."""
from pathlib import Path
import csv, hashlib, json, os
os.environ.setdefault('MPLCONFIGDIR','/tmp/euclid-annotation-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'research/results/annotation-example'
scheme=json.loads((ROOT/'dataset/scripts/inputs/approved_classification_scheme.json').read_text())
reviews=json.loads((ROOT/'dataset/scripts/inputs/semantic_review.json').read_text())['items']
r=reviews['Oxford_1705']
p=ROOT/'dataset'/r['witness']['local_image']
assert hashlib.sha256(p.read_bytes()).hexdigest()==r['witness']['image_sha256']
keys=['euclid_named','euclid_relation','selection','translation','commentary_explanation','addition','general_benefit','other_religious_credential','institutional_credential']
labels={c['category_id']:c['label'] for c in scheme['categories']}
colors=['#354F78','#B56612','#8051A1','#167C76','#AD476D','#3976AF','#7B7025','#8B4F34','#526640']
plt.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none'})
fig=plt.figure(figsize=(12,15.4),facecolor='white')
ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,12);ax.set_ylim(0,15.4);ax.axis('off')
def text(x,y,s,size=12,**kw):
 return ax.text(x,y,s,fontsize=size,va='center',color=kw.pop('color','#252932'),**kw)
def box(x,y,w,h,c,dashed=False):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.045,rounding_size=0.08',facecolor='none',edgecolor=c,linewidth=1.45,linestyle=(0,(5,3)) if dashed else '-'))
def badge(x,y,n):
 c=colors[n-1]
 text(x,y,str(n),9.5,color='white',ha='center',fontweight='bold',bbox=dict(boxstyle='circle,pad=.25',facecolor=c,edgecolor=c))
def line(y,s,size=16):return text(8.97,y,s,size,ha='center',fontfamily='DejaVu Serif')
text(.35,15.04,'Reading a Euclidean title page',21,fontweight='bold')
text(.35,14.62,'Edmund Scarburgh · The English Euclide · Oxford, 1705',12,color='#656B74')
text(.35,14.16,'A   Title-page facsimile',11,fontweight='bold')
text(6.25,14.16,'B   Annotated title and imprint',11,fontweight='bold')
ia=fig.add_axes([.028,5.85/15.4,5.53/12,8.03/15.4]);ia.imshow(Image.open(p));ia.axis('off')
line(13.66,'THE',13)
line(13.15,'ENGLISH EUCLIDE,',20)
box(7.25,12.90,3.47,.51,colors[0]);box(7.15,12.80,3.67,.71,colors[1]);badge(6.81,13.38,1);badge(6.81,12.91,2)
line(12.43,'BEING',12)
line(11.99,'The First SIX ELEMENTS',17)
box(6.91,11.73,4.10,.51,colors[2]);badge(6.57,11.99,3)
line(11.40,'OF',12);line(10.99,'GEOMETRY,',21)
line(10.43,'Translated out of the GREEK,',16)
box(6.79,10.17,4.36,.51,colors[3]);badge(6.45,10.43,4)
line(9.85,'WITH',12)
line(9.37,'Annotations',18)
box(7.85,9.11,2.22,.51,colors[4]);badge(7.50,9.37,5)
line(8.86,'and',13)
line(8.39,'useful Supplements.',18)
box(7.25,8.13,3.44,.51,colors[5]);box(7.15,8.03,3.64,.71,colors[6]);badge(6.81,8.60,6);badge(6.81,8.15,7)
line(7.62,'By EDMUND SCARBURGH M. A.',14)
line(7.19,'Chaplain to his Grace the Duke of',12.5)
line(6.91,'BUCKINGHAMSHIRE L.d Privy Seal,',12.5)
box(7.02,6.75,3.90,.62,colors[7]);badge(6.67,7.06,8)
line(6.35,'Prebendary of SARUM:',14)
box(7.47,6.12,3.00,.45,colors[8]);badge(7.10,6.35,9)
line(5.78,'And Rector of UPWEY in the County of DORSETT.',10.5)
line(5.35,'OXFORD,',15)
line(5.04,'Printed at the THEATER. 1705.',12)
text(6.25,4.69,'Lineation reflowed; device lettering omitted.',9,color='#656B74')
text(.35,4.46,'C   Evidence and current annotation categories',11,fontweight='bold')
for i,k in enumerate(keys):
 d=r['decisions'][k];assert d['value'] in ('yes','primary_work')
 quote=d['evidence']['wording']
 if k=='other_religious_credential':quote='Chaplain to his Grace the Duke\nof BUCKINGHAMSHIRE'
 label=labels[k]+ ('\nValue: primary work' if k=='euclid_relation' else '')
 y=3.92-i*.395
 box(.40,y,6.10,.285,colors[i]);box(6.83,y,4.72,.285,colors[i],True)
 badge(.61,y+.142,i+1)
 text(.85,y+.142,quote,10.4 if '\n' in quote else 11.2,linespacing=1.0)
 text(7.00,y+.142,label,10.3 if '\n' in label or k=='other_religious_credential' else 11.2,linespacing=1.0)
text(.40,.52,'Overlapping categories; credentials do not establish an institutional audience or a dedication.',9.4,color='#555C65')
text(.40,.23,'Image: Wellcome Library, via Internet Archive, b30452806, image 7. Public Domain Mark 1.0.',9,color='#555C65')
OUT.mkdir(exist_ok=True,parents=True)
fig.savefig(OUT/'scarburgh_1705_annotations.png',dpi=300)
fig.savefig(OUT/'scarburgh_1705_annotations.svg')
plt.close(fig)
with (OUT/'current_annotations_comparison.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['category_id','category','London_1678_value','London_1678_evidence','Oxford_1705_value','Oxford_1705_evidence'])
 for c in scheme['categories']:
  row=[c['category_id'],c['label']]
  for item in ['London_1678','Oxford_1705']:
   d=reviews[item]['decisions'][c['category_id']];row.extend([d['value'],d.get('evidence',{}).get('wording','')])
  w.writerow(row)
print('Rendered Scarburgh figure and exported 23-category comparison.')
