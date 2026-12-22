import os, struct, zlib, math

W = H = 1024
px = bytearray(W * H * 3)

def put(x, y, c, a=1.0):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if a >= 1.0:
            px[i:i+3] = bytes(c)
        else:
            for k in range(3):
                px[i+k] = int(px[i+k] * (1-a) + c[k] * a)

def rect(x0, y0, x1, y1, c, a=1.0):
    for y in range(max(0,y0), min(H,y1)):
        for x in range(max(0,x0), min(W,x1)):
            put(x, y, c, a)

def rrect(x0, y0, x1, y1, r, c, a=1.0):
    for y in range(max(0,y0), min(H,y1)):
        for x in range(max(0,x0), min(W,x1)):
            dx = max(x0+r-x, 0, x-(x1-r-1)); dy = max(y0+r-y, 0, y-(y1-r-1))
            if dx*dx + dy*dy <= r*r:
                put(x, y, c, a)

def ellipse(cx, cy, rx, ry, c, a=1.0):
    for y in range(max(0,int(cy-ry)), min(H,int(cy+ry)+1)):
        for x in range(max(0,int(cx-rx)), min(W,int(cx+rx)+1)):
            if ((x-cx)/rx)**2 + ((y-cy)/ry)**2 <= 1.0:
                put(x, y, c, a)

def ring(cx, cy, rx, ry, w, c, a=1.0):
    for y in range(max(0,int(cy-ry-w)), min(H,int(cy+ry+w)+1)):
        for x in range(max(0,int(cx-rx-w)), min(W,int(cx+rx+w)+1)):
            d = math.sqrt(((x-cx)/rx)**2 + ((y-cy)/ry)**2)
            if abs(d-1.0) * min(rx,ry) <= w:
                put(x, y, c, a)

def tri(p1, p2, p3, c, a=1.0):
    xs=[p1[0],p2[0],p3[0]]; ys=[p1[1],p2[1],p3[1]]
    def edge(ax,ay,bx,by,x,y): return (x-ax)*(by-ay)-(y-ay)*(bx-ax)
    d = edge(*p1,*p2,*p3)
    for y in range(max(0,min(ys)), min(H,max(ys)+1)):
        for x in range(max(0,min(xs)), min(W,max(xs)+1)):
            w1=edge(*p2,*p3,x,y)/d; w2=edge(*p3,*p1,x,y)/d; w3=edge(*p1,*p2,x,y)/d
            if w1>=-0.001 and w2>=-0.001 and w3>=-0.001:
                put(x,y,c,a)

def line(x0,y0,x1,y1,w,c,a=1.0):
    n=int(max(abs(x1-x0),abs(y1-y0),1))
    for i in range(n+1):
        ellipse(x0+(x1-x0)*i/n, y0+(y1-y0)*i/n, w, w, c, a)

FONT = {
 'O':["01110","10001","10001","10001","10001","10001","01110"],
 'P':["11110","10001","10001","11110","10000","10000","10000"],
 'E':["11111","10000","10000","11110","10000","10000","11111"],
 'N':["10001","11001","10101","10011","10001","10001","10001"],
 'M':["10001","11011","10101","10101","10001","10001","10001"],
 'I':["01110","00100","00100","00100","00100","00100","01110"],
 'S':["01111","10000","10000","01110","00001","00001","11110"],
 '3':["11110","00001","00001","01110","00001","00001","11110"],
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 '$':["00100","01111","10100","01110","00101","11110","00100"],
 '1':["00100","01100","00100","00100","00100","00100","01110"],
 '2':["01110","10001","00001","00110","01000","10000","11111"],
 '.':["00000","00000","00000","00000","00000","01100","01100"],
 '0':["01110","10001","10011","10101","11001","10001","01110"],
 ' ':["00000"]*7,
}
def text(s,x,y,scale,c):
    for ch in s:
        g=FONT.get(ch,FONT[' '])
        for ry,row in enumerate(g):
            for rx,v in enumerate(row):
                if v=='1': rect(x+rx*scale,y+ry*scale,x+(rx+1)*scale,y+(ry+1)*scale,c)
        x+=6*scale

