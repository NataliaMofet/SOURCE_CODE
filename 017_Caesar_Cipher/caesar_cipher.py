alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# text = input("Enter test: ").upper()
text = """QWKLWJVSQ
SDD EQ LJGMTDWK KWWEWV KG XSJ SOSQ
FGO AL DGGCK SK LZGMYZ LZWQ&#39;JW ZWJW LG KLSQ
GZ, A TWDAWNW AF QWKLWJVSQ
KMVVWFDQ
A&#39;E FGL ZSDX LZW ESF A MKWV LG TW
LZWJW&#39;K S KZSVGO ZSFYAF&#39; GNWJ EW
GZ, QWKLWJVSQ USEW KMVVWFDQ
OZQ KZW ZSV LG YG, A VGF&#39;L CFGO, KZW OGMDVF&#39;L KSQ
A KSAV KGEWLZAFY OJGFY, FGO A DGFY XGJ QWKLWJVSQ"""

for key in range(1, 26):
    result = ""
    for letter in text:
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position - key) % 26
            result = result + alphabet[new_position]
        else:
            result = result + letter
    print("Key", key, ": \n", result)