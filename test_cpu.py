from cpu import CPU
import test_alu
import pytest

def test_lda_indirect_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xB1
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0xFE
    cpu.memory[0x00] = 0xFF

    cpu.memory[0x0003] = 0x42

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.a == 0x42
    assert cpu.y == 0x05
    assert cpu.pc == 0x8002
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sta_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x05

    cpu.memory[0x8000] = 0x85
    cpu.memory[0x8001] = 0xFF

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.a == 0x05
    assert cpu.memory[0xFF] == 0x05
    assert cpu.pc == 0x8002
    assert cpu.status == oude_status

def test_sta_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x95
    cpu.memory[0x8001] = 0xFF

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.memory[0x02] == 0x42
    assert cpu.pc == 0x8002
    assert cpu.status == oude_status

def test_sta_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x8D
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.memory[0xFFFE] == 0x42
    assert cpu.pc == 0x8003
    assert cpu.status == oude_status

def test_sta_absolute_x():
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
    assert cpu.status == oude_status

def test_sta_absolute_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x99
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.memory[0x1304] == 0x42
    assert cpu.pc == 0x8003
    assert cpu.status == oude_status

def test_sta_indirect_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x81
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x13] = 0xFF
    cpu.memory[0x14] = 0x00

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.memory[0x00FF] == 0x42
    assert cpu.pc == 0x8002
    assert cpu.status == oude_status

def test_sta_indirect_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x03

    cpu.memory[0x8000] = 0x91
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x00
    cpu.memory[0x11] = 0x12

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.memory[0x1203] == 0x42
    assert cpu.pc == 0x8002
    assert cpu.status == oude_status

def test_ldx_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = 0xA6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x80

    oude_status = cpu.status
    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.x == 0x80
    assert cpu.pc == 0x8002
    assert zero == 0
    assert negative == 1

def test_ldx_zero_page_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x03

    cpu.memory[0x8000] = 0xB6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x02] = 0x80

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.x == 0x80
    assert cpu.pc == 0x8002
    assert zero == 0
    assert negative == 1

def test_ldx_absolute():
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = 0xAE
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x20

    cpu.memory[0x2000] = 0x40

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.x == 0x40
    assert cpu.pc == 0x8003
    assert zero == 0
    assert negative == 0

def test_ldx_absolute_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x03

    cpu.memory[0x8000] = 0xBE
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x20

    cpu.memory[0x2003] = 0x40

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.x == 0x40
    assert cpu.pc == 0x8003
    assert zero == 0
    assert negative == 0

def test_ldy_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = 0xA4
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x80

    oude_status = cpu.status
    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.y == 0x80
    assert cpu.pc == 0x8002
    assert zero == 0
    assert negative == 1

def test_ldy_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x03

    cpu.memory[0x8000] = 0xB4
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x02] = 0x42

    oude_status = cpu.status
    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.y == 0x42
    assert cpu.pc == 0x8002
    assert zero == 0
    assert negative == 0

def test_ldy_absolute():
    cpu = CPU()

    cpu.pc = 0x8000

    cpu.memory[0x8000] = 0xAC
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x20

    cpu.memory[0x2000] = 0x40

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.y == 0x40
    assert cpu.pc == 0x8003
    assert zero == 0
    assert negative == 0

def test_ldy_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x03

    cpu.memory[0x8000] = 0xBC
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x01] = 0x40

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.y == 0x40
    assert cpu.pc == 0x8003
    assert zero == 0
    assert negative == 0

def test_stx_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x42

    cpu.memory[0x8000] = 0x86
    cpu.memory[0x8001] = 0xFF

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.memory[0xFF] == 0x42
    assert cpu.pc == 0x8002
    assert cpu.status == oude_status

def test_stx_zero_page_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x42
    cpu.y = 0x03

    cpu.memory[0x8000] = 0x96
    cpu.memory[0x8001] = 0xFF

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.memory[0x02] == 0x42
    assert cpu.pc == 0x8002
    assert cpu.status == oude_status

def test_stx_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x42

    cpu.memory[0x8000] = 0x8E
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x20

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.memory[0x2000] == 0x42
    assert cpu.pc == 0x8003
    assert cpu.status == oude_status

