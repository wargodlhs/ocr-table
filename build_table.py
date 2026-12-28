"""2단계: OCR 글자 목록을 좌표로 묶어 표로 만든다.

실행 (run_ocr.py를 먼저 실행한 뒤):
    .venv\\Scripts\\python.exe build_table.py

입력  outputs/ocr/text_boxes.json   OCR이 읽은 글자와 좌표
      corrections.csv               원본을 보고 사람이 적는 수정 내역
출력  outputs/ocr/table_raw.csv     묶기만 하고 값은 고치지 않은 표
      outputs/ocr/table.csv         수정 내역을 반영한 표
"""
import csv
import json
import os
from pathlib import Path

os.chdir(Path(__file__).parent)
OUT = Path("outputs/ocr")

# 원본 이미지에서 확인한 표의 선 위치 (픽셀)
HEADER_BOTTOM = 98   # 이 위는 열 제목
TABLE_BOTTOM = 455   # 이 아래는 각주
COLUMN_LINES = (672, 857)  # 열을 나누는 세로선 2개
MAX_ROW_GAP = 10     # 같은 행으로 볼 세로 중심의 최대 차이 (행 간격은 약 22)

COLUMNS = ["Area", "Gross area (land and water) in square miles", "Population: 1910"]


def center(box):
    x1, y1, x2, y2 = box
    return (x1 + x2) / 2, (y1 + y2) / 2


def column_of(item):
    x, _ = center(item["box"])
    return sum(x > line for line in COLUMN_LINES)


def group(items):
    """지역명을 행의 기준으로 삼고, 숫자를 세로 위치가 가장 가까운 행에 붙인다."""
    body = [i for i in items if HEADER_BOTTOM < center(i["box"])[1] < TABLE_BOTTOM]
    names = sorted((i for i in body if column_of(i) == 0), key=lambda i: center(i["box"])[1])
    rows = [[name, None, None] for name in names]
    for item in body:
        col = column_of(item)
        if col == 0:
            continue
        y = center(item["box"])[1]
        row = min(rows, key=lambda r: abs(center(r[0]["box"])[1] - y))
        gap = abs(center(row[0]["box"])[1] - y)
        if gap > MAX_ROW_GAP or row[col] is not None:
            raise ValueError(f"행을 정할 수 없음: {item}")
        row[col] = item
    return rows


def clean(item, col):
    """값은 바꾸지 않고 모양만 정리: 지역명 끝의 점선, 숫자의 공백과 쉼표."""
    if item is None:
        return ""
    if col == 0:
        return item["text"].rstrip(". ")
    return item["text"].replace(" ", "").replace(",", "")


def write_csv(path, header, rows):
    # utf-8-sig: 엑셀에서 한글이 깨지지 않게 한다
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([header, *rows])


def check_sums(label, table):
    """합계 행과 세부 행이 맞는지 계산한다."""
    print(f"[{label}]")
    for col, name in ((1, "면적"), (2, "인구")):
        v = [int(r[col]) if r[col] else 0 for r in table]
        for title, total, parts in (("8개 지역 합 = Outlying possessions", v[2], sum(v[3:])),
                                    ("본토 + 속령 = 전체", v[0], v[1] + v[2])):
            print(f"  {name} {title}: {'일치' if total == parts else f'불일치 (차이 {parts - total:,})'}")


def main():
    items = json.loads((OUT / "text_boxes.json").read_text(encoding="utf-8"))
    rows = group(items)
    raw = [[clean(item, col) for col, item in enumerate(row)] for row in rows]
    write_csv(OUT / "table_raw.csv", COLUMNS, raw)

    fixed = [row + [""] for row in raw]
    ids = {item["id"]: (r, c) for r, row in enumerate(rows) for c, item in enumerate(row) if item}
    texts = {item["id"]: item["text"] for item in items}
    with open("corrections.csv", encoding="utf-8-sig", newline="") as f:
        for fix in csv.DictReader(f):
            box_id = int(fix["영역 번호"])
            r, c = ids[box_id]
            # OCR 결과가 달라졌는데 옛 수정을 덮어쓰는 일을 막는다
            if texts[box_id] != fix["OCR 원시값"] or fixed[r][0] != fix["행"]:
                raise ValueError(f"수정 내역이 OCR 결과와 맞지 않음: {fix}")
            fixed[r][c] = fix["수정값"].replace(",", "")
            fixed[r][3] = fix["각주"]
    write_csv(OUT / "table.csv", COLUMNS + ["Population note"], fixed)

    for row in fixed:
        print(row)
    check_sums("수정 전 table_raw.csv", raw)
    check_sums("수정 후 table.csv", fixed)


if __name__ == "__main__":
    main()
