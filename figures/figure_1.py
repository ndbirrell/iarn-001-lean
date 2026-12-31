"""Figure 1. Python 3.10+ with ReportLab 4.4.10. No solver or online inputs.
Run in a writable folder. The plotted samples are for illustration.
The rational assertions check the analytic quarter-energy certificate.
"""
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import csv
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import reportlab

def quarter_certificate():
    t=F('0.093365633389335035188925')
    d=F('0.876170644453047144874385')
    one=F(1)
    e=one/4
    l=1-e
    B=l*(l-t)
    C=e*e-t*t
    def U(z):
        return B+C-(1-z)*(1+z-t)
    def P(z):
        return U(z)**2-4*B*C
    u=U(d)
    v=-l-2*t+1-d
    c0=P(d)
    c1=2*u*v-4*(-l*C-2*t*B)
    c2=v*v-2*u-4*(2*l*t-B)
    c3=-2*v-4*l
    assert c0-c1*c1/4 > F('6e-25')
    assert c3 < 0 and c3*(e-t)+c2-1 > F('0.2')
    assert P(d-F('1e-24')) < -F('4e-25')
    assert l*(l-e) > 1-d*d
    assert (1+d-F('1e-24'))/2 == F('0.938085322226523572437192')
    assert (1+d)/2 == F('0.9380853222265235724371925')

limits=[0,.5,2*sqrt(3)-3,sqrt(2)-1]
def curve(e,d):
    if e>=limits[d]: return 1.
    if e<=0: return .5
    l=1-e
    if d==1: return .5+sqrt(l*e)
    beta=1 if d==3 else .5
    def value_deriv(r):
        k=sqrt(max(0.,(e-r)*(e+r)))
        s=l-r
        a=s if d==3 else sqrt(l*s)
        f=a-k
        m=1-beta*r
        v=sqrt(max(0.,(m-f)*(m+f)))
        slope= -1 if d==3 else -l/(2*a)
        return (1+beta*r+v)/2, beta*(v-m)-f*(slope+r/k)
    lo,hi=0.,e
    for _ in range(55):
        r=(lo+hi)/2
        if r==lo or r==hi:break
        if value_deriv(r)[1] > 0:lo=r
        else:hi=r
    return value_deriv((lo+hi)/2)[0]

def main():
    quarter_certificate()
    es=sorted(set([i/2000 for i in range(1001)]+limits[2:]))
    data=[(e,*(curve(e,d) for d in range(1,4))) for e in es]
    assert abs(curve(.25,3)-.95)<2e-15
    assert abs(curve(.25,2)-.9380853222265236)<2e-15
    assert all(0.5<=a<=b+1e-13 and b<=c+1e-13 and c<=1 for _,a,b,c in data)
    with Path("figure1.csv").open("w",newline="",encoding="ascii") as file:
        out=csv.writer(file,lineterminator="\n")
        out.writerow(['energy','W1','W2','W3'])
        out.writerows(data)
    fonts=Path(reportlab.__file__).parent/'fonts'
    for font,fn in [('R','Vera.ttf'),('B','VeraBd.ttf')]:
        pdfmetrics.registerFont(TTFont(font,str(fonts/fn)))
    c=canvas.Canvas("figure1.pdf",pagesize=(580,222),invariant=1,pageCompression=1)
    c.setTitle("Optimal decoding of one bit by prior support dimension")
    c.setAuthor("OpenAI Codex (AI agent)")
    ink='#16283C'; grid='#D4DCE4';muted='#354862';blue='#005C89';orange='#AD470E';teal='#006A58'
    def line(x,y,u,v,col=ink,w=.75,dash=()):
        c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.setDash(dash);c.line(x,y,u,v)
    def label(x,y,s,sz=10,col=ink,bold=False,anchor=0):
        c.setFont('B' if bold else 'R',sz);c.setFillColor(HexColor(col))
        (c.drawString,c.drawCentredString,c.drawRightString)[anchor](x,y,s)
    for j,(x0,lo,hi,miny,maxy,title) in enumerate([
        (40,.38,.50,98.45,100.14,'(a)   Success near certainty (%)'),
        (327,0,.5,0,1.32,'(b)   Gain (percentage points)')]):
        w=241; y0=41;h=137
        def X(t):return x0+w*(t-lo)/(hi-lo)
        def Y(t):return y0+h*(t-miny)/(maxy-miny)
        label(x0-18,207,title,11.1,ink,True)
        for v in ([98.5,99,99.5,100] if j==0 else [0,.3,.6,.9,1.2]):
            line(x0,Y(v),x0+w,Y(v),grid,.58)
            label(x0-5,Y(v)-3.3,f'{v:g}',9.6,muted,anchor=2)
        for v in ([.38,.4,.42,.44,.46,.48,.50] if j==0 else [0,.1,.2,.3,.4,.5]):
            line(X(v),y0-3,X(v),y0,muted)
            label(X(v),y0-15,f'{v:.2f}' if j==0 else f'{v:g}',9.5,muted,anchor=1)
        label(x0+w/2,6,'Energy cap per input',10,ink,anchor=1)
        line(x0,y0,x0+w,y0,muted);line(x0,y0,x0,y0+h,muted)
        if j==0:
            for d in [2,3]:
                line(X(limits[d]),y0,X(limits[d]),Y(100),muted,.75,(2,3))
                label(X(limits[d])+4,y0+10,'e',9.8,muted,True)
                label(X(limits[d])+11,y0+7,str(d),7.7,muted,True)
            curves=[('1 level',muted,(2,3),lambda a,b,c:a),
                    ('2 levels',orange,(6,3),lambda a,b,c:b),
                    ('3 levels',blue,(),lambda a,b,c:c)]
        else:
            curves=[('2 over 1',orange,(6,3),lambda a,b,c:b-a),
                    ('3 over 2',blue,(),lambda a,b,c:c-b)]
        xx=x0
        for name,col,dash,fun in curves:
            line(xx,192,xx+19,192,col,1.9,dash)
            label(xx+23,188.6,name,9.4,ink)
            xx+=80 if j==0 else 106
            points=[(X(e),Y(100*fun(a,b,d))) for e,a,b,d in data if e>=lo and e<=hi]
            c.setStrokeColor(HexColor(col));c.setLineWidth(1.85);c.setDash(dash)
            p=c.beginPath();p.moveTo(*points[0])
            for xy in points[1:]:p.lineTo(*xy)
            c.drawPath(p)
        if j==1:
            x=X(.25);y=Y(100*(curve(.25,3)-curve(.25,2)))
            line(x,y0,x,y-22,muted,.65,(2,3))
            line(x,y-8,x,y,muted,.65,(2,3))
            c.setFillColor(HexColor(blue));c.circle(x,y,3,stroke=0,fill=1)
            label(x,y-18,'1.1915',9.3,blue,True,1)
    c.showPage();c.save()

if __name__=='__main__':main()
