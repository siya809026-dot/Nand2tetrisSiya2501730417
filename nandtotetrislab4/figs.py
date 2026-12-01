import sys; sys.path.insert(0,'.')
from hackmodel import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
rd=lambda f: open(f+'.hack').read().split()
def wave(rows,n,fname,title,labels,figw=11):
    """rows: list of (name,kind,values) kind 'bit' or 'bus'; one value per cycle"""
    fig,ax=plt.subplots(figsize=(figw,0.55*len(rows)+1.5))
    ax.set_xlim(0,n); ax.set_ylim(0,len(rows)+1.1); ax.axis('off')
    # instruction label row on top
    for i in range(n):
        ax.text(i+.5,len(rows)+.75,labels[i],ha='center',va='center',fontsize=8.5,fontweight='bold')
        ax.axvline(i,color='#c9d1d9',lw=.8,ls='--',ymax=(len(rows)+.4)/(len(rows)+1.1))
    ax.axvline(n,color='#c9d1d9',lw=.8,ls='--',ymax=(len(rows)+.4)/(len(rows)+1.1))
    for k,(name,kind,vals) in enumerate(rows):
        y=len(rows)-k-.5
        ax.text(-.08,y,name,ha='right',va='center',fontsize=9)
        if kind=='clk':
            xs=[];ys=[]
            for i in range(n):
                xs+= [i,i,i+.5,i+.5]; ys+=[y-.3,y+.3,y+.3,y-.3]
            xs.append(n);ys.append(y-.3)
            ax.plot(xs,ys,color='#1f6feb',lw=1.4)
        elif kind=='bit':
            xs=[];ys=[]
            for i,v in enumerate(vals):
                lvl=y+.3 if v else y-.3
                xs+=[i,i+1];ys+=[lvl,lvl]
            ax.step([x for x in xs],ys,where='post',color='#1a7f37',lw=1.6)
            # vertical edges
            for i in range(1,n):
                if vals[i]!=vals[i-1]: ax.plot([i,i],[y-.3,y+.3],color='#1a7f37',lw=1.6)
            for i,v in enumerate(vals): ax.text(i+.5,y+(.0 if True else 0),'',fontsize=7)
        else:
            for i,v in enumerate(vals):
                ax.add_patch(FancyBboxPatch((i+.04,y-.28),.92,.56,boxstyle='round,pad=0,rounding_size=.08',fc='#eef2f7',ec='#57606a',lw=.9))
                ax.text(i+.5,y,v,ha='center',va='center',fontsize=8)
    ax.set_title(title,fontsize=10.5,pad=4)
    for i in range(n): ax.text(i+.5,-.05,f'cycle {i}',ha='center',va='top',fontsize=8,color='#57606a')
    fig.savefig(fname,dpi=170,bbox_inches='tight',facecolor='white'); plt.close(fig)

# ---- Fig A : trace.asm six cycles
_,code=assemble(open('trace.asm').read())
c=Cpu(rd('trace')); T=[c.step() for _ in range(6)]
asm=[x for x in code[:6]]
lab=[f'{i}: {a}' for i,a in enumerate(asm)]
f=lambda v:str(s16(v))
rows=[('clock','clk',None),
 ('PC (start of cycle)','bus',[str(r['pc']) for r in T]),
 ('instruction','bus',[r['ins'][:4]+' '+r['ins'][4:8]+' '+r['ins'][8:12]+' '+r['ins'][12:] for r in T]),
 ('A after cycle','bus',[str(r['A2']) for r in T]),
 ('D after cycle','bus',[str(r['D2']) for r in T]),
 ('ALU out','bus',[f(r['alu'])+('' if r['isC'] else ' *') for r in T]),
 ('zr','bit',[r['zr'] for r in T]),
 ('ng','bit',[r['ng'] for r in T]),
 ('writeM','bit',[r['writeM'] for r in T]),
 ('PC after cycle','bus',[str(r['pc2']) for r in T])]
wave(rows,6,'fig_trace.png','Model-generated waveform of trace.asm (* = ALU output ignored by an A-instruction)',lab)

# ---- Fig B : flags.asm correct vs ng stuck at 0, cycles 4..9 (from R0 load to the JGE)
b,codeF=assemble(open('flags.asm').read())
def part(fault):
    c=Cpu(b,fault=fault); tr=[c.step() for _ in range(11)]
    return tr
