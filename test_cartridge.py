from cartridge import Cartridge


def test_cartridge_load(tmp_path):
    gegevens = bytes([0xA9, 0x42, 0x85, 0x05])

    bestandsnaam = tmp_path / "test_rom.nes"

    with open(bestandsnaam, "wb") as bestand:
        bestand.write(gegevens)

    cartridge = Cartridge(bestandsnaam)

    assert len(cartridge.rom_data) == 4
    assert cartridge.rom_data == gegevens