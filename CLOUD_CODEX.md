# Cloud Codexで公表候補版まで進める

2026-11-29 / v0.32。研究目的は [00_research_plan.md](00_research_plan.md)、恒常的な実行規則は [AGENTS.md](AGENTS.md)、完成条件・課題・現在の判定は [PUBLICATION_ROADMAP.md](PUBLICATION_ROADMAP.md) が正本。本書は環境・継続・検証・保存の手引きであり、数学的な課題表を複製しない。

## 起動時の依頼文

対象repositoryは `uedakazushi/nc-quadric-surface`、再開の正本は最新main。Cloudのtaskまたは長時間実行の目標には次を指定する。

> AGENTS.md、00_research_plan.md、PUBLICATION_ROADMAP.md、CLOUD_CODEX.mdを読み、研究価値の最大化を最優先として、五稿A–Eそれぞれについて工程表D1–D6を満たす日本語公表候補版まで研究と編集を進めて下さい。既知の誤りがなければ工程表に記した最優先の未達条件から着手し、一次資料比較R3を必要に応じて並行して下さい。各単位で証明・反例・文献比較・原稿を実際に進め、必要な検証と通常保存を行い、実行可能な未達条件が残る限り次へ進んで下さい。課題順と公表単位は得られた証拠に応じて変更して下さい。一般枠の偏極認識などの強化課題だけで全体を止めず、必須の証明欠落を隠して完成扱いもしないで下さい。中断時は未達条件と次の命題・式・コマンドを現行資料に残して下さい。外部公表・投稿は、候補版と判断資料を整えた後の共同研究合意と区別して下さい。

この依頼は通常の研究・編集・検証・mainへの保存を含む。新しいtaskを作成したこと、環境をPublishしたこと、他のtaskが無期限に再起動することは、repoの整備からは帰結しない。サービス側の実行上限に達した場合は、保存した現在状態から次のtaskで続ける。

## 最初の確認

1. 現在のcheckout・未commit変更・mainとの差を確認する。最新remoteを取得し、並行変更を保持する。作業者の変更を消すresetやforce pushは使わない。
2. 上記四文書と共有hubの該当項目を読む。hubへアクセスできなくても対象repoの現行資料を使って進め、未確認情報を推測しない。
3. 下の軽い検査を実行する。巨大な研究ノートの全文ではなく、工程表の入口と定理ラベルから必要な節を読む。旧版の監査は、現在の入力に適用する範囲を確認して再利用する。

```sh
git status --short --branch
git fetch origin main
git log -1 --oneline origin/main
python3 scripts/check.py doctor
python3 scripts/check.py papers
```

`git fetch`や診断が失敗しても、既存の未保存変更は保持する。認証・ネットワークの制約と数学上の障害は区別する。`papers`はPython標準ライブラリだけで動く。

## 環境の準備

既に必要な依存がある環境では、次だけでよい。スクリプトはrepoの位置を自分で解決する。

```sh
bash scripts/bootstrap.sh
python3 scripts/check.py doctor --strict
```

通常計算の宣言依存は [requirements.txt](requirements.txt) のSymPy・mpmath。Python 3.9以上を用いる。bootstrapは宣言版が使える既存Pythonまたは`.venv`を再利用し、利用できれば依存導入の通信を行わない。不足時だけrepo内の隔離`.venv`へ導入する。既存の壊れた`.venv`は勝手に削除せず、不足を報告する。Pythonを明示する場合は`QUADRIC_PYTHON`に実行ファイルの絶対パスを渡す。checkerの選択順は既存のrepo内`.venv`、`QUADRIC_PYTHON`、checker自身のPythonであり、壊れた`.venv`も黙って飛ばさない。bootstrapの自動探索が別のPythonを見つけた場合は、表示された`Next diagnostic`の実行ファイルを使うか、その絶対パスを`QUADRIC_PYTHON`に指定する。計算のassertを有効に保つため、`python -O`/`-OO`や`PYTHONOPTIMIZE`を使用しない。

LuaTeX-ja・latexmk・BibTeX・必要なフォント・Popplerも準備する場合は、次をInstall scriptの候補とする。

```sh
set -e
bash scripts/bootstrap.sh --with-tex
python3 scripts/check.py doctor --strict
python3 scripts/check.py papers
```

