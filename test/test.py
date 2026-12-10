import cocotb
from cocotb.triggers import Timer


HEX_SEG_N = {
    0x0: 0b0000001,
    0x1: 0b1001111,
    0x2: 0b0010010,
    0x3: 0b0000110,
    0x4: 0b1001100,
    0x5: 0b0100100,
    0x6: 0b0100000,
    0x7: 0b0001111,
    0x8: 0b0000000,
    0x9: 0b0000100,
    0xA: 0b0001000,
    0xB: 0b1100000,
    0xC: 0b0110001,
    0xD: 0b1000010,
    0xE: 0b0110000,
    0xF: 0b0111000,
}


@cocotb.test()
async def test_comparador(dut):
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 1
    await Timer(10, units="ns")

    casos = [
        (0x0, 0x0, 0),
        (0x0, 0x0, 1),
        (0xF, 0xF, 0),
        (0xF, 0xF, 1),
        (0xF, 0x0, 0),
        (0x0, 0xF, 1),
        (0xA, 0x5, 0),
        (0x5, 0xA, 1),
    ]

    for a in range(16):
        for b in range(4):
            casos.append((a, b, 0))
            casos.append((a, b, 1))

    for a, b, btn0 in casos:
        dut.ui_in.value = (b << 4) | a
        dut.uio_in.value = btn0
        await Timer(10, units="ns")

        gt = 1 if a > b else 0
        eq = 1 if a == b else 0
        lt = 1 if a < b else 0
        esperado_uo = (btn0 << 3) | (lt << 2) | (eq << 1) | gt

        assert (int(dut.uo_out.value) & 0x0F) == esperado_uo, (
            f"Fallo LEDs A={a:X} B={b:X} btn0={btn0}: "
            f"esperado {esperado_uo:04b}, obtenido {int(dut.uo_out.value) & 0x0F:04b}"
        )

        dato = b if btn0 else a
        seg_n = HEX_SEG_N[dato]
        esperado_uio_upper = (1 << 6) | ((seg_n >> 1) & 0x3F)
        obtenido_uio_upper = (int(dut.uio_out.value) >> 1) & 0x7F
        assert obtenido_uio_upper == esperado_uio_upper, (
            f"Fallo 7-seg A={a:X} B={b:X} btn0={btn0} (dato={dato:X}): "
            f"esperado {esperado_uio_upper:07b}, obtenido {obtenido_uio_upper:07b}"
        )
