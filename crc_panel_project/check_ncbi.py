from Bio import Entrez, SeqIO
from crc_tools import analyze_sample

Entrez.email = "pbda26_student@example.com"

# 1. 실제 NCBI 공개 등록번호(Accession) 목록
ncbi_list = [
    ("DQ012971.1", "microbe_ncbi_fada"),
    ("J01859.1", "microbe_ncbi_ecoli"),
    ("NM_004985.5", "human_ncbi_kras"),
    ("NM_004333.6", "human_ncbi_braf"),
    ("NM_000038.6", "human_ncbi_apc")
]

print("=== Fetching Real Sequences from NCBI ===")

for acc, label in ncbi_list:
    handle = Entrez.efetch(db="nucleotide", id=acc, rettype="fasta", retmode="text")
    record = SeqIO.read(handle, "fasta")
    handle.close()

    seq_text = str(record.seq)
    print("\n[" + acc + "]", record.description)
    print("Length:", len(seq_text), "bp")

    # 미생물(fadA / 대장균 대조군)은 우리 함수로 바로 위험도 판별
    if label.startswith("microbe_"):
        result = analyze_sample(label, seq_text)
        print("Analysis -> risk_level:", result["risk_level"], "| marker:", result["marker_found"])