"""Vector diagrams for the exam guide. Run here with Python and reportlab."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from math import atan2,pi,cos,sin
Path("figures").mkdir(exist_ok=True)
ink,teal,orange,grey,fade,sea='#19334B','#006D69','#9F481B','#52677B','#D7E2E7','#EBF5F4'
def start(name,h):
 global c
 c=Canvas('figures/'+name+'.pdf',pagesize=(486,h),invariant=1)
 c.setTitle(name)
def line(x,y,u,v,col=grey,w=1):
 c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.line(x,y,u,v)
def lab(x,y,t,col=ink,size=10,bold=False):
 c.setFillColor(HexColor(col));c.setFont('Helvetica-Bold' if bold else 'Helvetica',size);c.drawCentredString(x,y,t)
def arrow(x,y,u,v,col=teal):
 line(x,y,u,v,col,1.3);a=atan2(y-v,x-u)
 for ang in (a+.5,a-.5):line(u,v,u+4*cos(ang),v+4*sin(ang),col,1.3)
def dot(x,y,col):
 c.setFillColor(HexColor(col));c.circle(x,y,3,fill=1,stroke=0)
for fig_name,j_label in [('multiplets','J'),('multiplets_ch5','j')]:
 start(fig_name,116)
 if j_label=='j':
  c.setFillColor(HexColor(sea))
  c.rect(21,51,441,22,stroke=0,fill=1)
 for x,t in ((46,'M'),(154,'Product basis'),(323,j_label+' = 3/2'),(417,j_label+' = 1/2')):lab(x,104,t,teal,10,True)
 for i,(m,p) in enumerate(zip(['+3/2','+1/2','-1/2','-3/2'],['(1, +)','(0, +)    (1, -)','(-1, +)    (0, -)','(-1, -)'])):
  y=82-23*i
  line(21,y-8,462,y-8,fade,.55)
  lab(46,y-2,m,ink,10,True);lab(154,y-2,p,ink,11)
  arrow(224,y+1,254,y+1,grey)
  for x,col in [(323,teal)]+([(417,orange)] if i in (1,2) else []):
   line(x-20,y,x+20,y,col,1.8);dot(x,y,col)
   if i!=3 and (x!=417 or i==1):arrow(x,y-5,x,y-18,col)
 c.save()
start('oscillator',91)
for i,(x,t,color) in enumerate([(85,'STATIC',ink),(250,'LINEAR DRIVE',teal),(413,'QUADRATIC DRIVE',orange)]):
 lab(x,80,t,color,9,True)
 for j in range(3):
  y=12+j*26; line(x-39,y,x+39,y,grey if (i==2 and j==1) else color,1.25)
  lab(x-54,y-3,[['n-1','n','n+1'],['0','1','2'],['0','1','2']][i][j],ink)
 if i==0:
  for y in (15,61):arrow(x-15,38,x-15,y,color);arrow(x+15,y,x+15,38,color)
 elif i==1:
  arrow(x-11,14,x-11,36,color);arrow(x+11,40,x+11,62,color)
 else:arrow(x,14,x,62,color)
 if i<2:line(x+77,5,x+77,77,fade)
c.save()
start('splitting',89)
for x,title in [(118,'Isotropic exchange'),(365,'XY exchange')]:
 lab(x,78,title,teal,10,True)
for x,y,w,t,energy,color in [(110,57,72,'T+, T0, T-','J/4',teal),(110,13,72,'S','-3J/4',orange),(357,68-5,72,'T0','J/2',teal),(357,38,72,'T+, T-','0',ink),(357,13,72,'S','-J/2',orange)]:
 line(x-w/2,y,x+w/2,y,color,2)
 lab(x-w/2-29,y-3,t,color,10,True);lab(x+w/2+25,y-3,energy,ink)
line(235,4,235,82,fade)
c.save()
