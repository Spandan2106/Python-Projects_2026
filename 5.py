#to take a binary integer and convert it to a decimal , octal,hexadecimal
def binary_to_decimal(binary):
    decimal = 0
    for i in range(len(binary)):
        decimal += int(binary[-(i+1)]) * (2 ** i)
    return decimal
def binary_to_octal(binary):
    decimal = binary_to_decimal(binary)
    octal = ''
    while decimal > 0:
