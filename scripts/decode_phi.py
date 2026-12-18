
import math

# Calculate the Golden Ratio
phi = (1 + math.sqrt(5)) / 2


# Convert one Phinary value into a decimal number
def phinary_to_decimal(phigit):

    integer, fraction = phigit.split(".")

    number = 0

    # Process digits before the decimal point
    integer = integer[::-1]

    for i, digit in enumerate(integer):
        if digit == "1":
            number += phi ** i

    # Process digits after the decimal point
    for i, digit in enumerate(fraction):
        if digit == "1":
            number += phi ** -(i + 1)

    return number


# Read the encoded data
with open("encoded_data.txt") as file:
    data = file.read().strip()


# Divide the data into 15-character chunks
phigits = [
    data[i:i + 15]
    for i in range(0, len(data), 15)
]


# Decode each chunk
decoded_characters = []

for phigit in phigits:
    decimal_value = phinary_to_decimal(phigit)

    character_code = math.ceil(decimal_value)

    decoded_characters.append(chr(character_code))


# Combine the decoded characters
result = "".join(decoded_characters)

print("Decoded message:")
print(result)
