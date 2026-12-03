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


