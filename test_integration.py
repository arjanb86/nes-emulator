from cpu import CPU
from bus import Bus
import test_alu

def test_cpu_bus_integration():
    bus = Bus()
    cpu = CPU(bus)

    cpu.pc = 0x0200

    bus.write(0x0200, 0xA9)
    bus.write(0x0201, 0x42)
    bus.write(0x0202, 0x8D)
    bus.write(0x0203, 0x05)
    bus.write(0x0204, 0x00)
    bus.write(0x0205, 0xA9)
    bus.write(0x0206, 0x00)
    bus.write(0x0207, 0xAD)
    bus.write(0x0208, 0x05)
    bus.write(0x0209, 0x08)

    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.pc == 0x0202
    assert cpu.cycles == 2

    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.pc == 0x0205
    assert cpu.cycles == 6
    assert bus.read(0x0005) == 0x42

    cpu.execute_instruction()

    assert cpu.a == 0x00
    assert cpu.pc == 0x0207
    assert cpu.cycles == 8
    assert bus.read(0x0005) == 0x42

    cpu.execute_instruction()

    assert cpu.a == 0x42
    assert cpu.pc == 0x020A
    assert cpu.cycles == 12
    assert bus.read(0x0805) == 0x42

def test_cpu_bus_stack_integration():
    bus = Bus()
    cpu = CPU(bus)

    cpu.pc = 0x0200
    cpu.sp = 0xFD

    bus.write(0x0200, 0xA9)
    bus.write(0x0201, 0x80)
    bus.write(0x0202, 0x48)
    bus.write(0x0203, 0xA9)
    bus.write(0x0204, 0x00)
    bus.write(0x0205, 0x68)

    cpu.execute_instruction()

    assert cpu.a == 0x80
    assert cpu.pc == 0x0202
    assert cpu.sp == 0xFD
    assert cpu.cycles == 2
    assert bus.read(0x01FD) == 0x00

    cpu.execute_instruction()

    assert cpu.a == 0x80
    assert cpu.pc == 0x0203
    assert cpu.sp == 0xFC
    assert cpu.cycles == 5
    assert bus.read(0x01FD) == 0x80

    cpu.execute_instruction()

    assert cpu.a == 0x00
    assert cpu.pc == 0x0205
    assert cpu.sp == 0xFC
    assert cpu.cycles == 7
    assert bus.read(0x01FD) == 0x80

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    assert cpu.a == 0x80
    assert cpu.pc == 0x0206
    assert cpu.sp == 0xFD
    assert cpu.cycles == 11
    assert bus.read(0x01FD) == 0x80
    assert zero == 0
    assert negative == 1

test_cpu_bus_stack_integration()