# Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü

BLM101 — Bilgisayar Mühendisliğine Giriş

- Ad Soyad: Damla BOZKURT
- Öğrenci Numarası: 25360859043


## Projenin Amacı

Bu projenin amacı, kullanıcıdan alınan komutların "Fetch" (Getir),
"Decode" (Çözümle) ve "Execute" (Yürüt) aşamalarıyla işlenmesini gösteren,
Python ile geliştirilmiş basit bir akümülatör tabanlı CPU simülatörü oluşturmaktır.

Kullanıcının girdiği komutlar, program belleğinde saklanır. `HALT` (Durdur) komutu girildiğinde komut girişi tamamlanır ve bellekteki komutlar sırayla çalıştırılır. Yürütme aşamasında `HALT` komutuna ulaşıldığında CPU durur.

Her komutun ardından "program sayacı" (PC) ve "akümülatör" (ACC) değerleri gösterilerek komut sırasının ve işlemlerin ara sonuçlarının takip edilmesi sağlanır.


## Kurulum ve Çalıştırma


### Gereksinimler

- Python 3
- Program Python 3.11.9 sürümüyle test edilmiştir.
- Harici kütüphane kurulumu gerektirmez.


### Çalıştırma

1. Projeyi bilgisayarınıza indirin veya Git ile klonlayın.
2. Terminali projenin ana klasöründe açın.
3. Aşağıdaki yöntemlerden birini kullanarak programı çalıştırın:

```bash
python src/main.py
```
veya
```bash
cd src
python main.py
```


## Kullanım

### Desteklenen Komutlar

| Komut | İşlevi |
| --- | --- |
| `LOAD X` | X değerini akümülatöre (ACC) yükler. |
| `ADD X` | Akümülatördeki (ACC) değere X ekler. |
| `SUB X` | Akümülatördeki (ACC) değerden X çıkarır. |
| `MUL X` | Akümülatördeki (ACC) değeri X ile çarpar. |
| `HALT` | Komut girişini tamamlar. Yürütme sırasında karşılaşıldığında CPU'yu durdurur. |

X, negatif veya pozitif bir tam sayı ya da sıfır olabilir.


### Giriş Kuralları

- Her satıra bir komut yazılır ve "Enter" tuşuyla gönderilir.
- Komut adları büyük veya küçük harfle girilebilir.
- `LOAD`, `ADD`, `SUB` ve `MUL` komutları bir tam sayı alır. Komut ile sayı arasında boşluk bırakılır.
- `HALT` komutu ek değer almaz.
- Hatalı veya eksik girişlerde uyarı gösterilir ve yeniden komut istenir.
  Hatalı giriş belleğe eklenmez; önceki geçerli komutlar korunur.
- `HALT` girildiğinde komut girişi tamamlanır ve bellekteki komutlar
  sırasıyla çalıştırılır.


### Örnek Çalıştırma

Program çalıştırıldıktan sonra aşağıdaki komutlar sırayla girilir.

```text
LOAD 10
ADD 5
SUB 3
MUL 2
HALT
```

Komutlar çalıştırıldığında aşağıdaki durum çıktıları elde edilir.

```text
PC: 1 | Akümülatör: 10
PC: 2 | Akümülatör: 15
PC: 3 | Akümülatör: 12
PC: 4 | Akümülatör: 24
PC: 5 | Akümülatör: 24
```

PC (Program Counter), "Fetch" aşamasında artırıldığı için çıktıda
işlenen komuttan sonraki bellek konumunu gösterir. Son komut
işlendiğinde PC değeri, bellekteki komut sayısına eşit olur.
`HALT` komutu akümülatörün değerini değiştirmeden yürütmeyi durdurur.


## Proje Algoritması ve Kodun Yapısı


### Program Belleği ve Yazmaçlar

Kullanıcıdan alınan geçerli komutlar, `get_command()` fonksiyonundaki
`commands` listesinde giriş sırasıyla saklanır. Fonksiyonun döndürdüğü
liste, `program_memory` değişkenine atanır ve `run_cpu(program_memory)` çağrısıyla yürütme fonksiyonuna aktarılır. Bu liste, simülatörün "program belleğini" temsil eder.

CPU yazmaçları, Python değişkenleriyle temsil edilir:

