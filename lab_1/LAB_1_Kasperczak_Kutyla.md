# Sprawozdanie z ćwiczenia Asemblacja de novo DNA

## Autorzy: Jonatan Kasperczak Paweł Kutyła


## Genom referencyjny i aplikacje

Numer indeksu wzięty do obliczeń: **341208**
`341208 mod 150 = 108`

Scieżka do pliku: **ftp://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/001/506/885/GCF_001506885.1_ASM150688v1/GCF_001506885.1_ASM150688v1_genomic.fna.gz**

## Generowanie odczytów

Po odpakowaniu pliku .gz uruchamiam aplikację pIRS z parametrami:
- pokrycie genomu odczytami: 50x
- średnią odległość pomiędzy sparowanymi końcami: 400 bp
- odchylenie standardowe od odległości pomiędzy sparowanymi końcami: 20
- długość odczytów: 100 bp
- współczynnik błędów podstawienia: 1%

Wykorzystane polecenie:
`docker run --rm -v /tmp:/tmp -w /tmp biocontainers/pirs:v2.0.2dfsg-8-deb_cv1 pirs simulate -x 50 -l 100 -m 400 -v 20 -e 0.01 GCF_001506885.1_ASM150688v1_genomic.fna`

Wycinek logów:
```
[pIRS] Done simulating reads from scaffold "NZ_CP010510.1 Campylobacter jejuni strain CJ677CC040 chromosome, complete genome" (length = 1640646)
[pIRS] 
[pIRS] Simulation complete (21 seconds elapsed)
[pIRS] 
[pIRS] Bases in reference sequences:    1640646
[pIRS] Read pairs simulated:            410161
[pIRS] Bases in reads:                  82032200
[pIRS] Coverage:                        50.00
[pIRS] Substitution error count:        1100927
[pIRS] Average substitution error rate: 1.342%
[pIRS] Insertion count:                 354
[pIRS] Deletion count:                  944
[pIRS] Average insertion rate:          0.00043%
[pIRS] Average deletion rate:           0.00115%
[pIRS] Average insertion length:        1.06
[pIRS] Average deletion length:         1.03
[pIRS] Fragments affected by GC bias:   8.00%
[pIRS] Bases masked by EAMSS algorithm: 0
```

## Sekcja pytań:
- Ile zostało wygenerowanych odczytów? Jakiej długości?

```
cat pirs_reads_100_400_1.fq | grep @read_400 | wc -l

410161

cat pirs_reads_100_400_2.fq | grep @read_400 | wc -l

410161

W sumie zostało wygenerowanych 820322 odczytów, każdy o długości 100 bp.
```
- Oblicz wygenerowaną głębokość pokrycia genomu odczytami. Czy wynik
jest przybliżony do zakładanego poziomu 50x?
```
Do obliczenia głębokosci pokrycia wykorzystamy:

- liczbę wygenerowanych odczytów - 820322
- długość jednego odczytu - 100
- wielkość genonu referencyjnego - 1640646

820322 * 100/1640646 = 49.9999390484
W przybliżeniu jest to bliskie pokryciu 50x

```

- W jaki sposób można znaleźć odczyty, które zawierają błędy?

```
Można to zrobić, analizując plik pirs_reads_100_400.read.info, który zawiera szczegółowe informacje o każdym odczycie, w tym o błędach substytucji, insercji oraz delecji.

Do tego wykorzystaliśmy polecenie: 

awk -F'\t' '($8 != "-" || $9 != "-" || $10 != "-") && !/^#/' pirs_reads_100_400.read.info > reads_with_errors2.txt

widzimy, że kolumny z błędami to:
8: substitutions (substytucje) — string lub -
9: insertions (insercje) — string lub -
10: deletions (delecje) — string lub -

```

- Odczytaj z wygenerowanych plików odległośći pomiędzy sparowanymi odczytami. Czy wartości zgadzają się z ustawianymi parametrami aplikacji?

