nilai = int(input("sebutkan nilai anda! : "))

if nilai >= 75 :
  print("kamu lulus!")
else:
  print("ULANGI LAGI!")

  
model_ai = ["gpt", "claude", "gemini"]
model_ai.append("llama")
print(model_ai[0])
print(model_ai[3])
print(len(model_ai))


numbers = [1, 2, 3, 4, 5]
for number in numbers:
  kali_dua = number*2
  print(kali_dua)