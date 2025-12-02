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
