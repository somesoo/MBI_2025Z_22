# Laboratorium 3 - Resekwencjonowanie genomu człowieka

## Autorzy Kasperczak Jonatan, Kutyła Paweł

## Wstęp
Zainstalowano narzędzia `bwa`, `samtools` i `bfctools`. Program `IGV`, pobrano dane.
## Mapowanie
Wykonując polecenia z instrukcji otrzymano zestaw plików:
- chr1.fa
- chr1.fa.amb
- chr1.fa.ann
- chr1.fa.bwt
- chr1.fa.fai
- chr1.fa.pac
- chr1.fa.sa
- coriell_chr1.bam
- coriell_chr1.bam.bai
- coriell_chr1.bcf
- coriell_chr1.fq
- coriell_chr1.sam


### Zawartość pliku SAM
```
head -10 coriell_chr1.sam 
@SQ	SN:chr1	LN:249250621
@HD	VN:1.5	SO:unsorted	GO:query
@PG	ID:bwa	PN:bwa	VN:0.7.18-r1243-dirty	CL:bwa mem -t 4 /data/chr1.fa /data/coriell_chr1.fq -o /data/coriell_chr1.sam
M01956:55:000000000-BDTHK:1:2114:23661:3523	16	chr1	14083	60	73M	*	0	0	CAACCACTTGAGCAAACTCCAAGACATCTTCTACCCCAACACCAGCAATTGTGCCAAGGGCCATTAGGCTCTC	GEFCGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGFGGGGGGGGGGGGGGGGGGGGGGGGGGGCCCCC	NM:i:0	MD:Z:73	AS:i:73	XS:i:0
M01956:55:000000000-BDTHK:1:1112:29336:15225	0	chr1	17434	60	76M	*	0	0	ACATCATCAGGGGCACAGCGTGCACTGTGGGGTCCCAGGCCTCCCGAGCCGAGCCACCCGTCACCCCCTGGCTCCT	CC<-AFEFG<E<CF+FGG@F;@F8FG8CFFGEC;CFFFCEBFE@C@@:FGCGC+C<FDEGCCF:FCGFGCGGFFGG	NM:i:0	MD:Z:76	AS:i:76	XS:i:0
M01956:55:000000000-BDTHK:1:1112:29336:15225	16	chr1	17620	60	75M	*	0	0	GTTGAAGAGCAGCAAGGAGCTGACAGAGCTGATGTTGCTGGGAAGACCCCCAAGTCCCTCTTCTGCATCGTCCTC	FEFDFFAC<GGDGGFGF<CFA<GGGGFGGGGGGGGGGGGECGGGGGGGGGFFFGCCGGGGGGGGGGGGGF9AA-<	NM:i:0	MD:Z:75	AS:i:75	XS:i:0
M01956:55:000000000-BDTHK:1:2117:6824:15111	0	chr1	19244	60	76M	*	0	0	TCCACGTGCAGAGCAGCCTCAGCACTCACCGGGCACGAGCGAGCCTGTGTGGTGCGCAGGGATGAGAAGGCAGAGG	CCCCCGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG	NM:i:0	MD:Z:76	AS:i:76	XS:i:0
M01956:55:000000000-BDTHK:1:2117:6824:15111	16	chr1	19319	60	76M	*	0	0	GCGCGACTGGGGTTCATGAGGAAGGGCAGGAGGAGGGTGTGGGATGGTGGAGGGGTTTGAGAAGGCAGAGGCGCGA	GGGGGGECGEGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGCCCCC	NM:i:0	MD:Z:76	AS:i:76	XS:i:0
M01956:55:000000000-BDTHK:1:2106:12104:23462	0	chr1	20941	60	76M	*	0	0	TAATTTGCCAGGAGCTCACCTGCCTGCGTCACTGGGCACAGACGCCAGTGAGGCCAGAGGCCGGGCTGTGCTGGGG	CCCCCGCCDFF@F,DFGFGFC8@FCFGGGDEDGDFFFFEGFF<:FFCFE<FFFGGFFF8FGFEGEEGCGF99<@CF	NM:i:0	MD:Z:76	AS:i:76	XS:i:0
M01956:55:000000000-BDTHK:1:2106:12104:23462	16	chr1	21161	60	76M	*	0	0	AGTGCCACAGGAGGGGCAAGTGGAGGAGGAGAGGTGGCGGTGCTCCCCACTCCACTGCCAGTCGTCACTGGCTCTC	GGGFFGGGGGCDDF6,GFAGGEGGGGGGGEFAGGGGGGGGFF@CCF,<EGF8GGGGGF@CEGDGGGGGFFGCCCCC	NM:i:0	MD:Z:76	AS:i:76	XS:i:0
```
### Jaka jest typowa długość odczytów?
75/76

### Jak jest różnica w wielkości plików FASTQ, BAM, SAM?
fq - zawiera surowy odczyt
SAM - format tekstowy, dużo danych. Zawiera odczyty i informacje o dopasowaniu do genomu referencyjnego
BAM - Skompresowany format SAM w formie binarnej. Szybki do przetwarzania

**fq - 55 MB**

**SAM - 73 MB**

**BAM - 14 MB**

## Wizualizacja w programie IGV
* Jaka jest pozycja tego wariantu?

`Pozycja danego wariantu to 156499969.`
* Ile odczytów wskazuje na wariant a ile na referencje?

`Wszystkie 187 odczytów wskazuje na wariant. ˙Zaden z odczytów nie wskazuje na referencje.`
* Czy jest to wariant homo czy heterozygotyczny?

`Wynik ten potwierdza fakt, i˙z dany wariant jest homozygotyczny.`

