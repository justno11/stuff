"""Original procedural pixel-art materials for the Gothic Atelier character sheet.

Requires Pillow. Run from any directory. No external source images are used.
All texture and ornament geometry is rendered at native pixel resolution.
"""
from PIL import Image, ImageDraw
from pathlib import Path
import random, math

OUT=Path(__file__).resolve().parent
def save(im,name,scale=1):
    if scale>1: im=im.resize((im.width*scale,im.height*scale), Image.Resampling.NEAREST)
    im.save(OUT/name,optimize=True)
def rgb(hexnum): return tuple(int(hexnum[i:i+2],16) for i in (0,2,4))
def adjust(c,v): return tuple(max(0,min(255,x+v)) for x in c)
def rn(seed): return random.Random(seed)
def mix(c,d,f): return tuple(round(x*(1-f)+y*f) for x,y in zip(c,d))

# Staggered blocks. Hatches are clustered strokes, not noise; shade and
# orientation are separate from mortar and the visible edges of the stone.
W,H=256,192
wall=Image.new("RGB",(W,H),rgb("151913"))
for row in range(6):
    y=row*32; rand=rn(319+row)
    widths=[rand.randint(48,77) for _ in range(3)]
    widths.append(W-sum(widths))
    # Avoid a final very narrow or wide block.
    if widths[-1]<41: widths[0]-=41-widths[-1]; widths[-1]=41
    if widths[-1]>87: widths[0]+=widths[-1]-87; widths[-1]=87
    x=-(34 if row%2 else 12)
    for col,bw in enumerate(widths):
        rr=rn(1024+row*47+col*83)
        base=rgb(rr.choice(["292e25","30352a","2d3329","2c3026","34372b","272d25","31362c"]))
        tile=Image.new("RGB",(bw,32),rgb("151913")); d=ImageDraw.Draw(tile)
        d.rectangle((1,1,bw-2,30),fill=base)
        d.line([(2,2),(bw-3,2)],fill=adjust(base,21),width=1)
        d.line([(2,3),(2,28)],fill=adjust(base,12),width=1)
        d.line([(bw-2,3),(bw-2,29)],fill=adjust(base,-12),width=1)
        d.line([(1,30),(bw-2,30)],fill=adjust(base,-17),width=1)
        # Chiselled chipped corners and directional strokes.
        for edge in [0,1]:
            if rr.random()<.72:
                cx=rr.randint(5,bw-7); cw=rr.randint(2,5)
                d.line([(cx,2 if edge==0 else 29),(cx+cw,2 if edge==0 else 29)],fill=adjust(base,-9))
        for hy in range(5,29,2):
            hx=rr.randint(4,10)
            while hx<bw-4:
                n=min(rr.randint(3,12),bw-3-hx); slope=rr.choice([-1,0,0,0,1])
                colr=adjust(base,rr.choice([12,15,18,21,23,-6,-9]))
                d.line((hx,hy,hx+n,hy+slope),fill=colr,width=1)
                hx+=n+rr.randint(2,6)
        # A couple of lower-shadow parallel cuts, no stippling.
        for k in range(rr.randint(2,5)):
            xx=rr.randint(3,bw-8); yy=rr.randint(6,26)
            d.line((xx,yy,xx+rr.randint(3,6),yy+1),fill=adjust(base,-9),width=1)
        for repeat in [x-W,x,x+W]:
            wall.paste(tile,(repeat,y))
        x+=bw
save(wall,"masonry.png")

# Low-contrast reading surface: diagonally broken woodcut marks.
p=Image.new("RGB",(96,96),rgb("20251d")); d=ImageDraw.Draw(p); r=rn(815)
for y in range(-7,100,3):
    x=r.randint(-8,4)
    while x<96:
        n=r.randint(4,13)
        d.line((x,y,x+n,y-2),fill=rgb(r.choice(["252b22","262c23","292e25","1c211a","1d221b"])))
        x+=n+r.randint(5,13)
save(p,"reading-stone.png")

