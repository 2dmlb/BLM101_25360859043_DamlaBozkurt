#Akümülatör (Accumulator) CPU Simülatörü
pc = 0  #Program Counter (Program Sayacı): Sıradaki komutun bellekteki adresini tutar.
acc = 0  #Accumulator (Akümülatör): İşlem yapılan sayıyı ve işlem sonucunu tutar.
program_memory = []  #Program Belleği: Kullanıcının girdiği komutların tutulduğu liste.

#Kullanıcıdan istenilen komutlar, bir liste içerisinde tutulur.
while True:
    command = input("Komut giriniz: ")
    program_memory.append(command)

    if command == "HALT":
        break

print(program_memory)