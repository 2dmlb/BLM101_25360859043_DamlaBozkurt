#Akümülatör (Accumulator) CPU Simülatörü

# Kullanıcıdan HALT dahil komutları alan ve giriş sırasıyla bir liste döndüren fonksiyon
def get_command():
    commands = [] 

    while True:
        user_command = input("Komut giriniz: ")
        commands.append(user_command)

        if user_command == "HALT":  # HALT, yürütme aşamasında da kullanılacağı için belleğe kaydedilir.
            break

    return commands

# Program belleğindeki komutları Fetch, Decode ve Execute aşamalarıyla çalıştıran fonksiyon
def run_cpu(memory):
    pc = 0  # Program Counter (Program Sayacı): Sıradaki komutun bellekteki adresini tutan değişken
    acc = 0  # Accumulator (Akümülatör): İşlem yapılan değeri ve ara sonucu tutaran değişken

    while pc < len(memory):
        # Fetch: PC'nin gösterdiği komutu IR'ye alır ve PC'yi sonraki komuta ilerletir.
        ir = memory[pc]  # Instruction Register (Komut Yazmacı): Komutun tamamını tutan değişken
        pc += 1

        # Decode: işlem adına ve varsa sayısal operand'ına ayırır.
        parts = ir.split()
        opcode = parts[0]  # Operation Code: Yapılacak işlemi tutan değişken

        if opcode != "HALT":
            operand = int(parts[1])  # İşlemde kullanılacak değeri tutan değişken

            # Execute: Çözümlenen işlemi ACC üzerinde uygular.
            if opcode == "LOAD":
                acc = operand
            elif opcode == "ADD":
                acc += operand
            elif opcode == "SUB":
                acc -= operand
            elif opcode == "MUL":
                acc *= operand

        else:  # opcode == "HALT"
            break

        print("PC:", pc, "| Akümülatör:", acc)

# Kullanıcının komutlarını alır ve oluşturulan programı CPU simülatöründe çalıştırır.
program_memory = get_command()
run_cpu(program_memory)