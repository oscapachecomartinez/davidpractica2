<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the name of the image must contain ONLY letters, numbers, underscores, and periods.

-->

## How it works

El sistema compara dos números binarios sin signo de 4 bits (`ui_in[3:0]` para `A` y `ui_in[7:4]` para `B`) y selecciona cuál mostrar en formato hexadecimal según `uio_in[0]` (`BTN0`):

- **Indicadores de magnitud (`uo_out[2:0]`):** Enciende `uo_out[0]` si `A > B`, `uo_out[1]` si `A == B` o `uo_out[2]` si `A < B` (siempre solo uno activo).
- **Selección en hexadecimal (`uio_in[0]`):** Con `BTN0 = 0` muestra `A` y con `BTN0 = 1` muestra `B` en los segmentos codificados en `uio_out[6:1]`.

## How to test

El testbench en `test/test.py` evalúa casos límite (`0x0`, `0xF`), comparaciones `A > B`, `A == B` y `A < B`, y ambos estados de `BTN0` (`0` y `1`), verificando `uo_out[3:0]` y los bits de segmento en `uio_out`.

## External hardware

Switches para `A` y `B`, pulsador `BTN0`, LEDs indicadores de comparación y display de 7 segmentos.
