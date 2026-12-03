daftar_murid = [
  {"nama" : "Ahmad", "biaya" : 100000},
  {"nama" : "Budi", "biaya" : 75000},
  {"nama" : "Citra", "biaya" : 150000},
  {"nama" : "Dodi", "biaya" : 500000},
]

# for murid in daftar_murid:
#   print (murid ["nama"])

# total = 0

# for murid in daftar_murid:
#   total = total + murid ["biaya"]
#   print (murid["nama"], "total sekarang :" ,total)

# print ("total keseluruhan :" ,total)

def hitung_total(data):
  total = 0
  for murid in data :
    total = total + murid["biaya"]

  return total

hasil = hitung_total(daftar_murid)
print("Total keseluruhan:", hasil)

if hasil >= 300000:
  print("Target Tercapai")
else:
  print("Target Belum Tercapai")

