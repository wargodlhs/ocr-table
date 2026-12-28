"""1단계: 표 이미지를 OCR로 읽어 원시 결과를 저장한다.

실행 (ocr-table 폴더 안에서):
    .venv\\Scripts\\python.exe run_ocr.py

이 단계에서는 글자를 고치거나 행, 열로 묶지 않는다.
"""
import json
import os
import platform
import shutil
from importlib.metadata import version
from pathlib import Path

# Paddle이 한글 절대경로의 모델 파일을 읽지 못하므로 상대경로를 쓴다.
# paddleocr를 불러오기 전에 지정해야 한다.
os.chdir(Path(__file__).parent)
os.environ["PADDLE_PDX_CACHE_HOME"] = "models"

import cv2
from paddleocr import PaddleOCR

INPUT = Path("input/census-table.png")
OUT = Path("outputs/ocr")

SETTINGS = {
    "lang": "en",
    "device": "cpu",
    "enable_mkldnn": False,  # oneDNN 가속은 이 모델에서 오류가 난다
    # 이미 반듯하게 잘린 이미지라 회전, 휨 보정은 쓰지 않는다
    "use_doc_orientation_classify": False,
    "use_doc_unwarping": False,
    "use_textline_orientation": False,
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy2(INPUT, OUT / INPUT.name)

    result = PaddleOCR(**SETTINGS).predict(str(INPUT))[0]

    # 1) PaddleOCR이 낸 결과 그대로
    result.save_to_json(str(OUT / "raw_ocr.json"))

    # 2) 글자, 점수, 좌표만 추린 목록 (좌표는 원본 이미지의 픽셀)
    items = [
        {"id": i, "text": text, "score": round(float(score), 4),
         "box": [int(v) for v in box]}
        for i, (text, score, box) in enumerate(
            zip(result["rec_texts"], result["rec_scores"], result["rec_boxes"]), 1)
    ]
    (OUT / "text_boxes.json").write_text(
        json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

    # 3) 원본 위에 글자 영역과 번호 표시 (2배 확대)
    image = cv2.resize(cv2.imread(str(INPUT)), None, fx=2, fy=2,
                       interpolation=cv2.INTER_CUBIC)
    for item in items:
        x1, y1, x2, y2 = (v * 2 for v in item["box"])
        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 0, 255), 2)
        cv2.putText(image, str(item["id"]), (max(x1 - 34, 0), y1 + 24),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
    cv2.imwrite(str(OUT / "boxes.png"), image)

    # 4) 실행 기록
    manifest = {
        "source": {
            "title": "1910 미국 인구조사 보고서 (1913년 발행), Table 1",
            "page": "PDF 2쪽, 인쇄 22쪽",
            "url": "https://www2.census.gov/library/publications/decennial/1910/volume-1/volume-1-p3.pdf",
            "license": "미국 연방정부 발행 퍼블릭 도메인",
        },
        "input_file": INPUT.as_posix(),
        "models": sorted(p.name for p in Path("models/official_models").iterdir()),
        "packages": {p: version(p) for p in ("paddlepaddle", "paddleocr", "paddlex")},
        "python": platform.python_version(),
        "run_location": f"내 컴퓨터 ({platform.system()}, CPU)",
        "settings": SETTINGS,
    }
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    for item in items:
        print(item["id"], item["score"], item["box"], item["text"], sep="\t")


if __name__ == "__main__":
    main()