def test_sty_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x42

    cpu.memory[0x8000] = 0x84
    cpu.memory[0x8001] = 0xFF

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.memory[0xFF] == 0x42
    assert cpu.pc == 0x8002
    assert cpu.status == oude_status

def test_sty_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x42
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x94
    cpu.memory[0x8001] = 0xFF

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.memory[0x02] == 0x42
    assert cpu.pc == 0x8002
    assert cpu.status == oude_status

def test_sty_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x42

    cpu.memory[0x8000] = 0x8C
    cpu.memory[0x8001] = 0x00
    cpu.memory[0x8002] = 0x20

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.memory[0x2000] == 0x42
    assert cpu.pc == 0x8003
    assert cpu.status == oude_status

def test_adc_immediate():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xFF

    cpu.memory[0x8000] = 0x69
    cpu.memory[0x8001] = 0x01

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_adc_immediate_overflow():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80

    cpu.memory[0x8000] = 0x69
    cpu.memory[0x8001] = 0x80

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x01
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_adc_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10

    cpu.memory[0x8000] = 0x65
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x20

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x30
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_adc_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x75
    cpu.memory[0x8001] = 0xFE

    cpu.memory[0x03] = 0x20

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x30
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_adc_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25

    cpu.memory[0x8000] = 0x6D
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3A
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_adc_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x7D
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0003] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3A
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_adc_absolute_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x79
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3A
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_adc_indirect_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x61
    cpu.memory[0x8001] = 0xFC

    cpu.memory[0xFF] = 0x34
    cpu.memory[0x00] = 0x12

    cpu.memory[0x1234] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x3A
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_adc_indirect_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x71
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0xFE
    cpu.memory[0x00] = 0xFF

    cpu.memory[0x0003] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x3A
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sbc_immediate():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35

    cpu.memory[0x8000] = 0xE9
    cpu.memory[0x8001] = 0x15

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x20
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sbc_immediate_zonder_carry():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35

    cpu.memory[0x8000] = 0xE9
    cpu.memory[0x8001] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x1F
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sbc_immediate_borrow():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10

    cpu.memory[0x8000] = 0xE9
    cpu.memory[0x8001] = 0x20

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xF0
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_sbc_immediate_overflow_positief():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x50

    cpu.memory[0x8000] = 0xE9
    cpu.memory[0x8001] = 0xB0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xA0
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_sbc_immediate_overflow_negatief():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xB0

    cpu.memory[0x8000] = 0xE9
    cpu.memory[0x8001] = 0x50

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x60
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_sbc_immediate_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x20

    cpu.memory[0x8000] = 0xE9
    cpu.memory[0x8001] = 0x1F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_sbc_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35

    cpu.memory[0x8000] = 0xE5
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x15

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x20
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sbc_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xF5
    cpu.memory[0x8001] = 0xFE

    cpu.memory[0x03] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x1F
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sbc_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xED
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x18

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x2A
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sbc_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x20
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xFD
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0003] = 0x30

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0xF0
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_sbc_absolute_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x70
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xF9
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_sbc_indirect_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xE1
    cpu.memory[0x8001] = 0xFE

    cpu.memory[0x03] = 0x34
    cpu.memory[0x04] = 0x12

    cpu.memory[0x1234] = 0x18

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x29
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sbc_indirect_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xF1
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0xFE
    cpu.memory[0x00] = 0xFF

    cpu.memory[0x0003] = 0x41

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_and_immediate():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C

    cpu.memory[0x8000] = 0x29
    cpu.memory[0x8001] = 0x0F

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_and_immediate_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xF0

    cpu.memory[0x8000] = 0x29
    cpu.memory[0x8001] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_and_immediate_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xF0

    cpu.memory[0x8000] = 0x29
    cpu.memory[0x8001] = 0xCC

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_and_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10

    cpu.memory[0x8000] = 0x25
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x35

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_and_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x35
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x02] = 0x35

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_and_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10

    cpu.memory[0x8000] = 0x2D
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0xFFFE] = 0x35

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_and_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x3D
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0001] = 0xFF

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_and_absolute_Y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xCC
    cpu.y = 0x03

    cpu.memory[0x8000] = 0x39
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0001] = 0xF0

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_and_indirect_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xCC
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x21
    cpu.memory[0x8001] = 0xFE

    cpu.memory[0x01] = 0xFF
    cpu.memory[0x02] = 0x12

    cpu.memory[0x12FF] = 0xF0

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_and_indirect_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xCC
    cpu.y = 0x03

    cpu.memory[0x8000] = 0x31
    cpu.memory[0x8001] = 0xFE

    cpu.memory[0xFE] = 0xFF
    cpu.memory[0xFF] = 0x12

    cpu.memory[0x1302] = 0xF0

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xC0
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_ora_immediate():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C

    cpu.memory[0x8000] = 0x09
    cpu.memory[0x8001] = 0x0F

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x3F
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_ora_immediate_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00

    cpu.memory[0x8000] = 0x09
    cpu.memory[0x8001] = 0x00

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1

