# 대장암 다중 유전자·미생물 위험 판별 프로그램 (crc_panel_project)

- **작성자**: 신하연 (202603590)
- **개발 환경**: Linux (cnubio), Python 3.9.18, Biopython 1.85, Matplotlib 3.9.4

## 1. 프로젝트 소개
단일 유전자(fadA)만 검사하던 초기 버전에서 확장하여 **대장암과 관련된 장내 미생물 2종(fadA, nusG)**과 **사람 대장암 핵심 유전자 3종(KRAS, BRAF, APC)** 총 5개 유전자(10개 시료)를 한 번에 판별하는 파이썬 분석 파이프라인입니다.

## 2. 파일 구성
- crc_samples.fasta: 검사 대상 10개 시료(미생물 4, 사람 4, 오류 2)
- crc_tools.py: 서열 정제(clean_sequence), 미생물 정방향/상보역순 탐지 및 사람 유전자 단백질 번역(analyze_sample)
- run_crc_analysis.py: FASTA 시료를 일괄 분석해 crc_results.csv로 저장
- plot_crc_results.py: 분석 결과를 crc_summary_chart.png 막대그래프로 시각화
- test_crc.py: assert 기반 단위 테스트 및 CSV 통합 테스트
- crc_ncbi_test/check_ncbi.py: NCBI 실제 공개 유전자 서열(DQ012971.1, J01859.1, NM_004985.5, NM_004333.6, NM_000038.6) 검증

## 3. 실행 방법
```bash
python3 run_crc_analysis.py
python3 plot_crc_results.py
python3 test_crc.py
