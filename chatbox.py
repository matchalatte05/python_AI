riwayat_chat =[]

print("Halo! Ketik 'keluar' buat berhenti")
while True:
  tanya = str(input("kamu : "))
  if tanya == "halo":
    print("halo juga")
  elif tanya == "apa kabar":
    print("Aku cuma program, tapi baik!")
  elif tanya == "keluar":
    break
  else:
    print("Aku belum ngerti")
  riwayat_chat.append({ "role" : "user", "content" : tanya})

for chat in riwayat_chat:
    print(chat["role"] , ":" ,chat["content"])

