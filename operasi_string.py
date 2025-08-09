# operasi dan manipulasi string

# 1. menyambung string 
nama_pertama = "dimas"
nama_tengah = "nur"
nama_akhir = "sukses"

nama_lengkap = nama_pertama + " " + nama_tengah + " " + nama_akhir
print(nama_lengkap)

# 2. menghitung panjang string
panjang = len(nama_lengkap)
print("panjang dari " + nama_lengkap + " = " + str(panjang))
 

 # 3. operator untuk string 

 # mencetak apakah ada komponen char atau string 
d = "d"
status = d in nama_lengkap
print(d + "string " + d + " ada di " + nama_lengkap + "=" + str(status))

D = "D"
status = d in nama_lengkap
print(D + "string " + d + " ada di " + nama_lengkap + "=" + str(status))

d = "d"
status = d not in nama_lengkap
print(d + "tidak ada di  " + d + " ada di " + nama_lengkap + "=" + str(status))

# mengulang string 
print("="*10)
print("pemograman")
print("="*10)

# indexing
print("index ke-1 : " + nama_lengkap[1])
print("index ke-4 : " + nama_lengkap[4])
print("index ke-(-1) : " + nama_lengkap[-1])
print("index ke-(-5) : " + nama_lengkap[-5])
print("index ke-(0:3) :" + nama_lengkap[0:3])
print("index ke-(3:7) :" + nama_lengkap[3:8])
print("index ke-(0,2,3,4,5) :" + nama_lengkap[0:11:2])


# item paling kacil
print("paling kecil : " + min(nama_lengkap))
# item paling besar 
print("paling besar : " + max(nama_lengkap))

ascii_code = ord(" ")
print("ASCII code untuk spasi adalah " + str(ascii_code))
data = 112
print("char untuk ASCII 112 adalah " + chr(data))

# 4. operator dalam bentuk method
data = " otong surotong pararotong"
jumlah = data.count("o")
print("jumlah o pada " + data + " = " + str(jumlah))