`--with-tex`は既にrootとして動いているDebian/Ubuntu環境でのみapt導入を試す。sudoや権限の変更を自動で行わない。他OS・権限のない環境では、既存TeX Live/MacTeX等を利用する。依存不足時は利用可能な証明・文献・ソース作業を続ける。旧taskのTeX overlay、一時絶対パス、外部研究のcacheを標準環境の前提にしない。

| 終了状態 | 意味と扱い |
|---|---|
| bootstrap 0 | 宣言した依存が利用可能。数学・組版を検証した意味ではない。 |
| bootstrap 1 | 導入等の実行に失敗。原因を直して必要な処理だけ再実行する。 |
| bootstrap 2 | 必要依存が不足。準備完了としない。独立な研究・編集は進める。 |
| doctor 0 | 通常は診断処理の終了。`--strict`付きの場合だけ、要求依存の不足がないことを表す。 |
| doctor --strict 2 | 通常計算・TeX・PDF表示の依存に不足。実際のbuild成功やフォント表示は別途確認する。 |

重い接空間検算などのNumPy/Numbaは通常suiteの依存と分ける。公表する証明にその計算証明書が必要なら、研究ノートと該当スクリプトから入力・依存・実行条件を確認して再現する。通常suiteが通っただけで未登録の証明書を確認済みにしない。

Cloudの再利用環境を整えるときは、接続するrepoと既存の公開範囲を維持し、Install scriptを実際に試してから環境をPublish/Republishする。repoへの保存、環境設定の保存、Publish、新しいtaskでの実行確認は別々の操作である。既存taskが新しい環境へ自動的に置き換わるとも仮定しない。

必要な通信先は、GitHubの対象repo・共有hub、Python/OSの依存配布元、および[文献ノート](notes/literature.md)に記した一次資料のホスト。許可済みの接続・connectorを使い、取得不能なら資料名・必要箇所を残して別課題を進める。認証情報をrepoに保存せず、アクセス権・公開範囲を変更して解決しない。

## 検証を選ぶ

検証は変更に必要な範囲から行う。数学の証明、内部点検、厳密計算、組版、表示、保存の結果は別々に記す。

| コマンド | 検証する範囲 |
|---|---|
| `python3 scripts/check.py doctor --strict` | 宣言Python依存・TeX・PDF確認コマンド。通信と書込認証、論文の証明は未確認。 |
| `python3 scripts/check.py papers` | 五稿のinput/root・ラベル・引用・原稿間参照、ローカル資料・設定・追跡対象。 |
| `python3 scripts/check.py math --only verify_noncubic_polarization_coordinates` | 指定した登録済み計算。`--only`を反復して複数指定できる。 |
| `python3 scripts/check.py math` | 登録された通常suiteの全計算。`computations/`の全ファイルとは限らない。 |
| `python3 scripts/check.py build --manuscript papers/nc-quadric-surface.tex` | 指定稿のLuaLaTeX、最終ログ、PDF・SyncTeX。目視確認は含まない。 |
| `python3 scripts/check.py all --manuscript papers/nc-quadric-surface-moduli.tex` | 指定稿のsources、通常math suite、build。必要に応じて`--only`で計算を限定する。 |

同梱の番号表を用いた五稿の再現は、次の順に実行する。番号表に `PROVISIONAL` がある間は、原稿間の印刷番号を検証済みとしない。

```sh
python3 scripts/check.py doctor --strict
python3 scripts/check.py papers
python3 scripts/check.py build --manuscript papers/nc-quadric-surface.tex
python3 scripts/check.py build --manuscript papers/nc-quadric-surface-moduli.tex
python3 scripts/check.py build --manuscript papers/nc-quadric-surface-avatar.tex
python3 scripts/check.py build --manuscript papers/nc-quadric-surface-good-moduli.tex
python3 scripts/check.py build --manuscript papers/nc-quadric-surface-spectral.tex
python3 scripts/paper_references.py
```

番号表が一致すれば再現は終了する。定理番号を変更して不一致となった場合は `python3 scripts/paper_references.py --update` を実行し、上の五つの `build` と番号照合をもう一度実行する。別稿へラベルを新設・移管して同梱表では初回組版ができないときだけ、`python3 scripts/paper_references.py --update --bootstrap` で仮表を作る。この `--bootstrap` は組版を可能にするだけであり、正常な最終検査はこの仮表を受け付けない。番号がなお変わった場合は通常の `--update` と再組版を反復して一致させる。