# A transparent short-stroke tile. Can be applied over any flat base colour.
p=Image.new("RGBA",(64,64),(0,0,0,0)); d=ImageDraw.Draw(p); r=rn(533)
for y in range(1,64,3):
    x=r.randint(-5,5)
    while x<64:
        n=r.randint(3,9)
        d.line((x,y,x+n,y-1),fill=r.choice([(199,180,123,22),(178,171,135,30),(20,19,13,52),(225,201,139,13)]))
        x+=n+r.randint(4,10)
save(p,"engraving.png")

# True 9-slice pixel carving. The transparent center is never filled.
p=Image.new("RGBA",(32,32),(0,0,0,0)); d=ImageDraw.Draw(p)
for z,c in [(0,"161912"),(1,"8d8058"),(2,"4b5143"),(3,"5b604e"),(4,"535847"),(5,"42483a"),(6,"a18b58"),(7,"151913")]:
    d.rectangle((z,z,31-z,31-z),outline=rgb(c))
# Hatches follow the edge orientation.
for z in range(9,24,3):
    d.line((z,2,z-2,5),fill=rgb("737763"))
    d.line((z,26,z-2,29),fill=rgb("737763"))
    d.line((2,z,5,z-2),fill=rgb("737763"))
    d.line((26,z,29,z-2),fill=rgb("737763"))
for x,y,sx,sy in [(2,2,1,1),(29,2,-1,1),(2,29,1,-1),(29,29,-1,-1)]:
    d.line([(x,y+sy*4),(x,y),(x+sx*4,y)],fill=rgb("ceb27a"),width=1)
    d.point((x+sx,y+sy),fill=rgb("efe0a4"))
    d.point((x+sx*2,y+sy*2),fill=rgb("a28a58"))
save(p,"carved-frame.png")

# A smaller square inset bezel for buttons, stat cards and inputs.
p=Image.new("RGBA",(16,16),(0,0,0,0)); d=ImageDraw.Draw(p)
d.rectangle((0,0,15,15),outline=rgb("151913"))
d.rectangle((1,1,14,14),outline=rgb("89764f"))
d.line((2,2,13,2),fill=rgb("a18d60"))
d.line((2,2,2,13),fill=rgb("7f704e"))
d.line((2,13,13,13),fill=rgb("3b3c30"))
d.line((13,2,13,13),fill=rgb("3b3c30"))
d.rectangle((3,3,12,12),outline=rgb("373a30"))
save(p,"inset-frame.png")

# Coherent, outlined Gothic glass. Hand-designed geometry at 108x288 logical
# pixels. Original lantern/astral motifs, twisted vines and leaves.
def sampled_curve(points,n=18):
    # Catmull-Rom for a continuous, hand-curved vine; output pixel coordinates.
    out=[]
    p=[points[0]]+points+[points[-1]]
    for k in range(1,len(p)-2):
        a,b,c,e=p[k-1:k+3]
        for i in range(n):
            t=i/n
            xx=.5*((2*b[0])+(-a[0]+c[0])*t+(2*a[0]-5*b[0]+4*c[0]-e[0])*t*t+(-a[0]+3*b[0]-3*c[0]+e[0])*t*t*t)
            yy=.5*((2*b[1])+(-a[1]+c[1])*t+(2*a[1]-5*b[1]+4*c[1]-e[1])*t*t+(-a[1]+3*b[1]-3*c[1]+e[1])*t*t*t)
            out.append((round(xx),round(yy)))
    out.append(points[-1]); return out

def lancet_poly(W,H,inset):
    m=W/2
    return [(round(m),2+inset*2),
       (round(m+10-inset*.22),12+inset),(round(m+22-inset*.48),28+inset),
       (round(m+36-inset*.75),49+inset),(W-4-inset,70+inset),
       (W-4-inset,H-4-inset),(4+inset,H-4-inset),
       (4+inset,70+inset),(round(m-36+inset*.75),49+inset),
       (round(m-22+inset*.48),28+inset),(round(m-10+inset*.22),12+inset)]

