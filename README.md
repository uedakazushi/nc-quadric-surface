# nc-quadric-surface

大川新之介・植田一石の共同研究。プロジェクトの共同性と各論文の著者確定は区別する。

O-marked 非可換二次曲面の分類、内在的モジュライ、AS/avatar/QPの比較。

2026-11-29 / v1.88。GitHub main が正本。最初に [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md) を読む。[research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa) は共同研究の入口。

## Cloud Codexの開始点

[公表工程表](PUBLICATION_ROADMAP.md) に D1–D6 の判定と根拠をまとめる。2026-11-29、A v1.74（79頁）・B v0.47（251頁）・C v4.73（415頁）は D1–D6 を満たす日本語公表候補版として内部確認を完了した。[起動・再現手順](CLOUD_CODEX.md)は同じリポジトリのルートから使える。

## 到達点と次の課題

A は構造対象を保つ体上の同値を二行列で判定する。B は相対族と全同型の降下を扱い、一致根対上で四つの生成元直線を並べ替えても canonical 偏極を判定できることを示す。C は有限窓からの復元と実現可能開を通じて良モジュライを構成する。滑らかな正則半単純楕円開では二つの分岐因子が異なる二捩れ条件に対応し、一方だけを満たす一般点の慣性も区別できる。[証明と範囲](notes/research_notes.md#論文の責任範囲と検証を要する依存)・[一次資料との比較](notes/literature.md)

公表単位はこの三稿とする。共同研究者による著者・謝辞・英文化・外部公表の判断は別段階に置く。一般の関係式枠での偏極回収と全特異層の分類は発展課題である。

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
python3 scripts/paper_references.py
```

bootstrapの0は依存が利用可能な状態を表し、導入失敗は1、不足は2。`doctor --strict`の不足も2となる。準備処理や機械検査だけで数学的な完成を判定しない。既存環境の診断だけなら`doctor`を使い、必要なTeX等の導入は [Cloud手順](CLOUD_CODEX.md) を参照する。

計算を選ぶ場合は `python3 scripts/check.py math --only verify_noncubic_polarization_coordinates` のように指定できる。`--only`は複数指定可。全通常suiteと、個別の重い検算・計算証明書は区別する。個別原稿の検証は例えば

```sh
python3 scripts/check.py all --manuscript papers/nc-quadric-surface-avatar.tex
```

のように指定する。Aの既定原稿は papers/nc-quadric-surface.tex。出力は build/ 内の同名PDF・synctex.gz。VS Codeではリポジトリのルートを開き、LaTeX Workshopから主原稿または対応するroot指定のある分割節を組版する。macOSではMacTeXの /Library/TeX/texbin を既存設定が補う。papers/ に移動して別のlatexmk設定を誤用しない。

別稿の定理・式は、TeX ソースでは安定ラベルを保持し、PDF では相手稿で実際に印刷される「命題」「系」「式」などの番号で示す。番号表を同梱しているため各稿は単独で組版できる。三稿を組版した後、上の最終コマンドで組版結果と照合する。定理番号を変更した場合は `python3 scripts/paper_references.py --update` で番号表を更新し、再組版して照合する。

公表候補版の全計算を再現するときは、Python 3.12 の仮想環境に通常依存と NumPy・Numba を入れ、assert を有効にして次を実行する。通常 suite の48本に加え、ここには接空間・二次変形・有限窓等の13本が含まれる。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt numpy==2.3.5 numba==0.68.1
for source in computations/*.py; do
  .venv/bin/python "$source" || exit 1
done
```

原稿ごとの頁・表示点検・検算の範囲は[研究ノート](notes/research_notes.md#公表に向けた編集と再現)に記す。

checkerのPASS/FAIL/SKIPは実行した検査の結果のみを示す。Cのビルド再現、計算・文献照合は研究ノートに記載する。Cで用いる四層分類と相対再埋め込み・並進は本文で証明する。PDF・組版中間物・環境キャッシュは追跡しない。

## 保存と更新

研究成果は現行論文・研究ノート・研究方針へ統合し、通常commitでmainへ保存する。保存結果を確認して共同研究hub research-hub-okawaを更新する。詳細な研究課題や証明はhubへ重複させない。