出力先は`build/`の同名PDFと`.synctex.gz`。参照未解決・文字欠落・はみ出し等は修正し、表示に影響する変更はPDFの該当頁を確認する。既知の限定的な環境警告を区別しても、ログ全体を無視しない。VS Codeの設定検査、レシピ相当コマンド、UIの実操作も別の確認である。

checkerは**PASS=0、FAIL=1、SKIP=2**。引数誤りも2なので出力を読む。依存不足により未実行ならD5を満たしたとしない。コード0は記載した機械検査だけの合格であり、D1–D6、新規性、全H2分類、形式証明の認証ではない。PDF・組版中間物・cache・`.venv`はGitに追跡しない。

## 研究と編集の反復

1. 工程表から未達条件に直結する一単位を選び、入口の定理・証明・文献を読む。課題の肯定・否定・既知性・本質的障害のどれが成果になるかを明確にする。
2. 証明・反例・比較・編集を実行する。独立な部分は担当ファイルを分けて委任できる。同じ原稿を複数担当が同時に書き換えない。
3. 新しい主張の仮定・依存・証明と反例を点検し、必要計算・ソース確認・組版を実行する。以前の点検結果を今回の再実行と呼ばない。
4. 原稿の適切な節と研究/文献ノートへ統合し、方針・工程表・READMEの必要箇所だけ更新する。別の作業ログ・旧版コピー・重複todoを増やさない。
5. 通常保存し、残るD条件と実行可能な課題を再評価して続ける。一つの補題の完成、予定の試行回数、工程表の更新だけで全体を完了扱いしない。

詰まった場合は、使えない仮定・最小反例・具体的な未解決写像を記し、入力を変える必要のある課題と独立課題を分ける。必要な一次資料や権限がないときも同じ扱いにする。R3/R4の未解決はそれだけで公表の阻害条件ではないが、主定理の未証明入力は阻害条件である。

## 保存と再開

- **前回の成功したpushから約15分以内を原則**に、意味のある単位を通常コミットで保存する。これは停止時刻ではない。長い計算・組版の前にも保存し、証明途中なら成立部分と未完成部分を明示する。
- 自分が扱ったファイルを選んでcommitする。保存直前に最新remoteを読み、通常の統合で並行変更を保持する。mainへの書込権限がある場合は`git push origin HEAD:main`し、拒否をforceで回避しない。利用可能なGitHub connectorによる通常コミットもよい。大規模再編や競合はbranch/PRで調整する。
- 保存後はremote mainに保存commitが含まれることを確認する。branchやPRのみへ保存した場合は「main未反映」と記し、変更と検証結果をレビュー可能な形で残す。読取成功から書込権限を推定しない。認証不足を繰り返し試さず、利用可能な正規の経路を確認する。
- 対象repoを保存した後、**research-hub-okawa**の最新READMEとAGENTSを読み、対応項目の概要・確実性・核心・次の一手・正本・資料確認日を更新する。詳細なtodo・証明は複製しない。個人hubの管理や私的情報を共同作業の前提にしない。
- 対象repoと共有hubの保存を別々に確認する。hub未反映でも研究成果は保存し、未反映内容と理由を残す。個人Libraryへの定常的二重保存・ZIP・GitHub Actionsは行わない。保存不能時はAGENTSの共同研究の緊急保存規則に従う。
- 中断時は工程表の該当課題を現在の状態へ書き換える。未達D条件、次に読むファイル/定理、次の命題・最初の式/コマンド、未実行検証、未保存/未反映範囲が分かればよい。履歴を追記する引継ぎログは作らない。

最終報告は「数学・編集で得た成果」「実行した検証と限界」「保存commitとhub反映」「残るD条件または外部手続」を分ける。D1–D6を満たせば内部候補版完成を報告し、必要な共同研究判断を具体的に提示する。人間の確認、外部査読、著者合意、公表・投稿をAIが代わりに済ませたとしない。

## 参照した公式資料

2026-11-29に公式本文を確認。UIの名称・利用可能な機能は実際の環境に従う。本書はrepo側の準備であり、Cloudのアカウント設定を変更した記録ではない。

- [Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments)：環境の準備・Install script・Publish、新規taskと既存taskの状態。
- [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)：repoに置く継続指示。
- [Long-running work](https://learn.chatgpt.com/docs/long-running-work)：目標・完成条件・制約を与えた継続作業。