def leaf(d,x,y,angle,sz=9,light=False):
    ux,uy=math.cos(angle),math.sin(angle); nx,ny=-uy,ux
    def pt(u,v):return (round(x+ux*u+nx*v),round(y+uy*u+ny*v))
    shape=[pt(0,0),pt(sz*.34,-sz*.38),pt(sz*.85,-sz*.23),pt(sz,0),pt(sz*.68,sz*.35),pt(sz*.30,sz*.27)]
    d.polygon(shape,fill=rgb("738362" if light else "526b52"),outline=rgb("252921"))
    d.line([pt(1,0),pt(sz*.83,0)],fill=rgb("a4ab78"),width=1)
def star(d,x,y,s=3):
    d.line((x-s,y,x+s,y),fill=rgb("a68142"))
    d.line((x,y-s,x,y+s),fill=rgb("a68142"))
    d.line((x-s+1,y,x+s-1,y),fill=rgb("e5c77d"))
    d.line((x,y-s+1,x,y+s-1),fill=rgb("f3de9a"))
    d.point((x,y),fill=rgb("fff2bc"))
def rosette(d,x,y,s=6,petal="a34a49"):
    d.ellipse((x-s,y-s,x+s,y+s),fill=rgb("2b3024"),outline=rgb("9c8f5a"))
    for ang in range(0,360,60):
        a=math.radians(ang)
        xx=x+round(math.cos(a)*s*.52); yy=y+round(math.sin(a)*s*.52)
        rad=max(2,s//2)
        d.ellipse((xx-rad,yy-rad,xx+rad,yy+rad),fill=rgb(petal),outline=rgb("3b3226"))
        d.point((xx-1,yy-1),fill=adjust(rgb(petal),37))
    d.rectangle((x-1,y-1,x+1,y+1),fill=rgb("d8b66c"))
def draw_glass(side):
    W,H=108,288; rand=rn(790 if side=="left" else 925)
    outer=Image.new("L",(W,H)); ImageDraw.Draw(outer).polygon(lancet_poly(W,H,0),fill=255)
    inner=Image.new("L",(W,H)); ImageDraw.Draw(inner).polygon(lancet_poly(W,H,8),fill=255)
    frame=Image.new("RGB",(W,H),rgb("262c25")); d=ImageDraw.Draw(frame)
    d.polygon(lancet_poly(W,H,0),fill=rgb("151913"))
    d.polygon(lancet_poly(W,H,1),fill=rgb("737765"))
    d.polygon(lancet_poly(W,H,3),fill=rgb("444c40"))
    d.polygon(lancet_poly(W,H,5),fill=rgb("5f6856"))
    d.polygon(lancet_poly(W,H,7),fill=rgb("1b2019"))
    # Hatch all stone surfaces. Masking retains the pointed architecture.
    hatch=Image.new("RGBA",(W,H),(0,0,0,0)); hd=ImageDraw.Draw(hatch)
    for y in range(1,H,2):
        x=rand.randint(2,8)
        while x<W:
            n=rand.randint(3,8)
            hd.line((x,y,x+n,y+rand.choice([-1,0,1])),fill=rand.choice([(152,153,125,180),(34,40,32,170),(118,129,102,180)]))
            x+=n+rand.randint(1,4)
    carved=Image.alpha_composite(frame.convert("RGBA"),hatch)
    # Retain dark lead and etched inner edge.
    d=ImageDraw.Draw(carved); d.line(lancet_poly(W,H,7)+[lancet_poly(W,H,7)[0]],fill=rgb("262c24"),width=2)
    art=Image.new("RGB",(W,H),rgb("253a36")); d=ImageDraw.Draw(art)
    pal=[rgb(x) for x in (["3b655f","457c77","305366","466c85","647e78","6b7553","9d844a"] if side=="left" else ["7c3b45","9b4e51","6d3944","865b48","5b5178","947247","aa8954"])]
    # Uneven hand-leaded polygon panes: not a repeating diamond grid.
    ys=list(range(-12,H+24,24)); nodes=[]
    for yi,y in enumerate(ys):
        nodes.append([(x+rand.randint(-7,7),y+rand.randint(-5,5)) for x in [-13,16,43,70,95,124]])
    for row in range(len(nodes)-1):
        for col in range(len(nodes[row])-1):
            poly=[nodes[row][col],nodes[row][col+1],nodes[row+1][col+1],nodes[row+1][col]]
            base=pal[(row*3+col+rand.randint(0,3))%len(pal)]
            d.polygon(poly,fill=base)
            # Pixel-step light facets within a pane, no blur or gradient.
            x0,y0=poly[0];x1,y1=poly[1];x2,y2=poly[2];x3,y3=poly[3]
            facet=[(round(x0*.8+x3*.2),round(y0*.8+y3*.2)),(round(x1*.85+x2*.15),round(y1*.85+y2*.15)),(round((x0+x1+x2+x3)/4),round((y0+y1+y2+y3)/4)),(round(x3*.65+x0*.35),round(y3*.65+y0*.35))]
            d.polygon(facet,fill=adjust(base,12))
            d.line(poly+[poly[0]],fill=rgb("252b26"),width=2)
            d.line([poly[0],poly[1]],fill=mix(base,rgb("b2a77a"),.32),width=1)
    # Restrained two-colour hatches etched inside glass panes.
    for yy in range(0,H,4):
        for xx in range(0,W,5):
            if rand.random()<.27:
                c=art.getpixel((xx,yy))
                if sum(c)>130: d.line((xx,yy,min(W-1,xx+2),yy-1),fill=adjust(c,10))
    # Two climbing organic vines, highlighted one pixel at a time.
    vines=[[(19,H-13),(28,249),(68,217),(28,184),(20,151),(68,116),(76,82),(40,54),(54,22)],
           [(90,H-15),(71,256),(42,224),(78,196),(85,160),(47,122),(32,90),(70,62),(54,23)]]
    for v in vines:
        path=sampled_curve(v)
        d.line(path,fill=rgb("22281f"),width=4)
        d.line(path,fill=rgb("777b54"),width=2)
        d.line([(x-1,y-1) for x,y in path],fill=rgb("aaa478"),width=1)
        for i in range(13,len(path)-6,12):
            x,y=path[i]
            if (i//12)%2: leaf(d,x,y,math.pi*.16 if x<54 else math.pi*.85,rand.randint(6,10),rand.random()>.55)
            else: leaf(d,x,y,-math.pi*.72 if x<54 else -math.pi*.21,rand.randint(6,10))
    for (x,y) in [(30,67),(78,105),(23,161),(80,204),(42,257)]:
        rosette(d,x,y,5,petal="b36150" if side=="left" else "c17b55")
    for (x,y) in [(55,54),(74,147),(32,118),(29,220),(71,238)]:star(d,x,y,3)
    # Gold-rimmed medallion with a deliberately original emblem.
    cx,cy=54,143
    d.ellipse((cx-24,cy-30,cx+24,cy+30),fill=rgb("222720"),outline=rgb("b8a06a"),width=2)
    d.ellipse((cx-21,cy-27,cx+21,cy+27),fill=rgb("394c44" if side=="left" else "51475d"),outline=rgb("6e734f"))
    for a in range(0,360,30):
        ar=math.radians(a); xx=cx+round(23*math.cos(ar)); yy=cy+round(28*math.sin(ar))
        d.point((xx,yy),fill=rgb("e0ca8a"))
    if side=="left":
        # Lantern, flame, engraved handle and metal ribs.
        d.line([(cx-4,cy-21),(cx-4,cy-24),(cx+4,cy-24),(cx+4,cy-21)],fill=rgb("bbaa77"),width=2)
        d.polygon([(cx-10,cy-18),(cx-6,cy-21),(cx+6,cy-21),(cx+10,cy-18)],fill=rgb("b89b62"),outline=rgb("292e22"))
        d.rectangle((cx-10,cy-16,cx+10,cy+13),fill=rgb("8b6941"),outline=rgb("d2b678"),width=1)
        d.rectangle((cx-7,cy-13,cx+7,cy+10),fill=rgb("c68d3d"))
        d.polygon([(cx-3,cy+8),(cx-5,cy+2),(cx-1,cy-6),(cx+1,cy-11),(cx+5,cy-2),(cx+5,cy+6),(cx+2,cy+9)],fill=rgb("f2d58b"))
        d.polygon([(cx-1,cy+6),(cx-2,cy+2),(cx+1,cy-5),(cx+3,cy+4)],fill=rgb("fff2b9"))
        d.line((cx-10,cy-17,cx-10,cy+13),fill=rgb("edcf90"),width=2)
        d.line((cx+10,cy-16,cx+10,cy+13),fill=rgb("60543a"),width=2)
        d.line((cx-11,cy+13,cx+11,cy+13),fill=rgb("d3af6b"),width=2)
        d.polygon([(cx-11,cy+16),(cx+11,cy+16),(cx+8,cy+21),(cx-8,cy+21)],fill=rgb("a18b54"),outline=rgb("2d3326"))
    else:
        # An eight-point illuminated compass star, not the reference's heraldry.
        pts=[]
        for i in range(16):
            a=-math.pi/2+i*math.pi/8; rad=19 if i%2==0 else 7
            pts.append((cx+round(math.cos(a)*rad),cy+round(math.sin(a)*rad)))
        d.polygon(pts,fill=rgb("dfbd77"),outline=rgb("282e29"))
        d.polygon([(cx,cy-19),(cx+5,cy-4),(cx,cy),(cx-5,cy-4)],fill=rgb("efe4ab"))
        d.polygon([(cx,cy),(cx+5,cy+4),(cx,cy+19),(cx-5,cy+4)],fill=rgb("ac824e"))
        d.ellipse((cx-3,cy-3,cx+3,cy+3),fill=rgb("fff2bf"),outline=rgb("816c47"))
        for x,y in [(cx-13,cy-15),(cx+15,cy+13),(cx-15,cy+13),(cx+14,cy-15)]:star(d,x,y,2)
    out=Image.new("RGBA",(W,H),(0,0,0,0))
    out.paste(carved,(0,0),outer)
    out.paste(art,(0,0),inner)
    save(out,"lancet-"+side+".png",2)

draw_glass("left");draw_glass("right")

# Rosette portrait backdrop. A mosaic, not a smooth conic-gradient.
p=Image.new("RGB",(72,100),rgb("26372f"));d=ImageDraw.Draw(p);r=rn(516)
cx,cy=36,43
pal=[rgb(x) for x in ["44685e","647b68","3f5874","625675","924b4a","988052"]]
for j in range(3):
    for i in range(12):
        a=i*math.pi/6+j*.13; b=a+math.pi/6
        r0=[0,11,25][j];r1=[11,25,52][j]
        poly=[(round(cx+math.cos(a)*r0),round(cy+math.sin(a)*r0)),(round(cx+math.cos(a)*r1),round(cy+math.sin(a)*r1)),(round(cx+math.cos(b)*r1),round(cy+math.sin(b)*r1)),(round(cx+math.cos(b)*r0),round(cy+math.sin(b)*r0))]
        base=pal[(i*3+j+r.randrange(3))%len(pal)]
        d.polygon(poly,fill=base,outline=rgb("292d24"))
        d.line((poly[0],poly[1]),fill=adjust(base,17))
for x,y in [(13,18),(56,20),(15,76),(56,72)]:star(d,x,y,4)
for y in range(0,100,4):
    for x in range(0,72,7):
        if r.random()<.25:
            c=p.getpixel((x,y));d.line((x,y,min(x+3,71),y-1),fill=adjust(c,10))
save(p,"rosette.png",2)
