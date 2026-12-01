// branching.asm - Lab 3, Task 1(b): conditional jumps
// Sign of R0:  R1 = 1 if R0 > 0,  R1 = 0 if R0 = 0,  R1 = -1 if R0 < 0
// R0 is set to -7 below, so the result is R1 = -1.
// (Change the first line to @7 / @0 and use D=A instead of D=-A to try the other cases.)

    @7
    D=-A
    @R0
    M=D             // R0 = -7

    @R0
    D=M
    @POSITIVE
    D;JGT           // R0 > 0 ?
    @ZERO
    D;JEQ           // R0 = 0 ?

    @R1             // otherwise R0 < 0
    M=-1
    @END
    0;JMP

(POSITIVE)
    @R1
    M=1
    @END
    0;JMP

(ZERO)
    @R1
    M=0

(END)
    @END
    0;JMP
