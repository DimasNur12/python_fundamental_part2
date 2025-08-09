# Pengantar
data = " ini adalah dimas"
print(data)
print(type(data))

# 1. cara membuat string
data = ' menggunakan single quote'
print(data)

data = "menggunkan double quote"
print(data)

print('"halo, apa kabar?"')
print("'halo, apa kabar?'")
print("ini adalah hari jum'at")

# 2. menggunkan tanda \

# membuat tanda ini menjadi string
print('hari ini adalah jum\'at')
print('g\'day, isn\'t it?')

# backlash
print("c:\\user\\dimas")

# tab
print("ucup\t\t\t\totong,  jadi jauhan pisan")

# backspace
print("ucup \botong, jadi deketan")

# newline
print("baris pertama.\nbaris kedua.") # lr -> line feed -> unix, macos, linux
print("baris pertama.\rbaris kedua.") # crv-> carriage return -> commodore. acorn, lisp
print("baris pertama.\r\nbaris kedua.") # crlf -> line feed carriage return -> dipakai oleh windows

# 3. string literal  atau raw

# hati-hati
print('c:\new folder')

# menggunakan raw
print(r'c:\new folder')

# multine string
print("""
    nama :  dimas 
    kelas : MI  
      """)

# multiline literal string dan raw
print(r"""
    nama :  dimas 
    kelas : MI \00226006 
    www.sukses30.com/newID
      """)