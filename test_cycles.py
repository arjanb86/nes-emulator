import pytest
import test_alu

from cpu import CPU

def test_nop_cycles():
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = 0xEA
    cpu.memory[0x8001] = 0xEA
    cpu.memory[0x8002] = 0xEA

    assert cpu.cycles == 0
    cpu.execute_instruction()
    assert cpu.cycles == 2
    cpu.execute_instruction()
    assert cpu.cycles == 4
    cpu.execute_instruction()
    assert cpu.cycles == 6

def test_mixed_instruction_cycles():
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = 0xA9
    cpu.memory[0x8001] = 0x42
    cpu.memory[0x8002] = 0xA5
    cpu.memory[0x8003] = 0xFF
    cpu.memory[0x8004] = 0xAD
    cpu.memory[0x8005] = 0x34
    cpu.memory[0x8006] = 0x12
    cpu.memory[0x8007] = 0xEA

    cpu.memory[0x00FF] = 0x80
    cpu.memory[0x1234] = 0x15

    assert cpu.cycles == 0
    assert cpu.pc == 0x8000
    assert cpu.a == 0x00
    cpu.execute_instruction()
    assert cpu.cycles == 2
    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    cpu.execute_instruction()
    assert cpu.cycles == 5
    assert cpu.pc == 0x8004
    assert cpu.a == 0x80
    cpu.execute_instruction()
    assert cpu.cycles == 9
    assert cpu.pc == 0x8007
    assert cpu.a == 0x15
    cpu.execute_instruction()
    assert cpu.cycles == 11
    assert cpu.pc == 0x8008
    assert cpu.a == 0x15

def test_page_crossed():
    cpu = CPU()

    assert cpu.page_crossed(0x1200, 0x1205) == False
    assert cpu.page_crossed(0x12FF, 0x1304) == True
    assert cpu.page_crossed(0xFFEE, 0x0003) == True
    assert cpu.page_crossed(0x1300, 0x12FF) == True

def test_lda_absolute_x_no_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xBD
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert cpu.x == 0x05
    assert cpu.cycles == 4

def test_lda_absolute_x_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xBD
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert cpu.x == 0x05
    assert cpu.cycles == 5

def test_lda_absolute_x_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xBD
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert cpu.x == 0x05
    assert cpu.cycles == 5

def test_lda_absolute_y_no_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xB9
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.y == 0x05
    assert cpu.cycles == 4

def test_lda_absolute_y_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xB9
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.y == 0x05
    assert cpu.cycles == 5

def test_lda_absolute_y_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xB9
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert cpu.y == 0x05
    assert cpu.cycles == 5

def test_lda_indirect_y_no_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xB1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x00
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1205] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.y == 0x05
    assert cpu.cycles == 5

def test_lda_indirect_y_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xB1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFF
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1304] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.y == 0x05
    assert cpu.cycles == 6

def test_lda_indirect_y_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xB1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFE
    cpu.memory[0x11] = 0xFF

    cpu.memory[0x0003] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.y == 0x05
    assert cpu.cycles == 6

def test_ldx_absolute_y_no_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xBE
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.x == 0x42
    assert cpu.cycles == 4

def test_ldx_absolute_y_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xBE
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.x == 0x42
    assert cpu.cycles == 5

def test_ldx_absolute_y_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xBE
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0003] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.x == 0x42
    assert cpu.cycles == 5

def test_ldy_absolute_x_no_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xBC
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.y == 0x42
    assert cpu.cycles == 4

def test_ldy_absolute_y_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xBC
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.y == 0x42
    assert cpu.cycles == 5

def test_ldy_absolute_y_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xBC
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0003] = 0x42

    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.y == 0x42
    assert cpu.cycles == 5

def test_adc_absolute_x_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x7D
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x15

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3B
    assert carry == 0
    assert cpu.cycles == 4

def test_adc_absolute_x_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x7D
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x15

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3B
    assert carry == 0
    assert cpu.cycles == 5

def test_adc_absolute_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x79
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x15

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3B
    assert carry == 0
    assert cpu.cycles == 4

def test_adc_absolute_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x79
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x15

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3B
    assert carry == 0
    assert cpu.cycles == 5

def test_adc_indirect_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x71
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x00
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1205] = 0x15

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x3B
    assert carry == 0
    assert cpu.cycles == 5

def test_adc_indirect_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x71
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFF
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1304] = 0x15

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x3B
    assert carry == 0
    assert cpu.cycles == 6

def test_sbc_absolute_x_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xFD
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x1F
    assert carry == 1
    assert cpu.cycles == 4

def test_sbc_absolute_x_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xFD
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x1F
    assert carry == 1
    assert cpu.cycles == 5

def test_sbc_absolute_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xF9
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x1F
    assert carry == 1
    assert cpu.cycles == 4

def test_sbc_absolute_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xF9
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x1F
    assert carry == 1
    assert cpu.cycles == 5

def test_sbc_indirect_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xF1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x00
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1205] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x1F
    assert carry == 1
    assert cpu.cycles == 5

def test_sbc_indirect_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xF1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFF
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1304] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x1F
    assert carry == 1
    assert cpu.cycles == 6

def test_and_absolute_x_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x3D
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0xFF

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3C
    assert cpu.cycles == 4

def test_and_absolute_x_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x3D
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0xFF

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3C
    assert cpu.cycles == 5

def test_and_absolute_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x39
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0xFF

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3C
    assert cpu.cycles == 4

def test_and_absolute_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x39
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0xFF

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3C
    assert cpu.cycles == 5

def test_and_indirect_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x31
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x00
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1205] = 0xFF

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x3C
    assert cpu.cycles == 5

def test_and_indirect_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x31
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFF
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1304] = 0xFF

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x3C
    assert cpu.cycles == 6

