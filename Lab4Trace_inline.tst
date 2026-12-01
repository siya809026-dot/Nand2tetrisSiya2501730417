// Lab4Trace_inline.tst - Lab 4 Tasks 1 and 2: trace.hack, 7 clock cycles
// Program is written straight into ROM32K (no .hack file needed).
load Computer.hdl,
output-list time%S1.4.1 reset%B2.1.2 ARegister[0]%D1.7.1 DRegister[0]%D1.7.1 PC[]%D0.4.0 RAM16K[0]%D1.7.1;

set ROM32K[0] %B0000000000000010,
set ROM32K[1] %B1110110000010000,
set ROM32K[2] %B0000000000000011,
set ROM32K[3] %B1110000010010000,
set ROM32K[4] %B0000000000000000,
set ROM32K[5] %B1110001100001000,
set ROM32K[6] %B0000000000000110,
set ROM32K[7] %B1110101010000111,
output;

repeat 7 {
  tick, tock, output;
}
