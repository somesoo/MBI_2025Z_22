# Sprawozdanie z ćwiczenia Adnotacja DNA

## Autorzy: Jonatan Kasperczak Paweł Kutyła

# 2.2 Przygotowanie danych
Numer indeksu wzięty do obliczeń: *341208*
341208 mod 150 = 108

Wybrano sekwencje o numerze 108 i zamieszczano ją w pojedynczym pliku `single_scaffold.fa`. Nastepnie plik został umieszczony w katalogu /tmp.

# 2.3 Maskowanie genomu
Maskowanie zostalo wykonane przy pomocy ponizszego polecenia
```sudo docker run -it --rm   -v /tmp:/tmp   -w /tmp   wkusmirek/repeatmasker   RepeatMasker --species arabidopsis single_scaffold.fa```
Wynik tej operacji, a wlasciwie jego koncowa czesc przedstawiono ponizej
```
Checking for E. coli insertion elements
identifying Simple Repeats in batch 1 of 3
identifying matches to arabidopsis sequences in batch 1 of 3
identifying Simple Repeats in batch 1 of 3

Checking for E. coli insertion elements
identifying Simple Repeats in batch 2 of 3
identifying matches to arabidopsis sequences in batch 2 of 3
identifying Simple Repeats in batch 2 of 3

Checking for E. coli insertion elements
identifying Simple Repeats in batch 3 of 3
identifying matches to arabidopsis sequences in batch 3 of 3
identifying Simple Repeats in batch 3 of 3
processing output: 
cycle 1 
cycle 2 
cycle 3 
cycle 4 
cycle 5 
cycle 6 
cycle 7 
cycle 8 
cycle 9 
cycle 10 
Generating output... 
masking
done
```
Sekwencja ma zamaskowane podsekwencje, ktore moga zostac zaobserwowane przez znak `N` widoczny w przetworzonym pliku
```
pawel@pawel-OMEN-by-HP-Laptop-17-cb0xxx:~/MBI_2025Z_22/lab2$ sudo cat /tmp/single_scaffold.fa.masked | grep "N"
TATTAATGCGATAAGAAATTGGGNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNGTGAAAAGATTTTTGTACTTATAGTTT
GTACTTGGCATCACATCAACCGCACAAAACTGCTGGATAAGAATGAANNN
NNNNNNNNNNNNNNNNNNNNNNNNNNAATTTGTATATTTGTTAACATGTG
AGTATCGACAGGGACATTGTCGGTATCCATAGATTCAGGTGCGGATTGAN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNTCTTTTTAGAGACAGAAGTT
GCTTCAGTTAATAGTTGTGCTGCAACACANNNNNNNNNNNNNNNNNNNNN
NNNNNNNTCCATAAGACAACTCCCTCTGATTTTTCTCTTTTTACGGAACT
TGGATGGTAAATTACGCTTATAAATATGACCCTTNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNCACTCAGTTTTTCGTAATCATTAAGAAAAA
ACATCTGAGTATGNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNATTGTAGAAAAAGTTTTAAAACAATTTTCCGTTAAGAATCGT
TTGGTTGTAAAGAAAGACTATNNNNNNNNNNNNNNNNNNNNNNNNNNNGT
AACTTACAACNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNCTATATTATTCGAATGATGACATATTTATGACCAAGTT
CTCAAAATTACATCTCGCAAGAAGGTTGCNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNACTAATAATTTGAGCTGTTGAAAATACAGCAAACAGATTCTT
GGTTAATAATATCAGTGTTTCTACGTTATATGTACGNNNNNNNNNNNNNN
NNNNNNNNNNNNNNACTGTTCAAAATTTCTAAAAAACTTAATGTGCTTTC
AAGAGCTAACAATTGTGAAGCAGAACACCAAGAGTTGAGTAGACCANNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNAA
AGGAAAAGGAAGGGTCAGTGCAGACNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNCAGGTCAGTTGAGGACACA
AGTTTGCCAATTGTGCNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNNNNNNTGTGAAAGGCGATGTGTTTTGTCTTAAA
AAGGTCATCGACATTCANNNNNNNNNNNNNNNNNNNNNNNNNNNGCATTA
CAGGATGTTTTTCTTCACTATTTGAACTCACGTGTGGCCTGGTGGATTNN
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
NNNNNNNNNNNNNNNNNAGGGTAGTAAGAGGGATCCTGGTGAAAGTAGCC
AACTNNNNNNNNNNNNNNNNNNNNNNNNNN
```


## 2.3.1 Liczba zamaskowanych nukleotydow
Przy uzyciu ponizszej komendy wyznaczylem ilosc zamaskowanych nukleotydow:
`grep -o N /tmp/single_scaffold.fa.masked | wc -l`
Wynik to 991.

