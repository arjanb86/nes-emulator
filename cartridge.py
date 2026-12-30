
class Cartridge:
    def __init__(self, bestandsnaam):
        with open(bestandsnaam, "rb") as bestand:
            self.rom_data = bestand.read()