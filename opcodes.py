OPCODE_CYCLES = {
    # LDA - Load Accumulator
    0xA9: 2,  # Immediate
    0xA5: 3,  # Zero Page
    0xAD: 4,  # Absolute
    0xB5: 4,  # Zero Page,X
    0xBD: 4,  # Absolute,X
    0xB9: 4,  # Absolute,Y
    0xA1: 6,  # Indirect,X
    0xB1: 5,  # Indirect,Y

    # LDX - Load X Register
    0xA2: 2,  # Immediate
    0xA6: 3,  # Zero Page
    0xB6: 4,  # Zero Page,Y
    0xAE: 4,  # Absolute
    0xBE: 4,  # Absolute,Y

    # LDY - Load Y Register
    0xA0: 2, # Immediate
    0xA4: 3, # Zero Page
    0xB4: 4, # Zero Page,X
    0xAC: 4, # Absolute
    0xBC: 4, # Absolute,X

    # STA - Store Accumulator
    0x85: 3, # Zero Page
    0x95: 4, # Zero Page,X
    0x8D: 4, # Absolute
    0x9D: 5, # Absolute,X
    0x99: 5, # Absolute,Y
    0x81: 6, # Indirect,X
    0x91: 6, # Indirect,Y

    # STX - Store Register X
    0x86: 3, # Zero Page
    0x96: 4, # Zero Page,Y
    0x8E: 4, # Absolute

    # STY - Store Register Y
    0x84: 3, # Zero Page
    0x94: 4, # Zero Page,X
    0x8C: 4, # Absolute

    # NOP - No Operation
    0xEA: 2,

}

print(len(OPCODE_CYCLES))