def test_ora_immediate_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x40

    cpu.memory[0x8000] = 0x09
    cpu.memory[0x8001] = 0x80

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xC0
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_ora_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C

    cpu.memory[0x8000] = 0x05
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xFC
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_ora_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x15
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x02] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xFC
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_ora_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C

    cpu.memory[0x8000] = 0x0D
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0xFFFE] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0xFC
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_ora_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x1D
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0001] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0xFC
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_ora_absolute_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x03

    cpu.memory[0x8000] = 0x19
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0001] = 0x10

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 1)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x3C
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_ora_indirect_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x01
    cpu.memory[0x8001] = 0xFE

    cpu.memory[0x01] = 0xFE
    cpu.memory[0x02] = 0xFF

    cpu.memory[0xFFFE] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xFC
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_ora_indirect_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x03

    cpu.memory[0x8000] = 0x11
    cpu.memory[0x8001] = 0xFE

    cpu.memory[0xFE] = 0xFE
    cpu.memory[0xFF] = 0xFF

    cpu.memory[0x0001] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xFC
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_eor_immediate():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C

    cpu.memory[0x8000] = 0x49
    cpu.memory[0x8001] = 0x0F

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x33
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_eor_immediate_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xAA

    cpu.memory[0x8000] = 0x49
    cpu.memory[0x8001] = 0xAA

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1

def test_eor_immediate_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x55

    cpu.memory[0x8000] = 0x49
    cpu.memory[0x8001] = 0xF0

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xA5
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_eor_immediate_tweemaal():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C

    cpu.memory[0x8000] = 0x49
    cpu.memory[0x8001] = 0x0F
    cpu.memory[0x8002] = 0x49
    cpu.memory[0x8003] = 0x0F

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x33
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

    cpu.execute_instruction()

    assert cpu.pc == 0x8004
    assert cpu.a == 0x3C

def test_eor_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C

    cpu.memory[0x8000] = 0x45
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x33
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_eor_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x55
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x02] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x33
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_eor_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C

    cpu.memory[0x8000] = 0x4D
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x33
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_eor_absolute_x():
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
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_eor_absolute_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x40
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x59
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x80

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0xC0
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_eor_indirect_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x41
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x15] = 0x34
    cpu.memory[0x16] = 0x12

    cpu.memory[0x1234] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x33
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_eor_indirect_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x3C
    cpu.y = 0x05

    cpu.memory[0x8000] = 0x51
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0x34
    cpu.memory[0x11] = 0x12

    cpu.memory[0x1239] = 0x0F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x33
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bit_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x0F

    cpu.memory[0x8000] = 0x24
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0xC0

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x0F
    assert carry == 0
    assert zero == 1
    assert negative == 1
    assert overflow == 1

def test_bit_zero_page_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80

    cpu.memory[0x8000] = 0x24
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x80

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_bit_zero_page_overflow():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x40

    cpu.memory[0x8000] = 0x24
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x40

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 1)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x40
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_bit_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80

    cpu.memory[0x8000] = 0x2C
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x40

    cpu.status = test_alu.maak_status_register(1, 0, 1, 1, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x80
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1
    assert interrupt_disable == 1
    assert decimal == 1

def test_cmp_immediate():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35

    cpu.memory[0x8000] = 0xC9
    cpu.memory[0x8001] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x35
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cmp_immediate_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xC9
    cpu.memory[0x8001] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 1)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_cmp_immediate_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10

    cpu.memory[0x8000] = 0xC9
    cpu.memory[0x8001] = 0x20

    cpu.status = test_alu.maak_status_register(1, 1, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x10
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_cmp_immediate_carry_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xF0

    cpu.memory[0x8000] = 0xC9
    cpu.memory[0x8001] = 0x10

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0xF0
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_cmp_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35

    cpu.memory[0x8000] = 0xC5
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x35
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cmp_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xD5
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x04] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x35
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cmp_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35

    cpu.memory[0x8000] = 0xCD
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x15

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x35
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cmp_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xCD
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1239] = 0x00

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1

