from cpu import CPU
import test_alu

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

    assert cpu.pc == 0x8002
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

test_cmp_indirect_y()