// arithmetic.asm - Lab 3, Task 1(a): arithmetic and logic operations
// Inputs are set inside the program: R0 = 12, R1 = 5
// Results:  R2 = R0 + R1   (17)
//           R3 = R0 - R1   (7)
//           R4 = -R0       (-12)
//           R5 = R0 & R1   (4)
//           R6 = R0 | R1   (13)

    @12
    D=A
    @R0
    M=D             // R0 = 12
    @5
    D=A
    @R1
    M=D             // R1 = 5

    @R0
    D=M
    @R1
    D=D+M           // D = R0 + R1
    @R2
    M=D             // R2 = 17

    @R0
    D=M
    @R1
    D=D-M           // D = R0 - R1
    @R3
    M=D             // R3 = 7

    @R0
    D=-M            // D = -R0
    @R4
    M=D             // R4 = -12

    @R0
    D=M
    @R1
    D=D&M           // D = R0 AND R1
    @R5
    M=D             // R5 = 4

    @R0
    D=M
    @R1
    D=D|M           // D = R0 OR R1
    @R6
    M=D             // R6 = 13

(END)
    @END
    0;JMP           // stop here