def test_cmp_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xDD
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1239] = 0x00

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1

def test_cmp_absolute_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xD9
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0003] = 0x00

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1

def test_cmp_indirect_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xC1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x15] = 0xFE
    cpu.memory[0x16] = 0xFF

    cpu.memory[0xFFFE] = 0x20

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x35
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cmp_indirect_y():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x35
    cpu.y = 0x05

    cpu.memory[0x8000] = 0xD1
    cpu.memory[0x8001] = 0x10

    cpu.memory[0x10] = 0xFE
    cpu.memory[0x11] = 0xFF

    cpu.memory[0x0003] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x35
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cpx_immediate():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x35
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xE0
    cpu.memory[0x8001] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.x == 0x35
    assert cpu.a == 0xFD
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cpx_immediate_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x10
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xE0
    cpu.memory[0x8001] = 0x10

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.x == 0x10
    assert cpu.a == 0xFD
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1

def test_cpx_immediate_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x40
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xE0
    cpu.memory[0x8001] = 0x80

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.x == 0x40
    assert cpu.a == 0xFD
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 1


def test_cpx_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x35
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xE4
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x25

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.x == 0x35
    assert cpu.a == 0xFD
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cpx_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.x = 0x35
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xEC
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x25

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.x == 0x35
    assert cpu.a == 0xFD
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cpy_immediate():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x35
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xC0
    cpu.memory[0x8001] = 0x15

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.y == 0x35
    assert cpu.a == 0xFD
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cpy_immediate_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x10
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xC0
    cpu.memory[0x8001] = 0x10

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.y == 0x10
    assert cpu.a == 0xFD
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1

def test_cpy_immediate_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x40
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xC0
    cpu.memory[0x8001] = 0x80

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.y == 0x40
    assert cpu.a == 0xFD
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 1


def test_cpy_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x35
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xC4
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x25

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.y == 0x35
    assert cpu.a == 0xFD
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_cpy_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.y = 0x35
    cpu.a = 0xFD

    cpu.memory[0x8000] = 0xCC
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x25

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.y == 0x35
    assert cpu.a == 0xFD
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_asl_accumulator_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xC2

    cpu.memory[0x8000] = 0x0A

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x84
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_asl_accumulator():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x21

    cpu.memory[0x8000] = 0x0A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_asl_accumulator_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80

    cpu.memory[0x8000] = 0x0A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 1

