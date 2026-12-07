import cairosvg, io
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from mark import LET, RING, path, VB
from PIL import Image
INK='#141414'; BLUE='#1F5BD1'; LUM='#D9C49B'; DUST='#F6F1E6'; PT='#6E7F45'; RED='#C8322B'; GRAIN='#A8854F'
G='/usr/share/fonts/truetype/sand-box/google/'
import os
def font(fam,file=None,loc=None):
    d=G+fam; fs=os.listdir(d)
    f=file or [x for x in fs if x.endswith('.ttf')][0]
    t=TTFont(d+'/'+f)
    return instantiateVariableFont(t,loc) if loc else t
print(os.listdir(G+'Barlow Condensed')[:20])
FB=font('Barlow Condensed','BarlowCondensed-ExtraBold.ttf'); FM=font('Barlow Condensed','BarlowCondensed-SemiBold.ttf')
def text_path(f,txt,size,x,y,track=0):
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); k=size/f['head'].unitsPerEm; hm=f['hmtx']; d=[]; cx=x
    for ch in txt:
        gn=cmap.get(ord(ch))
        if gn is None: continue
        if ch!=' ':
            pen=SVGPathPen(gs); gs[gn].draw(TransformPen(pen,(k,0,0,-k,cx,y))); d.append(pen.getCommands())
        cx+=hm[gn][0]*k+track
    return ' '.join(d), cx-x-track
def tw(f,t,s,tr=0): return text_path(f,t,s,0,0,tr)[1]
def mark(fill,ring=None,tx=0,ty=0,sc=1):
    x,y,w,h=VB
    return f'<g transform="translate({tx},{ty}) scale({sc}) translate({-x},{-y})"><path fill="{ring or fill}" d="{path(RING)}"/><path fill="{fill}" d="{path(LET)}"/></g>'
def svg(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}{body}</svg>'
def save(n,s,w=None):
    open(n+'.svg','w').write(s); cairosvg.svg2png(bytestring=s.encode(),write_to=n+'.png',output_width=w)
for n,f,r in [('emblem',INK,None),('emblem-light',DUST,None),('emblem-blue',INK,BLUE),('emblem-blue-light',DUST,BLUE)]:
    save(n,svg(690,690,mark(f,r)),512)
def horiz(tc,sub,ring=None,bg=None):
    t1,w1=text_path(FB,'H1 SERVICES',118,236,128,2)
    t2,w2=text_path(FM,'QUALITY WORK & RELIABLE SERVICE',31.5,240,178,4.2)
    W=int(236+max(w1,w2)+24)
    return svg(W,212,mark(tc,ring,10,8,0.284)+f'<path fill="{tc}" d="{t1}"/><path fill="{sub}" d="{t2}"/>',bg)
save('logo-h-light',horiz(INK,BLUE,BLUE)); save('logo-h-dark',horiz(DUST,'#9DB8F0',BLUE)); save('logo-h-ink',horiz(INK,INK))
def stacked(tc,sub,ring=None,bg=None):
    W=760; s1=124; w1=tw(FB,'H1 SERVICES',s1,3); t1,_=text_path(FB,'H1 SERVICES',s1,(W-w1)/2,610,3)
    s2=32; w2=tw(FM,'QUALITY WORK & RELIABLE SERVICE',s2,4.5); t2,_=text_path(FM,'QUALITY WORK & RELIABLE SERVICE',s2,(W-w2)/2,664,4.5)
    return svg(W,710,mark(tc,ring,(W-460)/2,20,460/690)+f'<path fill="{tc}" d="{t1}"/><path fill="{sub}" d="{t2}"/>',bg)
save('logo-stacked-light',stacked(INK,BLUE,BLUE),760); save('logo-stacked-dark',stacked(DUST,'#9DB8F0',BLUE),760); save('logo-original-style',stacked(INK,INK,None,'#FFFFFF'),760); save('logo-stacked-ink',stacked(INK,INK),760)
fav=svg(512,512,f'<rect width="512" height="512" rx="96" fill="{INK}"/>'+mark(DUST,BLUE,16,16,480/690))
open('favicon.svg','w').write(fav)
for n in [16,32,180,192,512]: cairosvg.svg2png(bytestring=fav.encode(),write_to=f'favicon-{n}.png',output_width=n)
Image.open('favicon-512.png').save('favicon.ico',sizes=[(16,16),(32,32),(48,48)])
inner=lambda s:s.split('>',1)[1].rsplit('<',1)[0]
sh=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1060" width="1600" height="1060"><rect width="1600" height="1060" fill="#EFE8DA"/>'
sh+=f'<rect x="40" y="40" width="470" height="470" rx="16" fill="#fff"/><g transform="translate(60,60) scale(0.62)">{inner(open("logo-stacked-ink.svg").read())}</g>'
sh+=f'<rect x="540" y="40" width="470" height="470" rx="16" fill="{DUST}"/><g transform="translate(560,60) scale(0.62)">{inner(open("logo-stacked-light.svg").read())}</g>'
sh+=f'<rect x="1040" y="40" width="520" height="470" rx="16" fill="{INK}"/><g transform="translate(1072,60) scale(0.62)">{inner(open("logo-stacked-dark.svg").read())}</g>'
hl=open('logo-h-light.svg').read(); hd=open('logo-h-dark.svg').read()
sh+=f'<rect x="40" y="540" width="760" height="210" rx="16" fill="#fff"/><g transform="translate(64,560) scale(0.82)">{inner(hl)}</g>'
sh+=f'<rect x="830" y="540" width="730" height="210" rx="16" fill="{INK}"/><g transform="translate(852,560) scale(0.82)">{inner(hd)}</g>'
sh+=f'<g transform="translate(40,790) scale(0.34)">{inner(fav)}</g><g transform="translate(230,820) scale(0.22)">{inner(fav)}</g><g transform="translate(370,850) scale(0.0625)">{inner(fav)}</g>'
for i,(c,n) in enumerate([(INK,'Brush ink'),(BLUE,'Chalk line'),(LUM,'PT lumber'),(GRAIN,'Grain'),(PT,'Treated green'),(RED,'Crayon red'),(DUST,'Sawdust')]):
    x=470+i*155; sh+=f'<rect x="{x}" y="800" width="135" height="110" rx="12" fill="{c}" stroke="#bbb"/><text x="{x}" y="940" font-family="DejaVu Sans" font-size="19" fill="#222">{n}</text><text x="{x}" y="966" font-family="DejaVu Sans Mono" font-size="17" fill="#555">{c}</text>'
sh+='<text x="40" y="1030" font-family="DejaVu Sans" font-size="18" fill="#555">H1 Services mark redrawn as clean vector from the brush-circle "H1" monogram on their Facebook graphics. Wordmark: Barlow Condensed ExtraBold, text as paths.</text></svg>'
open('logo-sheet.svg','w').write(sh); cairosvg.svg2png(bytestring=sh.encode(),write_to='logo-sheet.png')
