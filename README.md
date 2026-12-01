# Lab 4 – Waveform Analysis and Instruction Cycle

| File / folder | Purpose |
|---|---|
| Lab4_Report.docx | Report |
| trace.asm / trace.hack | Tasks 1 and 2: R0 = 2 + 3, six clock cycles |
| flags.asm / flags.hack | Task 3: R1 = abs(R0) with D;JGE (uses zr and ng) |
| io.asm / io.hack | Task 4: keyboard (RAM[24576]) to screen (RAM[16384]) |
| normal/ | Correct CPU, Memory, Computer and the two test scripts (program written into ROM32K) |
| bug/CPU.hdl | Task 3: CPU with the ALU ng flag forced to 0 (used for the supplied CPU test, Fig. 5b) |
| bug_single/Computer.hdl | Task 3: Computer with the CPU logic inside and the same ng bug (Fig. 5) |
| assembler.py | Hack assembler (python assembler.py file.asm) |
| hackmodel.py, figs.py | Python model of the Hack CPU and the script that drew the model waveforms (Fig. 2, 4, 6, 9) |

Screenshots in the report (Fig. 1, 3, 5, 5b, 7, 8) are from the Hardware Simulator and the CPU Emulator.
Fig. 2, 4, 6 and 9 are drawn from the Python model and the captions say so.
