---
title: 'Computer Architecture'
date: 2025-06-05
permalink: /posts/Computer-Architecture/
categories: [Coursework]
tags:
  - Computer Architecture
  - RISC-V
  - Assembly
  - Digital Logic
  - Optimization
  - Embedded Systems
  - C
---

A course project series covering the RISC-V toolchain, processor design, program optimization, and an embedded game.

The main [CS110 repository](https://github.com/AristurtleHu/CS110) also collects the labs and written homework.

| Project | Description | Repository |
| --- | --- | --- |
| **RISC-V to Machine Code Converter** | Two-phase assembler for RV32I with partial RV32M support | [RISC-V_to_MC_converter](https://github.com/AristurtleHu/RISC-V_to_MC_converter) |
| **MD5 in RISC-V** | MD5 hash algorithm in RISC-V assembly | [MD5_in_RISC-V](https://github.com/AristurtleHu/MD5_in-RISC-V) |
| **Single-Cycle CPU** | Single-cycle RISC-V CPU built in Logisim-evolution | [Single-Cycle_CPU_of-RISC-V](https://github.com/AristurtleHu/Single-Cycle_CPU_of-RISC-V) |
| **5-Stage Pipelined CPU** | Five-stage pipelined toy CPU with hazard handling | [5-Stage-Pipelined-Toy-CPU](https://github.com/AristurtleHu/5-Stage-Pipelined-Toy-CPU) |
| **Encrypt and Hash Optimization** | Performance optimization of ChaCha encryption and Merkle-tree hashing | [Encrypt-and-Hash](https://github.com/AristurtleHu/Encrypt-and-Hash) |
| **Shooting Game** | STG in C and RISC-V assembly for the Longan Nano board | [Shooting-Game](https://github.com/AristurtleHu/Shooting-Game) |

## Project Details

- **RISC-V assembler:** parses assembly into a symbol table and intermediate representation, expands pseudo-instructions, handles the `.data` segment, and translates each instruction into hexadecimal machine code for RV32I plus partial RV32M.
- **MD5 in RISC-V:** implements message padding, 512-bit block processing, the four MD5 rounds, and the 128-bit digest in RISC-V assembly, checked against known hash values.
- **Single-cycle CPU:** Logisim-evolution circuit that executes a defined subset of RV32I instructions (register arithmetic, shifts, comparisons, bitwise operations, and immediates).
- **5-stage pipelined CPU:** implements instruction fetch, decode, execute, memory, and write-back stages, with hazard handling for structural, data, and control hazards.
- **Encrypt and Hash:** optimizes a provided ChaCha stream-cipher and Merkle-tree hashing program with cache blocking, SIMD, loop unrolling, and multithreading, measured by runtime on benchmark inputs.
- **Shooting Game:** scenario selection written in RISC-V assembly, player/enemy shooting, key debouncing, memory management without crashes, FPS above 30, support for at least 512 bullets, homing bullets, and multiple bullet trajectories and enemy shooting patterns.

The CS110 repository also holds the course labs and written homework, including a custom floating-point parser, a skip-list + hash-map leaderboard, a RISC-V simulator with a unified cache simulator, and TLB/paging/cache problem sets.

<div align="center">
    <figure>
        <img src="/images/computer-architecture/fsm_circuit.png" alt="Logisim finite state machine circuit">
            <figcaption><em>Fig: Finite-state machine built in Logisim-evolution for the course logic design homework</em></figcaption>
    </figure>
</div>
