# STM32F407 Discovery

Use a fresh simulated board for each prompt. All three samples are built in.

## Find a fault

> Run the `hard-fault` sample on `stm32f407g-disc1`. Set a breakpoint at `HardFault_Handler` before running. Show the faulting address and the registers that identify it.

At handler entry, `SCB.CFSR = 0x8200` indicates a precise bus fault with a valid address. `SCB.BFAR = 0x5FFF0000`. Continuing triggers a second fault in the handler.

## Test a button

> Start `button` on `stm32f407g-disc1`. Run for 4 ms, press USER for 4 ms, then release it and run for 4 ms. Check LD4 and the UART output.

LD4 turns on, then off. The console prints `pressed` and `released`.

## Measure a signal

> Run `blinky` on `stm32f407g-disc1` for 12 ms. Use the PD12 pin history to measure the time between edges and the full period.

PD12 changes every 1 ms. The full period is 2 ms (500 Hz).
