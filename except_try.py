angka_rahasia = int(7)

while True:
   try:
    tebak_angka = int(input("tebak angka : "))
    if tebak_angka == angka_rahasia:
        print("Anda benar!")
        break
    else :
        print("Salah, Coba lagi!") 
   except ValueError :
      print("HARUS ANGKA BOLO!")
      continue