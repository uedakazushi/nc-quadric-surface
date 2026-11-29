# 研究リポジトリの作業指示 — nc-quadric-surface

2026-11-29 / v1.82。

## Cloud Codexの継続実行

研究・編集を進める依頼では、[研究方針](00_research_plan.md)、本書、[公表工程表](PUBLICATION_ROADMAP.md)、[実行手引き](CLOUD_CODEX.md)を読み、工程表の**D1–D6を満たす日本語公表候補版**まで実作業を継続する。数学的な完了条件と現在の課題は工程表の一か所へ集約する。会話履歴、旧bundle、過去の一時パスを再開の前提にしない。

- 既知の誤りがなければ工程表の現在の未達条件から始め、R3（一次資料比較）とR4（再現・表示）を必要に応じて並行する。独立な作業は、利用可能なら担当ファイルを分けて委任する。一本道の難問に詰まって全作業を止めない。
- 各単位で、根拠を読む→証明・反例・一次資料比較・編集を進める→必要な範囲を検証する→現行資料へ統合する→通常保存する→次の未達条件を選ぶ。計画の作成や一度のPASSだけで終了しない。
- 価値最大化を最優先とし、課題順・強化範囲・公表単位は証拠に応じて見直す。任意の一般化を無期限の必須課題にせず、必須証明の欠落を任意課題に付け替えない。有効な成果・証明を保持する。
- 通常の研究判断・編集・検証・コミットには逐一承諾を求めない。既存の共同研究合意を要する外部公表等は、候補版と判断資料を整えた後に必要事項だけを提示する。
- 依存不足・資料取得不能・権限制約があっても、独立に進められる仕事を続ける。時間等で中断する場合は未達条件、次の命題/式/コマンドと保存状況を残す。環境整備、数学の完成、外部公表は別に報告する。

## 現行の研究と優先順位

