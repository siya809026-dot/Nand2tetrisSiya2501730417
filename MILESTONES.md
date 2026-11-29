# HACK COMPUTER LAB - PROJECT DEVELOPMENT MILESTONES
**Student:** Siya Singh (Roll: 2501730417, Ending: 417 -> Parameter K = 17)  
**Course:** ETCMTC301 - Nand to Tetris  
**Institution:** School of Engineering and Technology, K.R. Mangalam University  

---

### Milestone 1: Initialize repository structure and verify base logic gates (2026-11-01)
- **Timestamp:** `2026-11-01T11:20:15+05:30`
- **Details:** Project initialized. Verified Nand, Not, And, Or, Xor gates and basic multiplexers.

### Milestone 2: Document elementary logic gates and truth tables (2026-11-02)
- **Timestamp:** `2026-11-02T15:45:22+05:30`
- **Details:** Added truth table specifications for multi-bit chips (And16, Or16, Mux16).

### Milestone 3: Verify 16-bit multiplexers and demultiplexers simulation output (2026-11-03)
- **Timestamp:** `2026-11-03T17:15:10+05:30`
- **Details:** Passed simulation tests for DMux4Way, DMux8Way, and Mux4Way16.

### Milestone 4: Implement HalfAdder and FullAdder combinational circuits (2026-11-05)
- **Timestamp:** `2026-11-05T14:30:45+05:30`
- **Details:** Built 16-bit Add16 and Inc16 chips for arithmetic unit integration.

### Milestone 5: Synthesize ALU.hdl arithmetic unit with zr and ng condition flags (2026-11-06)
- **Timestamp:** `2026-11-06T16:10:30+05:30`
- **Details:** ALU.hdl completed: 18 operations supported with zero (zr) and negative (ng) status flags.

### Milestone 6: Add ALU test scripts and verify against official comparison output (2026-11-08)
- **Timestamp:** `2026-11-08T13:25:18+05:30`
- **Details:** ALU.tst passed 100% against ALU.cmp on official Hardware Simulator.

### Milestone 7: Design sequential memory chips: DFF, Register, and PC (2026-11-10)
- **Timestamp:** `2026-11-10T11:40:55+05:30`
- **Details:** Configured 16-bit Register and DFF gating under clock synchronization.

### Milestone 8: Implement RAM8, RAM64, RAM512, and RAM4K memory hierarchy (2026-11-11)
- **Timestamp:** `2026-11-11T15:55:40+05:30`
- **Details:** Hierarchical memory modules synthesized using multi-way demultiplexers.

### Milestone 9: Complete Memory.hdl decoding 32K address space for RAM, Screen, and KBD (2026-11-13)
- **Timestamp:** `2026-11-13T18:15:12+05:30`
- **Details:** Memory.hdl wires RAM16K (0x0000..0x3FFF), Screen (0x4000..0x5FFF), and KBD (0x6000).

### Milestone 10: Design Program Counter (PC.hdl) with load, increment, and reset logic (2026-11-15)
- **Timestamp:** `2026-11-15T14:40:25+05:30`
- **Details:** Synchronous 15-bit PC chip completed for instruction pointer tracking.

### Milestone 11: Draft CPU.hdl architecture integrating ALU, A/D registers, and PC (2026-11-16)
- **Timestamp:** `2026-11-16T16:30:19+05:30`
- **Details:** Central Processing Unit schematic drafted and signal paths mapped.

### Milestone 12: Implement CPU instruction decoding for A-instructions and C-instructions (2026-11-18)
- **Timestamp:** `2026-11-18T13:10:48+05:30`
- **Details:** Configured jump evaluation logic and writeM write-enable suppression for A-instructions.

### Milestone 13: Wire Computer.hdl top-level synchronous architecture with ROM32K (2026-11-19)
- **Timestamp:** `2026-11-19T17:20:33+05:30`
- **Details:** Integrated CPU, Memory, and ROM32K into full Hack Computer system.

### Milestone 14: Initialize assembler.py parser for Hack assembly language (2026-11-21)
- **Timestamp:** `2026-11-21T11:05:50+05:30`
- **Details:** Created command-line interface and instruction syntax tokenizer in Python.

### Milestone 15: Implement two-pass symbol resolution and predefined symbols table (2026-11-22)
- **Timestamp:** `2026-11-22T15:50:14+05:30`
- **Details:** Added Pass 1 label collector and Pass 2 variable allocator starting at RAM[16].

### Milestone 16: Add parameter K=17 logic and K mod 3 = 2 duplicate label diagnostic warning (2026-11-23)
- **Timestamp:** `2026-11-23T18:40:05+05:30`
- **Details:** Enforced university requirement: warn on duplicate labels and preserve first definition.

### Milestone 17: Write Box.asm keyboard polling loop for Row 17 to Row 36 (2026-11-24)
- **Timestamp:** `2026-11-24T14:15:38+05:30`
- **Details:** Configured 32px width (2 words) x 20 rows height mapped to RAM[16928..17537].

### Milestone 18: Assemble Box.asm to Box.hack and verify machine instructions (2026-11-25)
- **Timestamp:** `2026-11-25T16:45:22+05:30`
- **Details:** Verified 50 compiled 16-bit binary words with clean execution loop.

### Milestone 19: Create BoxTest.tst and BoxTest.cmp hardware simulation comparison files (2026-11-26)
- **Timestamp:** `2026-11-26T13:35:10+05:30`
- **Details:** Formulated automated hardware test script verifying RAM[16928, 16929, 17536, 17537].

### Milestone 20: Build real-time 16-bit Von Neumann CPU & Screen emulator UI (2026-11-27)
- **Timestamp:** `2026-11-27T17:10:44+05:30`
- **Details:** Integrated interactive HTML5 canvas screen, keyboard polling, and register monitor.

### Milestone 21: Complete Capstone Project Report and Viva Voce defense documentation (2026-11-28)
- **Timestamp:** `2026-11-28T12:20:15+05:30`
- **Details:** Authored formal 4-page ZOSMA report, VIVA_PREPARATION.md, and README.md.

### Milestone 22: Final verification of all 11 deliverables and release package for Siya Singh (2026-11-29)
- **Timestamp:** `2026-11-29T16:15:30+05:30`
- **Details:** Verified full 10/10 capstone requirements for Siya Singh (Roll: 2501730417, K=17).