# ---- store interior, 3 a.m. ----
rect(0,0,W,H,(24,58,66))                       # wall
for y in range(0,720):                          # warm-to-cool wall gradient
    t=y/720
    rect(0,y,W,y+1,(int(30+34*t),int(72+30*t),int(78+18*t)))
rect(0,720,W,H,(52,44,58))                      # floor
for i in range(-4,14):
    line(i*110,1024,i*110+260,724,3,(70,60,76))
# window with night sky (left)
rrect(46,70,330,470,18,(16,26,58))
rrect(46,70,330,470,18,(0,0,0),0.0)
rrect(46,70,330,86,8,(120,170,175)); rrect(46,454,330,470,8,(120,170,175)); rect(46,70,62,470,(120,170,175)); rect(314,70,330,470,(120,170,175))
line(188,72,188,468,4,(120,170,175)); line(48,270,328,270,4,(120,170,175))
ellipse(262,138,34,34,(246,232,178)); ellipse(248,126,30,30,(16,26,58))  # crescent
for sx,sy in [(90,120),(130,190),(96,330),(286,300),(240,400),(120,420),(300,210)]:
    ellipse(sx,sy,4,4,(235,240,255))
rrect(88,486,292,552,14,(20,20,34))
text("OPEN",116,500,6,(255,92,150))
# shelves of snacks (right)
rrect(700,96,982,560,14,(34,84,88))
snack=[(238,92,92),(246,176,66),(96,190,150),(120,150,240),(240,120,190),(250,220,110)]
for row in range(4):
    y=128+row*108
    rect(716,y+74,966,y+86,(210,190,150))
    for col in range(5):
        x=724+col*50; c=snack[(row*2+col)%len(snack)]
        rrect(x,y,x+40,y+74,6,c)
        rect(x+6,y+12,x+34,y+30,(255,244,220))
        ellipse(x+20,y+52,10,10,(255,255,255),0.85)
# wall clock showing 3
ellipse(520,150,74,74,(248,244,230)); ring(520,150,74,74,7,(40,48,58))
for ang in range(0,360,30):
    r=math.radians(ang)
    ellipse(520+60*math.sin(r),150-60*math.cos(r),5,5,(40,48,58))
line(520,150,520,104,7,(40,48,58)); line(520,150,566,150,7,(214,64,64))
ellipse(520,150,10,10,(40,48,58))
# hanging lamp glow
line(430,0,430,64,5,(30,34,40))
tri((372,112),(488,112),(430,52),(244,178,84))
ellipse(430,150,240,150,(255,214,140),0.16)
ellipse(430,150,150,96,(255,224,160),0.16)