def test_asl_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x06
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x02
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_asl_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x16
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x04] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0x04] == 0x02
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_asl_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x0E
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0xFFFE] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0xFFFE] == 0x02
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_asl_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x1E
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0003] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x0003] == 0x02
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_lsr_accumulator():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xC3

    cpu.memory[0x8000] = 0x4A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x61
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_lsr_accumulator_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x01

    cpu.memory[0x8000] = 0x4A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_lsr_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x46
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x40
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_lsr_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x56
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x04] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0x04] == 0x40
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_lsr_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x4E
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0xFFFE] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0xFFFE] == 0x40
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_lsr_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x5E
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0001] = 0x81

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x0001] == 0x40
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_rol_accumulator():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xC3

    cpu.memory[0x8000] = 0x2A

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x87
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_rol_accumulator_zonder_carry():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0xC3

    cpu.memory[0x8000] = 0x2A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x86
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_rol_accumulator_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80

    cpu.memory[0x8000] = 0x2A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_rol_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x26
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0xC3

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x87
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_rol_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x06

    cpu.memory[0x8000] = 0x36
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x05] = 0xC3

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0x05] == 0x87
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_rol_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x2E
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0xFFFE] = 0xC3

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0xFFFE] == 0x86
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_rol_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x03

    cpu.memory[0x8000] = 0x3E
    cpu.memory[0x8001] = 0xFE
    cpu.memory[0x8002] = 0xFF

    cpu.memory[0x0001] = 0xC3

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x0001] == 0x87
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_ror_accumulator():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x6A

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0xA1
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_ror_accumulator_zero_carry():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x01

    cpu.memory[0x8000] = 0x6A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert carry == 1
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_ror_accumulator_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00

    cpu.memory[0x8000] = 0x6A

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_ror_accumulator_negative_gewist():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80

    cpu.memory[0x8000] = 0x6A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x40
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_ror_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x66
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x42

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0xA1
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_ror_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x76
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x04] = 0x42

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0x04] == 0xA1
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_ror_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x6E
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x12FF] = 0x42

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x12FF] == 0xA1
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_ror_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0x7E
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x42

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x1304] == 0xA1
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_inc_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xE6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x43
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_inc_zero_page_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xE6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x7F

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_inc_zero_page_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xE6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0xFF

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_inc_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xF6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x04] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0x04] == 0x43
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_inc_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xEE
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x12FF] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x12FF] == 0x43
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_inc_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xFE
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x1304] == 0x43
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_dec_zero_page():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xC6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x41
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_dec_zero_page_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xC6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x01

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_dec_zero_page_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xC6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x00

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0xFF
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_dec_zero_page_wis_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xC6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0xFF] = 0x80

    cpu.status = test_alu.maak_status_register(1, 1, 1, 1, 1, 1)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0xFF] == 0x7F
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_dec_zero_page_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xD6
    cpu.memory[0x8001] = 0xFF

    cpu.memory[0x04] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.memory[0x04] == 0x41
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_dec_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xCE
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x12FF] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x12FF] == 0x41
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_dec_absolute_x():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x05

    cpu.memory[0x8000] = 0xDE
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1304] = 0x42

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8003
    assert cpu.a == 0x42
    assert cpu.memory[0x1304] == 0x41
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_inx():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x00

    cpu.memory[0x8000] = 0xE8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x01
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_inx_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0xFF

    cpu.memory[0x8000] = 0xE8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_inx_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x80

    cpu.memory[0x8000] = 0xE8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x81
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_iny():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x00

    cpu.memory[0x8000] = 0xC8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.y == 0x01
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_iny_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0xFF

    cpu.memory[0x8000] = 0xC8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.y == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_iny_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x80

    cpu.memory[0x8000] = 0xC8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.y == 0x81
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_dex():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x02

    cpu.memory[0x8000] = 0xCA

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x01
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_dex_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x01

    cpu.memory[0x8000] = 0xCA

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_dex_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x82

    cpu.memory[0x8000] = 0xCA

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x81
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_dey():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x00

    cpu.memory[0x8000] = 0x88

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.y == 0xFF
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_dey_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x01

    cpu.memory[0x8000] = 0x88

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.y == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_dey_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x82

    cpu.memory[0x8000] = 0x88

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.y == 0x81
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_tax():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.x = 0x10

    cpu.memory[0x8000] = 0xAA

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_tax_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.x = 0x10

    cpu.memory[0x8000] = 0xAA

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert cpu.x == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_tax_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80
    cpu.x = 0x10

    cpu.memory[0x8000] = 0xAA

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x80
    assert cpu.x == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_tay():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.y = 0x10

    cpu.memory[0x8000] = 0xA8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.y == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_tay_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.y = 0x10

    cpu.memory[0x8000] = 0xA8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert cpu.y == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_tay_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80
    cpu.y = 0x10

    cpu.memory[0x8000] = 0xA8

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x80
    assert cpu.y == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_txa():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10
    cpu.x = 0x42

    cpu.memory[0x8000] = 0x8A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_txa_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10
    cpu.x = 0x00

    cpu.memory[0x8000] = 0x8A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert cpu.x == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_txa_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10
    cpu.x = 0x80

    cpu.memory[0x8000] = 0x8A

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x80
    assert cpu.x == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_tya():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10
    cpu.y = 0x42

    cpu.memory[0x8000] = 0x98

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.y == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_tya_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10
    cpu.y = 0x00

    cpu.memory[0x8000] = 0x98

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert cpu.y == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_tya_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x10
    cpu.y = 0x80

    cpu.memory[0x8000] = 0x98

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x80
    assert cpu.y == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_tsx():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.sp = 0xFD
    cpu.x = 0x10

    cpu.memory[0x8000] = 0xBA

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0xFD
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_tsx_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.sp = 0x00
    cpu.x = 0x10

    cpu.memory[0x8000] = 0xBA

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x00
    assert cpu.x == 0x00
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_tsx_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80
    cpu.sp = 0x80
    cpu.x = 0x10

    cpu.memory[0x8000] = 0xBA

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x80
    assert cpu.x == 0x80
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_txs():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.sp = 0xFD
    cpu.x = 0x42

    cpu.memory[0x8000] = 0x9A

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x42
    assert cpu.sp == 0x42
    assert cpu.status == oude_status

