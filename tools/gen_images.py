#!/usr/bin/env python3
"""폭염 연구실 01 — OpenAI 이미지 API로 표지·장면 그림을 만들어 제자리에 넣는다.

사용법 (저장소 맨 위 폴더에서):
    pip install openai pillow
    export OPENAI_API_KEY=sk-...          # Windows PowerShell: $env:OPENAI_API_KEY="sk-..."
    python tools/gen_images.py            # 표지 + 장면 3장 모두
    python tools/gen_images.py cover_01   # 하나만 다시 만들기

옵션:
    --model gpt-image-1    (기본값, 계정에서 쓸 수 있는 이미지 모델 이름으로 바꿔도 됨)
    --quality high         (low / medium / high)
    --no-ref               캐릭터 참고 그림 없이 글로만 생성

결과:
    assets/cover/cover_01.webp   1600x900, 220KB 이하
    assets/og/og_01.jpg          1200x630
    assets/scene/sc_01_*.webp    1200x800, 180KB 이하
    assets/raw/*.png             API 원본 (다시 자르기용, 커밋하지 않아도 됨)
    cover_manifest.json          받은 그림의 status를 ok로 바꿈
"""
import argparse, base64, io, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "tools" / "refs"
ITEMS = {
    # key: (IMAGE_PROMPTS.md 안 제목에 들어 있는 키, 저장 경로, 최종 크기, 용량 한도 KB, 참고 그림)
    "cover_01":      ("assets/cover/cover_01.webp", (1600, 900), 220, ["doc", "asst", "robo", "fly"]),
    "sc_01_solar":   ("assets/scene/sc_01_solar.webp", (1200, 800), 180, ["asst", "robo"]),
    "sc_01_map":     ("assets/scene/sc_01_map.webp", (1200, 800), 180, ["doc", "fly", "robo"]),
    "sc_01_shelter": ("assets/scene/sc_01_shelter.webp", (1200, 800), 180, ["asst", "doc"]),
}
REF_NOTE = ("The attached images are the official character reference sheets "
            "(professor, assistant Haru, abacus bot, fruit fly researcher). "
            "Keep each character's face, hair, outfit and colors exactly as in the references, "
            "but redraw them in the same detailed 16-bit pixel-art style as the scene. ")


def prompts():
    md = (ROOT / "IMAGE_PROMPTS.md").read_text(encoding="utf-8")
    out = {}
    for sec in re.split(r"\n## ", md):
        m = re.search(r"\((cover_01|sc_01_\w+)\)|^\d\.\s*(cover_01|sc_01_\w+)", sec)
        key = next((k for k in ITEMS if k in sec.split("\n", 1)[0]), None)
        code = re.search(r"```\n(.*?)```", sec, re.S)
        if key and code:
            out[key] = " ".join(code.group(1).split())
    return out


def fit_save(png_bytes, path, size, kb):
    from PIL import Image
    im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    W, H = size
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H))
    path.parent.mkdir(parents=True, exist_ok=True)
    for q in (90, 85, 80, 75, 70, 65, 60):
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= kb * 1024: break
    path.write_bytes(buf.getvalue())
    return im, buf.tell() // 1024


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("keys", nargs="*")
    ap.add_argument("--model", default="gpt-image-1")
    ap.add_argument("--quality", default="high")
    ap.add_argument("--no-ref", action="store_true")
    a = ap.parse_args()
    if not os.environ.get("OPENAI_API_KEY"):
        sys.exit("OPENAI_API_KEY 환경변수를 먼저 설정하세요.")
    from openai import OpenAI
    client = OpenAI()
    P = prompts()
    keys = a.keys or list(ITEMS)
    man_path = ROOT / "cover_manifest.json"
    man = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {"items": []}
    for key in keys:
        if key not in ITEMS or key not in P:
            print("건너뜀(지시문 없음):", key); continue
        dest, size, kb, refs = ITEMS[key]
        print(f"[{key}] 생성 중… ({a.model}, 1536x1024, {a.quality})")
        prompt = P[key]
        files = [] if a.no_ref else [open(REFS / f"ref_{r}.png", "rb") for r in refs if (REFS / f"ref_{r}.png").exists()]
        try:
            if files:
                res = client.images.edit(model=a.model, image=files, prompt=REF_NOTE + prompt,
                                         size="1536x1024", quality=a.quality)
            else:
                res = client.images.generate(model=a.model, prompt=prompt, size="1536x1024", quality=a.quality)
        finally:
            for f in files: f.close()
        png = base64.b64decode(res.data[0].b64_json)
        raw = ROOT / "assets" / "raw" / f"{key}.png"; raw.parent.mkdir(parents=True, exist_ok=True); raw.write_bytes(png)
        im, got = fit_save(png, ROOT / dest, size, kb)
        print(f"  → {dest} ({got} KB)")
        if key == "cover_01":
            from PIL import Image
            og = im.resize((1200, 675), Image.LANCZOS).crop((0, 22, 1200, 652))
            (ROOT / "assets/og").mkdir(parents=True, exist_ok=True)
            og.save(ROOT / "assets/og/og_01.jpg", "JPEG", quality=85)
            print("  → assets/og/og_01.jpg")
        for it in man.get("items", []):
            if it.get("id") == key or (key == "cover_01" and it.get("id") == "og_01"):
                it["status"] = "ok"
        if key.startswith("sc_") and not any(i.get("id") == key for i in man.get("items", [])):
            man.setdefault("items", []).append({"id": key, "role": "scene", "path": dest, "embedded_in": "index.html",
                                                 "size": list(size), "characters": refs, "status": "ok"})
    man_path.write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")
    print("끝. git add assets cover_manifest.json && git commit 으로 올리세요.")


if __name__ == "__main__":
    main()
