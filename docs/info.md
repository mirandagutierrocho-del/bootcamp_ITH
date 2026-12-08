<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

This is a 4-bit Arithmetic Logic Unit (ALU) that performs addition, subtraction, multiplication, 2-bit division, and logic operations (AND, OR, NAND, NOR).

## How to test

Set the 4-bit inputs A and B on `ui_in`, choose the operation using `uio_in[2:0]`, and check the result on `uo_out` and the status flags on `uio_out[5:3]`.

## External hardware

None.