## 2.3.2
Analizujac plik wynikowy masked mozna zauwazyc ze zamaksowane nukleotydy nie sa pojedynczymi elemetnami, a ciagami nukletydow.

## 2.3.3
Maskowanie sekwencji repetytywnych może wpływać na mapowanie na kilka prostych sposobów. Po pierwsze, usuwa z analizy fragmenty genomu, które powtarzają się wiele razy, więc zmniejsza liczbę błędnych dopasowań. Kiedy maper nie widzi powtórzeń, ma mniejszą szansę przypisać odczyt w złe miejsce tylko dlatego, że pasuje on do wielu lokalizacji.
Z drugiej strony takie maskowanie oznacza, że odczyty pochodzące z regionów repetytywnych często nie zmapują się wcale. Powoduje to spadek pokrycia w tych miejscach i utratę informacji o wariantach obecnych w powtórzeniach.
W praktyce daje to większą specyficzność kosztem czułości: mniej fałszywych dopasowań, ale też mniej odczytów, które w ogóle trafią na mapę. Jeśli odczyt składa się głównie z powtarzalnych motywów, to po maskowaniu zostają z niego tylko krótkie fragmenty unikalne, co może dodatkowo utrudnić dopasowanie.
Podusmowujac, mozemy dzieki tej operacji uzyskac czystsze mapowanie w regionach unikalnych, ale narazamy sie na utrate informacji z powtórzeń.


# 2.4 
stworzony plik -> (pierwsze 20 lini)

```
##gff-version 3
HDID_scaffold0000108_length%3D124930    .       contig  1       124930  .       .       .       ID=HDID_scaffold0000108_length%3D124930;Name=HDID_scaffold0000108_length%3D124930
###
HDID_scaffold0000108_length%3D124930    repeatmasker    match   119649  119717  14      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:0:1.3.0.0;Name=species:%28TTG%29n|genus:Simple_repeat;Target=species:%28TTG%29n|genus:Simple_repeat 1 69 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match_part      119649  119717  14      +       .       ID=HDID_scaffold0000108_length%3D124930:hsp:0:1.3.0.0;Parent=HDID_scaffold0000108_length%3D124930:hit:0:1.3.0.0;Target=species:%2528TTG%2529n|genus:Simple_repeat 1 69 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match   10224   10273   13      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:1:1.3.0.0;Name=species:%28TTAATAA%29n|genus:Simple_repeat;Target=species:%28TTAATAA%29n|genus:Simple_repeat 1 50 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match_part      10224   10273   13      +       .       ID=HDID_scaffold0000108_length%3D124930:hsp:1:1.3.0.0;Parent=HDID_scaffold0000108_length%3D124930:hit:1:1.3.0.0;Target=species:%2528TTAATAA%2529n|genus:Simple_repeat 1 50 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match   76272   76298   13      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:2:1.3.0.0;Name=species:%28AAC%29n|genus:Simple_repeat;Target=species:%28AAC%29n|genus:Simple_repeat 1 25 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match_part      76272   76298   13      +       .       ID=HDID_scaffold0000108_length%3D124930:hsp:2:1.3.0.0;Parent=HDID_scaffold0000108_length%3D124930:hit:2:1.3.0.0;Target=species:%2528AAC%2529n|genus:Simple_repeat 1 25 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match   44585   44620   12      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:3:1.3.0.0;Name=species:%28TTTTCA%29n|genus:Simple_repeat;Target=species:%28TTTTCA%29n|genus:Simple_repeat 1 36 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match_part      44585   44620   12      +       .       ID=HDID_scaffold0000108_length%3D124930:hsp:3:1.3.0.0;Parent=HDID_scaffold0000108_length%3D124930:hit:3:1.3.0.0;Target=species:%2528TTTTCA%2529n|genus:Simple_repeat 1 36 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match   77261   77312   21      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:4:1.3.0.0;Name=species:%28ATTTGAA%29n|genus:Simple_repeat;Target=species:%28ATTTGAA%29n|genus:Simple_repeat 1 53 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match_part      77261   77312   21      +       .       ID=HDID_scaffold0000108_length%3D124930:hsp:4:1.3.0.0;Parent=HDID_scaffold0000108_length%3D124930:hit:4:1.3.0.0;Target=species:%2528ATTTGAA%2529n|genus:Simple_repeat 1 53 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match   81887   81914   13      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:5:1.3.0.0;Name=species:%28TTAATA%29n|genus:Simple_repeat;Target=species:%28TTAATA%29n|genus:Simple_repeat 1 31 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match_part      81887   81914   13      +       .       ID=HDID_scaffold0000108_length%3D124930:hsp:5:1.3.0.0;Parent=HDID_scaffold0000108_length%3D124930:hit:5:1.3.0.0;Target=species:%2528TTAATA%2529n|genus:Simple_repeat 1 31 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match   23848   23876   12      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:6:1.3.0.0;Name=species:A-rich|genus:Low_complexity;Target=species:A-rich|genus:Low_complexity 1 29 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match_part      23848   23876   12      +       .       ID=HDID_scaffold0000108_length%3D124930:hsp:6:1.3.0.0;Parent=HDID_scaffold0000108_length%3D124930:hit:6:1.3.0.0;Target=species:A-rich|genus:Low_complexity 1 29 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match   43030   43057   12      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:7:1.3.0.0;Name=species:A-rich|genus:Low_complexity;Target=species:A-rich|genus:Low_complexity 1 27 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match_part      43030   43057   12      +       .       ID=HDID_scaffold0000108_length%3D124930:hsp:7:1.3.0.0;Parent=HDID_scaffold0000108_length%3D124930:hit:7:1.3.0.0;Target=species:A-rich|genus:Low_complexity 1 27 +
HDID_scaffold0000108_length%3D124930    repeatmasker    match   45714   45758   12      +       .       ID=HDID_scaffold0000108_length%3D124930:hit:8:1.3.0.0;Name=species:%28TTACTA%29n|genus:Simple_repeat;Target=species:%28TTACTA%29n|genus:Simple_repeat 1 49 +
```