* Załącz zrzut ekranu z programu IGV pokazujący wybrany wariant.
![wariant](./IQGAP3.png)



## Wykrywanie wariantów
* Ile wariantów zawiera plik?

`grep -v "^#" coriell_chr1.vcf | wc -l` -> `6460`

* Ile wariantów zostało po filtracji? 

`grep -v "^#" coriell_chr1_filtered.vcf | wc -l` -> `245`

* Jakich innych parametrów możemy użyć do dalszej filtracji liczby wariantów?
```
Poza głębokością pokrycia (DP), do szczegółowej filtracji wariantów można wykorzystać m.in.:

Jakość wariantu (QUAL) – odrzucanie zmian o niskiej wiarygodności, np. QUAL > 30.

Częstość allelu (AF) – eliminacja wariantów skrajnie rzadkich lub bardzo częstych, zależnie od celu analizy.

Typ i przewidywany wpływ wariantu – wybór zmian o istotnym znaczeniu funkcjonalnym (np. missense, nonsense, warianty w regionach regulatorowych).

Genotyp (GT) – filtrowanie na podstawie zygotyczności, np. uwzględnianie tylko wariantów homozygotycznych lub heterozygotycznych.

Jakość genotypu (GQ) – usuwanie wariantów z niską pewnością przypisanego genotypu, np. GQ > 20.

Obecność w bazach klinicznych – priorytetyzacja wariantów sklasyfikowanych jako patogenne, prawdopodobnie patogenne lub o niepewnym znaczeniu klinicznym (VUS).
```


## Adnotacje wariantów

Przy pomocy narzędzia VEP online:

![grch](./grch37.png)

### Jaki typ wariantu przeważa?
* Introny, które stanowią 36% wszystkich wariantów.

* Zidentyfikowany wariant podczas ćwiczenia
```
grep 156499969 grch37.txt
.	1:156499969-156499969	C	synonymous_variant	LOW	IQGAP3	ENSG00000183856	Transcript	ENST00000361170.2	protein_coding	34/38	-	-	-	4343	4332	1444L	ctA/ctG	rs1171566,COSV63253519	T	T/C	-	-1	-	HGNC	20669	-	-	-	-	-	-	-	0.6056	-	0,1	0,1	-	-	-	--	-
.	1:156499969-156499969	C	downstream_gene_variant	MODIFIER	snoU13	ENSG00000238843	Transcript	ENST00000458777.1	snoRNA	-	-	-	-	-	-	-	--	rs1171566,COSV63253519	T	T/C	748	1	-	RFAM	-	-	-	-	-	-	-	-	0.6056	-	0,1	0,1	-	-	-	-	--
.	1:156499969-156499969	C	synonymous_variant,NMD_transcript_variant	LOW	IQGAP3	ENSG00000183856	Transcript	ENST00000491900.1	nonsense_mediated_decay	33/38	-	-	-4319	4203	1401	L	ctA/ctG	rs1171566,COSV63253519	T	T/C	-	-1	-	HGNC	20669	-	-	-	-	-	-	-	0.6056	-	0,1	0,1--	-	-	-	-
```

*  Czy jest to wariant w części kodującej?


Wariant zlokalizowany w pozycji 1:156499969 został zaklasyfikowany jako synonymous_variant w genie IQGAP3, co jednoznacznie wskazuje, że znajduje się on w regionie kodującym transkryptu białkowego. Zmiana ta obejmuje kodon, jednak nie powoduje zmiany aminokwasu, dlatego jej wpływ funkcjonalny określany jest jako niski.

W anotacji pojawia się również opis downstream_gene_variant względem elementu snoU13 (snoRNA). Ten drugi zapis dotyczy obszaru położonego poza sekwencją kodującą, w regionie nie wpływającym bezpośrednio na strukturę białka.

## Zadanie implemetacyjne
Napisany został skrypt w python.

```
         Gene  Variant_Count
824      RGS7            380
724   PDE4DIP            345
283     ESRRG            254
111    CAMTA1            238
207      DAB1            233
...       ...            ...
7       ACAP3              1
1003  TXNDC12              1
3      ABCB10              1
1075   ZYG11B              1
0     A3GALT2              1

```

```python
import pyranges as pr
import pandas as pd
import gzip


refFlat = []

with gzip.open("refFlat.txt.gz", "rt") as f:
    for line in f:
        fields = line.strip().split("\t")
        if len(fields) < 11:
            continue

        gene_name = fields[0]
        transcript_name = fields[1]
        chrom = fields[2]
        strand = fields[3]
        txStart = int(fields[4])
        txEnd = int(fields[5])

        refFlat.append([chrom, txStart, txEnd, gene_name, strand])

refFlat_df = pd.DataFrame(refFlat, columns=["Chromosome", "Start", "End", "Gene", "Strand"])

# Zamiana na PyRanges
refFlat_ranges = pr.PyRanges(refFlat_df)

vcf_variants = []

with open("coriell_chr1.vcf") as f:
    for line in f:
        if line.startswith("#"):
            continue
        fields = line.strip().split("\t")
        chrom = fields[0]
        pos = int(fields[1]) - 1  # PyRanges uses 0-based [Start, End)
        vcf_variants.append([chrom, pos, pos + 1])

vcf_df = pd.DataFrame(vcf_variants, columns=["Chromosome", "Start", "End"])
variant_ranges = pr.PyRanges(vcf_df)
# Przecięcie wariantów z genami
overlaps = variant_ranges.join(refFlat_ranges)
# Zliczenie liczby wariantów na gen
counts = overlaps.df.groupby("Gene").size().reset_index(name="Variant_Count")
# Sortowanie po liczbie wariantów malejąco
counts = counts.sort_values("Variant_Count", ascending=False)
print(counts)
```