# ---- the cat: tired professional, centre stage ----
ORANGE=(240,150,62); DARK=(196,104,38); CREAM=(255,232,196); PINK=(244,140,150)
# tail curling up beside the till
for i in range(46):
    t=i/45; ang=math.radians(-40+190*t)
    cx=700+120*math.cos(ang); cy=640+105*math.sin(ang)
    ellipse(cx,cy,30,30,ORANGE if (i//5)%2==0 else DARK)
# body + uniform vest
ellipse(470,660,196,190,ORANGE)
ellipse(470,700,196,150,(28,128,132))          # teal vest
tri((470,560),(372,820),(568,820),CREAM)        # shirt V
rect(462,640,478,820,(28,128,132))
for by in (680,730,780): ellipse(470,by,9,9,(250,214,110))
# ears
tri((318,372),(352,196),(452,300),ORANGE); tri((622,372),(588,196),(488,300),ORANGE)
tri((342,338),(360,238),(424,300),PINK);  tri((598,338),(580,238),(516,300),PINK)
# head
ellipse(470,420,188,168,ORANGE)
ellipse(470,478,118,84,CREAM)                  # muzzle
for sx in (-70,-24,24,70):                      # forehead stripes
    line(470+sx,272,470+sx*0.8,322,9,DARK)
for sx,sy in [(-168,420),(-160,478),(168,420),(160,478)]:
    line(470+sx,sy,470+sx*0.78,sy+8,8,DARK)
# sleepy half-lidded eyes: heavy lids, unimpressed stare
for ex in (398,542):
    ellipse(ex,414,42,40,(255,252,244))
    ellipse(ex,424,20,24,(52,84,60))
    ellipse(ex,426,10,16,(18,18,22))
    ellipse(ex-7,412,6,6,(255,255,255))
    rect(ex-46,368,ex+46,404,ORANGE)            # drooping lid
    line(ex-46,404,ex+46,404,6,DARK)
    line(ex-40,362,ex+40,356,7,DARK)            # flat brow
# nose + flat mouth
tri((452,472),(488,472),(470,494),PINK)
line(470,494,470,508,5,DARK)
line(470,508,446,514,4,DARK); line(470,508,494,514,4,DARK)
ellipse(356,486,34,20,PINK,0.45); ellipse(584,486,34,20,PINK,0.45)  # cheeks
for s in (-1,1):                                # whiskers
    for dy in (-16,0,16):
        line(470+s*86,486+dy,470+s*196,478+dy*2,3,(255,248,235),0.9)
# name tag
rrect(330,632,428,686,10,(250,244,220))
text("MISO",346,646,4,(36,70,80))

# ---- counter, conveyor, scanner, till ----
rect(0,800,W,1024,(96,64,52))
rect(0,800,W,842,(150,104,72))
for x in range(40,1000,120): rect(x,862,x+84,982,(116,78,60))
rrect(36,742,430,812,12,(58,62,74))             # conveyor belt
for x in range(60,420,44): rect(x,750,x+8,804,(84,90,104))
# fish tin on the belt, barcode facing the cat
rrect(150,668,268,752,12,(96,178,210))
ellipse(209,700,44,22,(220,240,250)); tri((246,700),(272,682),(272,718),(220,240,250))
ellipse(188,694,6,6,(30,40,50))
rect(164,724,254,744,(255,255,255))
for i,bx in enumerate(range(170,250,7)):
    rect(bx,727,bx+(3 if i%2 else 2),741,(20,20,20))
# scanner glass under the paw, red laser
rrect(560,748,760,816,12,(40,44,56))
rrect(578,760,742,804,8,(120,220,230))
for lx in range(596,740,24): line(lx,764,lx-14,800,4,(255,60,70))
# till with glowing total
rrect(786,560,972,800,16,(44,52,66))
rrect(808,584,950,676,10,(150,240,190))
text("$12.30",812,620,4,(24,80,52))
for r in range(3):
    for cix in range(4):
        rrect(812+cix*36,692+r*32,840+cix*36,716+r*32,5,(210,218,228))
rect(786,772,972,800,(30,36,48))
# one paw planted on the scanner, the other by a coffee
line(560,700,648,756,34,ORANGE)
ellipse(656,762,52,34,ORANGE)
for tx in (-30,-10,10,30): line(656+tx,742,656+tx,768,4,DARK)
line(372,706,318,762,32,ORANGE)
ellipse(312,770,48,32,ORANGE)
# coffee cup with steam
rrect(216,716,292,800,10,(250,246,238))
rect(216,744,292,772,(214,92,84))
ring(302,758,20,24,7,(250,246,238))
for sx in (238,264):
    for i in range(26):
        ellipse(sx+10*math.sin(i/4.5),706-i*3,5,5,(255,255,255),0.5)
ellipse(512,300,430,300,(255,220,150),0.07)    # warm wash over the cat

raw = b"".join(b"\x00" + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as f:
    f.write(png)
print(len(png))
