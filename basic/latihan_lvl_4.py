riwayat_chat = [
  {"role" :"user", "content": "halo"},
  {"role" :"assistant", "content": "hai, mau dibantu apa?"},
  {"role" :"user", "content": "ajarin python"},
  {"role": "assistant", "content": "oke"}
]
for chat in riwayat_chat:
  if (chat["role"]) == "user":
    print(chat["content"])
    



for chat in riwayat_chat:
  print(chat["role"], ":" , chat["content"])












ai_chat = [
  {"role" : "ai", "chat" : "halo, selamat datang!"},
  {"role" : "user", "chat" : "kamu siapa?"},
  {"role" : "ai", "chat" : "saya assistent pribadi kamu"},
  {"role" : "user", "chat" : "oiya kah, sebutkan nama anda!"},
  {"role" : "ai", "chat" : "saya belum punya nama tuan"},
  {"role" : "user", "chat" : "sekarang nama kamu delynn"},
  {"role" : "ai", "chat" : "siap tuan!"},
]

for chat in ai_chat:
  if chat["role"] == "ai":
    print (chat["chat"])