def test_eor_absolute_x_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x5D
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x33
    assert cpu.cycles == 4

def test_eor_absolute_x_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x5D
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x33
    assert cpu.cycles == 5

def test_eor_absolute_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x59
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x33
    assert cpu.cycles == 4

def test_eor_absolute_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x59
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x33
    assert cpu.cycles == 5

def test_eor_indirect_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x51
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x00
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1205] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x33
    assert cpu.cycles == 5

def test_eor_indirect_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x51
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFF
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1304] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x33
    assert cpu.cycles == 6

def test_ora_absolute_x_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x1D
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0xFC
    assert carry == 1
    assert cpu.cycles == 4

def test_ora_absolute_x_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x1D
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0xFC
    assert carry == 1
    assert cpu.cycles == 5

def test_ora_absolute_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x19
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0xFC
    assert carry == 1
    assert cpu.cycles == 4

def test_ora_absolute_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x19
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0xFC
    assert carry == 1
    assert cpu.cycles == 5

def test_ora_indirect_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x11
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x00
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1205] = 0xF0

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xFC
    assert cpu.cycles == 5

def test_ora_indirect_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x11
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFF
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1304] = 0xF0

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xFC
    assert cpu.cycles == 6

def test_cmp_absolute_x_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xDD
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x00

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert cpu.cycles == 4

def test_cmp_absolute_x_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xDD
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x00

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert cpu.cycles == 5

def test_cmp_absolute_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xD9
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x00

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert cpu.cycles == 4

def test_cmp_absolute_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xD9
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x00

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert cpu.cycles == 5

def test_cmp_indirect_y_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xD1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x00
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1205] = 0x00

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x00
    assert cpu.cycles == 5

def test_cmp_indirect_y_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xD1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFF
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1304] = 0x00

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x00
    assert cpu.cycles == 6

def test_sta_absolute_x_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x9D
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.memory[0x1205] == 0x42
    assert cpu.pc == 0x8003
    assert cpu.cycles == 5

def test_sta_absolute_x_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x9D
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.memory[0x1304] == 0x42
    assert cpu.pc == 0x8003
    assert cpu.cycles == 5

def test_asl_absolute_x_no_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x1E
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1205] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x1205] == 0x02
    cpu.cycles == 7

def test_asl_absolute_x_page_crossing():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x1E
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x1304] == 0x02
    cpu.cycles == 7

def test_bcc_cycles_no_branch():
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = 0x90
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.cycles == 2
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcc_cycles_branch():
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = 0x90
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8007
    assert cpu.cycles == 3
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcc_cycles_branch_forward_crossing():
    cpu = CPU()

    cpu.pc = 0x80FC

    cpu.memory[0x80FC] = 0x90
    cpu.memory[0x80FD] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8103
    assert cpu.cycles == 4
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcc_cycles_branch_backward_crossing():
    cpu = CPU()

    cpu.pc = 0x8100

    cpu.memory[0x8100] = 0x90
    cpu.memory[0x8101] = 0xFC

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x80FE
    assert cpu.cycles == 4
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcc_cycles_branch_wraparound():
    cpu = CPU()

    cpu.pc = 0xFFFC

    cpu.memory[0xFFFC] = 0x90
    cpu.memory[0xFFFD] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x0003
    assert cpu.cycles == 4
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0



BRANCH_NOT_TAKEN_CASES = [
    (0x90, 1, 0, 0, 0),  # BCC
    (0xB0, 0, 0, 0, 0),  # BCS
    (0xF0, 0, 0, 0, 0),  # BEQ
    (0xD0, 0, 1, 0, 0),  # BNE
    (0x30, 0, 0, 0, 0),  # BMI
    (0x10, 0, 0, 0, 1),  # BPL
    (0x50, 0, 0, 1, 0),  # BVC
    (0x70, 0, 0, 0, 0),  # BVS
]

BRANCH_TAKEN_CASES = [
    (0x90, 0, 0, 0, 0),  # BCC
    (0xB0, 1, 0, 0, 0),  # BCS
    (0xF0, 0, 1, 0, 0),  # BEQ
    (0xD0, 0, 0, 0, 0),  # BNE
    (0x30, 0, 0, 0, 1),  # BMI
    (0x10, 0, 0, 0, 0),  # BPL
    (0x50, 0, 0, 0, 0),  # BVC
    (0x70, 0, 0, 1, 0),  # BVS
]

@pytest.mark.parametrize(
    "opcode, carry, zero, overflow, negative",
    BRANCH_NOT_TAKEN_CASES
)
def test_branch_not_taken(opcode, carry, zero, overflow, negative):
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = opcode
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(carry, zero, 0, 0, overflow, negative)

    cpu.execute_instruction()

    assert cpu.pc == 0x8002
    assert cpu.cycles == 2


@pytest.mark.parametrize(
    "opcode, carry, zero, overflow, negative",
    BRANCH_TAKEN_CASES
)
def test_branch_taken(opcode, carry, zero, overflow, negative):
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = opcode
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(carry, zero, 0, 0, overflow, negative)

    cpu.execute_instruction()

    assert cpu.pc == 0x8007
    assert cpu.cycles == 3

@pytest.mark.parametrize(
    "opcode, carry, zero, overflow, negative",
    BRANCH_TAKEN_CASES
)
def test_branch_taken_page_crossing(opcode, carry, zero, overflow, negative):
    cpu = CPU()

    cpu.pc = 0x80FC

    cpu.memory[0x80FC] = opcode
    cpu.memory[0x80FD] = 0x05

    cpu.status = test_alu.maak_status_register(carry, zero, 0, 0, overflow, negative)

    cpu.execute_instruction()

    assert cpu.pc == 0x8103
    assert cpu.cycles == 4