def test_txs_zero():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x25
    cpu.sp = 0xFD
    cpu.x = 0x00

    cpu.memory[0x8000] = 0x9A

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 1)

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.pc == 0x8001
    assert cpu.a == 0x25
    assert cpu.x == 0x00
    assert cpu.sp == 0x00
    assert cpu.status == oude_status

def test_pha():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42
    cpu.sp = 0xFD

    cpu.memory[0x8000] = 0x48

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.sp == 0xFC
    assert cpu.memory[0x01FD] == 0x42
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_pha_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x80
    cpu.sp = 0x00

    cpu.memory[0x8000] = 0x48

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x80
    assert cpu.sp == 0xFF
    assert cpu.memory[0x0100] == 0x80
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_pla():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.sp = 0xFC

    cpu.memory[0x8000] = 0x68

    cpu.memory[0x01FD] = 0x42

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.sp == 0xFD
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_pla_nulwaarde():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.sp = 0xFC

    cpu.memory[0x8000] = 0x68

    cpu.memory[0x01FD] = 0x42

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.sp == 0xFD
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_pla_negative():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x00
    cpu.sp = 0xFF

    cpu.memory[0x8000] = 0x68

    cpu.memory[0x0100] = 0x80

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x80
    assert cpu.sp == 0x00
    assert carry == 1
    assert zero == 0
    assert negative == 1
    assert overflow == 1

def test_php():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0xFD
    cpu.status = 0x01

    cpu.memory[0x8000] = 0x08

    cpu.execute_instruction()

    assert cpu.pc == 0x8001
    assert cpu.sp == 0xFC
    assert cpu.status == 0x01
    assert cpu.memory[0x01FD] == 0b00110001

def test_php_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0x00
    cpu.status = 0xC5

    cpu.memory[0x8000] = 0x08

    cpu.execute_instruction()

    assert cpu.pc == 0x8001
    assert cpu.sp == 0xFF
    assert cpu.status == 0xC5
    assert cpu.memory[0x0100] == 0xF5

def test_plp():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0xFC
    cpu.status = 0x20

    cpu.memory[0x8000] = 0x28

    cpu.memory[0x01FD] = 0xD5

    cpu.execute_instruction()

    assert cpu.pc == 0x8001
    assert cpu.sp == 0xFD
    assert cpu.status == 0xE5
    assert cpu.memory[0x01FD] == 0xD5

def test_clc():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x18

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_sec():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x38

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_cli():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x58

    cpu.status = test_alu.maak_status_register(0, 0, 1, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert interrupt_disable == 0
    assert negative == 0
    assert overflow == 0

def test_sei():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x78

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert interrupt_disable == 1
    assert negative == 0
    assert overflow == 0

def test_cld():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xD8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 1, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert decimal == 0
    assert negative == 0
    assert overflow == 0

def test_sed():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xF8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert decimal == 1
    assert negative == 0
    assert overflow == 0

def test_clv():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xB8

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcc_branch():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x90
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8007
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcc():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x90
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcc_wraparound():
    cpu = CPU()

    cpu.pc = 0xFFFC
    cpu.a = 0x42

    cpu.memory[0xFFFC] = 0x90
    cpu.memory[0xFFFD] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x0003
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcs_branch():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xB0
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(1, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8007
    assert cpu.a == 0x42
    assert carry == 1
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bcs():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xB0
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_beq_branch():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xF0
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8007
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_beq():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xF0
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bne_branch():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xD0
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8007
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bne():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0xD0
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 1, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 1
    assert negative == 0
    assert overflow == 0

def test_bmi_branch():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x30
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 1)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8007
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_bmi():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x30
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bpl_branch():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x10
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8007
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bpl():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x10
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 1)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 1
    assert overflow == 0

