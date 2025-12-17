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