研究固有の目標・確実性・次の着手先は [00_research_plan.md](00_research_plan.md) を正本とし、本書に重複して書かない。研究価値の最大化を最優先とし、[公表工程表](PUBLICATION_ROADMAP.md)を現在有効な工程・達成条件・見直し基準として更新する。A（体上分類）、B（内在的相対モジュライと有限認識）、C（指定AS/avatar/QP再構成）、D（良モジュライとruling）、E（spectral/Frickeと境界）の五稿を現行の公表単位とするが、課題順・章順・論文の分割と統合は証明依存・新規性・読者の理解に応じて変更する。S1–S5の原稿上の証明と指定範囲S6の2026-11-24の点検を、全raw比較、形式証明、外部査読、新規性の確定と混同しない。無標識Abel圏を分類する標的の対角の非準コンパクト性は論文Bに統合した。[依存証明の点検記録](notes/unmarked_moduli_obstruction.md) ・[Aの体上分類の公表前内部監査](notes/research_notes.md#論文aの体上分類の点検)・[Bの相対理論の公表前内部監査](notes/research_notes.md#論文bの内在的相対理論の点検)・[Cの指定四項目の点検](notes/research_notes.md#論文cの相対比較の点検)を参照し、次は研究方針の優先順に従う。

cotangent表示群oid上のMorita比較と本文で証明したCY構造の一般化を研究課題・完了条件に加えない。

研究を依頼された場合は、現在の優先課題に実際に着手し、可能な範囲で証明・反例・計算・原稿を進める。単なる計画整理を数学の進展としない。ただし整理・評価・監査を個別に依頼された場合はその範囲を守る。

## 入口と正本

- 全体の入口：[research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa)。再開時に該当研究の概要、他研究との関係、再開先を確認する。
- 最初に読む研究方針：`00_research_plan.md`。続いて本AGENTS.md、`PUBLICATION_ROADMAP.md` の完成条件と自走タスク、`CLOUD_CODEX.md`、課題に必要な原稿・研究ノートの節を確認する。巨大なノート全体を毎回読み直す代わりに、現行の参照先と定理ラベルから読む。
- 別稿B：`papers/nc-quadric-surface-moduli.tex`。相対モジュライ・境界の現行証明本文を保持。指定した七項目の公表前内部監査は研究ノートに記載。
- 別稿C：`papers/nc-quadric-surface-avatar.tex`。有限foundationからの相対AS/heart復元、avatar・八・十・十二本矢の表示比較を扱う。分割節は `papers/quiver-avatar/`。個別の `sources`・`build` には `--manuscript papers/nc-quadric-surface-avatar.tex` を付ける。
- 別稿D：`papers/nc-quadric-surface-good-moduli.tex`。全H2の良モジュライ・不変式・rulingの幾何。分割節は `papers/good-moduli/`。
- 別稿E：`papers/nc-quadric-surface-spectral.tex`。spectral二同種、相対gerbe、Fricke境界延長と障害。分割節は `papers/spectral/`。
- 五稿の共通基礎は証明の正本を一箇所に定め、正確な仮定と定理番号で引用する。論文本数を理由に結果や必要な証明を削らない。再編後の各稿についてD1–D6を判定する。
- 主たる公表用原稿：`papers/nc-quadric-surface.tex`。リポジトリ直下からの相対パスであり、本文のある主原稿とする。節のソースを別ファイルから読み込んでもよい。独立した別論文には内容を表す名前を付け、役割をREADMEと研究方針に記す。
- 本研究の現行ソース・入力・再現資産の正本はGitHubの `main`。研究以外の日常todoは別に管理する。

共通原則の参照先は [CHATGPT_CUSTOM_INSTRUCTIONS.md](https://github.com/uedakazushi/research-hub-okawa/blob/main/CHATGPT_CUSTOM_INSTRUCTIONS.md)。実行に必要な規則は以下にも記載し、hubへ接続できない場合にも対象研究の既存資料に基づく作業と保存を進める。未確認のhub情報は推測しない。

## 研究と執筆

1. 数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性から研究全体の価値を最大化する。方針は現在有効な目標、到達基準、成果、核心、次の具体的な課題へ書き換える。一般原則・保存許可と研究固有の計画を分ける。
2. 証明済み、追加仮定付き、証明未完成、予想、計算的観察を区別する。仮定、依存結果、証明の所在、未解決箇所を示す。原稿中の証明、今回の点検、計算、形式証明器、新規性の確認を混同しない。
3. 重要な既知結果と文献情報は一次資料で確認し、Introductionで既存結果との関係を具体的に説明する。他研究から用いる定理にも仮定と出典を付す。未確認の文献内容や新規性を推測しない。
4. 別指定がなければ日本語LuaLaTeXで書く。[論文テンプレート](https://github.com/uedakazushi/research-hub-okawa/blob/main/papers/paper-template.tex) と [導入手順](https://github.com/uedakazushi/research-hub-okawa/blob/main/papers/README.md) を参考にし、説明文・例を研究内容に置き換える。公表価値のある内容と十分な証明を現行論文に統合し、軽量化のために削らない。主原稿の改名・移動時は分割原稿のroot指定、input、文献、README、研究方針、ビルド・エディタ設定も更新する。
5. 研究ノートは現在有効な知識を整理する。論文外の着想、計算、例、反例、失敗した方法の本質的な障害、再取得困難な情報を保持し、論文の証明は参照する。旧会話、日誌、更新履歴、重複原稿を蓄積しない。
6. 誤りが判明したら、依存する主張と本文・要約・方針を訂正する。有用な反例や障害はノートに保持する。訂正をhubにも反映する。

## 保存と再現

- 現行資料だけで研究を再開できるようにする。必要なソース、入力、証明書、文献情報、依存関係、再現手順を保持する。元資料だけが持つ有用な内容を移行・検証前に失わない。
- 研究の区切りでは、追加の承諾を求めず、必要な通常コミットと `main` へのpushを行う。**長時間作業でも前回の成功したpushから15分を超えないことを原則とし、切りのよいところではそれより早く保存する。** 証明途中でも、成立済み部分・未完成部分・次の具体的一手を明示して保存する。組版・長時間計算・文献調査・独立監査の完了を待ってpushを遅らせない。最新内容と並行変更を保持し、force pushとGitHub Actionsの追加・起動は行わない。
- research-hub-okawaの [.latexmkrc](https://github.com/uedakazushi/research-hub-okawa/blob/main/.latexmkrc)、[settings.json](https://github.com/uedakazushi/research-hub-okawa/blob/main/.vscode/settings.json)、[extensions.json](https://github.com/uedakazushi/research-hub-okawa/blob/main/.vscode/extensions.json) を参考に、既存の有効な設定を保持して本研究に合わせる。LuaLaTeX・latexmkとVS CodeのLaTeX Workshopから組版できるようにし、PDFの出力先とSyncTeXを整合させる。program magic commentによるレシピの迂回にも注意する。設定の検査、レシピ相当コマンドの実行、VS Code UIの操作を区別して検証結果を報告する。生成PDF、組版の中間ファイル、キャッシュ、旧版ZIPは原則Gitで追跡しない。数学的内容や検証可能性を損なう削除はしない。
- GitHub管理中は個人Libraryへの定常的な二重保存やZIP作成は行わない。pushできない場合の緊急保存は共同研究者間で認めた非公開保存先に限り、利用できなければ未保存範囲と制約を報告する。既存Libraryファイルの削除は明示的な指示なしには行わない。
- 日付・版、ファイル名、参照、記法、主張の状態を整合させる。必要な範囲の組版・検算・参照確認を行い、生成、論理点検、計算、組版、pushの成否を別々に報告する。

## 研究の区切りにresearch-hub-okawaを更新する

1. 先に本repoの原稿・研究ノート・研究方針・READMEを現在の内容へ更新して保存する。
2. [research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa) の最新READMEと適用される指示を読み、本研究の該当項目を更新する。主要到達点、主張の確実性、未解決の核心、次の一手、依存関係、正本・再開先、実際の資料確認日を反映する。誤りの訂正や重要な障害の発見も対象とする。
3. 詳細なtodo・証明・作業履歴をhubへ重複させず、概要と参照先を保つ。実質的な変化がなければ形式的な書換えや日付だけの更新はしない。文書の編集日、コミット日、数学的な検証日を区別する。
4. 他研究の記述と並行変更を保持し、必要な範囲を通常コミットでhubの `main` に反映する。保存された本repoの内容とhubの要約を対応させ、未保存の成果を反映済みと記さない。
5. 本repoの保存とhub更新の成否を別々に確認する。hubにアクセスできない場合や更新が失敗した場合も研究成果を保存し、未反映項目と理由を報告する。指定された公開範囲を維持する。

## 共同研究の共有と公表

- 本研究は大川新之介・植田一石の共同研究である。README冒頭に共同研究者を明記する。各原稿の著者・謝辞・公表・投稿・外部配布は共同研究の合意と区別し、未確認の著者を推測しない。
- 通常の研究・編集・必要なコミットは委任された範囲で進める。共有範囲・権限を変更せず、共同研究の未公表情報を個人hub・個人Library・公開サイトへ自動転記しない。個人側の優先順位管理を共同研究者に要求しない。
- 最新mainと並行変更を保持する。同じ箇所の競合や大規模な再編はbranch/PRで調整し、通常の小さな編集はmainへ保存する。公表工程の更新と公表・投稿の実行は別の状態として記録する。

## 研究固有の規則

- H2の対象は構造対象のみを指定した `(C,O)`。無標識の課題はOを忘れる分類射について別に定式化する。Gabriel–Krull商でrank one torsion-free、exceptionalを要求する。exact平方根 `s² ≅ S⁻¹[2]`、Artin–Zhang豊富性、二次AS正則持上げの存在は性質であり、`s`・根同型・ambient・方程式を追加標識としない。
- 通常のquadratic envelopeはquadric切断式も含むためAS4にはならない。正しい強い条件は orbit環 `B(C,O,s) ≅ A/(g)`、`A` が左右noetherian quadratic Koszul AS-regular型 `(1,4,6,4,1)`、`g∈A₂` が左右正則正規であること。中心性を無条件に課さない。
- 本repoは右加群規約を使う。`a∈B_m, b∈B_n` に対し `a*b=s^n(a)∘b`。cubic repoの表示された積とは逆の規約なので、Nakayama公式を輸入する際は反対環・左右を照合する。
- 既存の体上分類は全H2対象のpointed exact同値分類。無標識モジュライの対角の障害とは仮定・結論を区別する。graded環の同型、Zhang twist、root付き同値、derived同値を混同しない。既存のcubic Z-algebra/elliptic quadrupleの分類だけで全H2分類済みとしない。
- 候補データからの構成、全H2からの回復、データ上の同値判定、全領域の被覆を別の命題として証明する。「H2を与える表示全体を取る」や未知のAS/admissibilityを条件に残したincidence記述は、全分類の完成ではない。
- GIT商のorbit closure・S-equivalenceをpointed exact同値と同一視しない。反Serre環で同値類を判定できても、graded自己同型群とpointed自己同値群の一致や相対moduliまで自動的に従うとはしない。
- 主原稿の全同値類分類、全H2の有限型代数性、被約境界の相対商表示・全慣性・DM粗モジュライ・一致類の形式対には原稿上の証明がある。Bの `thm:qa-intrinsic-h2-open-in-foundation-stack` は全H2と有限foundationの実現可能開の相対同値を扱う。全Q_fnd点のH2実現を主張するものではない。全平方根・ambient忘却ファイバー、一般枠とcubic横断方向での陽な偏極方程式は別の課題とし、ラベルと現行状態を維持する。
- N^DM→A¹は任意底変更と両立する粗モジュライだがgoodではなく、慣性は非proper。全H2には粗モジュライ代数空間がない。一致類の共通étale商近傍の局所良モジュライと、Dで三半不変式から構成した全H2の準射影的good moduliを区別し、両者の局所比較を明示する。
- 他repoは必要な一次資料として参照する。`nc-cubic-classification` の完全分類定理を本repoの既知入力にしない。Serre根についての一般研究は `categorical-fano-index`、tensor/quadruple分類は確認済み文献と役割を区別する。
- 無標識課題の結論は対角の非準コンパクト性とする。非準分離な代数スタックの存在や有限型性そのものを排除したと書かない。分類射の幾何点判定は両方向を要求し、集合論的な同型類ファイバーと2-fiber、自然同型を持つ2圏と通常の1-stackを区別する。
- Bの `thm:polarization-inertia-open`（`papers/moduli/h2_smooth_atlas.tex`）の局所閉性と、元の関係式座標での消去を区別する。慣性開は全canonical点を含み、その外には四次のHilbert関数が違う点がある。
- 次の着手先は研究方針の優先課題。有限次数の計算だけでAS正則性・smoothness・全次数正則性・全対象の被覆を証明したと報告しない。
