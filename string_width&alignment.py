# data 

data_nama = "Dimas nur"
data_umur = 20
data_tinggi = 170.2
data_nomor_sepatu = 49
data_gendre = "pria"

# string standar
data_string = f"nama = {data_nama}, umur = {data_umur}, tinggi = {data_tinggi}, sepatu = {data_nomor_sepatu}"
print(7*"="+"data string"+7*"=") #bikin baris sama dengan
print(data_string)

# string multiline (dengan menggunakan enter, newline, \n)
data_string = f"nama = {data_nama}, \numur = {data_umur}, \ntinggi = {data_tinggi}, \nsepatu = {data_nomor_sepatu}"
print("\n"+7*"="+"data string"+7*"=") #bikin baris sama dengan
print(data_string)

# string multi;ine (kutip trplets)
data_string = f"""nama = {data_nama}
umur = {data_umur}  
tinggi = {data_tinggi}
sepatu = {data_nomor_sepatu}
kelamin = {data_gendre}
"""
print("\n"+7*"="+"data string"+7*"=") #bikin baris sama dengan
print(data_string)

# mengatur lebar 
data_string = f"""
nama   = {data_nama}
nama   = {data_nama:>20}
umur   = {data_umur:>6}
tinggi = {data_tinggi:>11}
sepatu = {data_nomor_sepatu}
gendre = {data_gendre:>11}

"""
print("\n"+7*"="+"data string"+7*"=") #bikin baris sama dengan
print(data_string)
