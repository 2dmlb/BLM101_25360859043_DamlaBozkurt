'''Akümülatör (Accumulator) CPU Simülatörü
Kullanıcıdan alınan komutları program belleğinde saklar ve 'HALT' girildiğinde Fetch, Decode ve Execute
aşamalarından oluşan makine döngüsünü başlatır.
LOAD, ADD, SUB ve MUL işlemlerini akümülatör üzerinde gerçekleştirir.
Her komutun sonunda program sayacı (PC) ve akümülatör (ACC) değerlerini gösterir.
Hatalı ve eksik girişlerde uyarı vererek komutun yeniden girilmesini ister.'''

# Kullanıcıdan HALT dahil komutları alan ve giriş sırasıyla bir liste döndüren fonksiyon
def get_command():
    commands = []

    print("===================================================================================")
    print("Akümülatör (Accumulator) CPU Simülatörü") 
    print("-----------------------------------------------------------------------------------")
    print("Geçerli Komutlar: LOAD X, ADD X, SUB X, MUL X, HALT            (X bir tam sayıdır.)")
    print("Her satıra bir komut giriniz. 'HALT' ile giriş tamamlanır ve komutlar çalıştırılır.")
    print("===================================================================================")

    while True:
        user_command = input("Komut giriniz: ").strip().upper()

        # Boş girişte uyarı verip yeniden komut ister.
        if user_command == "":
            print("Komut alanı boş bırakılamaz.")
            continue

        # Komut adını, parça sayısını ve gereken sayısal değeri doğrular.
        check_user_command = user_command.split()
        if check_user_command[0] in ["LOAD","ADD","SUB","MUL"]:
            if len(check_user_command) != 2:
                print("Bir komut adı ve bir sayı girilmelidir.")
                continue
            else:
                try:
                    int(check_user_command[1])
                except ValueError:
                    print("Tam sayı girilmelidir.")
                    continue
                 
        elif check_user_command[0] == "HALT":
            if len(check_user_command) != 1:
                print("'HALT' komutu ek değer almaz.")
                continue

        else:
            print("Geçerli komut girilmedi.")
            continue 

        # Doğrulanan komutu belleğe ekler; HALT giriş aşamasını sonlandırır. 
        commands.append(user_command)

        if user_command == "HALT":  # HALT, yürütme aşamasında da kullanılacağı için belleğe kaydedilir.
            break

    return commands

# Program belleğindeki komutları Fetch, Decode ve Execute aşamalarıyla çalıştıran fonksiyon
def run_cpu(memory):
    pc = 0  # Program Counter (Program Sayacı): Sıradaki komutun bellekteki adresini tutan değişken
    acc = 0  # Accumulator (Akümülatör): İşlem yapılan değeri ve ara sonucu tutan değişken

    print("\n===================================================================================")
    print("Makine Döngüsü Adımları")
    print("===================================================================================")

    while pc < len(memory):

        # Fetch: PC'nin gösterdiği komutu IR'ye alır ve PC'yi sonraki komuta ilerletir.
        ir = memory[pc]  # Instruction Register (Komut Yazmacı): Komutun tamamını tutan değişken
        pc += 1

        # Decode: işlem adına ve varsa sayısal operand'ına ayırır.
        parts = ir.split()
        opcode = parts[0]  # Operation Code (İşlem Kodu): Yapılacak işlemi tutan değişken

        if opcode != "HALT":
            operand = int(parts[1])  # Operand (İşlenen): İşlemde kullanılacak değeri tutan değişken

            # Execute: Çözümlenen işlemi ACC üzerinde uygular.
            if opcode == "LOAD":
                acc = operand
            elif opcode == "ADD":
                acc += operand
            elif opcode == "SUB":
                acc -= operand
            elif opcode == "MUL":
                acc *= operand

        print("PC:", pc, "| Akümülatör:", acc)

        if opcode == "HALT":
            break
    print("===================================================================================")

# Kullanıcının komutlarını alır ve oluşturulan programı CPU simülatöründe çalıştırır.
program_memory = get_command()
run_cpu(program_memory)