```
Odległsci pomi˛edzy sparowanymi odczytami można odczytaż z pliku:  pirs_reads_100_400.insert_len.distr

# This file shows the length distribution of the simulated inserts.
# We were trying to simulate inserts with a mean length of 400 and a
# standard deviation of 20.  The actual mean is 399.498, and the actual
# standard deviation is 19.9395.


Ustawiony parametr średniej wynosi 400 bp, a odchylenie standardowe to 20.

Rzeczywiste wyniki symulacji to:

średnia długość inserta: 399,498 bp

odchylenie standardowe: 19,9395

Wartości odległości między sparowanymi końcami są zgodne z parametrami symulacji pIRS. Otrzymana średnia i odchylenie standardowe niemal idealnie pokrywają się z oczekiwaniami (400 bp ± 20 bp), co potwierdza poprawność działania symulacji.

```

## Asemblacja de novo

Uruchamiamy asemblacje de novo dla parametrów:
- wymiar grafu de Bruijn’a: 55
- długość genomu, liczba nukleotydów w badanej sekwencji DNA bakterii
- średnia odległość pomiędzy sparowanymi odczytami: 400 bp 
- odchylenie standardowe od odległości pomiędzy sparowanymi odczytami: 20
- próg wagi krawędzi w grafie de Bruijn’a: 5 (parametr -single_edge_counter_threshold)

Polecenie:

```
docker run --rm -v /tmp:/tmp -w /tmp wkusmirek/dnaasm dnaasm -assembly -k 55 -genome_length 1640646 -insert_size_mean_inward 400 -insert_size_std_dev_inward 20 -single_edge_counter_threshold 5 -i1_1 pirs_reads_100_400_1.fq -i1_2 pirs_reads_100_400_2.fq -output_file_name wynik.dnaasm
```

Logi z apikacji:
```
[2025-Nov-17 23:32:42.812083] [info] - num of sequences: 269
[2025-Nov-17 23:32:42.812146] [info] - sum: 3282648
[2025-Nov-17 23:32:42.812156] [info] - max: 279529
[2025-Nov-17 23:32:42.812169] [info] - average: 12203.152344
[2025-Nov-17 23:32:42.812180] [info] - median: 128.000000
[2025-Nov-17 23:32:42.812190] [info] - N50: 55094
```

## Sekcja pytań

- Czy suma długości wygenerowanych sekwencji jest w przybliżeniu równa
długości badanego genomu? Dlaczego?

```
Rozmiar zadanego genomu wynosi 1640646, natomiast suma długości wygenerowanych sekwencji to 3282648, co stanowi około dwukrotność oczekiwanej długości genomu.

Przyczyna tego zjawiska jest taka, że podczas sekwencjonowania uzyskuje się odczyty zarówno z nici kodującej, jak i z nici komplementarnej. Obie nici zawierają tę samą informację genetyczną, jednak sekwencjonowane są oddzielnie. W efekcie suma długości wszystkich wygenerowanych sekwencji wynosi około dwukrotność rzeczywistej długości genomu.
```

- Czy plik z sekwencjami wynikowymi jest w formacie FASTA czy FASTQ?

```
Plik wynikowy zawierający sekwencje ma format FASTA. Można to rozpoznać przede wszystkim po tym, że każda sekwencja nukleotydowa poprzedzona jest linią zaczynającą się od znaku ">", a także po rozszerzeniu pliku, które zwykle kończy się na ".fasta".
```

- Czy możliwa jest konwersja pliku w formacie FASTA na FASTQ? Jaką informacje należy wówczas sztucznie wygenerować?

```
Tak, konwersja pliku z formatu FASTA na FASTQ jest możliwa, ale wymaga dodania informacji o jakości odczytu, które w formacie FASTA nie występują.

W pliku FASTQ oprócz samej sekwencji nukleotydowej zawarte są dane o jakości każdej pozycji, wyrażone jako wartości jakości (ang. quality scores). Podczas konwersji z FASTA na FASTQ te informacje muszą zostać sztucznie wygenerowane, najczęściej przez przypisanie jednolitej (domyślnej) wartości jakości, np. odpowiadającej wysokiej wiarygodności odczytu (np. litera I oznaczająca PHRED score 40).
```

