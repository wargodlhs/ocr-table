# Census Table 1: 1910년 미국과 속령의 면적, 인구

## 출처

- 자료: 1910 미국 인구조사 보고서 (1913년 발행), Table 1
- 위치: PDF 2쪽, 인쇄 22쪽
- 원문: https://www2.census.gov/library/publications/decennial/1910/volume-1/volume-1-p3.pdf
- 공유 조건: 미국 연방정부 발행 퍼블릭 도메인

## 원본

![원본 표 이미지](census-table.png)

## 복원한 표

| Area | Gross area (land and water) in square miles | Population: 1910 |
|---|---:|---:|
| **United States, with outlying possessions** | **3,743,306** | **101,115,487** |
| United States, exclusive of outlying possessions | 3,026,789 | 91,972,266 |
| Outlying possessions | 716,517 | 9,143,221 |
| Alaska | 590,884 | 64,356 |
| Hawaii | 6,449 | 191,909 |
| Porto Rico | 3,435 | 1,118,012 |
| Military and naval service abroad | (원본 빈칸) | 55,608 |
| Philippine Islands | 115,026 | 7,635,426 **[수정 1]** |
| Panama Canal Zone | 436 | 62,810 **[수정 2]** |
| Guam (population estimated) | 210 | 9,000 |
| Samoa (population estimated) | 77 | 6,100 |

- Philippine Islands의 인구: 1903년 자료 (원본 각주 1)
- Panama Canal Zone의 인구: 1912년 자료 (원본 각주 2)
- 계산용 파일: [table.csv](table.csv) (쉼표 없는 숫자, 각주는 `Population note` 열)

## 수정 내역

| 번호 | 행 / 열 | OCR 원시값 | 수정값 | 이유 | 영역 번호 | 확인 |
|---|---|---:|---:|---|---:|---|
| 수정 1 | Philippine Islands / Population | 17,635,426 | 7,635,426 | 각주 번호 1이 숫자 앞에 붙음 | 30 | 본인 확인 완료 |
| 수정 2 | Panama Canal Zone / Population | 262,810 | 62,810 | 각주 번호 2가 숫자 앞에 붙음 | 33 | 본인 확인 완료 |

영역 번호의 위치: [boxes.png](boxes.png)

![각주 번호 확대](footnote_zoom.png)

값은 그대로 두고 모양만 정리한 부분

- 숫자 사이의 공백 제거 (예: `101, 115, 487`)
- 지역명 끝에 붙은 점선 제거 (예: `Alaska.`)

## 검토 기록

| 대상 | 방법 | 결과 |
|---|---|---|
| 숫자 21개 | Claude가 원본 이미지와 전부 대조 | 19개 일치, 2개 수정 |
| 수정하지 않은 19개 | 본인이 원본 이미지와 직접 대조 | 본인 확인 완료 (2026-12-28) |
| 수정한 2개 | 본인이 확대 이미지로 확인 | 각주 번호로 확인 |
| 면적 합계 | 8개 지역의 합과 합계 행 비교 | 일치 |
| 인구 합계 | 8개 지역의 합과 합계 행 비교 | 수정 전 10,200,000 차이, 수정 후 일치 |
| 전체 합계 | 본토와 속령의 합을 전체 행과 비교 | 면적, 인구 모두 일치 |
| 빈칸 1개 | 원본과 비교 | 원본도 빈칸, 채우지 않음 |

## 확인 필요

- 판독하지 못해 "확인 필요"로 남긴 값: 없음
- 숫자 21개 모두 본인 확인 완료 (2026-12-28)

## 처리 범위

- 처리한 범위: Table 1 한 개 (11행, 숫자 21개, 각주 2개)
- 처리하지 않은 범위: 보고서의 나머지 본문과 표
- 열을 나누는 위치는 이 이미지에 맞춘 값이므로 다른 표에는 그대로 쓸 수 없음
