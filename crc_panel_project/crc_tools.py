from Bio.Seq import Seq

# 대장암 관련 푸조박테리아(Fusobacterium nucleatum) 기준 염기서열
FADA_SEQ = "TTCTGCTTCAGCATTCGC"
NUSG_SEQ = "TGGTGTCATTCTTCCAAAAATATCA"


def clean_sequence(raw_seq):
    # 앞뒤 공백을 없애고 모두 대문자로 바꿉니다.
    seq = raw_seq.strip().upper()

    # 서열이 비어 있으면 오류를 돌려줍니다.
    if len(seq) == 0:
        return "", "empty_sequence"

    # A, T, G, C 외의 글자가 들어있으면 오류를 돌려줍니다.
    for base in seq:
        if base not in "ATGC":
            return "", "invalid_character"

    return seq, "ok"


def analyze_sample(sample_id, raw_seq):
    seq, status = clean_sequence(raw_seq)

    # 오류가 난 시료는 숫자 0 대신 빈칸("")으로 남깁니다.
    if status != "ok":
        return {
            "sample_id": sample_id,
            "status": status,
            "length": "",
            "gc_percent": "",
            "protein": "",
            "risk_level": "",
            "marker_found": ""
        }

    dna = Seq(seq)
    rev_dna = dna.reverse_complement()
    length = len(seq)

    # GC 함량(%) 계산
    gc_count = 0
    for base in seq:
        if base == "G" or base == "C":
            gc_count = gc_count + 1
    gc_percent = round((gc_count / length) * 100, 1)

    protein = "-"
    risk_level = "normal"
    marker_found = "no_marker"

    # 1) 사람 대장암 유전자(KRAS, BRAF, APC) 검사: 단백질 번역
    if sample_id.startswith("human_"):
        protein = str(dna.translate(table=1, to_stop=True))
        lower_id = sample_id.lower()

        if "kras" in lower_id:
            if len(protein) >= 2 and protein[1] == "D":
                risk_level = "risk"
                marker_found = "kras_G12D"
            else:
                risk_level = "normal"
                marker_found = "kras_wt"

        elif "braf" in lower_id:
            if len(protein) >= 2 and protein[1] == "E":
                risk_level = "risk"
                marker_found = "braf_V600E"
            else:
                risk_level = "normal"
                marker_found = "braf_wt"

        elif "apc" in lower_id:
            if len(protein) < 7:
                risk_level = "risk"
                marker_found = "apc_truncated"
            else:
                risk_level = "normal"
                marker_found = "apc_wt"

    # 2) 장내 미생물(fadA, nusG) 검사: 정방향 + 상보역순 확인
    else:
        dna_text = str(dna)
        rev_text = str(rev_dna)

        if FADA_SEQ in dna_text:
            risk_level = "risk"
            marker_found = "fadA_forward"
        elif FADA_SEQ in rev_text:
            risk_level = "risk"
            marker_found = "fadA_reverse_complement"
        elif NUSG_SEQ in dna_text or NUSG_SEQ in rev_text:
            risk_level = "risk"
            marker_found = "nusG_detected"
        else:
            risk_level = "normal"
            marker_found = "no_marker"

    return {
        "sample_id": sample_id,
        "status": status,
        "length": length,
        "gc_percent": gc_percent,
        "protein": protein,
        "risk_level": risk_level,
        "marker_found": marker_found
    }