- Czy możliwa jest konwersja pliku w formacie FASTQ na FASTA? Jaka informacja przy takiej konwersji zostaje utracona?

```
Tak, możliwa jest konwersja pliku z formatu FASTQ na FASTA. Podczas takiej konwersji tracona jest informacja o jakości poszczególnych nukleotydów, która w formacie FASTQ jest zapisywana jako dodatkowe wartości jakości (quality scores).

Format FASTA zawiera wyłącznie nagłówek i sekwencję nukleotydową, natomiast FASTQ dodatkowo zawiera linię z oceną jakości dla każdego nukleotydu. W efekcie konwersja FASTQ → FASTA powoduje utratę całej warstwy informacji jakościowej, która jest kluczowa do oceny pewności i dokładności odczytu sekwencji.
```

## Sprawdzenie wyników


Weryfikację wyników za pomocą aplikacji QUAST uruchomiono poleceniem:

```
docker run --rm -it -v /tmp:/tmp -w /tmp staphb/quast:5.3.0 python /quast-5.3.0/quast.py -R GCF_001506885.1_ASM150688v1_genomic.fna wynik.dnaasm
```

Wygenerowany plik raportu:

```
quast_results/results_2025_11_17_18_35_23/report.txt
All statistics are based on contigs of size >= 500 bp, unless otherwise noted (e.g., "# contigs (>= 0 bp)" and "Total length (>= 0 bp)"
 include all contigs).

Assembly                     wynik.dnaasm
# contigs (>= 0 bp)          269         
# contigs (>= 1000 bp)       105         
# contigs (>= 5000 bp)       86          
# contigs (>= 10000 bp)      66          
# contigs (>= 25000 bp)      40          
# contigs (>= 50000 bp)      22          
Total length (>= 0 bp)       3282648     
Total length (>= 1000 bp)    3258081     
Total length (>= 5000 bp)    3194606     
Total length (>= 10000 bp)   3050827     
Total length (>= 25000 bp)   2557445     
Total length (>= 50000 bp)   1919086     
# contigs                    117         
Largest contig               279529      
Total length                 3265859     
Reference length             1640646     
GC (%)                       30.30       
Reference GC (%)             30.30       
N50                          55094       
NG50                         85827       
N90                          17906       
NG90                         59867       
auN                          88019.4     
auNG                         175210.8    
L50                          17          
LG50                         5           
L90                          58          
LG90                         15          
# misassemblies              0           
# misassembled contigs       0           
Misassembled contigs length  0           
# local misassemblies        0           
# scaffold gap ext. mis.     0           
# scaffold gap loc. mis.     0           
# unaligned mis. contigs     0           
# unaligned contigs          0 + 0 part  
Unaligned length             0           
Genome fraction (%)          99.587      
Duplication ratio            1.999       
# N's per 100 kbp            0.00        
# mismatches per 100 kbp     0.09        
# indels per 100 kbp         0.03        
Largest alignment            279529      
Total aligned length         3265732     
NA50                         55094       
NGA50                        85827       
NA90                         17906       
NGA90                        59867       
auNA                         88019.3     
auNGA                        175210.6    
LA50                         17          
LGA50                        5           
LA90                         58          
LGA90                        15  
```

## Sejcha pytań

- Czy asemblacja de novo genomu pozwoliła uzyskać satysfakcjonujące wyniki? Dlaczego?

```
Asemblacja de novo genomu dała satysfakcjonujące wyniki, co potwierdzają liczne wskaźniki jakościowe i statystyki. W raporcie z analizy wyników (quast_results/results_2025_11_17_18_35_23/report.txt) widać, że:

- nie wystąpiły poważne błędy składania, takie jak misassemblies (0 błędów),

- nie ma nieprzypisanych kontigów ani lokalnych błędów składania (wszystkie wskaźniki błędów równe zero),

- liczba drobnych niedopasowań jest bardzo niska — jedynie 0,09 mismatches na 100 tys. par zasad oraz 0,03 insercji/delecji na 100 kbp,

- pełność genomu jest wysoka, z połową genomu pokrytą na poziomie 99,6% (Genome fraction = 99,59%),
```

