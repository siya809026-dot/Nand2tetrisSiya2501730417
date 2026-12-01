// trace.asm - Lab 4, Tasks 1 and 2: R0 = 2 + 3
// Six instructions = six clock cycles (cycle 0 .. 5), then an infinite loop.
@2
D=A
@3
D=D+A
@0
M=D
(END)
@END
0;JMP
