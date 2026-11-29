# nc-quadric-surface

大川新之介・植田一石の共同研究。プロジェクトの共同性と各論文の著者確定は区別する。

O-marked 非可換二次曲面の分類、内在的モジュライ、AS/avatar/QPの比較。

2026-11-29 / v1.87。GitHub main が正本。最初に [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md) を読む。[research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa) は共同研究の入口。

## Cloud Codexの開始点

[公表工程表](PUBLICATION_ROADMAP.md)が完成条件D1–D6と現在の判定・実行課題R1–R5の正本。[CLOUD_CODEX.md](CLOUD_CODEX.md)に起動依頼文、環境準備、検証、保存・中断時の再開手順を置く。目標は、研究価値を最大化しながら、証明と一次資料比較を備えた日本語公表候補版をmainに保存すること。現在は候補版未完成であり、環境整備・数学の完成・共同研究の公表合意を区別する。

既知の誤りがなければR1の中心依存と公表単位の確定から始め、R2の文献比較を並行する。強化研究R3/R4は得られた証拠に応じて選び、独立な編集・公表準備を止めない。完了条件を満たすまで、研究・編集・検証・保存・次課題の選択を繰り返す。

## 到達点と次の課題

**研究価値の最大化を最優先に、公表へ向けた研究と編集を進める。** [公表工程表](PUBLICATION_ROADMAP.md) に、中心結果の点検、価値を高める研究、原稿構成、証明・再現資産、最終稿、公表手続の各工程と達成条件を記す。課題順と論文の分割・統合は進展に応じて見直す。

現行成果は、A の全 pointed exact 分類、B の内在的相対モジュライと境界・標識忘却の障害、C の相対 AS/avatar/QP 比較と全 H2 の good moduli・spectral 幾何である。原稿内の証明と、今回の点検・計算・組版・新規性確認は区別する。

Bには、一致根対を通る正規形上の偏極回収式を追加した。Cには、良モジュライ上の ruling 忘却の二分岐成分、特殊点の長さ4のfiber、中央開の横断A1型を追加し、序論を再構成した。次は原稿間の証明依存と一次資料との差を閉じ、枠依存の解消、分岐の大域座標と既存自己同値記述の対応、最終編集を進める。一般枠・cubic横断方向の全解決は一律の公表条件にしない。詳細な証明と未解決範囲は [研究方針](00_research_plan.md)・[研究ノート](notes/research_notes.md) を参照する。

## 公表用原稿

| 原稿 | 役割 |
|---|---|
| [A — nc-quadric-surface.tex](papers/nc-quadric-surface.tex) | 主原稿。強いH2の体上の全pointed exact分類、cubic/noncubicの全被覆と同値判定。分割節は papers/sections/。 |
| [B — nc-quadric-surface-moduli.tex](papers/nc-quadric-surface-moduli.tex) | 内在的相対H2の代数性・smooth性・境界・慣性・good/coarse moduli・形式対。楕円型の標識忘却と無標識モジュライの対角の障害。分割節は papers/moduli/。 |
| [C — nc-quadric-surface-avatar.tex](papers/nc-quadric-surface-avatar.tex) | 指定AS/avatar/8・10・12矢QPの相対分類と比較、全H2のgood moduli、忘却射・fiber、spectral境界。分割節は papers/quiver-avatar/。 |

Aの体上分類の公表前内部監査F6を2026-11-25に完了した。Bの指定七項目の点検記録は同日付。Cの指定四項目の内部監査と一次資料照合を完了した。三稿の先行結果との比較を序論に収録した。Bの主結果、CのS1–S5は原稿上証明されている。Cの指定範囲のS6点検を2026-11-24に記録した。全数学的独立監査、網羅的新規性、外部査読、形式証明は別状態である。正確な仮定、既知結果との関係、未解決の核心は研究方針・論文を参照する。CのMorita比較は指定cotangent表示群oidに限る。比較やCY構造の一般化は完了条件に含めない。幾何点分類と相対stack、good moduliとcoarse moduliを区別する。

## 現行資料

- [公表工程表](PUBLICATION_ROADMAP.md)：価値最大化の判断基準、可変の工程と達成条件。
- [研究ノート](notes/research_notes.md)：補助定理・反例・計算・証明監査と再現性の範囲。
- [文献ノート](notes/literature.md)、[共通BibTeX](papers/references.bib)：一次資料・定理番号・比較。
- [Ore変形の研究ノート](notes/ore_quadric_deformations.md)：別の具体的変形の証明と境界。
- [computations/](computations/)：厳密計算・独立検算。
- [CLOUD_CODEX.md](CLOUD_CODEX.md)：環境と継続実行手順。

## 組版と検証

Python 3.9以上とSymPy、LuaTeX-jaを含むTeX Live/MacTeX、latexmk、BibTeX。PDF表示確認にはPoppler等を用いる。リポジトリのルートで次を実行する。

```sh
bash scripts/bootstrap.sh
python3 scripts/check.py doctor --strict
python3 scripts/check.py papers
python3 scripts/check.py math
latexmk papers/nc-quadric-surface.tex
latexmk papers/nc-quadric-surface-moduli.tex
latexmk papers/nc-quadric-surface-avatar.tex
```

bootstrapの0は依存が利用可能な状態を表し、導入失敗は1、不足は2。`doctor --strict`の不足も2となる。準備処理や機械検査だけで数学的な完成を判定しない。既存環境の診断だけなら`doctor`を使い、必要なTeX等の導入は [Cloud手順](CLOUD_CODEX.md) を参照する。

計算を選ぶ場合は `python3 scripts/check.py math --only verify_noncubic_polarization_coordinates` のように指定できる。`--only`は複数指定可。全通常suiteと、個別の重い検算・計算証明書は区別する。個別原稿の検証は例えば

```sh
python3 scripts/check.py all --manuscript papers/nc-quadric-surface-avatar.tex
```

のように指定する。Aの既定原稿は papers/nc-quadric-surface.tex。出力は build/ 内の同名PDF・synctex.gz。VS Codeではリポジトリのルートを開き、LaTeX Workshopから主原稿または対応するroot指定のある分割節を組版する。macOSではMacTeXの /Library/TeX/texbin を既存設定が補う。papers/ に移動して別のlatexmk設定を誤用しない。

2026-11-29に、A v1.73（79頁）、B v0.46（249頁）、C v4.72（416頁）のLuaLaTeX・SyncTeX、三稿の参照、新しい二検算と既存pencil検算を確認した。追加節・序論・書誌等の代表22頁を表示確認した。[検証範囲と環境](notes/research_notes.md#公表に向けた編集と再現)を参照する。

checkerのPASS/FAIL/SKIPは実行した検査の結果のみを示す。Cのビルド再現、計算・文献照合は研究ノートに記載する。Cで用いる四層分類と相対再埋め込み・並進は本文で証明する。PDF・組版中間物・環境キャッシュは追跡しない。

## 保存と更新

研究成果は現行論文・研究ノート・研究方針へ統合し、通常commitでmainへ保存する。保存結果を確認して共同研究hub research-hub-okawaを更新する。詳細な研究課題や証明はhubへ重複させない。
