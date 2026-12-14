"""Rebuild the vector figure from the exact data using ReportLab."""
import csv
from fractions import Fraction
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from math import sqrt
folder = Path(__file__).resolve().parent
with (folder/'point_counts.csv').open() as f:
    points = [r for r in csv.DictReader(f) if r['genus']=='7']
assert len(points)==7, 'Run verify.py --genus 7 first'
c=Canvas(str(folder/'means.pdf'),pagesize=(468,177),invariant=1)
c.setTitle('Genus 7. Mean normalized Frobenius trace by rational point count')
ink,gray,line,teal,clay='#142B3B','#4A6474','#D9E4E9','#007569','#BC492A'
def segment(x0,y0,x1,y1,color,width):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(color))
    c.line(x0,y0,x1,y1)
def txt(x,y,t,size=9,color=gray,font='Helvetica',align='center'):
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    if align=='left': c.drawString(x,y,t)
    else: c.drawCentredString(x,y,t)
txt(0,166,'MEAN NORMALIZED TRACE',8.7,gray,'Helvetica-Bold','left')
txt(386,166,'GENUS 7    /    q = 3',8.7,gray,'Helvetica-Bold')
for k in range(3):
    x0 = 18+153*k
    center = 84
    space = 17.7
    txt(x0+69,144,'Power '+str(k+15),11,ink,'Helvetica-Bold')
    for unit in [-2,-1,0,1,2]:
        y = center+unit*space
        segment(x0,y,x0+138,y,gray if not unit else line,0.8 if not unit else 0.4)
        if k==0:
            txt(7,y-3,str(unit),9)
    for i,row in enumerate(points):
        y = float(Fraction(row['Y'+str(k+1)]))/sqrt(3**(k+1))
        color = (teal if y>0 else clay) if abs(y)>.03 else gray
        x = x0+10+19.6*i
        segment(x,center,x,center+y*space,color,2.2)
        c.setFillColor(HexColor(color))
        c.circle(x,center+y*space,3.1,stroke=0,fill=1)
        txt(x,20,str(i+1),9,ink)
txt(234,2,'Rational points in the group',10,gray)
c.showPage()
c.save()
