# 폭염 연구실 01 — 그림 지시문 (Genspark 등 이미지 생성 도구용)

> 지금 페이지에 들어간 표지 `assets/cover/cover_01.webp`는 캐릭터 팩 그림과 지도 실루엣으로 만든 **임시 대체 표지**입니다. 아래 지시문으로 고해상도 픽셀아트를 받아 같은 이름으로 바꿔 넣으면 됩니다(1600×900 WebP, 220 KB 이하, LANCZOS 축소).
>
> 공통 규칙: 16비트 RPG 픽셀아트, 가로 1600 이상에서 직접 그린 촘촘한 픽셀(얼굴·손·소품이 세밀하게), 흰색에 가까운 밝은 바탕, 그림 안에 글자·숫자·로고 없음. 캐릭터 참고 그림(박사·조수 하루·초파리 연구원·주판봇 기본 표정)을 함께 올립니다. 박사·조수는 좌우 반전 금지, 키 비율 박사 1.00 · 조수 0.90 · 주판봇 0.72 · 초파리 0.41.

## 만드는 순서

| 순서 | 키 | 판 | 비율 | 넣는 곳 |
|---|---|---|---|---|
| 1 | `cover_01` | L (글 표지) | 16:9, 1600×900 | `#cover` |
| 2 | `sc_01_solar` | 장면 | 3:2, 1200×800 | (선택) ② 단계 위 |
| 3 | `sc_01_map` | 장면 | 3:2, 1200×800 | (선택) ④ 단계 위 |
| 4 | `sc_01_shelter` | 장면 | 3:2, 1200×800 | (선택) 아웃트로 |

표지를 먼저 받아 그림체를 확인한 뒤, 나머지 요청에 표지를 참고 그림으로 함께 올립니다.

## 1. cover_01 (글 표지)

```
Detailed 16-bit SNES-era RPG pixel art, drawn natively at 1600 px wide or more with small dense pixels (fine detail on faces, hands and props), wide 16:9 hero illustration.
A bright, sunlit outdoor research rooftop on a scorching summer afternoon. A huge pixel sun with shimmering heat-haze rings in the upper right. On the left, a large glowing table-top map of the Korean peninsula made of warm orange-to-deep-red tiles (a heat-risk map), floating holographic markers above some regions. Behind it, rows of blue solar panels catching sunlight, with tiny golden light particles flowing into them.
Characters (use the attached reference sheets exactly, keep outfits and colors):
- the Professor (short swept-back gray-white hair with small ponytail, thin teal square glasses, white lab coat over black vest) on the right of the map, pointing at a red region with an open palm, confident smile;
- assistant Haru (long pink hair in two buns with navy streaks, lavender hoodie under lab coat, jeans) holding a tablet showing a simple bar chart, raised index finger;
- the Abacus Bot (boxy beige robot with green square pixel-eye screen, holding a wooden abacus, tank treads) beside the solar panels looking up at the sun with round surprised eyes;
- the small Fruit Fly researcher (red compound eyes, white coat over black vest, black gloves) hovering near the map with a magnifying glass, looking skeptical.
Height ratio professor 1.00, Haru 0.90, robot 0.72, fly 0.41. Professor faces left toward the map, Haru faces right; do not mirror them.
Background mostly bright and airy (very light warm white sky), clean readable composition, soft warm palette with orange, red and teal accents.
No text, no letters, no numbers, no logos, no UI.
```

## 2. sc_01_solar (햇볕 계량기)

```
Detailed 16-bit SNES-era RPG pixel art, 3:2, drawn natively at 1200 px wide or more with small dense pixels.
A solar power field at midday. Golden light particles fall from the sun into blue solar panels; one panel has a small glowing gauge rising. Assistant Haru crouches beside the panel, holding a clipboard, surprised-happy face; the Abacus Bot stands behind flicking abacus beads to count. Light warm white sky, thin drifting pixel clouds on the right side.
No text, no letters, no numbers, no logos.
```

## 3. sc_01_map (위험 지도)

```
Detailed 16-bit SNES-era RPG pixel art, 3:2, drawn natively at 1200 px wide or more with small dense pixels.
Inside a bright white lab, a large floor-projected map of the Korean peninsula glows in heat colors; a translucent orange "heat dome" circle drifts over the southern regions. The Professor, arms crossed with firm eyes, studies the map; the Fruit Fly researcher points at a rural farming region where tiny elderly farmer figures and greenhouses are drawn; the Abacus Bot points at the hottest city region instead.
No text, no letters, no numbers, no logos.
```

## 4. sc_01_shelter (안전한 곳으로)

```
Detailed 16-bit SNES-era RPG pixel art, 3:2, drawn natively at 1200 px wide or more with small dense pixels.
A hot city street in summer with heat shimmer. A big smartphone-shaped hologram floats in the middle showing a chat with round answer buttons (no readable text, only abstract shapes). A dotted green path leads from the sunny street into a cool underground shopping arcade entrance with a snowflake-like cool glow. Assistant Haru guides a small elderly passer-by along the path; the Professor gives a thumbs-up at the arcade entrance.
No text, no letters, no numbers, no logos.
```

## 받은 그림 넣기

1. `assets/cover/cover_01.webp`를 새 그림으로 바꾼다 (1600×900, LANCZOS, WebP 220 KB 이하).
2. `assets/og/og_01.jpg`는 표지를 1200×630으로 잘라 다시 만든다.
3. `cover_manifest.json`의 `cover_01` 항목 `status`를 `placeholder` → `ok`로 바꾼다.
