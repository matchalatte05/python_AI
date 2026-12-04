riwayat_chat =[]


print("Halo! Ketik 'keluar' buat berhenti")
while True:
  tanya = str(input("kamu : "))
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
    

