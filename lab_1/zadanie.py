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

