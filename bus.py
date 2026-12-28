class Bus:
    def __init__(self):
        self.ram = [0] * 2048

    def read(self, adres):
        if adres >= 0x0000 and adres <= 0x1FFF:
            return self.ram[adres & 0x07FF]
        else:
            raise NotImplementedError("Adres nog niet ondersteund")

    def write(self, adres, waarde):
        if adres >= 0x0000 and adres <= 0x1FFF:
            self.ram[adres & 0x07FF] = waarde & 0xFF
        else:
            raise NotImplementedError("Adres nog niet ondersteund")

class FlatMemoryBus:
    def __init__(self):
        self.memory = [0] * 65536

    def read(self, adres):
        if adres >= 0x0000 and adres <= 0xFFFF:
            return self.memory[adres]
        else:
            raise ValueError("Ongeldig geheugenadres")
        
    def write(self, adres, waarde):
        if adres >= 0x0000 and adres <= 0xFFFF:
            self.memory[adres] = waarde & 0xFF
        else:
            raise ValueError("Ongeldig geheugenadres")