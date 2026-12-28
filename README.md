# OCR로 표 이미지를 다시 쓰기

1913년에 발행된 인구조사 보고서의 표 이미지를 OCR로 읽어, 검색하고 복사할 수 있는 표로 복원한 과제

## 결과

- 복원한 표와 검토 기록: [outputs/ocr/document.md](outputs/ocr/document.md)
- OCR이 읽은 숫자 21개 중 19개 일치, 2개 오류
- 오류 2개는 모두 각주 번호를 숫자의 첫 자리로 읽은 것 (예: `7,635,426`을 `17,635,426`으로 인식)
- 수정 후 숫자 21개를 원본과 직접 대조, 합계 계산도 일치
- 판독하지 못해 "확인 필요"로 남긴 값은 없음
- 실행 전 예상과 실제 비교: [예상기록.md](예상기록.md)

## 실행 방법

실행 위치: 내 컴퓨터 (Windows 11, CPU). 모든 명령은 이 폴더 안에서 PowerShell로 실행

1. [uv](https://docs.astral.sh/uv/)로 파이썬 3.12 환경을 만들고 패키지 설치

   ```powershell
   uv venv --python 3.12 .venv
   uv pip install --python .venv\Scripts\python.exe -r requirements.txt
   ```

2. 표 이미지를 OCR로 읽기 (첫 실행 때 모델 약 130MB를 `models/`에 자동으로 내려받음)

   ```powershell
   .venv\Scripts\python.exe run_ocr.py
   ```

3. 좌표로 행과 열을 묶고 수정 내역 반영

   ```powershell
   .venv\Scripts\python.exe build_table.py
   ```

## 처리 순서

1. `run_ocr.py`: 글자, 점수, 좌표를 읽어 고치지 않고 저장
2. `build_table.py`: 좌표로 행과 열을 묶어 `table_raw.csv` 생성
3. `corrections.csv`: 원본을 보고 확인한 수정 내역 기록
4. `build_table.py`: 수정 내역을 반영해 `table.csv`를 만들고 합계 검증

## 파일

| 파일 | 내용 |
|---|---|
| `input/census-table.png` | 입력 표 이미지 |
| `corrections.csv` | 수정 내역 (원시값, 수정값, 이유, 확인 상태) |
| `outputs/ocr/raw_ocr.json` | OCR 원시 결과 |
| `outputs/ocr/text_boxes.json` | 글자, 점수, 좌표 목록 |
| `outputs/ocr/boxes.png` | 원본 위에 글자 영역과 번호를 표시한 그림 |
| `outputs/ocr/table_raw.csv` | 묶기만 하고 고치지 않은 표 |
| `outputs/ocr/table.csv` | 수정 내역을 반영한 표 |
| `outputs/ocr/document.md` | 복원한 표, 출처, 검토 기록 |
| `outputs/ocr/manifest.json` | 출처, 버전, 실행 위치, 설정 |

`document.md`와 각주 확대 그림 `footnote_zoom.png`는 코드를 실행해도 다시 만들어지지 않음

## 도구와 설정을 고른 이유

본인이 정한 것

| 선택 | 이유 | 실제 결과 |
|---|---|---|
| Census Table 1 | 표가 더 짧아 오차가 덜 날 것으로 예상 | 숫자 21개 중 2개 오류, 전부 직접 대조 가능 |
| 내 컴퓨터, CPU | 내 컴퓨터에서 실행하려고 선택 | CPU로 실행 완료 |

교안을 따른 것

| 선택 | 이유 | 실제 결과 |
|---|---|---|
| PaddleOCR | 교안의 요청문이 지정한 도구. 다른 도구와 비교하지 않음 | 글자와 함께 좌표, 점수를 얻어 원본 위치를 추적 |
| 표의 형식 | 교안의 예시를 따름 (CSV 숫자의 쉼표 제거, 문서에는 표시) | 숫자가 여러 열로 갈라지지 않음 |

Claude Code의 제안을 받은 것. 판단 기준에 대한 지식이 없어 제안을 받고 진행함

| 선택 | 이유 | 실제 결과 |
|---|---|---|
| 좌표로 묶기 | OCR은 빈칸을 알려 주지 않아, 순서대로 채우면 값이 옆 칸으로 밀릴 수 있음 | 빈칸이 있는 행도 값이 밀리지 않음 |
| 회전, 휨 보정 끔 | 이미 반듯한 스캔 이미지 | 제출 전 임시로 켜서 비교. 회전 보정은 결과가 같았고, 휨 보정은 인구 열의 숫자가 잘려 나빠짐 |
| oneDNN 가속 끔 | 켜면 이 모델에서 실행 오류 발생 | 끄고 정상 실행 |
| 모델을 상대경로에 저장 | 한글이 들어간 절대경로에서는 Paddle이 모델 파일을 읽지 못함 | 한글 폴더에서도 정상 실행 |
| 각주를 별도 열로 분리 | 각주 번호를 지우면 조사 연도 정보가 사라짐 | `Population note` 열에 보존 |

## 한계

- 표 1개만 처리함. 열을 나누는 위치를 이 이미지에 맞춰 정했으므로 다른 표에는 그대로 쓸 수 없음
- 점수가 높아도 틀릴 수 있음. 잘못 읽은 `17,635,426`의 점수가 0.99
- 각주 번호는 자동으로 구분하지 못하고 사람이 원본을 보고 수정함

## 출처

- 1910 미국 인구조사 보고서 (1913년 발행), Table 1, PDF 2쪽, 인쇄 22쪽: [원문 PDF](https://www2.census.gov/library/publications/decennial/1910/volume-1/volume-1-p3.pdf)
- 미국 연방정부 발행 퍼블릭 도메인 자료
- 코드 작성과 1차 대조에 Claude Code를 사용하고, 최종 확인은 본인이 함
