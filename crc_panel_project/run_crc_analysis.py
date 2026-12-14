import csv
from Bio import SeqIO
from crc_tools import analyze_sample

INPUT_FILE = "crc_samples.fasta"
OUTPUT_FILE = "crc_results.csv"

results = []

# 1. FASTA 파일에서 시료를 하나씩 꺼내 검사합니다.
for record in SeqIO.parse(INPUT_FILE, "fasta"):
    row = analyze_sample(record.id, str(record.seq))
    results.append(row)

# 2. 결과를 CSV 표 파일로 저장합니다.
columns = [
    "sample_id",
    "status",
    "length",
    "gc_percent",
    "protein",
    "risk_level",
    "marker_found"
]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    for row in results:
        writer.writerow(row)

# 3. 화면에 요약 결과를 출력합니다.
risk_count = 0
normal_count = 0
error_count = 0

for row in results:
    if row["status"] != "ok":
        error_count = error_count + 1
    elif row["risk_level"] == "risk":
        risk_count = risk_count + 1
    else:
        normal_count = normal_count + 1

print("=== CRC Panel Analysis Complete ===")
print("Total samples:", len(results))
print("Risk:", risk_count, "| Normal:", normal_count, "| Error:", error_count)
print("Saved to:", OUTPUT_FILE)