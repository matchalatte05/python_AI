# hitungan = 5

# while hitungan >= 1:
#   print (hitungan)
 
#   hitungan -= 1


# rahasia = 7
# while True:
#   tebakan = int(input("tebak angka: "))
#   if tebakan == rahasia:
#     print("Anda Benar!")
#     break
#   else:
#     print("Salah, Coba Lagi!")

berapa_kali = 0
while True:
  tanya = str(input("ketik sesuatu: "))
  if tanya == "keluar":
      break
  else:
      print(tanya)

  berapa_kali += 1
print("jumlah ketikan :", berapa_kali)