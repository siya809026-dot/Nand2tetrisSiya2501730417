// flags.asm - Lab 4, Task 3: R1 = |R0| using the conditional jump D;JGE
// R0 is set to -7 below, so the correct result is R1 = 7.
// To test other inputs change the first two lines (e.g. "@0 / D=A" or "@7 / D=A").
@7
D=-A
@R0
M=D       // R0 = -7
@R0
D=M       // D = R0 (the ALU sets zr / ng from this value)
@NONNEG
D;JGE     // jump if D >= 0  -> needs the zr and ng flags
D=-D      // only reached when D < 0
(NONNEG)
@R1
M=D       // R1 = |R0|
(END)
@END
0;JMP
