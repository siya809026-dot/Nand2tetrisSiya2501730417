"""Small assembler + cycle-accurate Hack CPU model (used to generate Lab 4 traces)."""
import re
COMP={'0':'0101010','1':'0111111','-1':'0111010','D':'0001100','A':'0110000','!D':'0001101','!A':'0110001',
'-D':'0001111','-A':'0110011','D+1':'0011111','A+1':'0110111','D-1':'0001110','A-1':'0110010','D+A':'0000010',
'D-A':'0010011','A-D':'0000111','D&A':'0000000','D|A':'0010101','M':'1110000','!M':'1110001','-M':'1110011',
'M+1':'1110111','M-1':'1110010','D+M':'1000010','D-M':'1010011','M-D':'1000111','D&M':'1000000','D|M':'1010101'}
DEST={'':'000','M':'001','D':'010','MD':'011','A':'100','AM':'101','AD':'110','AMD':'111'}
JUMP={'':'000','JGT':'001','JEQ':'010','JGE':'011','JLT':'100','JNE':'101','JLE':'110','JMP':'111'}
def assemble(src):
    sym={'SP':0,'LCL':1,'ARG':2,'THIS':3,'THAT':4,'SCREEN':16384,'KBD':24576}
    sym.update({f'R{i}':i for i in range(16)})
    lines=[]
    for l in src.splitlines():
        l=re.sub(r'//.*','',l).strip()
        if l: lines.append(l)
    n=0; code=[]
    for l in lines:
        if l.startswith('('): sym[l[1:-1]]=n
        else: code.append(l); n+=1
    nxt=16; out=[]
    for l in code:
        if l.startswith('@'):
            v=l[1:]
            if v.isdigit(): val=int(v)
            else:
                if v not in sym: sym[v]=nxt; nxt+=1
                val=sym[v]
            out.append(format(val,'016b'))
        else:
            d,c,j='',l,''
            if '=' in c: d,c=c.split('=')
            if ';' in c: c,j=c.split(';')
            out.append('111'+COMP[c]+DEST[d]+JUMP[j])
    return out,code
def alu(x,y,zx,nx,zy,ny,f,no):
    M=0xFFFF
    if zx:x=0
    if nx:x=~x&M
    if zy:y=0
    if ny:y=~y&M
    o=(x+y)&M if f else x&y
    if no:o=~o&M
    return o,int(o==0),int(o>>15)
def s16(v): return v-65536 if v>=32768 else v
class Cpu:
    def __init__(s,rom,fault=None,key=0):
        s.rom=rom;s.pc=0;s.A=0;s.D=0;s.ram={};s.fault=fault;s.key=key
    def M(s):
        a=s.A
        return s.key if a==24576 else s.ram.get(a,0)
    def step(s):
        ins=int(s.rom[s.pc],2); r={'pc':s.pc,'ins':s.rom[s.pc],'A':s.A,'D':s.D,'M':s.M()}
        isC=ins>>15
        y=s.M() if (ins>>12)&1 else s.A
        o,zr,ng=alu(s.D,y,*[(ins>>b)&1 for b in (11,10,9,8,7,6)])
        if s.fault=='ng_stuck0': ng=0
        if s.fault=='zr_inverted': zr=1-zr
        r.update(alu=o,zr=zr,ng=ng,isC=isC)
        writeM=isC&((ins>>3)&1); r['writeM']=writeM; r['addressM']=s.A
        pos=int(not(zr or ng))
        j=isC&(((ins>>2)&1&ng)|((ins>>1)&1&zr)|((ins&1)&pos)); r['jump']=j
        if writeM: s.ram[s.A]=o
        nA=ins if not isC else (o if (ins>>5)&1 else s.A)
        nD=o if isC&((ins>>4)&1) else s.D
        npc=s.A if j else s.pc+1
        s.A,s.D,s.pc=nA,nD,npc
        r.update(A2=s.A,D2=s.D,pc2=s.pc,ram=dict(s.ram))
        return r
