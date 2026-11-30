# 장내 미생물 대장암 위험균(푸조박테리아) 구별 프로그램

## 1. 질문과 입력
- **질문**: 장내 미생물 DNA 시료에서 대장암과 연관된 푸조박테리아(*Fusobacterium nucleatum*)의 'fadA' 특이 서열(TTCTGCTTCAGCATTCGC, 18 bp)을 정방향,역상보 양방향으로 탐색하고 오염('X'),빈 시료를 분리해 비율을 검증할 수 있는가?
- **입력 파일**: 'bacteria_samples.fasta' (손 계산 검증용 30 nt 교육용 시료 5개 + 빈 시료 1개 = 총 6개 레코드)
- **마커 출처**: PMC11178829 (Table 2 'F3' 특이 서열), GenBank 'DQ012971.1'

## 2. 실행 환경
- **OS**: Linux (학교 실습 서버, MobaXterm SSH 접속)
- **Python**: 3.9.18
- **Biopython**: 1.85
- **Matplotlib**: 3.9.4

## 3. 생물학적 가정 및 오류 처리 조건
- 앞뒤 공백 제거 및 대문자 정규화 후 검사
- 빈 서열 → 'status = "empty_sequence"', 판정 열 빈 값("") 유지
- ACGT 외 문자(X 등) 포함 → 'status = "invalid_character"', 판정 열 빈 값("") 유지
- 정방향(forward) 또는 역상보(reverse_complement)에 TTCTGCTTCAGCATTCGC 포함 → risk, 미포함 → normal

## 4. 실행 순서
1. python3 run_microbe_analysis.py → microbe_summary.csv 생성 (6행)
2. python3 plot_microbe_results.py → microbe_plot.png 생성 (Risk, Normal, Error 3개 막대)
3. python3 test_microbe.py → 단위·오류·연결 assert 테스트 실행

## 5. 실행 결과 및 검증 (중간 점검 완료 범위)
- **microbe_summary.csv**: 6개 레코드 순서 및 값 정상 저장 확인
  - sample_1: ok / risk (forward)
  - sample_2: ok / normal (none)
  - sample_3: ok / risk (reverse_complement)
  - sample_4: ok / normal (none)
  - sample_5: invalid_character (판정 빈 값)
  - sample_6: empty_sequence (판정 빈 값)
- **microbe_plot.png**: 막대 높이 Risk=2, Normal=2, Error=2로 CSV 결과와 일치 확인
- **test_microbe.py**: 단위 테스트 및 FASTA→CSV 연결 테스트 모두 PASS 확인

## 6. 한계 및 향후 계획
- 현재 모형은 교육용 30 bp 시료 6개에 대한 정확 일치(in) 검사만 수행하므로 1염기 변이가 생긴 서열은 검출하지 못하며 실제 임상 진단을 대체하지 않는다.
- 최종 발표 전까지 실제 NCBI 공개 유전자 서열(DQ012971.1 등)을 사본 폴더에 적용한 확장 테스트를 추가로 진행할 예정이다.