def test_bvc_branch():
    cpu = CPU()

    cpu.pc = 0xFFFE
    cpu.a = 0x42

    cpu.memory[0xFFFE] = 0x50
    cpu.memory[0xFFFF] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x0005
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bvc():
    cpu = CPU()

    cpu.pc = 0xFFFE
    cpu.a = 0x42

    cpu.memory[0xFFFE] = 0x50
    cpu.memory[0xFFFF] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x0005
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_bvs_branch():
    cpu = CPU()

    cpu.pc = 0xFFFE
    cpu.a = 0x42

    cpu.memory[0xFFFE] = 0x70
    cpu.memory[0xFFFF] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 1, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x0005
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 1

def test_bvs():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x70
    cpu.memory[0x8001] = 0x05

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_jmp_absolute():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x4C
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x1234
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_jmp_indirect_met_bug():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x6C
    cpu.memory[0x8001] = 0xFF
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x12FF] = 0x34
    cpu.memory[0x1300] = 0x56
    cpu.memory[0x1200] = 0x78

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x7834
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_jmp_indirect():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x6C
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x00
    cpu.memory[0x1235] = 0x20

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x2000
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_jsr():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0xFD
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x20
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x1234
    assert cpu.memory[0x01FD] == 0x80
    assert cpu.memory[0x01FC] == 0x02
    assert cpu.sp == 0xFB
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_jsr_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0x00
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x20
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.pc == 0x1234
    assert cpu.memory[0x0100] == 0x80
    assert cpu.memory[0x01FF] == 0x02
    assert cpu.sp == 0xFE
    assert cpu.a == 0x42
    assert carry == 0
    assert zero == 0
    assert negative == 0
    assert overflow == 0

def test_jsr_rts_wraparound():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0x00
    cpu.a = 0x42

    cpu.memory[0x8000] = 0x20
    cpu.memory[0x8001] = 0x34
    cpu.memory[0x8002] = 0x12

    cpu.memory[0x1234] = 0x60

    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.pc == 0x1234
    assert cpu.memory[0x0100] == 0x80
    assert cpu.memory[0x01FF] == 0x02
    assert cpu.sp == 0xFE
    assert cpu.a == 0x42
    assert cpu.status == oude_status

    oude_status = cpu.status
    cpu.execute_instruction()

    assert cpu.pc == 0x8003
    assert cpu.sp == 0x00
    assert cpu.a == 0x42
    assert cpu.status == oude_status

def test_brk():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0xFD
    cpu.a = 0x42
    cpu.status = 0x21

    cpu.memory[0x8000] = 0x00

    cpu.memory[0xFFFE] = 0x00
    cpu.memory[0xFFFF] = 0x90

    cpu.execute_instruction()

    assert cpu.pc == 0x9000
    assert cpu.a == 0x42
    assert cpu.sp == 0xFA
    assert cpu.memory[0x01FD] == 0x80
    assert cpu.memory[0x01FC] == 0x02
    assert cpu.memory[0x01FB] == 0x31
    assert cpu.status == 0x25

def test_brk_rti():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0xFD
    cpu.a = 0x42
    cpu.status = 0x21

    cpu.memory[0x8000] = 0x00

    cpu.memory[0x9000] = 0x40

    cpu.memory[0xFFFE] = 0x00
    cpu.memory[0xFFFF] = 0x90

    cpu.execute_instruction()

    assert cpu.pc == 0x9000
    assert cpu.a == 0x42
    assert cpu.sp == 0xFA
    assert cpu.memory[0x01FD] == 0x80
    assert cpu.memory[0x01FC] == 0x02
    assert cpu.memory[0x01FB] == 0x31
    assert cpu.status == 0x25

    cpu.execute_instruction()

    assert cpu.pc == 0x8002
    assert cpu.a == 0x42
    assert cpu.sp == 0xFD
    assert cpu.status == 0x21

def test_nop():
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0xFD
    cpu.a = 0x42
    cpu.x = 0x80
    cpu.y = 0x15
    cpu.status = 0xE5

    cpu.memory[0x8000] = 0xEA

    cpu.execute_instruction()

    assert cpu.pc == 0x8001
    assert cpu.a == 0x42
    assert cpu.x == 0x80
    assert cpu.y == 0x15
    assert cpu.sp == 0xFD
    assert cpu.status == 0xE5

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