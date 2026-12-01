"""assembler.py - Hack assembler (Hack ASM -> 16-bit binary).
Usage:  python assembler.py program.asm      ->  writes program.hack
Prints line-numbered errors (e.g. "line 5: unknown comp 'D+X'")."""
import re, sys
COMP = {'0':'0101010','1':'0111111','-1':'0111010','D':'0001100','A':'0110000','!D':'0001101','!A':'0110001',
 '-D':'0001111','-A':'0110011','D+1':'0011111','A+1':'0110111','D-1':'0001110','A-1':'0110010','D+A':'0000010',
 'D-A':'0010011','A-D':'0000111','D&A':'0000000','D|A':'0010101','M':'1110000','!M':'1110001','-M':'1110011',
 'M+1':'1110111','M-1':'1110010','D+M':'1000010','D-M':'1010011','M-D':'1000111','D&M':'1000000','D|M':'1010101'}
DEST = {'':'000','M':'001','D':'010','MD':'011','A':'100','AM':'101','AD':'110','AMD':'111'}
JUMP = {'':'000','JGT':'001','JEQ':'010','JGE':'011','JLT':'100','JNE':'101','JLE':'110','JMP':'111'}

def assemble(text):
    sym = {'SP':0,'LCL':1,'ARG':2,'THIS':3,'THAT':4,'SCREEN':16384,'KBD':24576}
    sym.update({'R%d' % i: i for i in range(16)})
    errors, code = [], []
    for no, raw in enumerate(text.splitlines(), 1):
        line = re.sub(r'\s+', '', re.sub(r'//.*', '', raw))
        if not line: continue
        if line.startswith('('):
            if not line.endswith(')') or len(line) < 3: errors.append("line %d: bad label '%s'" % (no, raw.strip())); continue
            sym[line[1:-1]] = len(code)
        else:
            code.append((no, line))
    out, nxt = [], 16
    for no, l in code:
        if l.startswith('@'):
            v = l[1:]
            if not v: errors.append("line %d: empty A-instruction" % no); continue
            if v.isdigit():
                n = int(v)
                if n > 32767: errors.append("line %d: value %d does not fit in 15 bits" % (no, n)); continue
            else:
                if v not in sym: sym[v] = nxt; nxt += 1
                n = sym[v]
            out.append(format(n, '016b'))
        else:
            d, c, j = '', l, ''
            if '=' in c: d, c = c.split('=', 1)
            if ';' in c: c, j = c.split(';', 1)
            if c not in COMP: errors.append("line %d: unknown comp '%s'" % (no, c)); continue
            if d not in DEST: errors.append("line %d: unknown dest '%s'" % (no, d)); continue
            if j not in JUMP: errors.append("line %d: unknown jump '%s'" % (no, j)); continue
            out.append('111' + COMP[c] + DEST[d] + JUMP[j])
    return out, errors

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit('usage: python assembler.py program.asm')
    out, errors = assemble(open(sys.argv[1]).read())
    if errors:
        print('\n'.join(errors)); sys.exit(1)
    dest = re.sub(r'\.asm$', '', sys.argv[1]) + '.hack'
    open(dest, 'w').write('\n'.join(out) + '\n')
    print('wrote %s (%d instructions)' % (dest, len(out)))
