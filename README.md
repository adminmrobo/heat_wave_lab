**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 폭염 연구실 (heat_wave_lab)

**폭염이 아니라 '폭염 피해'를 예보한다** — 2018년 (주)M-Robo의 폭염 피해 예보 프로젝트(Hot-Visor · Sun-Bot)를 연구실 식구(박사 · 조수 하루 · 초파리 연구원 · 주판봇)와 함께 지도와 움직이는 실험으로 다시 풀어 본 해설 페이지입니다.

▶ 페이지: https://adminmrobo.github.io/heat_wave_lab/

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/heat_wave_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/heat_wave_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/heat_wave_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/heat_wave_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/heat_wave_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/heat_wave_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/heat_wave_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 무엇을 다루나

| 단계 | 질문 | 실험 |
|---|---|---|
| ① 피해 예보 | 무엇을 예보하나? | 같은 여름, 두 동네 (폭염 예보 vs 피해 예보) |
| ② 태양 에너지 | 더위의 세기를 무엇으로 재나? | 햇볕 계량기 — 하루 동안 모이는 태양 에너지 |
| ③ 위험 점수 | 에너지가 피해를 얼마나 설명하나? | 점 사이로 선 긋기 (회귀, 최소제곱, R²) + AI 판단 코너 |
| ④ 지도 | 어디가 더 위험한가? | 17개 시도 폭염 피해 위험 지도 (실제 고령인구비율 + 움직이는 더위 덩어리) |
| ⑤ 챗봇 | 어떻게 행동하게 하나? | 서울 25개 구 버튼식 챗봇, 레드존, 쉼터 길 안내, 한·영·일 모드, 로봇저널리즘 문장 틀 |
| 대결 | 폭염일 여부 vs 태양 에너지 | 가상 여름 90일, 앞 60일로 맞추고 뒤 30일로 검증 |

페이지 끝에는 지식 색인(`#kg`)과 온톨로지·서지 꾸러미(`#export`, ZIP 내려받기)가 있습니다.

## 프로젝트 이력 (공개 정보)

