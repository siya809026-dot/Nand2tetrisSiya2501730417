// loop.asm - Lab 3, Task 1(c): a simple loop
// Sum of 1 + 2 + ... + n  for n = 10
//   R0 = n (10), R1 = i (counter), R2 = sum
// Result: R2 = 55

    @10
    D=A
    @R0
    M=D             // n = 10
    @R1
    M=1             // i = 1
    @R2
    M=0             // sum = 0

(LOOP)
    @R1
    D=M
    @R0
    D=D-M           // D = i - n
    @STOP
    D;JGT           // if i > n, leave the loop

    @R1
    D=M
    @R2
    M=D+M           // sum = sum + i
    @R1
    M=M+1           // i = i + 1
    @LOOP
    0;JMP

(STOP)
    @STOP
    0;JMP
