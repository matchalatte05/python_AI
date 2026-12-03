# def cek_lulus(nilai):
#     if nilai >= 75:
#       return "Lulus!"
#     else:
#      return "Ulangi"

# print(cek_lulus(90))
# print(cek_lulus(40))


# daftar_token = [120,450,300,80]

# def hitung_total(daftar_token):
#     total=0
#     for token in daftar_token:
#         total=token+total
#     return(total)

# print(hitung_total(daftar_token))
    

# riwayat_chat = [
#   {"role" :"user", "content": "halo"},
#   {"role" :"assistant", "content": "hai, mau dibantu apa?"},
#   {"role" :"user", "content": "ajarin python"},
#   {"role": "assistant", "content": "oke"}
# ]

# def hitung_pesan_user(data):
#    total=0
#    for chat in data:
#       if (chat["role"])  == "user":
#          total += 1
#    return total
# print (hitung_pesan_user(riwayat_chat))      

riwayat_chat = [ 
  {"role" : "assistant", "content" : "Selamat Datang!"},
  {"role" : "user", "content" : "Buatkan saya teh!"},
  {"role" : "assistant", "content" : "Saya tidak bisa, saya hanya AI"},
  {"role" : "user", "content" : "kamu aneh!"},
]

def hitung_pesan(pesan):
  total = 0
  for chat in pesan:
    if (chat) == []:
      total += 1
  return total
print(hitung_pesan(riwayat_chat, "user"))
print(hitung_pesan(riwayat_chat, "assistant"))