- 2018.08.28 제6회 공공데이터 활용 비즈니스 아이디어 공모전 우수상 (한국수력원자력 사장상)
- 2018.09.01 2018 아시아 오픈 데이터 해커톤 대상 (행정안전부 장관상) · HERE상
- 특허 출원: 태양광 데이터를 이용한 폭염피해 예측시스템 및 방법
- 자세한 소개: [머니로보 데이터 저널리즘 : 오픈데이터](https://money-robo.com/datajournalism/)

참가신청서의 개인정보(연락처·생년월일·팀원 개인 정보)는 이 저장소에 싣지 않습니다.

## 파일

| 경로 | 내용 |
|---|---|
| `index.html` | 해설 페이지 (단일 파일, 외부 요청은 글꼴 하나) |
| `assets/cover/`, `assets/og/` | 표지·공유 미리보기·장면 그림 3장 (GPT 이미지 API로 생성) |
| `IMAGE_PROMPTS.md` | 고해상도 픽셀아트 표지·장면 그림 지시문 |
| `data/*.csv` | 페이지에 쓴 실제 수치 (온열질환자, 고령인구비율, 2014·2015 비교) |
| `kg/` | 지식 색인 원본 (kg.json · refs.json · meta.json) |
| `cover_manifest.json` | 표지 현황판 연결 |

## 데이터 출처

- 질병관리청 온열질환 응급실감시체계 운영 결과
- KOSIS e-지방지표 고령인구비율(2024), 행정안전부 주민등록인구현황
- 공공데이터포털 발전소 발전량 현황(진도태양광 발전소)
- 지도 경계: 통계청 2013 행정구역 경계 기반 southkorea-maps / seoul-maps 단순화 GeoJSON

페이지 안의 노란 도장 `설명용 모형`이 붙은 그림의 숫자는 실제 통계가 아니라 원리를 보여 주는 예시값입니다.

---

글 · 안상선 ((주)M-Robo 대표) · [www.ahnboat.xyz](https://www.ahnboat.xyz) · [www.m-robo.com](https://www.m-robo.com)
캐릭터 그림: 연구실 캐릭터 팩 (저작권자 허락 없이 사용할 수 없음)

## 그림 만들기 (OpenAI 이미지 API)

```
pip install openai pillow
export OPENAI_API_KEY=sk-...
python tools/gen_images.py          # 표지 + 장면 3장
python tools/gen_images.py cover_01 # 하나만 다시
```

지시문은 `IMAGE_PROMPTS.md`, 캐릭터 참고 그림은 `tools/refs/`. 결과는 `assets/`에 맞는 크기로 저장되고 `cover_manifest.json` 상태가 바뀝니다. 장면 그림은 파일이 생기면 페이지에 자동으로 나타납니다.

---

<a id="en"></a>

# Heat Wave Lab (heat_wave_lab)

**It forecasts heat-wave damage, not heat waves** — a commentary page that re-works the 2018 heat-wave damage forecast project of (Ju)M-Robo (Hot-Visor · Sun-Bot) as an interactive map and moving experiment together with the lab family (Doctor · Assistant Haru · Fruit Fly Researcher · AbaBot).

▶ Page: https://adminmrobo.github.io/heat_wave_lab/index.en.html

## Language

This series is available in the original Korean and six translations.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: On the first visit to the Korean page, if the browser language is supported, it moves to that language version. Opening a translated address keeps it as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Language files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/heat_wave_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/heat_wave_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/heat_wave_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/heat_wave_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/heat_wave_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/heat_wave_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/heat_wave_lab/index.vi.html) |
<!-- /i18n:langtable -->

## What this covers

| Stage | Question | Experiment |
|---|---|---|
| ① Damage forecast | What do we forecast? | Same summer, two towns (heat forecast vs damage forecast) |
| ② Solar energy | What measures the heat's strength? | A sunlight gauge — solar energy collected over a day |
| ③ Risk score | How much does energy explain damage? | Drawing a line through points (regression, least squares, R²) + AI judgment corner |
| ④ Map | Where is more dangerous? | Heat-damage risk map of 17 metropolitan and provincial regions (actual elderly population share + moving heat mass) |
| ⑤ Chatbot | How do we make it act? | Button-based chatbot for Seoul's 25 districts, red zones, shelter routes, Korean/English/Japanese modes, robot-journalism sentence templates |
| Showdown | Heat-day occurrence vs solar energy | 90 days of a hypothetical summer, matched on the first 60 days and validated on the last 30 |

At the end of the page are the knowledge index (`#kg`) and the ontology & bibliography package (`#export`, ZIP download).

## Project history (public information)

- 2018.08.28 Excellence Award, 6th Public Data Utilization Business Idea Contest (President's Award of Korea Hydro & Nuclear Power)
- 2018.09.01 Grand Prize, 2018 Asia Open Data Hackathon (Minister of the Interior and Safety's Award) · HERE Award
- Patent application: heat-damage prediction system and method using solar data
- More details: [Money-Robo Data Journalism: Open Data](https://money-robo.com/datajournalism/)

Personal information in the application forms (contact, date of birth, team members' personal details) is not included in this repository.

## Files

| Path | Content |
|---|---|
| `index.html` | Commentary page (single file, one external request for the font) |
| `assets/cover/`, `assets/og/` | Cover, share preview, and 3 scene images (generated with the GPT Image API) |
| `IMAGE_PROMPTS.md` | Instructions for the high-resolution pixel-art cover and scene images |
| `data/*.csv` | Actual figures used on the page (heat-stroke patients, elderly population share, 2014 vs 2015 comparison) |
| `kg/` | Knowledge index source (kg.json · refs.json · meta.json) |
| `cover_manifest.json` | Link to the cover status board |

## Data sources

- KDCA heat-related illness ER surveillance operation results
- KOSIS e-Regional Indicators elderly population share (2024), Ministry of the Interior and Safety resident registration population
- Public Data Portal power plant generation status (Jindo solar plant)
- Map boundaries: simplified GeoJSON from southkorea-maps / seoul-maps, based on Statistics Korea 2013 administrative boundaries

The numbers in pictures marked with the yellow stamp `Explanatory model` on the page are example values that show the principle, not actual statistics.

---

Written by Ahn Sangsun (CEO, M-Robo Inc.) · [www.ahnboat.xyz](https://www.ahnboat.xyz) · [www.m-robo.com](https://www.m-robo.com)
Character art: lab character pack (may not be used without the copyright holder's permission)

## Making images (OpenAI Image API)

```
pip install openai pillow
export OPENAI_API_KEY=sk-...
python tools/gen_images.py          # 표지 + 장면 3장
python tools/gen_images.py cover_01 # 하나만 다시
```

The instructions are in `IMAGE_PROMPTS.md`, and character reference images are in `tools/refs/`. Results are saved to `assets/` at the right size, and the `cover_manifest.json` status is updated. Scene images appear on the page automatically once their files exist.

---

<a id="zh"></a>

# 高温研究室 (heat_wave_lab)

**预报的不是高温，而是「高温危害」** — 这是 2018 年 (株)M-Robo 的高温危害预报项目（Hot-Visor · Sun-Bot），由研究室成员（博士 · 助手 Haru · 果蝇研究员 · 算盘宝）借助地图与动态实验重新演绎的解说页。

▶ 页面：https://adminmrobo.github.io/heat_wave_lab/index.zh.html

## 语言

本系列可以阅读韩文原版及 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持的语言，会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/heat_wave_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/heat_wave_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/heat_wave_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/heat_wave_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/heat_wave_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/heat_wave_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/heat_wave_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 本页涵盖内容

| 步骤 | 问题 | 实验 |
|---|---|---|
| ① 危害预报 | 预报什么？ | 同一个夏天，两个街区（高温预报 vs 危害预报） |
| ② 太阳能 | 用什么衡量暑热的强度？ | 阳光计量器 — 一天内积累的太阳能 |
| ③ 危险分数 | 能量能解释多少危害？ | 在点之间画线（回归、最小二乘法、R²）+ AI 判断专区 |
| ④ 地图 | 哪里更危险？ | 17 个市道高温危害风险地图（实际老年人口比例 + 移动的暑热团块） |
| ⑤ 聊天机器人 | 如何引导行动？ | 首尔 25 个区按钮式聊天机器人、红区、避难所路线指引、韩·英·日模式、机器人新闻句式模板 |
| 对决 | 是否为高温日 vs 太阳能 | 虚拟夏季 90 天，前 60 天拟合，后 30 天验证 |

页面末尾有知识索引（`#kg`）与本体·文献包（`#export`，ZIP 下载）。

## 项目历程（公开信息）

- 2018.08.28 第 6 届公共数据活用商业创意大赛 优秀奖（韩国水力原子力公司社长奖）
- 2018.09.01 2018 亚洲开放数据黑客松 大奖（行政安全部部长奖）· HERE 奖
- 专利申请：利用太阳光数据的高温危害预测系统及方法
- 详细介绍：[Money-Robo 数据新闻：开放数据](https://money-robo.com/datajournalism/)

参赛申请书中的个人信息（联系方式、出生日期、队员个人信息）不收录于本仓库。

## 文件

| 路径 | 内容 |
|---|---|
| `index.html` | 解说页（单一文件，外部请求仅字体一个） |
| `assets/cover/`, `assets/og/` | 封面·分享预览·场景图 3 张（使用 GPT 图像 API 生成） |
| `IMAGE_PROMPTS.md` | 高分辨率像素艺术封面·场景图生成指令 |
| `data/*.csv` | 页面中使用的实际数值（温热病患者、老年人口比例、2014·2015 对比） |
| `kg/` | 知识索引原始数据（kg.json · refs.json · meta.json） |
| `cover_manifest.json` | 封面状态面板链接 |

## 数据来源

- 韩国疾病管理厅温热疾病急诊室监测系统运行结果
- KOSIS e-地方指标 老年人口比例（2024），行政安全部 居民登记人口现况
- 公共数据门户 发电厂发电量现况（镇道太阳能发电厂）
- 地图边界：基于统计厅 2013 行政区边界的 southkorea-maps / seoul-maps 简化 GeoJSON

页面中贴有黄色印章 `示例模型` 的图中数字并非实际统计,而是用于说明原理的示例值。

---

文：安相善（(株)M-Robo 社长） · [www.ahnboat.xyz](https://www.ahnboat.xyz) · [www.m-robo.com](https://www.m-robo.com)
角色插画：研究室角色包（未经版权人许可不得使用）

## 图像制作（OpenAI 图像 API）

```
pip install openai pillow
export OPENAI_API_KEY=sk-...
python tools/gen_images.py          # 표지 + 장면 3장
python tools/gen_images.py cover_01 # 하나만 다시
```

指令见 `IMAGE_PROMPTS.md`，角色参考图见 `tools/refs/`。结果保存至 `assets/` 并按尺寸要求，`cover_manifest.json` 状态随之更新。场景图文件生成后会自动出现在页面中。

---

<a id="ja"></a>

# 猛暑研究室（heat_wave_lab）

**猛暑そのものではなく、'暑さ被害'を予報する** — 2018年、(株)M-Robo の暑さ被害予報プロジェクト（Hot-Visor · Sun-Bot）を、研究室の仲間（博士 · 助手ハル · ショウジョウバエ研究員 · アバボット）と一緒に、地図と動く実験でやり直した解説ページです。

▶ ページ: https://adminmrobo.github.io/heat_wave_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と、外国語版6つで読めます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイル名は `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/heat_wave_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/heat_wave_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/heat_wave_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/heat_wave_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/heat_wave_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/heat_wave_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/heat_wave_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 何を扱うか

| 段階 | 質問 | 実験 |
|---|---|---|
| ① 被害予報 | 何を予報するのか？ | 同じ夏、2つの町（猛暑予報 vs 被害予報） |
| ② 太陽エネルギー | 暑さの強さを何で測るか？ | 日射計 — 1日に集まる太陽エネルギー |
| ③ リスクスコア | エネルギーは被害をどれだけ説明するか？ | 点の間に線を引く（回帰、最小二乗、R²）+ AI判断のコーナー |
| ④ 地図 | どこがより危険か？ | 17の市・道の暑さ被害危険度マップ（実際の高齢人口比率 + 動く暑さのかたまり） |
| ⑤ チャットボット | どう行動させるか？ | ソウル25区のボタン式チャットボット、レッドゾーン、休憩所への道案内、韓・英・日モード、ロボットジャーナリズムの文の枠 |
| 対決 | 猛暑日の有無 vs 太陽エネルギー | 仮想の夏90日、前の60日で合わせ、後ろの30日で検証 |

ページの最後には知識索引（`#kg`）と、オントロジー・書誌パッケージ（`#export`、ZIPダウンロード）があります。

## プロジェクトの経緯（公開情報）

- 2018.08.28 第6回公共データ活用ビジネスアイデア公募展 優秀賞（韓国水力原子力社長賞）
- 2018.09.01 2018 アジアオープンデータハッカソン 大賞（行政安全部長官賞）· HERE賞
- 特許出願: 太陽光データを用いた暑さ被害予測システムおよび方法
- 詳しい紹介: [マネーロボ データジャーナリズム : オープンデータ](https://money-robo.com/datajournalism/)

参加申込書の個人情報（連絡先・生年月日・チームメンバーの個人情報）は、このリポジトリには載せていません。

## ファイル

| 経路 | 内容 |
|---|---|
| `index.html` | 解説ページ（単一ファイル、外部リクエストはフォント1つ） |
| `assets/cover/`, `assets/og/` | 表紙・共有プレビュー・場面の絵3枚（GPT画像APIで生成） |
| `IMAGE_PROMPTS.md` | 高解像度ピクセルアート表紙・場面の絵の指示文 |
| `data/*.csv` | ページに書いた実際の数値（熱中症患者、高齢人口比率、2014・2015の比較） |
| `kg/` | 知識索引の原本（kg.json · refs.json · meta.json） |
| `cover_manifest.json` | 表紙の現況ボードへのリンク |

## データ出典

- 疾病管理庁 熱中症 救急室監視体制 運営結果
- KOSIS e-地方指標 高齢人口比率（2024）、行政安全部 住民登録人口現況
- 公共データポータル 発電所の発電量現況（珍島太陽光発電所）
- 地図の境界: 統計庁2013年行政区域境界に基づく southkorea-maps / seoul-maps の簡略化 GeoJSON

ページ内の黄色いスタンプ `説明用モデル` が付いた図の数字は、実際の統計ではなく、仕組みを示す例示値です。

---

文 · アン・サンソン（(株)M-Robo 代表） · [www.ahnboat.xyz](https://www.ahnboat.xyz) · [www.m-robo.com](https://www.m-robo.com)
キャラクターの絵: 研究室のキャラクターパック（著作権者の許可なく使用不可）

## 絵の作成（OpenAI 画像API）

```
pip install openai pillow
export OPENAI_API_KEY=sk-...
python tools/gen_images.py          # 표지 + 장면 3장
python tools/gen_images.py cover_01 # 하나만 다시
```

指示文は `IMAGE_PROMPTS.md`、キャラクター参考画像は `tools/refs/`。結果は `assets/` に適切なサイズで保存され、`cover_manifest.json` の状態が変わります。場面の絵はファイルができるとページに自動で現れます。

---

<a id="uz"></a>

# Issiqlik laboratoriyasi (heat_wave_lab)

**Issiqlik emas, 'issiqlik zarari'ni bashorat qiladi** — 2018-yilda (M-Robo MChJ) issiqlik zarari bashorati loyihasi (Hot-Visor · Sun-Bot)ni laboratoriya aʼzolari (doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot) bilan xarita va harakatlanuvchi tajriba orqali qayta koʻrib chiqqan sharh sahifasi.

▶ Sahifa: https://adminmrobo.github.io/heat_wave_lab/index.uz.html

## Til

Bu seriya asl koreys tilida va 6 ta xorijiy tilda koʻriladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili orqali kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/heat_wave_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/heat_wave_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/heat_wave_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/heat_wave_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/heat_wave_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/heat_wave_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/heat_wave_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nimalar yoritiladi

| Bosqich | savol | Tajriba |
|---|---|---|
| ① Zarar bashorati | Nimani bashorat qilamiz? | Bir yoz, ikki shahar (issiqlik bashorati va zarar bashorati) |
| ② Quyosh energiyasi | Issiqlik kuchi nima bilan o‘lchanadi? | Quyosh oʻlchagichi — kun davomida toʻplangan quyosh energiyasi |
| ③ Xavf bali | Energiya zararni qanchalik tushuntiradi? | Nuqtalar orasiga chiziq chizish (regressiya, eng kichik kvadratlar, R²) + sunʼiy intellekt hukm boʻlimi |
| ④ Xarita | Qayer ko‘proq xavfli? | 17 ta shahar-viloyat boʻyicha issiqlik zarari xaritasi (haqiqiy qariyalar ulushi + harakatlanuvchi issiq boʻlak) |
| ⑤ Chatbot | Uni qanday harakatga keltiramiz? | Seul 25 tuman tugmali chatbot, qizil zona, boshpanagacha yoʻl koʻrsatish, koreys·ingliz·yapon rejimi, robot jurnalistika gap shablonlari |
| Bellashuv | Issiq kun bor-yoʻqligi va quyosh energiyasi | Taxminiy yoz 90 kun, oldingi 60 kunga moslab, keyingi 30 kunda tekshiriladi |

Sahifa oxirida bilimlar indeksi (`#kg`) va ontologiya·adabiyot toʻplami (`#export`, ZIP yuklab olish) bor.

## Loyiha tarixi (ochiq maʼlumot)

- 2018.08.28 6-chi ochiq maʼlumotdan foydalanish biznes gʻoyasi tanlovi — gʻolib (Koreya suv-elektr atom elektr stansiyasi rahbari mukofoti)
- 2018.09.01 2018 Osiyo ochiq maʼlumotlar hakaton — bosh mukofot (Xavfsizlik va boshqaruv vaziri mukofoti) · HERE mukofoti
- Patent arizasi: quyosh maʼlumotidan foydalanib issiqlik zarari bashorat tizimi va usuli
- Batafsil: [Money Robo maʼlumot jurnalistikasi: ochiq maʼlumot](https://money-robo.com/datajournalism/)

Ishtirok arizasidagi shaxsiy maʼlumotlar (aloqa, tugʻilgan sana, jamoa aʼzolari maʼlumoti) bu omborga kiritilmagan.

## Fayllar

| Yoʻl | Mazmun |
|---|---|
| `index.html` | Sharh sahifasi (yagona fayl, tashqi soʻrov — bitta shrift) |
| `assets/cover/`, `assets/og/` | Muqova, ulashish oldindan koʻrinishi va sahna rasmlari 3 ta (GPT tasvir API bilan yaratilgan) |
| `IMAGE_PROMPTS.md` | Yuqori aniqlikdagi piksel-art muqova va sahna rasmlari uchun koʻrsatma |
| `data/*.csv` | Sahifada yozilgan haqiqiy raqamlar (issiqlik kasallari, qariyalar ulushi, 2014·2015 taqqoslash) |
| `kg/` | Bilimlar indeksi asl nusxasi (kg.json · refs.json · meta.json) |
| `cover_manifest.json` | Muqova holati paneliga ulanish |

## Maʼlumot manbalari

- KDCA issiqlik kasalligi tez yordam kuzatuv tizimi natijalari
- KOSIS e-mahalliy koʻrsatkichlar: qariyalar ulushi (2024), Xavfsizlik va boshqaruv vazirligi aholi roʻyxati
- Ochiq maʼlumotlar portali: elektr stansiyasi ishlab chiqarish holati (Jindo quyosh elektr stansiyasi)
- Xarita chegaralari: 2013-yil statistika boshqarmasi maʼmuriy chegaralari asosida southkorea-maps / seoul-maps soddalashtirilgan GeoJSON

Sahifadagi sariq muhr `Tushuntirish modeli` bilan belgilangan rasmlardagi raqamlar haqiqiy statistika emas, qonuniyatni koʻrsatuvchi namunaviy qiymatlar.

---

Matn · Ahn Sangsun (M-Robo MChJ rahbari) · [www.ahnboat.xyz](https://www.ahnboat.xyz) · [www.m-robo.com](https://www.m-robo.com)
Qahramon rasmlari: laboratoriya qahramonlar toʻplami (muallif roziligisiz foydalanish mumkin emas)

## Rasm yaratish (OpenAI tasvir API)

```
pip install openai pillow
export OPENAI_API_KEY=sk-...
python tools/gen_images.py          # 표지 + 장면 3장
python tools/gen_images.py cover_01 # 하나만 다시
```

Koʻrsatmalar `IMAGE_PROMPTS.md` da, qahramon namunaviy rasmlari `tools/refs/` da. Natijalar `assets/` ga mos oʻlchamda saqlanadi va `cover_manifest.json` holati oʻzgaradi. Sahna rasmi fayli paydo boʻlganda sahifada avtomatik koʻrinadi.

---

<a id="ru"></a>

# Лаборатория жары (heat_wave_lab)

**Прогнозируем не «жару», а «ущерб от жары»** — разбор проекта (ООО «М-Робо», 2018): прогноз ущерба от жары (Hot-Visor · Sun-Bot), пересказанный через сотрудников лаборатории (доктор, ассистент Хару, исследователь-дрозофила, АбаБот) вместе с картой и интерактивным опытом.

▶ Страница: https://adminmrobo.github.io/heat_wave_lab/index.ru.html

## Язык

Эта серия доступна на корейском (оригинал) и ещё на 6 языках.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на нём. Переведённая ссылка открывается как есть.
- Добавьте к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/heat_wave_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/heat_wave_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/heat_wave_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/heat_wave_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/heat_wave_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/heat_wave_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/heat_wave_lab/index.vi.html) |
<!-- /i18n:langtable -->

## О чём эта страница

| Уровень | вопрос | Эксперимент |
|---|---|---|
| ① Прогноз ущерба | Что прогнозируем? | Одно лето, два района (прогноз жары vs прогноз ущерба) |
| ② Солнечная энергия | Чем измеряем силу жары? | Солнечный счётчик — энергия солнца за день |
| ③ Балл риска | Насколько энергия объясняет ущерб? | Проводим линию через точки (регрессия, МНК, R²) + угол «суд ИИ» |
| ④ Карта | Где опаснее? | Карта рисков ущерба от жары в 17 регионах (реальная доля пожилых + движущийся очаг жары) |
| ⑤ Чат-бот | Как заставить действовать? | Чат-бот с кнопками по 25 районам Сеула, красные зоны, маршрут к приюту, режимы на корейском, английском и японском, шаблоны робожурналистики |
| Поединок | Дни жары vs солнечная энергия | Виртуальное лето из 90 дней: подгонка на первых 60, проверка на последних 30 |

В конце страницы — указатель знаний (`#kg`) и пакет онтологии и библиографии (`#export`, скачивание ZIP).

## История проекта (открытые сведения)

- 2018.08.28 — Премия Почёта «Конкурс бизнес-идей по использованию открытых данных» (6-й), премия президента Korea Hydro & Nuclear Power
- 2018.09.01 — Гран-при «Азиатский хакатон открытых данных 2018» (премия министра внутренних дел и безопасности) · премия HERE
- Заявка на патент: система и способ прогнозирования ущерба от жары с использованием данных солнечной энергетики
- Подробнее: [Data journalism Money-Robo: открытые данные](https://money-robo.com/datajournalism/)

Личные данные из заявки (контакты, дата рождения, сведения о членах команды) в этом репозитории не публикуются.

## Файлы

| Путь | Содержание |
|---|---|
| `index.html` | Страница разбора (один файл, внешний запрос — только шрифт) |
| `assets/cover/`, `assets/og/` | Обложка, превью для соцсетей и 3 сюжетных рисунка (созданы через API изображений GPT) |
| `IMAGE_PROMPTS.md` | Инструкции к пиксельным обложке и сюжетным рисункам высокого разрешения |
| `data/*.csv` | Реальные цифры со страницы (заболевшие от теплового удара, доля пожилых, сравнение 2014 и 2015) |
| `kg/` | Исходники указателя знаний (kg.json · refs.json · meta.json) |
| `cover_manifest.json` | Связь с табло обложки |

## Источники данных

- Результаты системы наблюдения за заболеваемостью от жары KDCA (эпидемиологическая служба)
- KOSIS e-지방지표 고령인구비율(2024), 행정안전부 주민등록인구현황
- Открытый портал данных: выработка электростанций (солнечная электростанция Чиндо)
- Границы карты: упрощённый GeoJSON на основе административных границ 2013 года (Статистическое управление Кореи) — southkorea-maps / seoul-maps

Цифры на рисунках с жёлтой пометкой `Учебная модель` — не реальная статистика, а иллюстративные значения, показывающие принцип.

---

Текст — Ahn Sangsun (генеральный директор M-Robo) · [www.ahnboat.xyz](https://www.ahnboat.xyz) · [www.m-robo.com](https://www.m-robo.com)
Персонажи: набор персонажей лаборатории (без разрешения правообладателя использовать нельзя)

## Создание изображений (API изображений OpenAI)

```
pip install openai pillow
export OPENAI_API_KEY=sk-...
python tools/gen_images.py          # 표지 + 장면 3장
python tools/gen_images.py cover_01 # 하나만 다시
```

Инструкции — в `IMAGE_PROMPTS.md`, опорные рисунки персонажей — в `tools/refs/`. Результаты сохраняются в `assets/` подходящего размера, статус в `cover_manifest.json` обновляется. Сюжетные рисунки появятся на странице автоматически, когда файлы будут созданы.

---

<a id="vi"></a>

# Phòng thí nghiệm nắng nóng (heat_wave_lab)

**Dự báo 'thiệt hại do nắng nóng' chứ không phải 'nắng nóng'** — Trang giải thích này làm lại dự án dự báo thiệt hại do nắng nóng năm 2018 của (Công ty) M-Robo (Hot-Visor · Sun-Bot) cùng các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý Haru · Nhà nghiên cứu Ruồi giấm · AbaBot) qua bản đồ và thí nghiệm tương tác.

▶ Trang: https://adminmrobo.github.io/heat_wave_lab/index.vi.html

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch, trang mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/heat_wave_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/heat_wave_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/heat_wave_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/heat_wave_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/heat_wave_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/heat_wave_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/heat_wave_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nội dung

| Bước | Hỏi | Thí nghiệm |
|---|---|---|
| ① Dự báo thiệt hại | Dự báo cái gì? | Cùng một mùa hè, hai thị trấn (dự báo nắng nóng vs dự báo thiệt hại) |
| ② Năng lượng mặt trời | Đo cường độ nắng nóng bằng gì? | Máy đo nắng — năng lượng mặt trời thu được trong một ngày |
| ③ Điểm nguy cơ | Năng lượng giải thích được bao nhiêu thiệt hại? | Kẻ đường qua các điểm (hồi quy, bình phương tối thiểu, R²) + góc phán đoán AI |
| ④ Bản đồ | Đâu nguy hiểm hơn? | Bản đồ nguy cơ thiệt hại nắng nóng 17 tỉnh thành (tỷ lệ dân số cao tuổi thực tế + khối nóng di chuyển) |
| ⑤ Chatbot | Làm sao để người ta hành động? | Chatbot nút bấm cho 25 quận Seoul, vùng đỏ, chỉ đường tới nơi trú mát, chế độ Hàn·Anh·Nhật, khung câu báo chí do robot viết |
| Đối đầu | Ngày nắng nóng hay năng lượng nắng? | Mùa hè ảo 90 ngày, khớp 60 ngày đầu và kiểm chứng 30 ngày sau |

Cuối trang có chỉ mục tri thức (`#kg`) và gói bản thể học·thư mục (`#export`, tải ZIP).

## Lịch sử dự án (thông tin công khai)

- 2018.08.28 Giải Khuyến khích cuộc thi ý tưởng kinh doanh ứng dụng dữ liệu mở công (Giải Giám đốc Công ty Thủy điện Hàn Quốc)
- 2018.09.01 Giải Nhất Hackathon Dữ liệu mở châu Á 2018 (Giải Bộ trưởng Bộ An toàn Hành chính) · Giải HERE
- Đơn xin cấp bằng sáng chế: Hệ thống và phương pháp dự báo thiệt hại nắng nóng dùng dữ liệu năng lượng mặt trời
- Giới thiệu chi tiết: [Báo chí dữ liệu Moneyrobo: Dữ liệu mở](https://money-robo.com/datajournalism/)

Thông tin cá nhân trong đơn đăng ký tham gia (liên hệ, ngày sinh, thông tin thành viên) không được đưa vào kho lưu trữ này.

## Tệp

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Trang giải thích (một tệp, yêu cầu bên ngoài chỉ có phông chữ) |
| `assets/cover/`, `assets/og/` | Bìa·ảnh xem trước chia sẻ·3 ảnh cảnh (tạo bằng GPT Image API) |
| `IMAGE_PROMPTS.md` | Chỉ dẫn ảnh bìa pixel art và ảnh cảnh độ phân giải cao |
| `data/*.csv` | Số liệu thực tế đưa vào trang (ca bệnh nắng nóng, tỷ lệ dân số cao tuổi, so sánh 2014·2015) |
| `kg/` | Bản gốc chỉ mục tri thức (kg.json · refs.json · meta.json) |
| `cover_manifest.json` | Liên kết bảng hiện trạng trên bìa |

## Nguồn dữ liệu

- Kết quả hệ thống giám sát phòng cấp cứu bệnh nhân nắng nóng của Cơ quan Phòng chống Dịch bệnh (KDCA)
- KOSIS e-Local Indicators tỷ lệ dân số cao tuổi (2024), Dữ liệu dân cư đăng ký của Bộ An toàn Hành chính
- Dữ liệu phát điện nhà máy điện (nhà máy điện mặt trời Jindo) trên Cổng dữ liệu công
- Ranh giới bản đồ: GeoJSON đơn giản hóa southkorea-maps / seoul-maps dựa trên ranh giới hành chính thống kê 2013

Các con số trong hình có nhãn đóng dấu vàng `Mô hình minh họa` là giá trị ví dụ để trình bày nguyên lý, không phải thống kê thực tế.

---

Văn bản · Ahn Sangsun (Giám đốc (Công ty) M-Robo) · [www.ahnboat.xyz](https://www.ahnboat.xyz) · [www.m-robo.com](https://www.m-robo.com)
Hình nhân vật: bộ nhân vật phòng thí nghiệm (không được dùng nếu không có sự cho phép của bản quyền)

## Tạo hình ảnh (OpenAI Image API)

```
pip install openai pillow
export OPENAI_API_KEY=sk-...
python tools/gen_images.py          # 표지 + 장면 3장
python tools/gen_images.py cover_01 # 하나만 다시
```

Chỉ dẫn nằm trong `IMAGE_PROMPTS.md`, ảnh tham chiếu nhân vật trong `tools/refs/`. Kết quả được lưu vào `assets/` đúng kích thước và trạng thái trong `cover_manifest.json` được cập nhật. Ảnh cảnh sẽ tự xuất hiện trên trang khi tệp đã có.
