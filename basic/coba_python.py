

murid = int(input("jumblah murid"))
biaya = int(input("Masukkan biaya per murid: "))
total_pemasukan = murid*biaya

print(total_pemasukan)

if total_pemasukan >= 100000:
  print("target tercapai")
else:
  print("belum tercapai")