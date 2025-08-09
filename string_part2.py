# operator dalam bentuk methods

## merubah case dari string

# merubah semua ke upper case

salam = " bray!"
print("normal = " + salam)
salam = salam.upper()
print("upper = " + salam)


# merubah semua ke lower
alay = " aku KECE ABIezzzz"
print("normal = " + alay)
alay = alay.lower()
print("lower = " + alay)

## pengececkan dengan isx method

# contoh pengecekan
salam = "sist"
apakah_lower = salam.islower() #hasilnya boolean
print(salam + " is lover = " + str(apakah_lower))
apakah_upper = salam.isupper() # hasilnya bool
print(salam + " is upper = " + str(apakah_upper))

#isalpha() <------- untuk mengecek semuanya huruf 
#isalnum() <------- huruf dan angka
#isdecimal() <------ angka saja
#isspace() <------ spasi, tab, newline \n
#istitle() <------ semua kata dimulai dengan huruf besar

judul = "It Okay Not To be Orkay"
cek_judul = judul.istitle() # hasil bool

print(judul + " is tittle = " + str(cek_judul))

## ngecek komponen startwith() endswith() <---- keren
cek_start = " Ratna Komalla".startswith("dimas")
print("start = " + str(cek_start))

cek_end = " Ratna Komalla".startswith("Ratna Komalla")
print("end = " + str(cek_end))

# penggabungan komponen join() split()
pisah = [ 'aku', 'sayang', 'kamu']
gabungan = ','.join(pisah)
print(pisah)
print(gabungan)

gabungan = ' cuahkkkk'. join(pisah)
print(gabungan)

gabungan = "akucuahkkkkssayangcuakhkkkkkamu"
print(gabungan.split("cuahkkk"))

## alokasi karakter rjust(),ljust(), center()

kanan = " suksessssssss svsv".rjust(11)
print("'"+kanan+"'")

kiri = "kiri".ljust(11,"*")
print("'"+kiri+"'")

tengah = "tengah".center(10,"-")
print("'"+tengah+"'")

# kebalikannya ___>
tengah = tengah.strip("")
print("'"+tengah+"'")