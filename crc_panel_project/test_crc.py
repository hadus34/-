import csv
from crc_tools import clean_sequence, analyze_sample


def test_clean_sequence():
    seq, status = clean_sequence("  atgc ")
    assert seq == "ATGC"
    assert status == "ok"

    seq, status = clean_sequence("")
    assert seq == ""
    assert status == "empty_sequence"

    seq, status = clean_sequence("ATGX")
    assert seq == ""
    assert status == "invalid_character"


def test_microbe_markers():
    r1 = analyze_sample("microbe_1_fada_fwd", "AAAAAATTCTGCTTCAGCATTCGCTTTTTT")
    assert r1["risk_level"] == "risk"
    assert r1["marker_found"] == "fadA_forward"

    r2 = analyze_sample("microbe_2_fada_rev", "CCCCCCGCGAATGCTGAAGCAGAAGGGGGG")
    assert r2["risk_level"] == "risk"
    assert r2["marker_found"] == "fadA_reverse_complement"

    r3 = analyze_sample("microbe_3_nusg_fwd", "AAATGGTGTCATTCTTCCAAAAATATCAAA")
    assert r3["risk_level"] == "risk"
    assert r3["marker_found"] == "nusG_detected"

    r4 = analyze_sample("microbe_4_normal", "AAGCTAGCTAGCTAGCTAGCTAGCTAGCTA")
    assert r4["risk_level"] == "normal"
    assert r4["marker_found"] == "no_marker"


def test_human_genes():
    k_wt = analyze_sample("human_kras_wt", "ATGGGTGGCGTAGGCAAGAGTTAA")
    assert k_wt["protein"] == "MGGVGKS"
    assert k_wt["risk_level"] == "normal"
    assert k_wt["marker_found"] == "kras_wt"

    k_mut = analyze_sample("human_kras_mut", "ATGGATGGCGTAGGCAAGAGTTAA")
    assert k_mut["protein"] == "MDGVGKS"
    assert k_mut["risk_level"] == "risk"
    assert k_mut["marker_found"] == "kras_G12D"

    b_mut = analyze_sample("human_braf_mut", "ATGGAGAAATCTCGGTGGAGTTAA")
    assert b_mut["protein"] == "MEKSRWS"
    assert b_mut["risk_level"] == "risk"
    assert b_mut["marker_found"] == "braf_V600E"

    a_trunc = analyze_sample("human_apc_trunc", "ATGCAGTTTCCGGCTTAGAAATAA")
    assert a_trunc["protein"] == "MQFPA"
    assert a_trunc["risk_level"] == "risk"
    assert a_trunc["marker_found"] == "apc_truncated"


def test_error_samples():
    err1 = analyze_sample("error_invalid", "AAAAAATTCTGCTTXXXXCATTCGCTTTTT")
    assert err1["status"] == "invalid_character"
    assert err1["length"] == ""

    err2 = analyze_sample("error_empty", "")
    assert err2["status"] == "empty_sequence"
    assert err2["length"] == ""


def test_csv_integration():
    rows = []
    with open("crc_results.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    assert len(rows) == 10

    risk_count = 0
    normal_count = 0
    error_count = 0
    for row in rows:
        if row["status"] != "ok":
            error_count = error_count + 1
        elif row["risk_level"] == "risk":
            risk_count = risk_count + 1
        else:
            normal_count = normal_count + 1

    assert risk_count == 6
    assert normal_count == 2
    assert error_count == 2


test_clean_sequence()
test_microbe_markers()
test_human_genes()
test_error_samples()
test_csv_integration()
print("All CRC panel tests passed!")