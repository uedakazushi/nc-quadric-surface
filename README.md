# nc-quadric-surface

大川新之介・植田一石の共同研究。プロジェクトの共同性と各論文の著者確定は区別する。

O-marked 非可換二次曲面の分類、内在的モジュライ、AS/avatar/QP再構成、良モジュライ、spectral/Fricke境界。

2026-11-29 / v1.90。GitHub main が正本。最初に [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md) を読む。[research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa) は共同研究の入口。

## Cloud Codexの開始点

公表単位は五稿 A–E（I–V）。[公表工程表](PUBLICATION_ROADMAP.md) D1–D6を五稿について確認し、研究価値の最大化を最優先に編集・必要な研究・再現を進める。五稿への本文再編と指定経路の証明・一次資料点検を完了し、mainへ統合した。全五稿のLuaLaTeX・SyncTeXと300箇所の原稿間参照を確認した。重点読解・代表頁の表示確認の範囲は研究ノートに明記し、全頁の独立数学監査・網羅的新規性確認と区別する。[起動・再現手順](CLOUD_CODEX.md)は同じrepoのルートから使える。

## 到達点と次の課題

体上の全pointed exact分類、相対Abel族と全Isom、有限窓からのAS/heart復元、全H2の良モジュライ、spectral相対射と境界障害には原稿上の証明がある。これらを、分類・相対モジュライ・表示再構成・商幾何・spectral境界の五つの問いへ再配置した。Aの余核消滅、Dの不変idealの降下を直接説明し、C/Eの相対siteと射の範囲を明確にした。数学的な追加主張と、既存証明の移管・依存整理は区別する。

次はこの五稿に対する共同研究者の内容確認と公表判断である。一般枠での偏極回収や全特異層の分類は発展課題であり、公表候補版の必要な証明と混同しない。

## 公表用原稿

| 原稿 | 現行版・組版頁数 | 役割 |
|---|---|---|
| [A / I — nc-quadric-surface.tex](papers/nc-quadric-surface.tex) | v1.76・80頁 | 主原稿。構造対象だけを保つ全H2の体上分類と二行列判定。papers/sections/。 |
| [B / II — nc-quadric-surface-moduli.tex](papers/nc-quadric-surface-moduli.tex) | v0.49・260頁 | 内在的相対H2・境界・慣性・偏極・無標識対角障害。二rulingと有限foundation認識を共通基礎として集約。papers/moduli/。 |
| [C / III — nc-quadric-surface-avatar.tex](papers/nc-quadric-surface-avatar.tex) | v5.1・279頁 | 有限foundationと全整数線束からのAS/heart復元、avatar・8/10/12矢QPの相対比較。papers/quiver-avatar/。 |
| [D / IV — nc-quadric-surface-good-moduli.tex](papers/nc-quadric-surface-good-moduli.tex) | v0.2・58頁 | 全H2の良モジュライ・半不変式環・ruling分岐と非平坦fiber・既存GITとの比較。papers/good-moduli/。 |
| [E / V — nc-quadric-surface-spectral.tex](papers/nc-quadric-surface-spectral.tex) | v0.2・81頁 | spectral二同種・相対gerbe・持上げと延長障害・二次自己双対TF標的へのFricke延長。papers/spectral/。 |

共通定理の証明正本は一箇所に置き、他稿は仮定・結論・番号を指定して引用する。成立済みの成果・必要な証明・再現資産は保持し、頁数を揃えるために削らない。各稿の確実性・依存は[研究方針](00_research_plan.md)と[研究ノート](notes/research_notes.md#論文の責任範囲と検証を要する依存)を参照。内部点検・計算・組版・全数学的独立監査・網羅的新規性・外部査読・形式証明は別の状態である。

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
latexmk papers/nc-quadric-surface-good-moduli.tex
latexmk papers/nc-quadric-surface-spectral.tex
python3 scripts/paper_references.py
```

bootstrapの0は依存が利用可能な状態を表し、導入失敗は1、不足は2。`doctor --strict`の不足も2となる。準備処理や機械検査だけで数学的な完成を判定しない。既存環境の診断だけなら`doctor`を使い、必要なTeX等の導入は [Cloud手順](CLOUD_CODEX.md) を参照する。

計算を選ぶ場合は `python3 scripts/check.py math --only verify_noncubic_polarization_coordinates` のように指定できる。`--only`は複数指定可。全通常suiteと、個別の重い検算・計算証明書は区別する。個別原稿の検証は例えば

```sh
python3 scripts/check.py all --manuscript papers/nc-quadric-surface-avatar.tex
```

のように指定する。Aの既定原稿は papers/nc-quadric-surface.tex。出力は build/ 内の同名PDF・synctex.gz。VS Codeではリポジトリのルートを開き、LaTeX Workshopから主原稿または対応するroot指定のある分割節を組版する。macOSではMacTeXの /Library/TeX/texbin を既存設定が補う。papers/ に移動して別のlatexmk設定を誤用しない。

別稿の定理・式は、TeX ソースでは安定ラベルを保持し、PDF では相手稿で実際に印刷される「命題」「系」「式」などの番号で示す。番号表を同梱しているため各稿は単独で組版できる。五稿を組版した後、上の最終コマンドで同梱番号表をauxと照合する。定理番号を変更した場合は `python3 scripts/paper_references.py --update` で番号表を更新し、再組版して照合する。新しい別稿ラベルの初回組版では `--update --bootstrap` で暫定表を作れるが、`PROVISIONAL` の表は検証済みではない。五稿のauxが揃ってからbootstrapなしで更新・再組版・照合する。

公表候補版の全計算を再現するときは、Python 3.12 の仮想環境に通常依存と NumPy・Numba を入れ、assert を有効にして次を実行する。通常 suite の48本に加え、ここには接空間・二次変形・有限窓等の13本が含まれる。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt numpy==2.3.5 numba==0.68.1
for source in computations/*.py; do
  .venv/bin/python "$source" || exit 1
done
```

原稿ごとの頁・表示点検・検算の範囲は[研究ノート](notes/research_notes.md#公表に向けた編集と再現)に記す。

checkerのPASS/FAIL/SKIPは実行した検査の結果のみを示す。再編前の計算・文献照合と、五稿化後の確認は研究ノートで区別する。Cで用いる四層分類と相対再埋め込み・並進は本文で証明する。PDF・組版中間物・環境キャッシュは追跡しない。

## 保存と更新

研究成果は現行論文・研究ノート・研究方針へ統合し、通常commitでmainへ保存する。保存結果を確認して共同研究hub research-hub-okawaを更新する。詳細な研究課題や証明はhubへ重複させない。
