# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start ALU test")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    dut._log.info("Testing ALU operations")

    # Operandos: B = 5 (bits 7:4 = 0101), A = 3 (bits 3:0 = 0011) -> ui_in = 0x53
    dut.ui_in.value = 0x53

    # 1. SUMA (M=0, S=00 -> uio_in = 0b000): 3 + 5 = 8
    dut.uio_in.value = 0b000
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 8

    # 2. RESTA (M=0, S=01 -> uio_in = 0b001): 3 - 5 = 14 (0xE en 4 bits) + BOUT=1
    dut.uio_in.value = 0b001
    await ClockCycles(dut.clk, 1)
    assert (int(dut.uo_out.value) & 0x0F) == 14
    assert ((int(dut.uio_out.value) >> 4) & 1) == 1  # BOUT en uio[4]

    # 3. MULTIPLICACION (M=0, S=10 -> uio_in = 0b010): 3 * 5 = 15
    dut.uio_in.value = 0b010
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 15

    # 4. DIVISION 2-bit (M=0, S=11 -> uio_in = 0b011): A[1:0]=3 / B[1:0]=1 -> cociente q=3
    dut.uio_in.value = 0b011
    await ClockCycles(dut.clk, 1)
    assert (int(dut.uo_out.value) & 0x03) == 3

    # 5. AND (M=1, S=00 -> uio_in = 0b100): 0011 & 0101 = 0001 (1)
    dut.uio_in.value = 0b100
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 1

    # 6. OR (M=1, S=01 -> uio_in = 0b101): 0011 | 0101 = 0111 (7)
    dut.uio_in.value = 0b101
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 7

    # 7. NAND (M=1, S=10 -> uio_in = 0b110): ~(0011 & 0101) = 1110 (14)
    dut.uio_in.value = 0b110
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 14

    # 8. NOR (M=1, S=11 -> uio_in = 0b111): ~(0011 | 0101) = 1000 (8)
    dut.uio_in.value = 0b111
    await ClockCycles(dut.clk, 1)
    assert dut.uo_out.value == 8
