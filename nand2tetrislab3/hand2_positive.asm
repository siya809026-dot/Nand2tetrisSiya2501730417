// hand2_positive.asm - Task 2, program 2: if R0 > 0 then R1 = 1 else R1 = 0
@R0
D=M
@POS
D;JGT
@R1
M=0
@END
0;JMP
(POS)
@R1
M=1
(END)
@END
0;JMP