good=part(None); bad=part('ng_stuck0')
sel=range(3,11)
def lbl(tr):
    out=[]
    for r in tr:
        p=r['pc']
        out.append(f"{p}: {codeF[p]}")
    return out
for name,tr,fn,tt in (('good',good,'fig_flags_ok.png','flags.asm with correct flag logic (R0 = -7)'),('bad',bad,'fig_flags_bug.png','flags.asm with ng stuck at 0 (faulty ALU flag logic)')):
    sub=[tr[i] for i in sel]; l=lbl(tr); lab=[l[i] for i in sel]
    rows=[('clock','clk',None),
      ('PC (start)','bus',[str(r['pc']) for r in sub]),
      ('D (before)','bus',[f(r['D']) for r in sub]),
      ('ALU out','bus',[f(r['alu']) for r in sub]),
      ('zr','bit',[r['zr'] for r in sub]),
      ('ng','bit',[r['ng'] for r in sub]),
      ('jump','bit',[r['jump'] for r in sub]),
      ('PC (next)','bus',[str(r['pc2']) for r in sub])]
    wave(rows,len(sub),fn,tt,lab,figw=13)

# ---- Fig C : toolchain flow diagram
fig,ax=plt.subplots(figsize=(11,5.6)); ax.axis('off'); ax.set_xlim(0,11); ax.set_ylim(0,5.6)
def box(x,y,w,h,t,fc,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.08',fc=fc,ec='#444',lw=1))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=8.5,fontweight='bold' if bold else 'normal')
def arrow(x1,y1,x2,y2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=11,color='#333',lw=1.1))
ax.text(.05,5.3,'A. Real toolchain (C on a modern OS)',fontsize=10.5,fontweight='bold')
Y=4.0; W=1.45; H=.8; xs=[.05,1.8,3.55,5.3,7.05,8.8]
labels=['prog.c\nsource','Compiler\n(C → assembly)','prog.s\nassembly','Assembler\n(→ object)','prog.o\nobject file','Linker\n(+ libc, other .o)']
cols=['#fff4d6','#dbeafe','#fff4d6','#dbeafe','#fff4d6','#dbeafe']
for x,t,cl in zip(xs,labels,cols): box(x,Y,W,H,t,cl)
for i in range(5): arrow(xs[i]+W,Y+H/2,xs[i+1],Y+H/2)
box(8.8,2.75,W+.6,.8,'a.out / .exe\nexecutable','#fff4d6'); arrow(8.8+W/2,Y,8.8+W/2,3.55)
box(5.7,2.75,2.3,.8,'Loader (OS)\nmaps into memory,\nrelocates, sets up stack','#dcfce7'); arrow(8.8,3.15,8.0,3.15)
box(3.3,2.75,1.9,.8,'RAM: code, data,\nheap, stack','#fff4d6'); arrow(5.7,3.15,5.2,3.15)
box(.9,2.75,1.8,.8,'CPU runs the\nmachine code','#ede9fe'); arrow(3.3,3.15,2.7,3.15)
ax.plot([0,11],[2.35,2.35],color='#bbb',lw=1,ls='--')
ax.text(.05,2.05,'B. Hack toolchain (this course)',fontsize=10.5,fontweight='bold')
Y2=.8; xs2=[.05,2.0,3.95,5.9,7.85]
l2=['prog.asm\nHack assembly','Assembler\n(assembler.py:\nsymbols + encode)','prog.hack\n16-bit binary','"Loader":\nROM32K load /\nload program','CPU + RAM\n(Computer chip)']
c2=['#fff4d6','#dbeafe','#fff4d6','#dcfce7','#ede9fe']
for x,t,cl in zip(xs2,l2,c2): box(x,Y2,1.75,1.0,t,cl)
for i in range(4): arrow(xs2[i]+1.75,Y2+.5,xs2[i+1],Y2+.5)
ax.text(9.8,1.3,'No separate\nlinker: one\nfile, labels are\nresolved by the\nassembler',fontsize=8,va='center',ha='left',color='#444')
fig.savefig('fig_toolchain.png',dpi=170,bbox_inches='tight',facecolor='white'); plt.close(fig)
print('ok')
