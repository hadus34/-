import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INPUT_FILE = "crc_results.csv"
OUTPUT_IMAGE = "crc_summary_chart.png"

risk_count = 0
normal_count = 0
error_count = 0

# 1. CSV 결과 파일을 읽어 개수를 셉니다.
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["status"] != "ok":
            error_count = error_count + 1
        elif row["risk_level"] == "risk":
            risk_count = risk_count + 1
        else:
            normal_count = normal_count + 1

# 2. 막대그래프에 넣을 이름과 숫자, 색상을 준비합니다.
labels = ["Risk", "Normal", "Error"]
counts = [risk_count, normal_count, error_count]
colors = ["#FF6B6B", "#3B5BDB", "#868E96"]

plt.figure(figsize=(6, 4))
bars = plt.bar(labels, counts, color=colors, width=0.5)

# 막대 위에 숫자 표시
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.15,
        str(int(height)),
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )

plt.title("CRC Panel Analysis Summary (10 Samples)", fontsize=13, fontweight="bold")
plt.ylabel("Number of Samples", fontsize=11)
plt.ylim(0, max(counts) + 1.5)
plt.grid(axis="y", linestyle="--", alpha=0.4)

# 3. 그림 파일로 저장합니다.
plt.savefig(OUTPUT_IMAGE, dpi=150, bbox_inches="tight")
print("Chart saved to:", OUTPUT_IMAGE)