import pytest

from bus import Bus, FlatMemoryBus

def test_ram_read_write():
    bus = Bus()

    bus.write(0x0342, 0x42)

    assert bus.read(0x0342) == 0x42

def test_ram_boundaries():
    bus = Bus()

    bus.write(0x0000, 0x42)
    bus.write(0x07FF, 0x80)

    assert bus.read(0x0000) == 0x42
    assert bus.read(0x07FF) == 0x80

def test_ram_value_masking():
    bus = Bus()

    bus.write(0x0342, 0x142)

    assert bus.read(0x0342) == 0x42

def test_ram_initialization():
    bus = Bus()

    assert len(bus.ram) == 2048
    assert bus.ram == [0] * 2048

def test_ram_read_write_original():
    bus = Bus()

    bus.write(0x0005, 0x42)

    assert bus.read(0x0005) == 0x42
    assert bus.read(0x0805) == 0x42
    assert bus.read(0x1005) == 0x42
    assert bus.read(0x1805) == 0x42

def test_ram_read_write_mirror():
    bus = Bus()

    bus.write(0x1005, 0x80)

    assert bus.read(0x0005) == 0x80
    assert bus.read(0x0805) == 0x80
    assert bus.read(0x1005) == 0x80
    assert bus.read(0x1805) == 0x80

def test_ram_read_write_edgecase():
    bus = Bus()

    bus.write(0x0800, 0x42)
    bus.write(0x1FFF, 0x80)

    assert bus.read(0x0800) == 0x42
    assert bus.read(0x0000) == 0x42
    assert bus.read(0x1FFF) == 0x80
    assert bus.read(0x07FF) == 0x80

def test_bus_unsupported_read():
    bus = Bus()

    with pytest.raises(NotImplementedError):
        bus.read(0x2000)

def test_bus_unsupported_write():
    bus = Bus()

    with pytest.raises(NotImplementedError):
        bus.write(0x2000, 0x42)

def test_memory_initialization():
    bus = FlatMemoryBus()

    assert len(bus.memory) == 65536
    assert bus.memory == [0] * 65536

def test_memory_read_write():
    bus = FlatMemoryBus()

    bus.write(0x1250, 0x42)

    assert bus.read(0x1250) == 0x42

def test_memory_read_write_edgecase():
    bus = FlatMemoryBus()

    bus.write(0x0000, 0x42)
    bus.write(0xFFFF, 0x80)

    assert bus.read(0x0000) == 0x42
    assert bus.read(0xFFFF) == 0x80

def test_memory_value_masking():
    bus = FlatMemoryBus()

    bus.write(0x1234, 0x142)

    assert bus.read(0x1234) == 0x42

def test_memory_read_write_no_mirroring():
    bus = FlatMemoryBus()

    bus.write(0x0005, 0x42)
    bus.write(0x0805, 0x80)

    assert bus.read(0x0005) == 0x42
    assert bus.read(0x0805) == 0x80

@pytest.mark.parametrize(
    "adres",
    [-1, 0x10000],
)
def test_flatmemorybus_unsupported_write(adres):
    bus = FlatMemoryBus()

    with pytest.raises(ValueError):
        bus.write(adres, 0x42)

@pytest.mark.parametrize(
    "adres",
    [-1, 0x10000],
)
def test_flatmemorybus_unsupported_read(adres):
    bus = FlatMemoryBus()

    with pytest.raises(ValueError):
        bus.read(adres)