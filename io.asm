// io.asm - Lab 4, Task 4: memory mapped I/O
// If any key is pressed (RAM[KBD] != 0) the first screen word is set to -1
// (16 black pixels); if no key is pressed it is cleared to 0 (white).
(LOOP)
@KBD      // 24576, keyboard register
D=M
@PRESSED
D;JNE     // key code != 0 ?
@SCREEN   // 16384, first word of the screen
M=0       // white
@LOOP
0;JMP
(PRESSED)
@SCREEN
M=-1      // 1111111111111111 = 16 black pixels
@LOOP
0;JMP
