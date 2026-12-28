import test_alu
from opcodes import OPCODE_CYCLES

class CPU:
    def __init__(self):
        self.a = 0
        self.x = 0
        self.y = 0
        self.pc = 0
        self.sp = 0xFD
        self.status = 0
        self.memory = [0] * 65536
        self.cycles = 0

    def execute_alu(self, operatie, register, waarde, bestemming):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        resultaat, carry, overflow, zero, negative = test_alu.alu(operatie, register, waarde)

        if bestemming == "a":
            self.a = resultaat
        elif bestemming == "x":
            self.x = resultaat
        elif bestemming == "y":
            self.y = resultaat

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def lees_adres(self, adres):
        lage_byte = self.memory[adres]
        hoge_adres = (adres + 1) & 0xFF
        hoge_byte = self.memory[hoge_adres]

        adres = (hoge_byte << 8) | lage_byte
        return adres

    def lees_adres_indirect(self, adres):
        lage_byte = self.memory[adres]
        hoge_adres = (adres & 0xFF00) | ((adres + 1) & 0x00FF)
        hoge_byte = self.memory[hoge_adres]

        adres = (hoge_byte << 8) | lage_byte
        return adres

    def fetch_byte(self):
        byte = self.memory[self.pc]
        self.pc = (self.pc + 1) & 0xFFFF
        return byte

    def fetch_word(self):
        lage_byte = self.fetch_byte()
        hoge_byte = self.fetch_byte()
        adres = (hoge_byte << 8) | lage_byte
        return adres

    def page_crossed(self, basis_adres, effectief_adres):
        return (basis_adres & 0xFF00) != (effectief_adres & 0xFF00)

    def branch(self, adres, conditie):
        if adres & 0x80:
            adres -= 0x100
            
        if conditie:
            old_pc = self.pc
            self.pc = (self.pc + adres) & 0xFFFF
            self.cycles += 1
            if self.page_crossed(old_pc, self.pc):
                self.cycles += 1

    def execute_instruction(self):
        opcode = self.fetch_byte()
        self.cycles += OPCODE_CYCLES[opcode]

        if opcode == 0xA9:
            waarde = self.fetch_byte()
            self.lda(waarde)

        elif opcode == 0xA2:
            waarde = self.fetch_byte()
            self.ldx(waarde)

        elif opcode == 0XA0:
            waarde = self.fetch_byte()
            self.ldy(waarde)

        elif opcode == 0x8D:
            waarde = self.fetch_word()
            self.sta_absolute(waarde)

        elif opcode == 0x8E:
            waarde = self.fetch_word()
            self.stx_absolute(waarde)

        elif opcode == 0x8C:
            waarde = self.fetch_word()
            self.sty_absolute(waarde)

        elif opcode == 0xAD:
            waarde = self.fetch_word()
            self.lda_absolute(waarde)

        elif opcode == 0xAE:
            waarde = self.fetch_word()
            self.ldx_absolute(waarde)

        elif opcode == 0xAC:
            waarde = self.fetch_word()
            self.ldy_absolute(waarde)

        elif opcode == 0xA5:
            waarde = self.fetch_byte()
            self.lda_zero_page(waarde)

        elif opcode == 0xA6:
            waarde = self.fetch_byte()
            self.ldx_zero_page(waarde)

        elif opcode == 0xB5:
            waarde = self.fetch_byte()
            self.lda_zero_page_x(waarde)

        elif opcode == 0xA4:
            waarde = self.fetch_byte()
            self.ldy_zero_page(waarde)

        elif opcode == 0xB4:
            waarde = self.fetch_byte()
            self.ldy_zero_page_x(waarde)

        elif opcode == 0xBD:
            waarde = self.fetch_word()
            self.lda_absolute_x(waarde)

        elif opcode == 0xB9:
            waarde = self.fetch_word()
            self.lda_absolute_y(waarde)

        elif opcode == 0xBE:
            waarde = self.fetch_word()
            self.ldx_absolute_y(waarde)

        elif opcode == 0xA1:
            waarde = self.fetch_byte()
            self.lda_indirect_x(waarde)

        elif opcode == 0xB1:
            waarde = self.fetch_byte()
            self.lda_indirect_y(waarde)

        elif opcode == 0x85:
            waarde = self.fetch_byte()
            self.sta_zero_page(waarde)

        elif opcode == 0x95:
            waarde = self.fetch_byte()
            self.sta_zero_page_x(waarde)

        elif opcode == 0x9D:
            waarde = self.fetch_word()
            self.sta_absolute_x(waarde)

        elif opcode == 0x99:
            waarde = self.fetch_word()
            self.sta_absolute_y(waarde)

        elif opcode == 0x81:
            waarde = self.fetch_byte()
            self.sta_indirect_x(waarde)

        elif opcode == 0x91:
            waarde = self.fetch_byte()
            self.sta_indirect_y(waarde)

        elif opcode == 0xB6:
            waarde = self.fetch_byte()
            self.ldx_zero_page_y(waarde)

        elif opcode == 0xBC:
            waarde = self.fetch_word()
            self.ldy_absolute_x(waarde)

        elif opcode == 0x86:
            waarde = self.fetch_byte()
            self.stx_zero_page(waarde)

        elif opcode == 0x96:
            waarde = self.fetch_byte()
            self.stx_zero_page_y(waarde)

        elif opcode == 0x84:
            waarde = self.fetch_byte()
            self.sty_zero_page(waarde)

        elif opcode == 0x94:
            waarde = self.fetch_byte()
            self.sty_zero_page_x(waarde)

        elif opcode == 0x29:
            waarde = self.fetch_byte()
            self.and_(waarde)

        elif opcode == 0x25:
            waarde = self.fetch_byte()
            self.and_zero_page(waarde)

        elif opcode == 0x35:
            waarde = self.fetch_byte()
            self.and_zero_page_x(waarde)

        elif opcode == 0x2D:
            waarde = self.fetch_word()
            self.and_absolute(waarde)

        elif opcode == 0x3D:
            waarde = self.fetch_word()
            self.and_absolute_x(waarde)

        elif opcode == 0x39:
            waarde = self.fetch_word()
            self.and_absolute_y(waarde)

        elif opcode == 0x21:
            waarde = self.fetch_byte()
            self.and_indirect_x(waarde)

        elif opcode == 0x31:
            waarde = self.fetch_byte()
            self.and_indirect_y(waarde)

        elif opcode == 0x09:
            waarde = self.fetch_byte()
            self.ora(waarde)

        elif opcode == 0x05:
            waarde = self.fetch_byte()
            self.ora_zero_page(waarde)

        elif opcode == 0x15:
            waarde = self.fetch_byte()
            self.ora_zero_page_x(waarde)

        elif opcode == 0x0D:
            waarde = self.fetch_word()
            self.ora_absolute(waarde)

        elif opcode == 0x1d:
            waarde = self.fetch_word()
            self.ora_absolute_x(waarde)

        elif opcode == 0x19:
            waarde = self.fetch_word()
            self.ora_absolute_y(waarde)

        elif opcode == 0x01:
            waarde = self.fetch_byte()
            self.ora_indirect_x(waarde)

        elif opcode == 0x11:
            waarde = self.fetch_byte()
            self.ora_indirect_y(waarde)

        elif opcode == 0x49:
            waarde = self.fetch_byte()
            self.eor(waarde)

        elif opcode == 0x45:
            waarde = self.fetch_byte()
            self.eor_zero_page(waarde)

        elif opcode == 0x55:
            waarde = self.fetch_byte()
            self.eor_zero_page_x(waarde)

        elif opcode == 0x4D:
            waarde = self.fetch_word()
            self.eor_absolute(waarde)

        elif opcode == 0x5D:
            waarde = self.fetch_word()
            self.eor_absolute_x(waarde)

        elif opcode == 0x59:
            waarde = self.fetch_word()
            self.eor_absolute_y(waarde)

        elif opcode == 0x41:
            waarde = self.fetch_byte()
            self.eor_indirect_x(waarde)

        elif opcode == 0x51:
            waarde = self.fetch_byte()
            self.eor_indirect_y(waarde)

        elif opcode == 0x69:
            waarde = self.fetch_byte()
            self.adc(waarde)

        elif opcode == 0x65:
            waarde = self.fetch_byte()
            self.adc_zero_page(waarde)

        elif opcode == 0x75:
            waarde = self.fetch_byte()
            self.adc_zero_page_x(waarde)

        elif opcode == 0x6D:
            waarde = self.fetch_word()
            self.adc_absolute(waarde)

        elif opcode == 0x7D:
            waarde = self.fetch_word()
            self.adc_absolute_x(waarde)

        elif opcode == 0x79:
            waarde = self.fetch_word()
            self.adc_absolute_y(waarde)

        elif opcode == 0x61:
            waarde = self.fetch_byte()
            self.adc_indirect_x(waarde)

        elif opcode == 0x71:
            waarde = self.fetch_byte()
            self.adc_indirect_y(waarde)

        elif opcode == 0xE9:
            waarde = self.fetch_byte()
            self.sbc(waarde)

        elif opcode == 0xE5:
            waarde = self.fetch_byte()
            self.sbc_zero_page(waarde)

        elif opcode == 0xF5:
            waarde = self.fetch_byte()
            self.sbc_zero_page_x(waarde)

        elif opcode == 0xED:
            waarde = self.fetch_word()
            self.sbc_absolute(waarde)

        elif opcode == 0xFD:
            waarde = self.fetch_word()
            self.sbc_absolute_x(waarde)

        elif opcode == 0xF9:
            waarde = self.fetch_word()
            self.sbc_absolute_y(waarde)

        elif opcode == 0xE1:
            waarde = self.fetch_byte()
            self.sbc_indirect_x(waarde)

        elif opcode == 0xF1:
            waarde = self.fetch_byte()
            self.sbc_indirect_y(waarde)

        elif opcode == 0xC9:
            waarde = self.fetch_byte()
            self.cmp(waarde)

        elif opcode == 0xC5:
            waarde = self.fetch_byte()
            self.cmp_zero_page(waarde)

        elif opcode == 0xD5:
            waarde = self.fetch_byte()
            self.cmp_zero_page_x(waarde)

        elif opcode == 0xCD:
            waarde = self.fetch_word()
            self.cmp_absolute(waarde)

        elif opcode == 0xDD:
            waarde = self.fetch_word()
            self.cmp_absolute_x(waarde)

        elif opcode == 0xD9:
            waarde = self.fetch_word()
            self.cmp_absolute_y(waarde)

        elif opcode == 0xC1:
            waarde = self.fetch_byte()
            self.cmp_indirect_x(waarde)

        elif opcode == 0xD1:
            waarde = self.fetch_byte()
            self.cmp_indirect_y(waarde)

        elif opcode == 0xE0:
            waarde = self.fetch_byte()
            self.cpx(waarde)

        elif opcode == 0xE4:
            waarde = self.fetch_byte()
            self.cpx_zero_page(waarde)

        elif opcode == 0xEC:
            waarde = self.fetch_word()
            self.cpx_absolute(waarde)

        elif opcode == 0xC0:
            waarde = self.fetch_byte()
            self.cpy(waarde)

        elif opcode == 0xC4:
            waarde = self.fetch_byte()
            self.cpy_zero_page(waarde)

        elif opcode == 0xCC:
            waarde = self.fetch_word()
            self.cpy_absolute(waarde)

        elif opcode == 0xAA:
            self.tax()

        elif opcode == 0x8A:
            self.txa()

        elif opcode == 0xA8:
            self.tay()

        elif opcode == 0x98:
            self.tya()

        elif opcode == 0xBA:
            self.tsx()

        elif opcode == 0x9A:
            self.txs()

        elif opcode == 0xE8:
            self.inx()

        elif opcode == 0xC8:
            self.iny()

        elif opcode == 0xCA:
            self.dex()

        elif opcode == 0x88:
            self.dey()

        elif opcode == 0x48:
            self.pha()

        elif opcode == 0x68:
            self.pla()

        elif opcode == 0x08:
            self.php()

        elif opcode == 0x28:
            self.plp()

        elif opcode == 0x90:
            waarde = self.fetch_byte()
            self.bcc(waarde)

        elif opcode == 0xB0:
            waarde = self.fetch_byte()
            self.bcs(waarde)

        elif opcode == 0xF0:
            waarde = self.fetch_byte()
            self.beq(waarde)

        elif opcode == 0xD0:
            waarde = self.fetch_byte()
            self.bne(waarde)

        elif opcode == 0x30:
            waarde = self.fetch_byte()
            self.bmi(waarde)

        elif opcode == 0x10:
            waarde = self.fetch_byte()
            self.bpl(waarde)

        elif opcode == 0x50:
            waarde = self.fetch_byte()
            self.bvc(waarde)

        elif opcode == 0x70:
            waarde = self.fetch_byte()
            self.bvs(waarde)

        elif opcode == 0x18:
            self.clc()

        elif opcode == 0x38:
            self.sec()

        elif opcode == 0x58:
            self.cli()

        elif opcode == 0x78:
            self.sei()

        elif opcode == 0xB8:
            self.clv()

        elif opcode == 0xD8:
            self.cld()

        elif opcode == 0xF8:
            self.sed()

        elif opcode == 0x4C:
            waarde = self.fetch_word()
            self.jmp_absolute(waarde)

        elif opcode == 0x6C:
            waarde = self.fetch_word()
            self.jmp_indirect(waarde)

        elif opcode == 0x20:
            waarde = self.fetch_word()
            self.jsr(waarde)

        elif opcode == 0x60:
            self.rts()

        elif opcode == 0x40:
            self.rti()

        elif opcode == 0x0A:
            self.asl()

        elif opcode == 0x06:
            waarde = self.fetch_byte()
            self.asl_zero_page(waarde)

        elif opcode == 0x16:
            waarde = self.fetch_byte()
            self.asl_zero_page_x(waarde)

        elif opcode == 0x0E:
            waarde = self.fetch_word()
            self.asl_absolute(waarde)

        elif opcode == 0x1E:
            waarde = self.fetch_word()
            self.asl_absolute_x(waarde)

        elif opcode == 0x4A:
            self.lsr()

        elif opcode == 0x46:
            waarde = self.fetch_byte()
            self.lsr_zero_page(waarde)

        elif opcode == 0x56:
            waarde = self.fetch_byte()
            self.lsr_zero_page_x(waarde)

        elif opcode == 0x4E:
            waarde = self.fetch_word()
            self.lsr_absolute(waarde)

        elif opcode == 0x5E:
            waarde = self.fetch_word()
            self.lsr_absolute_x(waarde)

        elif opcode == 0x2A:
            self.rol()

        elif opcode == 0x26:
            waarde = self.fetch_byte()
            self.rol_zero_page(waarde)

        elif opcode == 0x36:
            waarde = self.fetch_byte()
            self.rol_zero_page_x(waarde)

        elif opcode == 0x2E:
            waarde = self.fetch_word()
            self.rol_absolute(waarde)

        elif opcode == 0x3E:
            waarde = self.fetch_word()
            self.rol_absolute_x(waarde)

        elif opcode == 0x6A:
            self.ror()

        elif opcode == 0x66:
            waarde = self.fetch_byte()
            self.ror_zero_page(waarde)

        elif opcode == 0x76:
            waarde = self.fetch_byte()
            self.ror_zero_page_x(waarde)

        elif opcode == 0x6E:
            waarde = self.fetch_word()
            self.ror_absolute(waarde)

        elif opcode == 0x7E:
            waarde = self.fetch_word()
            self.ror_absolute_x(waarde)

        elif opcode == 0xE6:
            waarde = self.fetch_byte()
            self.inc_zero_page(waarde)

        elif opcode == 0xF6:
            waarde = self.fetch_byte()
            self.inc_zero_page_x(waarde)

        elif opcode == 0xEE:
            waarde = self.fetch_word()
            self.inc_absolute(waarde)

        elif opcode == 0xFE:
            waarde = self.fetch_word()
            self.inc_absolute_x(waarde)

        elif opcode == 0xC6:
            waarde = self.fetch_byte()
            self.dec_zero_page(waarde)

        elif opcode == 0xD6:
            waarde = self.fetch_byte()
            self.dec_zero_page_x(waarde)

        elif opcode == 0xCE:
            waarde = self.fetch_word()
            self.dec_absolute(waarde)

        elif opcode == 0xDE:
            waarde = self.fetch_word()
            self.dec_absolute_x(waarde)

        elif opcode == 0x24:
            waarde = self.fetch_byte()
            self.bit(waarde)

        elif opcode == 0x2C:
            waarde = self.fetch_word()
            self.bit(waarde)

        elif opcode == 0x00:
            self.brk()

        elif opcode == 0xEA:
            self.nop()
    
    
    def lda(self, waarde):
        self.a = waarde

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if waarde == 0:
            zero = 1
        else:
            zero = 0

        negative = (waarde >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def lda_absolute(self, adres):
        waarde = self.memory[adres]
        self.lda(waarde)

    def ldy_absolute(self, adres):
        waarde = self.memory[adres]
        self.ldy(waarde)

    def ldy_zero_page(self, adres):
        waarde = self.memory[adres]
        self.ldy(waarde)

    def ldy_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        self.ldy(waarde)

    def ldx_zero_page_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFF
        waarde = self.memory[effectief_adres]
        self.ldx(waarde)

    def lda_zero_page(self, adres):   
        waarde = self.memory[adres]
        self.lda(waarde)

    def lda_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.lda(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def ldy_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.ldy(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def lda_absolute_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.lda(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def ldx_absolute(self, adres):
        waarde = self.memory[adres]
        self.ldx(waarde)

    def ldx_zero_page(self, adres):
        waarde = self.memory[adres]
        self.ldx(waarde)

    def ldx_absolute_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.ldx(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def lda_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        self.lda(waarde)

    def lda_indirect_y(self, adres):
        basis_adres = (self.lees_adres(adres))
        effectief_adres = (basis_adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.lda(waarde)

        if self.page_crossed(basis_adres, effectief_adres):
            self.cycles += 1

    def lda_indirect_x(self, adres):
        pointer_adres = (adres + self.x) & 0xFF
        effectief_adres = self.lees_adres(pointer_adres)
        waarde = self.memory[effectief_adres]
        self.lda(waarde)

    def sta_indirect_x(self, adres):
        pointer_adres = (adres + self.x) & 0xFF
        effectief_adres = self.lees_adres(pointer_adres) & 0xFFFF
        self.memory[effectief_adres] = self.a

    def sta_indirect_y(self, adres):
        effectief_adres = (self.lees_adres(adres) + self.y) & 0xFFFF
        self.memory[effectief_adres] = self.a

    def sta_absolute(self, adres):
        self.memory[adres] = self.a

    def sta_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        self.memory[effectief_adres] = self.a

    def sta_absolute_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFFFF
        self.memory[effectief_adres] = self.a

    def sta_zero_page(self, adres):
        self.memory[adres] = self.a

    def sta_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        self.memory[effectief_adres] = self.a

    def stx_absolute(self, adres):
        self.memory[adres] = self.x

    def sty_absolute(self, adres):
        self.memory[adres] = self.y

    def stx_zero_page(self, adres):
        self.memory[adres] = self.x

    def sty_zero_page(self, adres):
        self.memory[adres] = self.y

    def stx_zero_page_y(self, adres):
        effectieve_adres = (adres + self.y) & 0xFF
        self.memory[effectieve_adres] = self.x

    def sty_zero_page_x(self, adres):
        effectieve_adres = (adres + self.x) & 0xFF
        self.memory[effectieve_adres] = self.y

    def cmp(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.a - waarde == 0:
            zero = 1
        else:
            zero = 0

        if self.a >= waarde:
            carry = 1
        else:
            carry = 0

        resultaat = (self.a - waarde) & 0xFF
        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def cmp_zero_page(self, adres):
        waarde = self.memory[adres]
        self.cmp(waarde)

    def cmp_zero_page_x(self, adres):
        effectieve_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectieve_adres]
        self.cmp(waarde)

    def cmp_absolute(self, adres):
        waarde = self.memory[adres]
        self.cmp(waarde)

    def cmp_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.cmp(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def cmp_absolute_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.cmp(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def cmp_indirect_y(self, adres):
        basis_adres = self.lees_adres(adres)
        effectief_adres = (self.lees_adres(adres) + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.cmp(waarde)

        if self.page_crossed(basis_adres, effectief_adres):
            self.cycles += 1

    def cmp_indirect_x(self, adres):
        pointer_adres = (adres + self.x) & 0xFF
        effectief_adres = self.lees_adres(pointer_adres) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.cmp(waarde)


    def cpx(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.x - waarde == 0:
            zero = 1
        else:
            zero = 0

        if self.x >= waarde:
            carry = 1
        else:
            carry = 0

        resultaat = (self.x - waarde) & 0xFF
        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def cpx_zero_page(self, adres):
        waarde = self.memory[adres]
        self.cpx(waarde)

    def cpx_absolute(self, adres):
        waarde = self.memory[adres]
        self.cpx(waarde)

    def cpy(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.y - waarde == 0:
            zero = 1
        else:
            zero = 0

        if self.y >= waarde:
            carry = 1
        else:
            carry = 0

        resultaat = (self.y - waarde) & 0xFF
        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def cpy_zero_page(self, adres):
        waarde = self.memory[adres]
        self.cpy(waarde)

    def cpy_absolute(self, adres):
        waarde = self.memory[adres]
        self.cpy(waarde)

    def ldx(self, waarde):
        self.x = waarde

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if waarde == 0:
            zero = 1
        else:
            zero = 0

        negative = (waarde >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def ldy(self, waarde):
        self.y = waarde

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if waarde == 0:
            zero = 1
        else:
            zero = 0

        negative = (waarde >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def inx(self):
        self.x = (self.x + 1) & 0xFF

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.x == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.x >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def iny(self):
        self.y = (self.y + 1) & 0xFF

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.y == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.y >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def tax(self):
        self.x = self.a

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.x == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.x >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def tay(self):
        self.y = self.a

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.y == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.y >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def txa(self):
        self.a = self.x

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.a == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.a >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def tya(self):
        self.a = self.y

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.a == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.a >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def and_(self, waarde):
        resultaat = test_alu.alu("AND", self.a, waarde)[0]

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.a = resultaat

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def and_zero_page(self, adres):
        waarde = self.memory[adres]
        self.and_(waarde)

    def and_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        self.and_(waarde)

    def and_absolute(self, adres):
        waarde = self.memory[adres]
        self.and_(waarde)

    def and_absolute_x(self, adres):
        effectief_adres = (adres + self.x)  & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.and_(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def and_absolute_y(self, adres):
        effectief_adres = (adres + self.y)  & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.and_(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def and_indirect_x(self, adres):
        pointer_adres = (adres + self.x) & 0xFF
        effectief_adres = self.lees_adres(pointer_adres) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.and_(waarde)

    def and_indirect_y(self, adres):
        basis_adres = (self.lees_adres(adres))
        effectief_adres = (basis_adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.and_(waarde)

        if self.page_crossed(basis_adres, effectief_adres):
            self.cycles += 1

    def ora(self, waarde):
        resultaat = test_alu.alu("OR", self.a, waarde)[0]

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.a = resultaat

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def ora_zero_page(self, adres):
        waarde = self.memory[adres]
        self.ora(waarde)

    def ora_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        self.ora(waarde)

    def ora_absolute(self, adres):
        waarde = self.memory[adres]
        self.ora(waarde)

    def ora_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.ora(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def ora_absolute_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.ora(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def ora_indirect_x(self, adres):
        pointer_adres = (adres + self.x) & 0xFF
        effectief_adres = self.lees_adres(pointer_adres) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.ora(waarde)

    def ora_indirect_y(self, adres):
        basis_adres = self.lees_adres(adres)
        effectief_adres = (basis_adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.ora(waarde)

        if self.page_crossed(basis_adres, effectief_adres):
            self.cycles += 1
        
    def eor(self, waarde):
        resultaat = test_alu.alu("XOR", self.a, waarde)[0]

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.a = resultaat

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def eor_zero_page(self, adres):
        waarde = self.memory[adres]
        self.eor(waarde)

    def eor_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        self.eor(waarde)

    def eor_absolute(self, adres):
        waarde = self.memory[adres]
        self.eor(waarde)

    def eor_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.eor(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def eor_absolute_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.eor(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def eor_indirect_x(self, adres):
        pointer_adres = (adres + self.x) & 0xFF
        effectief_adres = self.lees_adres(pointer_adres) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.eor(waarde)

    def eor_indirect_y(self, adres):
        basis_adres = self.lees_adres(adres)
        effectief_adres = (self.lees_adres(adres) + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.eor(waarde)

        if self.page_crossed(basis_adres, effectief_adres):
            self.cycles += 1

    def asl(self):
        resultaat = self.asl_waarde(self.a)
        self.a = resultaat

    def asl_zero_page(self, adres):
        waarde = self.memory[adres]
        resultaat = self.asl_waarde(waarde)
        self.memory[adres] = resultaat

    def asl_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        resultaat = self.asl_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def asl_absolute(self, adres):
        waarde = self.memory[adres]
        resultaat = self.asl_waarde(waarde)
        self.memory[adres] = resultaat

    def asl_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        resultaat = self.asl_waarde(waarde)
        self.memory[effectief_adres] = resultaat
        
    def asl_waarde(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        resultaat, carry, _, _, _ = test_alu.alu("SHL", waarde, 0)

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

        return resultaat

    def lsr(self):
        resultaat = self.lsr_waarde(self.a)
        self.a = resultaat

    def lsr_zero_page(self, adres):
        waarde = self.memory[adres]
        resultaat = self.lsr_waarde(waarde)
        self.memory[adres] = resultaat

    def lsr_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        resultaat = self.lsr_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def lsr_absolute(self, adres):
        waarde = self.memory[adres]
        resultaat = self.lsr_waarde(waarde)
        self.memory[adres] = resultaat

    def lsr_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        resultaat = self.lsr_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def lsr_waarde(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)
        
        resultaat, carry, _, _, _ = test_alu.alu("SHR", waarde, 0)

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = 0

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

        return resultaat

    def rol(self):
        resultaat = self.rol_waarde(self.a)
        self.a = resultaat

    def rol_zero_page(self, adres):
        waarde = self.memory[adres]
        resultaat = self.rol_waarde(waarde)
        self.memory[adres] = resultaat

    def rol_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        resultaat = self.rol_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def rol_absolute(self, adres):
        waarde = self.memory[adres]
        resultaat = self.rol_waarde(waarde)
        self.memory[adres] = resultaat

    def rol_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        resultaat = self.rol_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def rol_waarde(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        oude_carry = carry
        nieuwe_carry = (waarde >> 7) & 1
        carry = nieuwe_carry

        resultaat = ((waarde << 1) | oude_carry) & 0xFF

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

        return resultaat

    def ror(self):
        resultaat = self.ror_waarde(self.a)
        self.a = resultaat

    def ror_zero_page(self, adres):
        waarde = self.memory[adres]
        resultaat = self.ror_waarde(waarde)
        self.memory[adres] = resultaat

    def ror_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        resultaat = self.ror_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def ror_absolute(self, adres):
        waarde = self.memory[adres]
        resultaat = self.ror_waarde(waarde)
        self.memory[adres] = resultaat

    def ror_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        resultaat = self.ror_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def ror_waarde(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        oude_carry = carry
        resultaat = (oude_carry << 7 | (waarde >> 1)) & 0xFF

        nieuwe_carry = waarde & 1
        carry = nieuwe_carry

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)   

        return resultaat

    def inc_zero_page(self, adres):
        waarde = self.memory[adres]
        resultaat = self.inc_waarde(waarde)
        self.memory[adres] = resultaat

    def inc_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        resultaat = self.inc_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def inc_absolute(self, adres):
        waarde = self.memory[adres]
        resultaat = self.inc_waarde(waarde)
        self.memory[adres] = resultaat

    def inc_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        resultaat = self.inc_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def inc_waarde(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        resultaat = (waarde + 1) & 0xFF

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

        return resultaat

    def dec_zero_page(self, adres):
        waarde = self.memory[adres]
        resultaat = self.dec_waarde(waarde)
        self.memory[adres] = resultaat

    def dec_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        resultaat = self.dec_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def dec_absolute(self, adres):
        waarde = self.memory[adres]
        resultaat = self.dec_waarde(waarde)
        self.memory[adres] = resultaat

    def dec_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        resultaat = self.dec_waarde(waarde)
        self.memory[effectief_adres] = resultaat

    def dec_waarde(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        resultaat = (waarde -1) & 0xFF

        if resultaat == 0:
            zero = 1
        else:
            zero = 0

        negative = (resultaat >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

        return resultaat

    def adc(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        resultaat = self.a + waarde + carry
        teken_a = (self.a >> 7) & 1
        self.a = resultaat & 0xFF
        carry = (resultaat >> 8) & 1

        if self.a == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.a >> 7) & 1

        teken_waarde = (waarde >> 7) & 1
        teken_resultaat = (self.a >> 7) & 1

        if teken_a == teken_waarde and teken_resultaat != teken_a:
            overflow = 1
        else:
            overflow = 0

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def adc_zero_page(self, adres):
        waarde = self.memory[adres]
        self.adc(waarde)

    def adc_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        self.adc(waarde)

    def adc_absolute(self, adres):
        waarde = self.memory[adres]
        self.adc(waarde)

    def adc_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.adc(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def adc_absolute_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.adc(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def adc_indirect_x(self, adres):
        pointer_adres = (adres + self.x) & 0xFF
        effectief_adres = self.lees_adres(pointer_adres) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.adc(waarde)

    def adc_indirect_y(self, adres):
        basis_adres = (self.lees_adres(adres))
        effectief_adres = (basis_adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.adc(waarde)

        if self.page_crossed(basis_adres, effectief_adres):
            self.cycles += 1

    def sbc(self, waarde):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)
        
        resultaat = self.a - waarde - (1 - carry)
        teken_a = (self.a >> 7) & 1

        if resultaat >= 0:
            carry = 1
        else:
            carry = 0

        self.a = resultaat & 0xFF

        if self.a == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.a >> 7) & 1

        teken_waarde = (waarde >> 7) & 1
        teken_resultaat = (self.a >> 7) & 1

        if teken_a != teken_waarde and teken_resultaat != teken_a:
            overflow = 1
        else:
            overflow = 0

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def sbc_zero_page(self, adres):
        waarde = self.memory[adres]
        self.sbc(waarde)

    def sbc_zero_page_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFF
        waarde = self.memory[effectief_adres]
        self.sbc(waarde)

    def sbc_absolute(self, adres):
        waarde = self.memory[adres]
        self.sbc(waarde)

    def sbc_absolute_x(self, adres):
        effectief_adres = (adres + self.x) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.sbc(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def sbc_absolute_y(self, adres):
        effectief_adres = (adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.sbc(waarde)

        if self.page_crossed(adres, effectief_adres):
            self.cycles += 1

    def sbc_indirect_x(self, adres):
        pointer_adres = (adres + self.x) & 0xFF
        effectief_adres = (self.lees_adres(pointer_adres)) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.sbc(waarde)

    def sbc_indirect_y(self, adres):
        basis_adres = (self.lees_adres(adres))
        effectief_adres = (basis_adres + self.y) & 0xFFFF
        waarde = self.memory[effectief_adres]
        self.sbc(waarde)

        if self.page_crossed(basis_adres, effectief_adres):
            self.cycles += 1

    def dex(self):
        self.x = (self.x - 1) & 0xFF

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.x == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.x >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def dey(self):
        self.y = (self.y - 1) & 0xFF

        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        if self.y == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.y >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def pha(self):
        adres = 0x0100 + self.sp
        self.memory[adres] = self.a
        self.sp = (self.sp - 1) & 0xFF

    def pla(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.sp = (self.sp + 1) & 0xFF
        adres = 0x0100 + self.sp
        waarde = self.memory[adres]
        self.a = waarde

        if waarde == 0:
            zero = 1
        else:
            zero = 0

        negative = (waarde >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def php(self):
        status_op_stack = self.status | 0x30
        adres = 0x0100 + self.sp
        self.memory[adres] = status_op_stack
        self.sp = (self.sp - 1) & 0xFF

    def plp(self):
        self.sp = (self.sp + 1) & 0xFF
        adres = 0x0100 + self.sp
        self.status = self.memory[adres]

        self.status = self.status & 0xEF
        self.status = self.status | 0x20

    def brk(self):
        terugkeeradres = (self.pc + 1) & 0xFFFF
        hoge_byte = (terugkeeradres >> 8) & 0xFF
        lage_byte = terugkeeradres & 0xFF

        adres = 0x0100 + self.sp
        self.memory[adres] = hoge_byte
        self.sp = (self.sp - 1) & 0xFF

        adres = 0x0100 + self.sp
        self.memory[adres] = lage_byte
        self.sp = (self.sp - 1) & 0xFF
        
        self.php()

        self.status = self.status | 0x04

        vector_lage_byte = self.memory[0xFFFE]
        vector_hoge_byte = self.memory[0xFFFF]

        self.pc = (vector_hoge_byte << 8) | vector_lage_byte

    def rti(self):
        self.sp = (self.sp + 1) & 0xFF
        adres = 0x0100 + self.sp
        self.status = self.memory[adres]

        self.status = self.status & 0xEF
        self.status = self.status | 0x20

        self.sp = (self.sp + 1) & 0xFF
        adres = 0x0100 + self.sp
        lage_byte = self.memory[adres]

        self.sp = (self.sp + 1) & 0xFF
        adres = 0x0100 + self.sp
        hoge_byte = self.memory[adres]

        terugkeeradres = (hoge_byte << 8) | lage_byte
        self.pc = terugkeeradres

    def tsx(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.x = self.sp

        if self.sp == 0:
            zero = 1
        else:
            zero = 0

        negative = (self.sp >> 7) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def txs(self):
        self.sp = self.x

    def jmp_absolute(self, adres):
        self.pc = adres

    def jmp_indirect(self, adres):
        effectief_adres = self.lees_adres_indirect(adres)
        self.pc = effectief_adres

    def jsr(self, adres):
        terugkeeradres = self.pc - 1
        hoge_byte = (terugkeeradres >> 8) & 0xFF
        lage_byte = terugkeeradres & 0xFF

        stack_adres = 0x0100 + self.sp
        self.memory[stack_adres] = hoge_byte
        self.sp = (self.sp - 1) & 0xFF

        stack_adres = 0x0100 + self.sp
        self.memory[stack_adres] = lage_byte
        self.sp = (self.sp - 1) & 0xFF

        self.pc = adres

    def rts(self):
        self.sp = (self.sp + 1) & 0xFF
        stack_adres = 0x0100 + self.sp
        lage_byte = self.memory[stack_adres]

        self.sp = (self.sp + 1) & 0xFF
        stack_adres = 0x0100 + self.sp
        hoge_byte = self.memory[stack_adres]

        terugkeeradres = (hoge_byte << 8) | lage_byte
        self.pc = terugkeeradres + 1

    def beq(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.branch(adres, zero == 1)

    def bne(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.branch(adres, zero == 0)

    def bcc(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.branch(adres, carry == 0)

    def bcs(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.branch(adres, carry == 1)

    def bmi(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.branch(adres, negative == 1)

    def bpl(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)
        
        self.branch(adres, negative == 0)

    def bvc(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        self.branch(adres, overflow == 0)

    def bvs(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)
        
        self.branch(adres, overflow == 1)

    def clc(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        carry = 0

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def sec(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        carry = 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def cli(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        interrupt_disable = 0

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def sei(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        interrupt_disable = 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def clv(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        overflow = 0

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def cld(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        decimal = 0

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def sed(self):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        decimal = 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def bit(self, adres):
        carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(self.status)

        geheugenwaarde = self.memory[adres]
        waarde = self.a & geheugenwaarde

        if waarde == 0:
            zero = 1
        else:
            zero = 0

        negative = (geheugenwaarde >> 7) & 1
        overflow = (geheugenwaarde >> 6) & 1

        self.status = test_alu.maak_status_register(carry, zero, interrupt_disable, decimal, overflow, negative)

    def nop(self):
        pass

    def voer_programma_uit(self, programma):
        self.pc = 0

        while self.pc < len(programma):

            instructie, waarde = programma[self.pc]

            if instructie == "LDA":
                self.lda(waarde)

            elif instructie == "LDA_ABSOLUTE":
                self.lda_absolute(waarde)

            elif instructie == "LDA_ABSOLUTE_X":
                self.lda_absolute_x(waarde)

            elif instructie == "LDA_ZERO_PAGE":
                self.lda_zero_page(waarde)

            elif instructie == "LDA_ZERO_PAGE_X":
                self.lda_zero_page_x(waarde)

            elif instructie == "LDA_ABSOLUTE_Y":
                self.lda_absolute_y(waarde)

            elif instructie == "LDA_INDIRECT_Y":
                self.lda_indirect_y(waarde)

            elif instructie == "LDX_ZERO_PAGE":
                self.ldx_zero_page(waarde)

            elif instructie == "STA_ABSOLUTE":
                self.sta_absolute(waarde)

            elif instructie == "STA_ABSOLUTE_X":
                self.sta_absolute_x(waarde)

            elif instructie == "STA_ABSOLUTE_Y":
                self.sta_absolute_y(waarde)

            elif instructie == "STA_INDIRECT_Y":
                self.sta_indirect_y(waarde)

            elif instructie == "STA_ZERO_PAGE_X":
                self.sta_zero_page_x(waarde)

            elif instructie == "STA_ZERO_PAGE":
                self.sta_zero_page(waarde)

            elif instructie == "STX_ABSOLUTE":
                self.stx_absolute(waarde)

            elif instructie == "STY_ABSOLUTE":
                self.sty_absolute(waarde)

            elif instructie == "STX_ZERO_PAGE":
                self.stx_zero_page(waarde)

            elif instructie == "STY_ZERO_PAGE":
                self.sty_zero_page(waarde)

            elif instructie == "STX_ZERO_PAGE_Y":
                self.stx_zero_page_y(waarde)

            elif instructie == "STY_ZERO_PAGE_X":
                self.sty_zero_page_x(waarde)

            elif instructie == "ASL":
                self.asl()

            elif instructie == "LSR":
                self.lsr()

            elif instructie == "ROL":
                self.rol()

            elif instructie == "ROR":
                self.ror()

            elif instructie == "ADC":
                self.adc(waarde)

            elif instructie == "SBC":
                self.sbc(waarde)

            elif instructie == "DEX":
                self.dex()

            elif instructie == "DEY":
                self.dey()

            elif instructie == "DEC":
                self.dec(waarde)

            elif instructie == "CMP":
                self.cmp(waarde)

            elif instructie == "CPX":
                self.cpx(waarde)

            elif instructie == "CPY":
                self.cpy(waarde)

            elif instructie == "AND_":
                self.and_(waarde)

            elif instructie == "ORA":
                self.ora(waarde)

            elif instructie == "EOR":
                self.eor(waarde)

            elif instructie == "LDX":
                self.ldx(waarde)

            elif instructie == "LDY":
                self.ldy(waarde)

            elif instructie == "JMP":
                self.pc = waarde

            elif instructie == "BEQ":
                self.beq(waarde)

            elif instructie == "BNE":
                self.bne(waarde)

            elif instructie == "BCC":
                self.bcc(waarde)

            elif instructie == "BCS":
                self.bcs(waarde)

            elif instructie == "BMI":
                self.bmi(waarde)

            elif instructie == "BPL":
                self.bpl(waarde)

            elif instructie == "BVC":
                self.bvc(waarde)

            elif instructie == "BVS":
                self.bvs(waarde)

            elif instructie == "INX":
                self.inx()

            elif instructie == "INY":
                self.iny()

            elif instructie == "TAX":
                self.tax()

            elif instructie == "TAY":
                self.tay()

            elif instructie == "TXA":
                self.txa()

            elif instructie == "TYA":
                self.tya()

            elif instructie == "PHA":
                self.pha()

            elif instructie == "PLA":
                self.pla()

            elif instructie == "PHP":
                self.php()

            elif instructie == "PLP":
                self.plp()

            elif instructie == "JSR":
                self.jsr(waarde)

            elif instructie == "RTS":
                self.rts()

            elif instructie == "CLC":
                self.clc()

            elif instructie == "SEC":
                self.sec()

            elif instructie == "CLI":
                self.cli()

            elif instructie == "SEI":
                self.sei()

            elif instructie == "CLV":
                self.clv()

            elif instructie == "CLD":
                self.cld()

            elif instructie == "SED":
                self.sed()

            elif instructie == "BIT":
                self.bit(waarde)

            elif instructie == "NOP":
                self.nop()

            if instructie not in ("JMP", "BEQ", "BNE", "RTS", "BCC", "BCS", "BMI", "BPL", "BVC", "BVS"):
                self.pc += 1
                print("Na instructie:", instructie, "| PC:", self.pc)

            if instructie == "HALT":
                break


programma = [
    ("LDA", 10),
    ("BCS", 3),
    ("LDX", 20),
    ("LDY", 30),
    ("INX", 0),
    ("INY", 0),
]

if __name__ == "__main__":
    cpu = CPU()

    cpu.pc = 0x8000
    cpu.sp = 0xFD

    cpu.memory[0x8000] = 0xEA
    cpu.memory[0x8001] = 0xEA



    cpu.status = test_alu.maak_status_register(0, 0, 0, 0, 0, 0)

    cpu.execute_instruction()

    carry, zero, interrupt_disable, decimal, overflow, negative = test_alu.lees_status_register(cpu.status)

    print("A:", bin(cpu.a))
    print("PC:", hex(cpu.pc))
    print("SP:", hex(cpu.sp))
    print("SP 0xFD:", hex(cpu.memory[0x01FD]))
    print("SP 0xFC:", hex(cpu.memory[0x01FC]))
    print("SP 0xFB:", hex(cpu.memory[0x01FB]))

    print("Carry:", carry)
    print("Zero:", zero)
    print("Interrupt_disable:", interrupt_disable)
    print("Decimal:", decimal)
    print("Overflow:", overflow)
    print("Negative:", negative)


