#contoh generic

nama = "dimas"
format_str = f"hello {nama}"

print(format_str)

# angka
angka = 0508040.6
format_str = f"angka = {angka}"

print(format_str)

# boolean
boolean = False
format_str = f"boolean {boolean}"

print(format_str)

# bil bulat
angka = 30
format_str = f"bil bulat {angka}"

print(format_str)

# bil ribuan
angka = 3000000
format_str = f"ribuan {angka}"

print(format_str)

# desimal 
angka = 3034.422243
format_str = f"desimal {angka:.3f}"

print(format_str)

# leading zero
angka = 3034.422243
format_str = f"desimal {angka:09.3f}"

print(format_str)

# tanda + atau -
angka_minus = -10
angka_plus = -20
format_minus = f"minus = {angka_minus:+d}"
format_plus = f"plus = {angka_plus:+.2f}"

print(format_minus)
print(format_plus)

# format persen
persentase = 0.342
format_persen = f"persen = {persentase:.2%}"

print(format_persen)

# melakukan operasi aritmatika dalam placeholder
harga = 20000
jumlah = 3

format_string = f"harga total = Rp. {harga*jumlah:,}"
print(format_string)

# format angka lain

angka = 3444
format_binary = f"binary = {bin(angka)}"
format_octal = f"octal = {oct(angka)}"
format_hex = f"hex = {hex(angka)}"

print(format_binary)
print(format_octal)
print(format_hex)