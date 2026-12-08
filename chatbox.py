riwayat_chat =[]
def hitung_pesan(pesan,role_dicari):
  jumlah = 0
  for chat in pesan:
   if chat["role"] == role_dicari:
        jumlah += 1
  return jumlah

print("Halo! Ketik 'keluar' buat berhenti")
while True:
  tanya = str(input("kamu : ")).lower()
  if tanya == "halo":
    balasan = "halo juga"
    
  elif tanya == "apa kabar":
    balasan = "Aku cuma program, tapi baik"
    
  elif tanya == "keluar":
    break
  else:
    balasan = "Aku belum ngerti" 
    
  print(balasan)
  riwayat_chat.append({ "role" : "user", "content" : tanya})
  riwayat_chat.append({ "role" : "assistant", "content" : balasan})

for chat in riwayat_chat:
    print(chat["role"] , ":" ,chat["content"])
    
print("jumlah pesan : " , (hitung_pesan(riwayat_chat,"user")))