## 2.4.1

Plik .gff zapisuje adnotacje dotyczące sekwencji genomowej.
Każdy wiersz mówi o: 
- nazwie sekwencji,
- źródle adnotacji (-> repeatmasker,
- typie elementu np. match, match_part,
- pozycji w genomie,
- orientacji (+/-),
- id elementu i ewentualnie rodzicu,
- rodzaju znalezionego powtórzenia np. „Simple_repeat”, „Low_complexity”,

## 2.4.2
Do uzyskania liczby zdarzen typu expressed_sequeunce_match i protein_match wykorzystano polecenia:

`cat HDID_scaffold0000108_length\=124930.gff | grep expressed_sequence_match | wc -l` -> wynik to 18

`cat HDID_scaffold0000108_length\=124930.gff | grep protein_match | wc -l` -> wynik to 31

expressed_sequence_match - pokazuje miejsca w genomie, do których pasują sekwencje pochodzące z RNA, czyli takie, które faktycznie są przepisywane w komórce.
protein_match - oznacza dopasowanie znanych sekwencji białkowych do genomu. Pozwala zauwazyc, gdzie w genomie znajdują się fragmenty, które mogą kodować białka podobne do już opisanych.


# 2.5
Znaleziono fragment przy uzyciu komendy 
```
pawel@pawel-OMEN-by-HP-Laptop-17-cb0xxx:/tmp/single_scaffold.maker.output/single_scaffold_datastore/81/5C/HDID_scaffold0000108_length=124930$ grep "expressed_sequence_match" HDID_scaffold0000108_length=124930.gff
HDID_scaffold0000108_length%3D124930    blastn  expressed_sequence_match        925     6116    372     -       .       ID=HDID_scaffold0000108_length%3D124930:hit:19:3.2.0.0;Name=HDID_0000781001-mRNA-1
```
![Alt text](image.png)


Organizmy z najbardziej podobnymi sekwencjami:
- VDL60126.1 	Hymenolepis diminuta 
- VUZ50370.1 	Hymenolepis diminuta
- VUZ50369.1 	Hymenolepis diminuta
- KAM3184710.1 	Hymenolepis weldensis
- VDO11457.1 	Rodentolepis nana
Dokladniejsze metryki zostaly przedstawione na zrzucie ekranu

## 2.5.1
E-value w BLASTie pokazuje, jak bardzo wynik dopasowania może pojawić się przypadkowo. Im mniejsza wartość E, tym bardziej pewne jest, że sekwencja naprawdę jest podobna do tej w bazie danych, a nie tylko losowo. Na przykład E-value 1e-50 oznacza bardzo wysokie prawdopodobieństwo prawdziwego podobieństwa, a E-value 0.1 może oznaczać, że dopasowanie mogło się pojawić przypadkowo. Generalnie patrzymy na E-value razem z procentem identyczności, żeby ocenić, czy znalezione sekwencje naprawdę są homologiczne.

## 2.5.2
Lista pokazuje, że najbliższe dopasowania do badanej sekwencji pochodzą głównie od tego samego gatunku, czyli Hymenolepis diminuta. To potwierdza, że sekwencja naprawdę należy do tego tasiemca. Kolejne wyniki są od blisko spokrewnionych gatunków: Hymenolepis weldensis i Rodentolepis nana, co sugeruje, że mają podobne geny, ale są mniej identyczne niż u H. diminuta.


## 3
```

from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

class ProteinToRNAConverter:
    aa_to_codon = {
        "A": "GCU", "R": "CGU", "N": "AAU", "D": "GAU", "C": "UGU",
        "Q": "CAA", "E": "GAA", "G": "GGU", "H": "CAU", "I": "AUU",
        "L": "UUA", "K": "AAA", "M": "AUG", "F": "UUU", "P": "CCU",
        "S": "UCU", "T": "ACU", "W": "UGG", "Y": "UAU", "V": "GUU",
        "*": "UAA"
    }

    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file
        self.rna_records = []

    def read_protein_fasta(self):
        self.protein_records = list(SeqIO.parse(self.input_file, "fasta"))

    def convert_to_rna(self):
        for record in self.protein_records:
            rna_seq = "".join([self.aa_to_codon.get(aa, "NNN") for aa in str(record.seq)])
            rna_record = SeqRecord(Seq(rna_seq), id=record.id, description=record.description)
            self.rna_records.append(rna_record)

    def write_rna_fasta(self):
        SeqIO.write(self.rna_records, self.output_file, "fasta")
        print(f"Saved {len(self.rna_records)} RNA  sequences to file {self.output_file}")

    def run(self):
        self.read_protein_fasta()
        self.convert_to_rna()
        self.write_rna_fasta()


if __name__ == "__main__":
    converter = ProteinToRNAConverter("hymenolepis_diminuta.PRJEB507.WBPS10.protein.fa", "rna_sequences.fa")
    converter.run()



```

Wyniki dzialania skryptu:

```
pawel@pawel-OMEN-by-HP-Laptop-17-cb0xxx:~/MBI_2025Z_22/lab2$ head -10 hymenolepis_diminuta.PRJEB507.WBPS10.protein.fa
>HDID_0000000001-mRNA-1 transcript=HDID_0000000001-mRNA-1 gene=HDID_0000000001
MPISVRQFLVVMLFGATLALASFSPESAKEHLEERMLEEDENFDGPGEFIGELGFGVPYI
KKNANFWKKSRFWKRANPQFWKRGGSRFW
>HDID_0000000101-mRNA-1 transcript=HDID_0000000101-mRNA-1 gene=HDID_0000000101
MGCPPAPLVDIHLLPPTTLGSFHDTVCRCGGQTVFHFDNLFDRTVAFMEKPLRTTLRIFL
VELDSKLMSNTVLNAFCLEFRLWKPSQKISCDSLPPHCDWLMSVRPRQPPGGLQGGWKDK
PMALSRLFEKGFSLFERPLFIRQLLFKRSLLKTQIVFIIWFGGLCPPQI
>HDID_0000000201-mRNA-1 transcript=HDID_0000000201-mRNA-1 gene=HDID_0000000201
MREYKLVVLGSGGVGKSALTVQFVQSIFVEKYDPTIEDSYRKQIEVDGQQCMLEILDTAG
TEQFTAMRDLYMKNGQGFVLCYSITSQSTFNDLADLYEQILRVKDTQEVPLVLVGNKCDL
pawel@pawel-OMEN-by-HP-Laptop-17-cb0xxx:~/MBI_2025Z_22/lab2$ python3 protein_to_rna.py 
Saved 11271 RNA  sequences to file rna_sequences.fa
pawel@pawel-OMEN-by-HP-Laptop-17-cb0xxx:~/MBI_2025Z_22/lab2$ head -10 rna_sequences.fa
>HDID_0000000001-mRNA-1 transcript=HDID_0000000001-mRNA-1 gene=HDID_0000000001
AUGCCUAUUUCUGUUCGUCAAUUUUUAGUUGUUAUGUUAUUUGGUGCUACUUUAGCUUUA
GCUUCUUUUUCUCCUGAAUCUGCUAAAGAACAUUUAGAAGAACGUAUGUUAGAAGAAGAU
GAAAAUUUUGAUGGUCCUGGUGAAUUUAUUGGUGAAUUAGGUUUUGGUGUUCCUUAUAUU
AAAAAAAAUGCUAAUUUUUGGAAAAAAUCUCGUUUUUGGAAACGUGCUAAUCCUCAAUUU
UGGAAACGUGGUGGUUCUCGUUUUUGG
>HDID_0000000101-mRNA-1 transcript=HDID_0000000101-mRNA-1 gene=HDID_0000000101
AUGGGUUGUCCUCCUGCUCCUUUAGUUGAUAUUCAUUUAUUACCUCCUACUACUUUAGGU
UCUUUUCAUGAUACUGUUUGUCGUUGUGGUGGUCAAACUGUUUUUCAUUUUGAUAAUUUA
UUUGAUCGUACUGUUGCUUUUAUGGAAAAACCUUUACGUACUACUUUACGUAUUUUUUUA
```