- Czym są translokacje w genomie? Czy aplikacja QUAST dostarcza informacji o liczbie translokacji w wynikach asemblacji de novo względem genomu
referencyjnego? Jeśli tak, to skąd mogą być takie informacje odczytane?

```
Translokacje w genomie to mutacje genetyczne polegające na przemieszczeniu fragmentu materiału genetycznego z jednego chromosomu na inny lub na inne miejsce tego samego chromosomu. Mogą one być wzajemne — gdy dwa chromosomy zamieniają się fragmentami bez utraty materiału genetycznego (translokacje zrównoważone), lub niezrównoważone — kiedy zmienia się ilość materiału (brak lub nadmiar fragmentu chromosomu), co często powoduje efekty fenotypowe.

Aplikacja QUAST dostarcza informacji o błędach asemblacji, takich jak misassemblies, inwersje czy translokacje.

W pliku: quast_results/results_2025_11_17_18_35_23/contigs_reports/misassemblies_report.txt

Assembly                     wynik.dnaasm
# misassemblies              0           
  # contig misassemblies     0           
    # c. relocations         0           
    # c. translocations      0           
    # c. inversions          0           
  # scaffold misassemblies   0           
    # s. relocations         0           
    # s. translocations      0           
    # s. inversions          0           
# misassembled contigs       0           
Misassembled contigs length  0           
# local misassemblies        0           
# scaffold gap ext. mis.     0           
# scaffold gap loc. mis.     0           
# unaligned mis. contigs     0           
# mismatches                 3           
# indels                     1           
    # indels (<= 5 bp)       0           
    # indels (> 5 bp)        1           
Indels length                127 

```

## Zadanie implementacyjne

```python
from Bio import SeqIO

def calculate_gc_content(fasta_file):
    total_length = 0
    gc_count = 0

    for record in SeqIO.parse(fasta_file, "fasta"):
        seq = record.seq.upper()
        gc_count += seq.count('G') + seq.count('C')
        total_length += len(seq)

    if total_length == 0:
        return 0
    return (gc_count / total_length) * 100

# Użycie:
fasta_path = 'GCF_001506885.1_ASM150688v1_genomic.fna'
gc_content = calculate_gc_content(fasta_path)
print(f"Zawartość GC w pliku FASTA: {gc_content:.2f}%")
```

```bash
python3 zadanie.py 
Zawartość GC w pliku FASTA: 30.30%
```
W pliku report.txt z quast wynik wynosił GC (%) 30.30. Co potwierdza działanie.


### Jak to działa:

1. Wczytywanie sekwencji FASTA

`for record in SeqIO.parse(fasta_file, "fasta"):`

Funkcja SeqIO.parse iteruje po wszystkich kontigach (rekordach) w pliku FASTA.

2. Zliczanie nukleotydów G i C

`seq = record.seq.upper()`

`gc_count += seq.count('G') + seq.count('C')`

Dla każdej sekwencji:
zamieniamy ją na wielkie litery,
zliczamy liczbę nukleotydów G i C,
dodajemy wynik do zmiennej `gc_count`, która przechowuje sumę dla całego pliku.

3. Zliczanie całkowitej długości wszystkich sekwencji

`total_length += len(seq)`

Zmienne:

len(seq) — długość pojedynczego kontigu,

total_length — suma długości wszystkich kontigów.

To oznacza, że GC będzie liczone dla całego zbioru kontigów jako jedna połączona sekwencja.

4. Wyliczenie zawartości GC

`(gc_count / total_length) * 100`

To dokładnie implementuje wzór:

$$
\text{GC} = \frac{\sum_i (G_i + C_i)}{\sum_i \text{Len}(i)} \times 100\%
$$

czyli:
licznik: łączna liczba nukleotydów G i C,

mianownik: całkowita długość wszystkich sekwencji.

Jest to pierwszy z klasycznych sposobów liczenia GC — polegający na traktowaniu wszystkich kontigów jako jednej dużej sekwencji.