| Değişken | Temsil Ettiği Yazmaç | Görevi |
| --- | --- | --- |
| `pc` | Program Counter (Program Sayacı - PC) | Bellekten getirilecek sıradaki komutun indeksini tutar. Başlangıç değeri 0'dır. |
| `ir` | Instruction Register (Komut Yazmacı - IR) | Bellekten getirilen ve o anda işlenen komutun tamamını tutar. |
| `acc` | Accumulator (Akümülatör - ACC) | Yüklenen değeri ve aritmetik işlemlerin sonuçlarını tutar. Başlangıç değeri 0'dır. |

Bellekteki ilk komutun indeksi 0'dır. Fetch aşamasında komut `ir`
değişkenine alındıktan sonra `pc` bir artırılır. Bu nedenle ekrana
yazdırılan `pc`, işlenen komuttan sonraki bellek konumunu gösterir.
Son komuttan sonra bu değer, bellekteki komut sayısına eşit olur.


### Fonksiyonların Görevleri

#### `get_command()`

Kullanıcıdan komutları alır ve doğrular. Geçerli komutları giriş
sırasıyla bir listede saklar.

- Girişin başındaki ve sonundaki boşlukları temizler, harfleri büyütür.
- Boş girişleri, tanımsız komutları ve hatalı parametreleri kontrol eder.
- Hatalı girişlerde uyarı gösterir ve komutu listeye eklemeden yeniden giriş ister.
- Geçerli komutları `commands` listesine ekler.
- `HALT` komutunu da listeye ekleyerek giriş döngüsünü sonlandırır ve listeyi döndürür.

#### `run_cpu(memory)`

Parametre olarak aldığı komut listesini "program belleği" olarak kullanır.
Program sayacını ve akümülatörü sıfırdan başlatarak komutları bir
`while` döngüsünde sırayla çalıştırır.

- "Fetch" aşamasında sıradaki komutu bellekten alır.
- "Decode" aşamasında komutun işlem adını ve varsa sayısal değerini belirler.
- "Execute" aşamasında ilgili işlemi akümülatör üzerinde gerçekleştirir.
- Her komutun sonunda program sayacı ve akümülatör değerlerini ekrana yazdırır.
- `HALT` komutuna ulaşıldığında döngüyü sonlandırır.


### Programın Çalışma Akışı

1. `get_command()` çağrılarak kullanıcıdan komutlar alınır ve doğrulanır.
2. Kullanıcı geçerli bir `HALT` komutu girdiğinde giriş tamamlanır.
   Döndürülen komut listesi `program_memory` değişkenine atanır.
3. `run_cpu(program_memory)` çağrılarak makine döngüsü başlatılır.
   Başlangıçta `pc` ve `acc` değerleri 0 olarak ayarlanır.
4. Komutlar, `while pc < len(memory)` koşuluyla sırayla işlenir.
   Her döngüde aşağıdaki aşamalar uygulanır:

   - **Fetch (Getir):** `memory[pc]` konumundaki komut `ir`
     değişkenine alınır. Ardından `pc` bir artırılır.
   - **Decode (Çözümle):** Komut, `split()` ile parçalarına ayrılır.
     İşlem adı `opcode` değişkenine atanır. Komut `HALT` değilse
     sayısal değer tam sayıya dönüştürülerek `operand` değişkenine atanır.
   - **Execute (Yürüt):** `LOAD`, `ADD`, `SUB` veya `MUL` işlemi,
     `operand` değeri kullanılarak `acc` üzerinde gerçekleştirilir.
     Komut `HALT` ise akümülatör değiştirilmez.

5. Her komutun ardından `pc` ve `acc` değerleri ekrana yazdırılır.
6. İşlenen komut `HALT` ise `break` ile yürütme döngüsü sonlandırılır.

Aritmetik işlemler, akümülatördeki mevcut değer ile komutta verilen
sayısal değer kullanılarak gerçekleştirilir. İşlem sonucu tekrar
akümülatöre kaydedilir. Örneğin `ADD 5`, akümülatördeki mevcut değere
5 ekler ve sonucu yine akümülatörde tutar. Bu yapı, akümülatör tabanlı
mimarinin temel çalışma prensibini temsil eder.