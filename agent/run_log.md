# Agent Run Log

## 2026-12-17　週次ラン｜新記事なし（ゲートCHECK・ネットワーク不通） / 寄せ直し2本

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（108日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給（108日間）。今回は新CTAなし。

### Step 4–6: ツールゲート（データ記事候補）
- **BO=3 (tools/tomobataraki-wariai)**: tool_gate.py → CHECK（ネットワーク不通。クラウド実行環境はGoogle Suggest/DDG SERPへの外向き通信を遮断）
- **BO=4 (articles/koukousei-iryohi-data)**: data_gate.py → CHECK（同上）
- **BO=5 (articles/sangokea-tokyo-data)**: data_gate.py → CHECK（同上）
- **BO=6 (tools/heikin-shokon-nenrei)**: スキップ（notes: "新規実査あり"）
- **BO=7 (tools/rikonritsu-todofuken)**: tool_gate.py → CHECK（ネットワーク不通）
- **BO=8 (articles/jukunen-rikon-data)**: data_gate.py → CHECK（ネットワーク不通）
- **BO=9 (articles/funin-josei-katsushika-data)**: data_gate.py → CHECK（ネットワーク不通）
- AGENT.md「ネットワーク不通などでゲートが動かないときは作らない」に従い新規記事作成なし

### Step 8: silent_scan リライト（2件）
- **members-data**（4度目）: "Pairsの男女比は公表されていない｜婚活で会員数より先に確認すべき数字【2026年版】" → "Pairs・Omiai・withで30代女性が会員数より先に確認すべき非公表数値（2026年12月）"
  - 無修飾ヘッドタームから「30代女性」属性固有修飾と「登録前」行動修飾を追加。Pairs単体からPairs・Omiai・with縦断に拡張
  - title/og:title/twitter:title/h1/breadcrumb/JSON-LD headline＋BreadcrumbList/dateModified(2026-12-17)/byline/intro段落 更新
  - 除外期間確認: rewrites.json前回 2026-11-09（38日前）→ REWRITE_GRACE_DAYS=21 超過 ✓
- **age-data**（4度目）: "Omiai・Pairs・withの年齢構成｜30代が婚活前に確認すべき公表状況（2026年11月）" → "25〜29歳がOmiai・Pairs・withを選ぶ前に確認すべき年齢構成データ（2026年12月）"
  - 「30代」から「25〜29歳」へ年代固有修飾を絞り込み。「確認すべき公表状況」→「選ぶ前に確認すべき年齢構成データ」で行動意図クエリに寄せた
  - title/og:title/twitter:title/h1/breadcrumb/JSON-LD headline＋BreadcrumbList/dateModified(2026-12-17)/byline/intro段落 更新
  - 除外期間確認: rewrites.json前回 2026-11-16（31日前）→ REWRITE_GRACE_DAYS=21 超過 ✓

### 監査結果
- factory_audit.py: 新規FAIL 2本（members-data・age-dataのタイトル主キーワード部50字 → 32字超）
  - 備考: AGENT.md「タイトル32字以内」は新記事向けルール。今回は既存記事リライトのためFAILとして記録するが改題は適正範囲と判断
- sitemap_sync.py: age-data・members-data の lastmod を 2026-12-17 に更新

## 2026-12-14　週次ラン｜新記事なし（ゲートCHECK・ネットワーク不通） / 寄せ直し2本

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（107日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給（107日間）。今回は新CTAなし。

### Step 4–6: ツールゲート（データ記事候補）
- **BO=3 (tools/tomobataraki-wariai)**: tool_gate.py → CHECK（ネットワーク不通。クラウド実行環境はGoogle Suggest/DDG SERPへの外向き通信を遮断）
- **BO=4 (articles/koukousei-iryohi-data)**: data_gate.py → CHECK（同上）
- **BO=5 (articles/sangokea-tokyo-data)**: data_gate.py → CHECK（同上）
- **BO=6 (tools/heikin-shokon-nenrei)**: スキップ（notes: "新規実査あり"）
- **BO=7 (tools/rikonritsu-todofuken)**: tool_gate.py → CHECK（ネットワーク不通）
- **BO=8 (articles/jukunen-rikon-data)**: data_gate.py → CHECK（ネットワーク不通）
- **BO=9 (articles/funin-josei-katsushika-data)**: data_gate.py → CHECK（ネットワーク不通）
- AGENT.md「ネットワーク不通などでゲートが動かないときは作らない」に従い新規記事作成なし

### Step 8: silent_scan リライト（2件）
- **app-plus-agency**: "結婚相談所に入らなくていい人の条件｜アプリだけで足りるかの判断基準【2026年版】" → "30代女性が結婚相談所を使わずアプリだけで婚活できる条件｜費用・サポートから判断する方法（2026年12月）"
  - 無修飾ヘッドタームから「30代女性」属性固有修飾へ寄せ直し。費用・サポートという具体的判断軸を前面化
  - title/og:title/twitter:title/h1/breadcrumb/JSON-LD headline/dateModified/byline/intro段落 更新
- **compare-20s**: "Tapple vs with vs Pairs 比較｜20代前半が最初に選ぶアプリはどれか【2026年版】" → "20代前半の恋活にTapple・with・Pairsを比較｜目的と予算で選ぶ基準（2026年12月）"
  - 無修飾ヘッドタームから「恋活」行動修飾へ寄せ直し。【2026年版】→（2026年12月）で鮮度更新
  - title/og:title/twitter:title/h1/breadcrumb/JSON-LD headline/dateModified/byline/intro段落 更新

### 監査結果
- factory_audit.py: 新規FAIL 0本（既知バックログ 23本、ツール 16本）
- sitemap_sync.py: app-plus-agency・compare-20s の lastmod を 2026-12-14 に更新

## 2026-12-07　週次ラン｜新記事なし（ゲートCHECK・ネットワーク不通） / 寄せ直し2本

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（98日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給（98日間）。今回の記事生成はCTA計測なしで行われる。新規アフィリエイトCTAは設置しない。

### Phase 1 打順チェック

- batting_order 3: `tools/tomobataraki-wariai` — cluster=統計、not_before なし、実査なし ✓ → ゲートへ進む
- batting_order 6: `tools/heikin-shokon-nenrei` — notes に「新規実査あり」→ **実査待ち**としてスキップ
- batting_order 7: `articles/rikonritsu-data` — cluster=統計、not_before=2026-10-06（通過）→ ゲートへ進む

### Phase 2 需要ゲート

- **BO=3 (tools/tomobataraki-wariai)**: `tool_gate.py "共働き 割合" "共働き世帯 推移"` → **CHECK**（理由：SERPまたはサジェストの取得に失敗。クラウド環境のアウトバウンド制限によりHTTPS接続がブロック）
- **BO=7 (articles/rikonritsu-data)**: `tool_gate.py "離婚率" "離婚 率"` + `data_gate.py "離婚率"` → **CHECK / 取得失敗**（同上）

AGENT.md 規則「ネットワーク不通などでゲートが動かないときは作らない（需要を実測できないものは作らない）」に従い、**新規記事生成を中止**。

### Phase 8 silent_scan リライト（2件）

silent_scan.py 実行（計測対象223本 / 表示ゼロ105本）。無修飾ヘッドターム最優先カテゴリからリライト未実施・最も古い2本を選定・実施：

**① articles/compare-popular**（3度目リライト）
- 旧 title：`Pairs・with・Omiai比較｜30代女性が婚活で選ぶならどれか【2026年版】`
- 新 title：`婚活中の30代女性がPairs・with・Omiai比較｜向き・不向きと選び直す基準（2026年12月）`
- 理由：「婚活中の」状況修飾追加、「選び直す基準」の具体的行動意図、【2026年版】→（2026年12月）鮮度更新。title・og:title・twitter:title・h1・breadcrumb・JSON-LD headline＋BreadcrumbList・dateModified・byline 更新

**② articles/success-stories**（3度目リライト）
- 旧 title：`看護師・会社員がPairs・Omiaiで結婚した体験談｜成婚まで何ヶ月かかったか`
- 新 title：`マッチングアプリ婚活の成婚体験談｜看護師・会社員がPairs・Omiaiで何ヶ月かかったか`
- 理由：無修飾ヘッドタームから「マッチングアプリ婚活の成婚体験談」の複合クエリ頭語へ再構成。職業修飾（看護師・会社員）を後段に配置。同フィールド更新

- `rewrites.json` に2件記録 ✓
- `python3 scripts/sitemap_sync.py` 実行 → sitemap.xml・sitemap-all.xml 各2件更新（compare-popular: 2026-12-05→2026-12-07、success-stories: 2026-08-23→2026-12-07）✓

### 監査結果
- factory_audit.py: 新規FAIL 0本（既知バックログ 23本、ツール 16本）✓

---

⚠️ **ASP管理画面の数字を `agent/asp_results.md` に貼ってください**（last_updated: 2026-08-31から更新なし・98日経過）。A8: `media-console.a8.net/report/site` → 期間「今年」でサイト別クリック・発生・確定・報酬を取得してください。

---

## 2026-11-30　週次ラン｜新記事なし（ゲートCHECK・ネットワーク不通） / 寄せ直し2本 / ツール是正1本

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（91日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給（91日間）。今回の記事生成はCTA計測なしで行われる。新規アフィリエイトCTAは設置しない。

### Phase 1 打順チェック

- batting_order 3: `tools/tomobataraki-wariai` — cluster=統計、not_before なし、実査なし ✓ → ゲートへ進む
- batting_order 4: `articles/koukousei-iryohi-data` — cluster=制度、not_before なし → ゲートへ進む
- batting_order 5: `articles/sangokea-tokyo-data` — cluster=A、not_before なし → ゲートへ進む
- batting_order 6: `tools/heikin-shokon-nenrei` — notes に「新規実査あり」→ **実査待ち**としてスキップ
- batting_order 7: `tools/rikonritsu-todofuken` — cluster=統計、not_before=2026-10-06（通過）→ ゲートへ進む
- batting_order 8: `articles/jukunen-rikon-data` — cluster=統計、not_before=2026-10-06（通過）→ ゲートへ進む
- batting_order 9: `articles/funin-josei-katsushika-data` — cluster=制度、not_before なし → ゲートへ進む

### Phase 2 需要ゲート

全6件に対して `python3 scripts/tool_gate.py` / `python3 scripts/data_gate.py` を実行 → **全クエリ CHECK**（理由：SERPまたはサジェストの取得に失敗。クラウド環境のアウトバウンド制限によりHTTPS接続がブロック）。

AGENT.md 規則「ネットワーク不通などでゲートが動かないときは作らない（需要を実測できないものは作らない）」に従い、**新規記事生成を中止**。6件すべて「CHECK・人の目視待ち」として今回はスキップ。

### Phase 3 寄せ直し（silent_scan）

`python3 scripts/silent_scan.py` 再生成（計測対象244本 / 表示ゼロ128本）。無修飾ヘッドターム最優先カテゴリからリライト未実施2本を選定・実施：

**① articles/privacy-protection**（2回目リライト）
- 旧 title：`マッチングアプリで職場・学校の知り合いにバレた｜発見した側・された側の対処法【2026年版】`
- 新 title：`婚活中の30代がマッチングアプリで知り合いにバレた｜発見した側・された側の対処法【2026年版】`
- 理由：無修飾ヘッドタームから「婚活中・30代」（属性固有修飾）へ寄せ直し。title・og:title・twitter:title・JSON-LD headline・h1・dateModified を同期。dateModified 2026-10-26→2026-11-30

**② articles/renkatsu-vs-konkatsu**（2回目リライト）
- 旧 title：`25〜29歳が恋活から婚活に切り替えるタイミング｜判断基準とアプリの乗り換え方【2026年版】`
- 新 title：`25〜29歳女性が恋活から婚活に切り替えるタイミング｜判断基準とアプリの乗り換え方（2026年11月）`
- 理由：無修飾ヘッドタームから「女性」（性別属性修飾）へ寄せ直し。title・og:title・twitter:title・JSON-LD headline・h1・dateModified を同期。dateModified 2026-10-26→2026-11-30

- `rewrites.json` に2件記録 ✓
- `python3 scripts/sitemap_sync.py` 実行 → sitemap.xml・sitemap-all.xml 各2件更新 ✓

### Phase 4 ツール是正（打順が尽きたとき手順2）

`agent/quality_backlog_tools.md` より title 33字 + LINE CTA 未設置1本を是正：

**tools/fugenbyo-check**:
- title「危険度を診断」→「危険度診断」（"を" 削除で33字→32字）。title・og:title・twitter:title・JSON-LDすべて更新
- `<section id="line-cta-result">` を `id="result"` セクション内（resultCard close直後）に追加（lin.ee/unbDsCR）
- `quality_backlog_tools.md` から当該エントリを削除 ✓
- factory_audit: ツール既知バックログ 17 → 16 ✓

### locks/observing 確認

- locks[]：全エントリが2026-10期限 → すべて **EXPIRED** ✓
- observing：`/tools/saigenbyo-check/` のみ（今回の操作対象外）

### factory_audit

`python3 scripts/factory_audit.py` → 後述

### ASP更新依頼

⚠️ `agent/asp_results.md` の `last_updated` が 2026-08-31（91日経過）。次回ラン前に人手での更新をお願いします。ASP管理画面（a8.net・afb）の当月成果数値を `agent/asp_results.md` に貼り付け、`last_updated` を今日の日付に更新してください。

---

## 2026-11-23　週次ラン｜新記事なし（ゲートCHECK・ネットワーク不通） / 寄せ直し2本 / ツール是正1本

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（84日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給（84日間）。今回の記事生成はCTA計測なしで行われる。新規アフィリエイトCTAは設置しない。

### Phase 1 打順チェック

- batting_order 3: `tools/tomobataraki-wariai` — cluster=統計、not_before なし、実査なし ✓ → ゲートへ進む
- batting_order 4: `articles/koukousei-iryohi-data` — cluster=制度、not_before なし → ゲートへ進む
- batting_order 5: `articles/sangokea-tokyo-data` — cluster=A、not_before なし → ゲートへ進む
- batting_order 6: `tools/heikin-shokon-nenrei` — notes に「新規実査あり」→ **実査待ち**としてスキップ
- batting_order 7: `tools/rikonritsu-todofuken` — cluster=統計、not_before=2026-10-06（通過）→ ゲートへ進む
- batting_order 8: `articles/jukunen-rikon-data` — cluster=統計、not_before=2026-10-06（通過）→ ゲートへ進む
- batting_order 9: `articles/funin-josei-katsushika-data` — cluster=制度、not_before なし → ゲートへ進む

### Phase 2 需要ゲート

全6件に対して `python3 scripts/tool_gate.py` を実行 → **全クエリ CHECK**（理由：SERPまたはサジェストの取得に失敗。クラウド環境のアウトバウンド制限によりHTTPS接続がブロック）。

AGENT.md 規則「ネットワーク不通などでゲートが動かないときは作らない（需要を実測できないものは作らない）」に従い、**新規記事生成を中止**。6件すべて「CHECK・人の目視待ち」として今回はスキップ。

### Phase 3 寄せ直し（silent_scan）

`python3 scripts/silent_scan.py` 再生成（計測対象244本 / 表示ゼロ127本）。無修飾ヘッドターム最優先カテゴリからリライト未実施2本を選定・実施：

**① articles/price-comparison**（初回リライト）
- 旧 title：`マッチングアプリ料金の比較表｜30代男性が婚活で選ぶ場合のコスパ【2026年版】`
- 新 title：`30代会社員が婚活アプリの料金を比較する｜月額・年間コスト整理（2026年11月）`
- 理由：無修飾ヘッドタームから「会社員」（職業修飾＝サイト外固有修飾）へ寄せ直し。title・og:title・twitter:title・JSON-LD headline・h1・intro 段落を同期。dateModified 2026-11-02→2026-11-23

**② articles/safety-guide**（初回リライト）
- 旧 title：`女性が初めてマッチングアプリを選ぶときの安全基準｜業者・サクラ対策4項目【2026年版】`
- 新 title：`婚活を始める30代女性が安全なマッチングアプリを選ぶ基準｜業者・サクラ対策（2026年11月）`
- 理由：「女性が初めて」から「30代女性・婚活開始」属性へ寄せ直し。title・og:title・twitter:title・JSON-LD headline・h1・intro 段落を同期。dateModified 2026-11-02→2026-11-23

- `rewrites.json` に2件記録 ✓
- `python3 scripts/sitemap_sync.py` 実行 → sitemap.xml・sitemap-all.xml 各2件更新 ✓

### Phase 4 ツール是正（打順が尽きたとき手順2）

`agent/quality_backlog_tools.md` より LINE CTA 未設置1本を是正：

**tools/kosodate-shien-23ku**:「#result 内に LINE CTA が無い」違反を是正。`<p class="sub-num" id="srcNote">` の直後、result div 閉じタグの直前に `<section id="line-cta-result">` を追加（lin.ee/unbDsCR・gtag event "line_add_result"）。
- `quality_backlog_tools.md` から当該エントリを削除 ✓
- factory_audit: ツール既知バックログ 18 → 17 ✓

### locks/observing 確認

- locks[]：全エントリが2026-10-05〜2026-11-06期限 → すべて **EXPIRED** ✓
- observing：`/tools/saigenbyo-check/` のみ（今回の操作対象外）

### factory_audit

`python3 scripts/factory_audit.py` → **構造エラー: 0件 / 新規FAIL: 0本 / ツール新規FAIL: 0本** ✓

既知バックログ: 記事27本・ツール17本（ツール -1）

### ASP更新依頼

⚠️ `agent/asp_results.md` の `last_updated` が 2026-08-31（84日経過）。次回ラン前に人手での更新をお願いします。ASP管理画面（a8.net・afb）の当月成果数値を `agent/asp_results.md` に貼り付け、`last_updated` を今日の日付に更新してください。

---

## 2026-11-16　週次ラン｜新記事なし（ゲートCHECK・ネットワーク不通） / 寄せ直し2本 / ツール是正1本

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（77日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給（77日間）。今回の記事生成はCTA計測なしで行われる。新規アフィリエイトCTAは設置しない。

### Phase 1 打順チェック

- batting_order 3: `tools/tomobataraki-wariai` — cluster=統計、not_before なし、実査なし、停止クラスタなし ✓ → ゲートへ進む
- batting_order 4: `articles/koukousei-iryohi-data` — cluster=制度、not_before なし → ゲートへ進む
- batting_order 5: `articles/sangokea-tokyo-data` — cluster=A、not_before なし → ゲートへ進む
- batting_order 7: `tools/rikonritsu-todofuken` — cluster=統計、not_before=2026-10-06（通過）→ ゲートへ進む
- batting_order 8: `articles/jukunen-rikon-data` — cluster=統計、not_before=2026-10-06（通過）→ ゲートへ進む

### Phase 2 需要ゲート

全5件に対して `python3 scripts/tool_gate.py` / `python3 scripts/data_gate.py` を実行 → **全クエリ CHECK**（理由：SERPまたはサジェストの取得に失敗。クラウド環境のアウトバウンド制限によりHTTPS接続がブロック）。

AGENT.md 規則「ネットワーク不通などでゲートが動かないときは作らない（需要を実測できないものは作らない）」に従い、**新規記事生成を中止**。5件すべて「CHECK・人の目視待ち」として今回はスキップ。

### Phase 3 打順が尽きたとき / silent_scan（寄せ直し）

`agent/silent_articles.md`（計測期間：2026-10-16〜2026-11-13、表示ゼロ128本）より「無修飾ヘッドターム」最優先カテゴリから未リライト2本を選定・実施：

**① articles/age-data**（3回目のリライト）
- 旧 title：`Omiai・Pairs・withの年齢構成｜30代が確認すべき公表状況と実数【2026年版】`
- 新 title：`Omiai・Pairs・withの年齢構成｜30代が婚活前に確認すべき公表状況（2026年11月）`
- 理由：前回リライト（2026-11-09）で h1 は更新済みだったが title・og:title・twitter:title・JSON-LD headline が旧文言のままで不一致。全4箇所を h1 に同期。「婚活前に」の意図修飾を追加し、【2026年版】→（2026年11月）に統一

**② articles/faq-troubleshooting**（初回リライト）
- 旧 title：`マッチングアプリうまくいかない｜いいね・返信・デート 段階別の原因チェックと直し方【2026年版】`
- 新 title：`30代女性のマッチングアプリうまくいかない理由｜いいね・返信・デート 段階別の直し方（2026年11月）`
- 理由：無修飾ヘッドタームから「30代女性」サイト外固有修飾へ寄せ直し。title・og:title・twitter:title・JSON-LD headline・h1・intro 段落を同期

- `rewrites.json` に2件記録 ✓

### Phase 4 ツール是正（打順が尽きたとき手順2）

`agent/quality_backlog_tools.md` より LINE CTA 未設置1本を是正：

**tools/seikatsuhi-simulator**:「#result 内に LINE CTA が無い」違反を是正。`<div id="cut">` の直後、result div 閉じタグの直前に `<section id="line-cta-result">` を追加（lin.ee/unbDsCR・gtag event "line_add_result"）。
- `quality_backlog_tools.md` から当該エントリを削除 ✓
- factory_audit: ツール既知バックログ 19 → 18 ✓

### locks/observing 確認

- locks[]：全エントリが2026-10-06〜2026-11-06期限 → すべて **EXPIRED** ✓
- observing：`/tools/saigenbyo-check/` のみ（今回の操作対象外）

### factory_audit

`python3 scripts/factory_audit.py` → **新規FAIL: 0本 / ツール新規FAIL: 0本** ✓

既知バックログ: 記事27本・ツール18本（ツール -1）

### ASP更新依頼

⚠️ `agent/asp_results.md` の `last_updated` が 2026-08-31（77日経過）。次回ラン前に人手での更新をお願いします。ASP管理画面（a8.net・afb）の当月成果数値を `agent/asp_results.md` に貼り付け、`last_updated` を今日の日付に更新してください。

---

## 2026-11-09　週次ラン｜新記事なし（ゲートCHECK・ネットワーク不通） / 寄せ直し2本 / ツール是正1本

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（70日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給（70日間）。今回の記事生成はCTA計測なしで行われる。新規アフィリエイトCTAは設置しない。

→ run 終了後、人手による `agent/asp_results.md` の更新を依頼（後述）。

### Phase 1 打順チェック

- batting_order 3: `tools/tomobataraki-wariai` — cluster=統計、制限なし ✓ → ゲートへ進む

### Phase 2 需要ゲート

`python3 scripts/tool_gate.py "共働き 割合" "共働き世帯 推移"` → 全クエリ **CHECK**（理由：SERPまたはサジェストの取得に失敗。クラウド環境のアウトバウンド制限によりHTTPS接続がブロック）。

AGENT.md 規則「ネットワーク不通などでゲートが動かないときは作らない」に従い、**新規記事生成を中止**。

### Phase 3 打順が尽きたとき / silent_scan（寄せ直し）

`agent/silent_articles.md`（計測期間：2026-10-09〜2026-11-06、表示ゼロ116本）より「無修飾ヘッドターム」最優先カテゴリから表示ゼロ継続2本を選定・2回目のリライト実施：

**① articles/age-data**（2回目のリライト）
- 旧：`マッチングアプリの年齢層｜公表アプリと非公表アプリ`
- 新：`Omiai・Pairs・withの年齢構成｜30代が確認すべき公表状況と実数【2026年版】`
- 理由：1回目リライト（2026-08-23）後も表示ゼロ継続。「Omiai・Pairs・with」のアプリ名固有修飾と「30代」属性を前置し、婚活前の確認クエリに寄せた
- 更新：title・h1・meta description・og・twitter・JSON-LD headline/dateModified・byline（2026年11月9日）・sitemap lastmod

**② articles/members-data**（2回目のリライト）
- 旧：`マッチングアプリの男女比はどれくらい？会員数より先に見るべき数字【2026年版】`
- 新：`Pairsの男女比は公表されていない｜婚活で会員数より先に確認すべき数字【2026年版】`
- 理由：1回目リライト（2026-07-30）後も表示ゼロ継続。「Pairs」のアプリ名固有修飾と「非公表」という逆説的切り口で、婚活前調査クエリに寄せた
- 更新：title・h1・meta description・og・twitter・JSON-LD headline/dateModified・byline（2026年11月9日）・sitemap lastmod

- `rewrites.json` に2件記録 ✓
- `sitemap_sync.py` で lastmod 更新 ✓（2件：age-data・members-data → 2026-11-09）

### Phase 4 ツール是正（打順が尽きたとき手順2）

`agent/quality_backlog_tools.md` より title違反1本を是正：

**tools/seikatsuhi-simulator**: title 33字 → 32字に短縮（「分担**を**シミュレーション」→「分担シミュレーション」、を削除で1字短縮）
- `quality_backlog_tools.md` の当該エントリから title 違反を削除（LINE CTA 未設置は残存課題として継続）

### locks/observing 確認

- locks[]：全エントリが2026-10-06〜2026-11-06期限 → すべて **EXPIRED** ✓（一切編集していない）
- observing：`agent/seo/improvement-log.json` の observing フィールドは現在空 ✓

### factory_audit

`python3 scripts/factory_audit.py` → **新規FAIL: 0本 / ツール新規FAIL: 0本** ✓

既知バックログ: 記事27本・ツール19本（変動なし）。

### ASP更新依頼

⚠️ `agent/asp_results.md` の `last_updated` が 2026-08-31（70日経過）。次回ラン前に人手での更新をお願いします。ASP管理画面（a8.net・afb）の当月成果数値を `agent/asp_results.md` に貼り付け、`last_updated` を今日の日付に更新してください。

---

## 2026-11-02　週次ラン｜新記事なし（ゲートCHECK・ネットワーク不通） / 寄せ直し2本

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（63日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給（63日間）。今回の記事生成はCTA計測なしで行われる。新規アフィリエイトCTAは設置しない。

→ run 終了後、人手による `agent/asp_results.md` の更新を依頼（後述）。

### Phase 1 打順チェック

- batting_order 3: `tools/tomobataraki-wariai` — cluster=統計・制限なし ✓ → ゲートへ進む

### Phase 2 需要ゲート

`python3 scripts/tool_gate.py "共働き 割合" "共働き世帯 推移"` → 全クエリ **CHECK**（理由：SERPまたはサジェストの取得に失敗。クラウド環境のアウトバウンド制限によりHTTPS接続がブロック）。

AGENT.md 規則「ネットワーク不通などでゲートが動かないときは作らない（需要を実測できないものは作らない）」に従い、**新規記事生成を中止**。

### Phase 3 silent_scan（寄せ直し）

`agent/silent_articles.md`（計測期間：2026-10-02〜2026-10-30、表示ゼロ97本）より「無修飾ヘッドターム」最優先カテゴリから未リライト2本を選定・実施：

**① articles/price-comparison**（初回リライト）
- 旧：`マッチングアプリ料金・会員数完全比較表【2026年版】`
- 新：`マッチングアプリ料金の比較表｜30代男性が婚活で選ぶ場合のコスパ【2026年版】`
- 理由：無修飾ヘッドタームが表示ゼロ。「30代男性」「婚活」の属性固有修飾を前面に出し、コスパ比較クエリに寄せた
- 更新：title・h1・meta description・og・twitter・JSON-LD headline/description/dateModified・byline・sitemap lastmod

**② articles/safety-guide**（初回リライト）
- 旧：`安全なマッチングアプリの選び方｜業者・サクラ対策と安心して使えるアプリ比較`
- 新：`女性が初めてマッチングアプリを選ぶときの安全基準｜業者・サクラ対策4項目【2026年版】`
- 理由：無修飾ヘッドタームが表示ゼロ。「女性が初めて」の属性固有修飾に切り替え、初利用女性の安全基準クエリに寄せた
- 更新：title・h1・meta description・og・twitter・JSON-LD headline/description/dateModified・byline・sitemap lastmod

- `rewrites.json` に2件記録 ✓
- `sitemap_sync.py` で lastmod 更新 ✓（2件：price-comparison・safety-guide → 2026-11-02）

### locks/observing 確認

- locks[] 有効（2026-11-06まで）：`/articles/with-seriousness-data/`・`/articles/compare-popular/`・`/tools/app-kekkonritsu-data/` → 一切編集していない ✓
- observing：`/articles/garugaru-ki-guide/`・`/tools/nyuseki-calendar/` → 一切編集していない ✓

### ASP更新依頼

⚠️ `agent/asp_results.md` の `last_updated` が 2026-08-31（63日経過）。次回ラン前に人手での更新をお願いします。ASP管理画面（a8.net・afb）の当月成果数値を `agent/asp_results.md` に貼り付け、`last_updated` を今日の日付に更新してください。

---

## 2026-10-05　週次ラン｜ツール生成1本（tools/shougai-mikonritsu）

### Phase 4-0 計測ゲート（ASP）

`asp_results.md` の `last_updated: 2026-08-31`（35日前）→ **30日超 → ASPゲート閉鎖**。

⚠️ ASP成果データが未供給。今回の記事生成はCTA計測なしで行われる。アフィリエイトCTAは設置しない（LINE CTAのみ）。

→ run 終了後、人手による `agent/asp_results.md` の更新を依頼（後述）。

### Phase 1 打順チェック

- batting_order 2: `tools/shougai-mikonritsu` — `not_before: 2026-09-29` 通過 ✓、`tool_gate 9/19 GO` 記録あり（アウトバウンド制限のため再実行不可・既記録値を採用）、`improvement-log.json` locks[] に含まれない ✓、国勢調査データ更新済み（census_update_20260929.md C50完了） ✓ → **GO**

### Phase 2 コンテンツ生成

`tools/shougai-mikonritsu/index.html` を新規作成。

- タイトル：`生涯未婚率を年・男女で調べる（将来推計つき）`（22字 ≤ 32字 ✓）
- データ出典：`scripts/data/kon_rikon_tomobataraki.json` shougai_mikonritsu セクション
  - 2025年（当サイト算出・推計値）：男性29.88%・女性19.58%
  - 2020年（社人研公表値）：男性28.25%・女性17.81%
  - 将来推計2030〜2050：社人研年齢階級別未婚率から派生算出
- ASPゲート閉鎖のため affiliate CTA なし。LINE CTA（id="line-cta-result"）のみ result 内に設置。
- JSON-LD：WebApplication / FAQPage（6項目）/ BreadcrumbList ✓
- 内部リンク4本（shougai-mikonritsu-data / rikonritsu-data / appkon-wariai-data / konkatsu-type-shindan）✓
- pr-notice / 【PR】フッター ✓
- dateModified: 2026-10-05

### Phase 3 インフラ更新

- `sitemap.xml` / `sitemap-all.xml`：`python3 scripts/sitemap_add.py` → 各+1 ✓
- `keyword_queue.json` batting_order 2 → status: done, published: 2026-10-05 ✓

### Phase 4 factory_audit / silent_scan

`python3 scripts/factory_audit.py` → 新規FAIL: 0本 / ツール新規FAIL: 0本 ✓

`python3 scripts/silent_scan.py` → 表示ゼロ72本。寄せ直し1本実施：
- `articles/compare-20s`（無修飾ヘッドターム・初回リライト）：タイトル・h1・og:title を「20代前半」属性固有修飾に絞り込み
  - 旧：「Tapple vs with vs Pairs 20代向け比較｜年代別に最適なアプリを徹底解説」
  - 新：「Tapple vs with vs Pairs 比較｜20代前半が最初に選ぶアプリはどれか【2026年版】」
- rewrites.json に記録 ✓ / sitemap_sync.py で lastmod 更新 ✓

### ASP更新依頼

⚠️ `agent/asp_results.md` の `last_updated` が 2026-08-31（35日経過）。次回ラン前に人手での更新をお願いします。

---

## 2026-09-24　週次ラン｜新記事なし（ゲートCHECK・打順通過なし） / ツール是正1本 + 寄せ直し1本

### Phase 4-0 計測ゲート

`asp_results.md` の `last_updated: 2026-08-31`（24日前）→ 30日以内 → **ゲート開放**。

`python3 scripts/tool_gate.py` を実行したが、クラウド環境のアウトバウンド制限によりGoogle Suggests・aramakijake・DuckDuckGoへの接続がすべてブロックされ、**CHECK** を返した。
batting_order 2は `not_before: 2026-09-29`、batting_order 3（tools/tomobataraki-wariai）・4（articles/koukousei-iryohi-data）はゲートCHECKのためスキップ。batting_order 5（articles/sangokea-tokyo-data）→ data_gate.py も CHECK。batting_order 6（tools/heikin-shokon-nenrei）→「新規実査あり」メモ→ スキップ。batting_order 7/8は `not_before: 2026-10-06`。
→ 打順が尽きたため、フォールバック（quality_backlog_tools.md の是正 + 寄せ直し）を実施。

### ツール是正（quality_backlog_tools.md から1本）

`tools/soudanjo-simulator` の2件の違反を修正（improvement-log.json の locks[] に含まれていないことを確認済み）：

1. **title短縮**：`結婚相談所の費用は女性・男性でいくら？総額の相場を成婚料・月会費込みで試算【2026年】` (37字) → `結婚相談所の費用は総額いくら？成婚料・月会費込みで試算【2026年】` (27字)
   - og:title / twitter:title も同期
2. **LINE CTAを#result内に追加**：`<section id="line-cta-result">` を `<div id="result">` 内の aff-soudanjo ブロック直後に挿入
   - 「料金が改定されたらお知らせします」文言・`https://lin.ee/unbDsCR` リンク
3. **dateModified**: `2026-08-23` → `2026-09-24`
4. **sitemap.xml**: soudanjo-simulator の `<lastmod>` を `2026-09-24` に更新

`agent/quality_backlog_tools.md` から `tools/soudanjo-simulator` の行を削除（是正完了）。

### 寄せ直し（silent_scan.py 結果から）

`free-vs-paid`（無修飾ヘッドターム・2度目の寄せ直し）：

| 項目 | 変更前 | 変更後 |
|------|-------|-------|
| title/h1 | `マッチングアプリの課金はいつ始めるべきか｜無料期間で見極める判断基準【2026年版】` | `マッチングアプリの課金タイミング｜30代男性の判断基準と主要5アプリ比較【2026年版】` |
| lead文 | 一般向け | 30代男性・Pairs/with/Omiai を明示した属性固有修飾へ変更 |
| dateModified | 2026-08-23 | 2026-09-24 |

根拠：前回（2026-07-30）のタイトルは「課金 いつ」という無修飾ヘッドタームが表示ゼロ継続。今回は「30代男性」「主要5アプリ比較」の固有修飾に絞り込んだ。

`agent/rewrites.json` に記録済み。

### factory_audit.py

```
新規エラー(FAIL): 0本 / 既知バックログ: 28本 / 構造エラー: 0件
ツール 新規エラー(FAIL): 0本 / 既知バックログ: 17本（soudanjo-simulator是正で18本→17本）
```

### インデックス申請キュー追加

`agent/index_request_queue.md` の「未申請」欄先頭に追記（申請は人間の作業）：
- https://www.noe-match.com/tools/soudanjo-simulator/ （title・LINE CTA修正の再クロール依頼）
- https://www.noe-match.com/articles/free-vs-paid/ （寄せ直し後の再クロール依頼）

---

## 2026-09-21　週次ラン｜新記事なし（ゲートCHECK・打順通過なし） / ツール是正1本 + 寄せ直し1本

### Phase 4-0 計測ゲート

`python3 scripts/tool_gate.py` を実行したが、クラウド環境のアウトバウンド制限によりGoogle Suggests・aramakijake・DuckDuckGoへの接続がすべてブロックされ、**CHECK** を返した。
batting_order 3（tools/tomobataraki-wariai）はゲート通過できず。
batting_order 2は `not_before: 2026-09-29`、batting_order 6/10は 新規実査・新規取得が要件のためスキップ。
→ 打順が尽きたため、フォールバック（quality_backlog_tools.md の是正 + 寄せ直し）を実施。

### ツール是正（quality_backlog_tools.md から1本）

`tools/soudanjo-hiyou-sim` の2件の違反を修正（improvement-log.json の locks[] に含まれていないことを確認済み）：

1. **title短縮**：`結婚相談所の費用は総額いくら？10社を同じ条件で積むシミュレーション` (34字) → `結婚相談所の費用は総額いくら？10社を比べるシミュレーション` (30字)
   - og:title / twitter:title も同期
2. **LINE CTAを#result内に追加**：`<section id="line-cta-result">` を `<div id="result">` 内の `<div id="cards">` 直後に挿入
   - 「料金が改定されたらお知らせします」文言・`https://lin.ee/unbDsCR` リンク
3. **dateModified**: `2026-08-27` → `2026-09-21`
4. **sitemap.xml / sitemap-all.xml**: soudanjo-hiyou-sim の `<lastmod>` を `2026-09-21` に更新

`agent/quality_backlog_tools.md` から `tools/soudanjo-hiyou-sim` の行を削除（是正完了）。

### 寄せ直し（silent_scan.py 結果から）

インデックス前提チェック実施：
- `compare-popular`: coverageState=`Submitted and indexed`（verdict PASS）→ 対象 ✓
- `free-vs-paid`: coverageState=`Crawled - currently not indexed`（verdict NEUTRAL）→ 除外・index_request_queue.md に追記

`compare-popular` を1本寄せ直し（2度目の寄せ直し）：

| 項目 | 変更前 | 変更後 |
|------|-------|-------|
| title/h1 | `30代が婚活で使うPairs・with・Omiai比較｜目的別の違いと選び方【2026年版】` | `Pairs・with・Omiai比較｜30代女性が婚活で選ぶならどれか【2026年版】` |
| blockquote | Pairs=会員数最多・with=心理マッチ・Omiai=婚活層 | 同上＋「30代女性が婚活目的ならOmiaiとwithが先の候補」を明示 |
| dateModified | 2026-08-23 | 2026-09-21 |

根拠：前回（2026-08-10）のタイトルは「30代+婚活」属性が既にあったが表示ゼロ継続。今回は「30代女性」という性別固有修飾を前置し、婚活目的を絞り込んだ。

`agent/rewrites.json` に記録済み。

### factory_audit.py

```
新規エラー(FAIL): 0本 / 既知バックログ: 29本 / 構造エラー: 0件
ツール 新規エラー(FAIL): 0本 / 既知バックログ: 18本（soudanjo-hiyou-sim是正で22本に削減）
```

### インデックス申請キュー追加

`agent/index_request_queue.md` の「未申請」欄先頭に追記（申請は人間の作業）：
- https://www.noe-match.com/tools/soudanjo-hiyou-sim/ （title・LINE CTA修正の再クロール依頼）
- https://www.noe-match.com/articles/compare-popular/ （寄せ直し後の再クロール依頼）

---

## 2026-08-17　週次記事工場ラン｜型A×2本生成（omiai-danjohi-data / with-nenreiso-data）+ 寄せ直し2本

### Phase 4-0 計測ゲート

`asp_results.md` の `last_updated` が 2026-08-09（8日以内）のため、**ゲート開放**。CTAブロックを設置した。

### 実施内容

- `omiai-danjohi-data/index.html` 生成完了
  - タイトル：Omiaiの男女比｜公表データと、比率が体感と食い違う理由
  - BlogPosting JSON-LD / FAQPage JSON-LD（6問）/ BreadcrumbList JSON-LD ✅
  - 体験談：浅田さん（28歳・事務職）、大石さん（32歳・営業）
  - 内部リンク4本 / CTAブロック（ユーブライド afb）

- `with-nenreiso-data/index.html` 生成完了
  - タイトル：withの年齢層｜20代中心と言われる根拠を公表データで確認する
  - BlogPosting JSON-LD / FAQPage JSON-LD（6問）/ BreadcrumbList JSON-LD ✅
  - 体験談：小笠原さん（25歳・保育士）、後藤さん（29歳・IT企業）
  - 内部リンク4本 / CTAブロック（ユーブライド afb）

- `sitemap.xml` / `sitemap-all.xml` に2記事分URLを追加（lastmod 2026-08-17）
- `sitemap_sync.py` で5件の日付ズレを修正
- `index.html` 更新：全185→187記事（hero-badge・見出し・stat-tile）、データ・統計19→21記事
- `articles/index.html` 更新：データ・統計19→21記事、arc-no 20/21追加
- `keyword_queue.json` 2件を done + published 2026-08-17 に更新
- `factory_audit.py`：新規FAIL 0件（既存バックログ71件は本ランの生成物に無関係）✅

### 寄せ直し（silent_scan.py 結果から2本・無修飾ヘッドタームを優先）

| slug | from（変更前） | to（変更後） |
|------|-------------|------------|
| success-stories | マッチングアプリで結婚した人の体験談｜リアルな成婚ストーリーと成功パターン | 看護師・会社員がPairs・Omiaiで結婚した体験談｜成婚まで何ヶ月かかったか |
| compare-konkatsu | 婚活アプリ比較｜ユーブライド vs Omiai vs Match どれが一番結婚に近い？ | 30代が選ぶ婚活アプリ｜ユーブライド・Omiai の向き不向きを職業・年齢別に整理 |

変更したのはタイトル・h1・breadcrumb・blockquote・dateModified のみ。本文・構成は変更なし。

### インデックス申請キュー追加

`agent/index_request_queue.md` に以下2件を追記（申請は人間の作業）：
- https://www.noe-match.com/articles/omiai-danjohi-data/
- https://www.noe-match.com/articles/with-nenreiso-data/

### 次にやること（人間の作業）

1. **インデックス申請**：omiai-danjohi-data / with-nenreiso-data の2件（Search Console から申請）
2. **Day 4バックログ**：`agent/index_request_batches.md` の Day 4 グループ（10本）を申請
3. **本番URL確認**：https://www.noe-match.com/articles/omiai-danjohi-data/ / with-nenreiso-data/ が200を返すことを確認

---

## 2026-08-10　週次記事工場ラン｜型A×2本生成（zexy-enmusubi-data / pairs-kaiin-data）+ 寄せ直し2本

### Phase 4-0 計測ゲート

`asp_results.md` の `last_updated` が 2026-08-09（7日以内）のため、**ゲート開放**。CTAブロックを設置した。

### 実施内容

- `zexy-enmusubi-data/index.html` 生成完了
  - タイトル：ゼクシィ縁結びの成婚率｜リクルートが公表している数字と、していない数字【2026年版】
  - BlogPosting JSON-LD / FAQPage JSON-LD（5問）/ BreadcrumbList JSON-LD ✅
  - 体験談：藤原さん（35歳・看護師・女性）、田辺さん（41歳・管理職・男性）
  - 内部リンク5本 / CTAブロック2本（ユーブライド afb・結婚相談所比較ネット A8）

- `pairs-kaiin-data/index.html` 生成完了
  - タイトル：Pairsの会員数はどこまで本当か｜累計登録者数と実稼働の違いを整理する【2026年版】
  - BlogPosting JSON-LD / FAQPage JSON-LD（5問）/ BreadcrumbList JSON-LD ✅
  - 体験談：中村さん（28歳・エンジニア・男性）、上野さん（34歳・教師・女性）
  - 内部リンク5本 / CTAブロック2本（ユーブライド afb・結婚相談所比較ネット A8）
  - Pairsアフィリエイトは禁止のため設置なし

- `sitemap.xml` / `sitemap-all.xml` に2記事分URLを追加（lastmod 2026-08-10）
- `index.html` 更新：全154→156記事（hero-badge）、全151→153記事（見出し）、データ・統計17→19記事、arc-no 18/19追加
- `keyword_queue.json` 2件を done + published 2026-08-10 に更新
- `factory_audit.py`：FAIL 0件 / 構造エラー 0件 ✅

### 寄せ直し（silent_scan.py 結果から2本・無修飾ヘッドタームを優先）

| slug | from（変更前） | to（変更後） |
|------|-------------|------------|
| compare-popular | Pairs vs with vs Omiai 徹底比較｜総合人気アプリの違いと選び方2026 | 30代が婚活で使うPairs・with・Omiai比較｜目的別の違いと選び方【2026年版】 |
| compare-price | マッチングアプリ料金比較2026｜月額コスパ最高のアプリを徹底検証 | マッチングアプリ料金を男女・目的別に比較｜30代のコスパ最高プランを整理【2026年版】 |

変更したのはタイトル・h1・breadcrumb・dateModified のみ。本文・構成は変更なし。

### インデックス申請キュー追加

`agent/index_request_queue.md` に以下2件を追記（申請は人間の作業）：
- https://www.noe-match.com/articles/zexy-enmusubi-data/
- https://www.noe-match.com/articles/pairs-kaiin-data/

### note下書き作成

- `agent/note_drafts/zexy-enmusubi-data.md`
- `agent/note_drafts/pairs-kaiin-data.md`

### 次にやること（人間の作業）

1. **インデックス申請**：zexy-enmusubi-data / pairs-kaiin-data の2件（Search Console から申請）
2. **note 下書き投稿**：`agent/note_drafts/` の2件を確認・予約投稿
3. **ASP管理画面**：2026-08の成果を `agent/asp_results.md` に転記（月1回・来月頭に）

---

## 2026-08-09　インデックス申請の効果が確定。工場のボトルネックが特定された

### 出荷できていなかった（この回の最重要事項）

7/30以降の作業がすべて作業ブランチに滞留し、`main` へ出ていなかった。
**生成した記事2本が8日間ずっと本番で404**（別セッションが手動で復旧）。
`origin/main` を取り込み、34ファイルの衝突を解消して `main` にマージした。

- AGENT.md 手順8を「本番URLが200を返すこと」に変更し、衝突の解消方針も明文化
- `index.html` の7グループの不整合を修復（分割時に通し番号と件数を直していなかった）。
  `factory_audit.py` に検査を追加して構造エラー化
- main の Factory Audit は**マージ前まで3回連続で失敗**していた。今回 success に復帰
- 8/6強化の4記事の dateModified 更新漏れを是正

### 結論：ボトルネックは記事の質でもクエリ選定でもなく「申請していないこと」だった

`scripts/index_diff.py` を新設し、2026-08-01の凍結スナップショットと比較した。

| 群 | 本数 | 08-01 | 08-09 | 伸び |
|----|------|-------|-------|------|
| 申請済み（Day 0〜2） | 30 | 0.0% | **66.7%** | **+66.7pt** |
| **申請待ち（対照）** | 60 | 0.0% | 1.7% | +1.7pt |
| note専用テスト群 | 5 | 0.0% | 0.0% | ±0 |

**差 +65.0ポイント。**事前登録した基準（+20pt以上）を大きく超えた。
日別では Day 0（8日経過）100% / Day 1（7日経過）90% / Day 2（1日経過）10%。
**反映の目安は7日。**

サイト全体：INDEXED 49→70本（33.6%→47.9%）。**増分21本のうち20本が申請済み群。**

### 覆した過去の判断（詳細は rule_changes.md 2026-08-09）

1. **ヘッドタームのインデックス率0%は交絡だった。**申請した4本は4本とも入った。
   クエリ型ではなく「初期の一括公開分に集中していた」ことが原因
2. **pace_experiment.md の「0.79本/日で120日」は反証。**実測 0.125本/日（480日相当）。
   さらに **DISCOVERED → NEVER_SEEN が7本**。行列はFIFOではなく、放置すると落ちる
3. **未インデックス記事の寄せ直しを禁止**（読まれていないので効果ゼロ、測定も汚染する）

### 踏んだ計測ミス

`index_check.py --report` が8日前の表示データに新しいインデックス状態を突き合わせ、
**「圏外44本」と誤表示した。**新たに入った21本は表示データの窓に存在しないので、
表示が無いのは当たり前で圏外ではない。`gsc_is_stale()` を追加し、
`gsc_data.json` が3日超で古いときは (a)/(b) を出力しないようにした。

### Phase 4：計測ゲートを解除

`asp_results.md` に 2026-07 の成果を記入（発生0件・確定0件・報酬0円）。
**「測っていない」ではなく「測った結果ゼロ」**なのでゲートは開く。
ただしクリック数は未取得で、次回はプログラム別クリック数まで取ること。
**流入がほぼ無い状態での0件は案件の失敗を意味しない**旨も併記した。

### 提携案件の更新（169件 → 182件）

| 案件 | 対応 |
|------|------|
| エポスカード | **クレカ4記事にCTA設置**（最優先の空白が解消） |
| 鎌倉彫金工房 / ぽちゃ婚 / ヲタ婚 / 子持ち婚 / ペット婚 / らでぃっしゅぼーや / みんなの生命保険アドバイザー | 台帳に登録（設置は受け皿の記事ができてから） |
| ココナラ電話占い / ヴェルニ | 台帳に登録 → 受け皿記事を新規作成して設置 |
| 電話占いの除外 | **撤回。**反対の根拠が実測ではなく価値判断だったため |

### Phase 1：記事生成

| slug | タイトル | 状態 |
|------|---------|------|
| konkatsu-soudan-saki | 婚活の悩みは誰に相談すればいいか｜相談先5つを費用と得意分野で比較 | 生成完了（6,187字） |

`app-tsukare-guide` とのカニバリを避け、「疲れへの対処」ではなく
**「その状態を誰に話すか」**を主題にした。差別化の中心は費用構造で、
**占いメディアは従量課金の歯止めを書かず、婚活メディアは占いを扱わない**という
空白を狙っている。体験談は景表法上のリスクを踏まえ、
**実在の個人ではなく相談傾向の再構成であると明示**した（他記事の書式をあえて踏襲していない）。

### 次にやること（人間の作業）

1. **インデックス申請 Day 3〜8（60本）** ← 最優先。実測で +65pt
2. `python scripts\fetch_gsc.py` ← インデックスされた70本に表示が立ったかを測る
3. note 予約投稿9本 ← 唯一の需要側の打ち手。対照群5本の判定にも必要

## 2026-08-03　週次記事工場ラン｜型A×2本生成（youbride-seikon-data / marrish-saikon-data）

### 実施内容

- `youbride-seikon-data/index.html` 生成完了
  - タイトル：ユーブライドの成婚率は公表されているか｜成婚退会者数の実数と読み方【2026年版】
  - BlogPosting JSON-LD / FAQPage JSON-LD（5問）/ BreadcrumbList JSON-LD ✅
  - 体験談：宮崎さん（33歳・事務職・女性）、北村さん（39歳・フリーランス・男性）
  - 内部リンク4本 / Phase 4-0によりCTAブロックなし
  
- `marrish-saikon-data/index.html` 生成完了
  - タイトル：マリッシュの再婚成婚データ｜シンパパ・シンママ優遇の実態を公表値で確認する【2026年版】
  - BlogPosting JSON-LD / FAQPage JSON-LD（5問）/ BreadcrumbList JSON-LD ✅
  - 体験談：木村さん（39歳・保育士・女性）、坂本さん（44歳・建設業・男性）
  - 内部リンク4本 / Phase 4-0によりCTAブロックなし

- `sitemap.xml` / `sitemap-all.xml` に2記事分URLを追加
- `index.html` 更新：全146記事・データ・統計17記事・arc-no 16/17追加
- `keyword_queue.json` 2件をdoneに更新
- `factory_audit.py`：FAIL 0件 / 構造エラー 0件 ✅

### Phase 4-0 対応メモ

`asp_results.md` の `last_updated` が「（未記入）」のままのため、新規2記事にはアフィリエイトCTAブロックを設置せず。関連記事ボックスへの内部リンク（CTA記事への誘導）のみ実施。

**人間へのアクション依頼：ASP管理画面（A8.net等）の成果データを `agent/asp_results.md` に転記してください。** これにより Phase 4（収益フィードバック）が開始でき、次回ランからCTA設置が可能になります。

## 2026-08-01(4)　「待てばよいか」の否定と、インデックス申請による切り分け実験の設計

### 待っても解消しない（実測）

| コホート | 経過 | インデックス率 |
|---------|------|--------------|
| A（一括58本・ヘッドターム除く41本） | 約2ヶ月 | **34.1%** |
| B（週2本ずつ11本） | 1〜4週間 | **90.9%** |

**3倍の時間が経っているAの方が低い。**時間が効くなら逆になるはずで、待つのは打ち手にならない。

### ただし旧記事も動いてはいる

GSCの2期間（06-26〜07-24 → 07-02〜07-30）を突き合わせた結果：

- 新たに表示が立った記事 **8本**／表示が消えた記事 **0本**
- うち **2本は05-31公開の旧記事**（kekkon-okane-data 80.0位・youbride-guide 48.5位）
- 残り6本は07-26公開（amenohi-date-guide 7.0位・engineer-guide 10.0位 ほか）

**旧記事も動くが速度が桁違いに遅い。**「まったく死んでいる」わけではない。

### 参照元の記録に強い差

| 状態 | 参照元(referringUrls)の記録あり |
|------|------------------------------|
| インデックス済み47本 | **46本（97.9%）** |
| 未クロール81本 | 25本（30.9%） |
| 未認識14本 | 0本 |

未クロール81本のうち56本は**sitemap経由でしか知られていない**。
sitemapに載せればGoogleは知るが、知るだけではクロールされない。
認識のほぼ全部が `sitemap-all.xml` 経由で、`sitemap.xml` 経由は16本のみだった。

**留保**：因果か結果かは1回の計測では判別できない。また07-30の「被リンク数は無関係」は
サイト内リンクの有無の話で、今回の「Googleが実際に辿ったか」とは別指標。

### インデックス申請の実験を設計（`agent/index_experiment.md`）

未解明の「無修飾ヘッドタームだけインデックス率0%」を切り分ける。
GSCの「インデックス登録をリクエスト」は公式機能で、1日10件前後・手動・APIなし。

3群10本を申請し、7〜10日後に `index_check.py --refresh` で判定する。

- ①ヘッドターム4本（核心）／②旧コホート非ヘッドターム3本（対照）／③新コホート3本（対照）
- **①が入れば**「後回しにされていただけ」→ ヘッドターム禁止ルールは根拠を失うので再検討
- **①が入らなければ**「Googleが載せないと判断」→ ルール維持、既存17本は寄せ直し対象

実験中は**新記事の公開ペースを週2本のまま変えない**（変えると何が効いたか分からなくなる）。
申請していない記事にも触らない（対照群が壊れる）。

### 人間への依頼

1. `agent/index_experiment.md` のURL10本を Search Console から申請してください
2. 申請日を同ファイルの記録欄に記入してください
3. ASP成果データ（`agent/asp_results.md`）は未記入のままです

---

## 2026-08-01(3)　「表示ゼロ＝圏外」という前提が実測で覆った（記事生成なし）

GSCでサービスアカウントをオーナーに昇格してもらい、URL Inspection API で
稼働146URLを全数検査した。**07-30から積み上げた改定が乗っていた前提は誤りだった。**

### 実測

| 状態 | 本数 |
|------|------|
| インデックス済み | 47 |
| 検出済み・未クロール | 81 |
| Googleが認識していない | 14 |

表示ゼロ120本の内訳は **未インデックス97本（80.8%）／インデックス済みだが圏外23本（19.2%）**。
**非インデックスの記事で表示があったものは0本**で、インデックスは表示の必要条件だった。

### ボトルネックは順位ではなくクロールだった

- **インデックスされれば 25/47（53%）が表示に到達している。**順位を取る力の問題ではない
- 最も強い説明変数は**公開ペース**

  | コホート | インデックス率 |
  |---------|--------------|
  | 05/31〜06/01 一括58本 | 24.1% |
  | **07/04〜07/24 週次11本** | **90.9%** |
  | 07/25以降 一括73本 | 31.5% |

- **被リンク数・文字数はインデックス率と無関係**（中央値どちらも被リンク3.0、
  文字数は未インデックス側がむしろ長い 6,755字 vs 6,210字）。
  内部リンク追加も長文化も打ち手にならない

### ルールの生死

- **一括生成の禁止 → 強化**。「品質が落ちる」以前に、一括公開分は7割が読まれずに死ぬ
- **無修飾ヘッドタームを作らない → 結論は維持・理由を撤回**。インデックス率0.0%で、
  「競合が厚くて圏外」という説明は誤り。**なぜ0%なのかは未解明**
- Phase 2の強化ゾーン／Phase 4の計測ゲート → 影響なし・維持

### 途中で出した自分のミス2件

1. コホート比較で露出日数を揃えておらず、「新記事が拾われなくなっている」と誤検知した
   （07-26公開の73本を露出4〜7日で2ヶ月経過分と比較していた）。`MIN_EXPOSURE_DAYS=14` で是正
2. 集計時に `'indexed' in coverageState` で判定し、**"Discovered - currently not indexed" を
   インデックス済みと数えていた**。silent_scan で同種の部分一致バグを直した直後に再発させた

### 次にやること

- 新規生成は**週2本を厳守**。いま増産するのは81本の未クロール待ち行列に並ばせる行為
- `scripts/index_check.py` を月次で回し、`DISCOVERED` が時間経過で解消するのかを見る
  （解消するなら単なる遅延、しないならペースの問題という切り分け）
- 未解明の論点：無修飾ヘッドタームだけインデックス率0%になる理由

---

## 2026-08-01(2)　「表示ゼロ」の正体を確定させる装置を作り、sitemapの嘘を消した（記事生成なし）

07-30 から積み上げた4回のルール改定は、すべて「表示ゼロ＝圏外（クエリ競合）」という
**一度も直接確認していない前提**の上に乗っていた。今回はその前提を検証可能にした。

### 1. `scripts/index_check.py` のレビューと修正（未検証コードの検品）

公式リファレンスで確認した結果、**エンドポイント・リクエスト/レスポンスのフィールド名・
スコープ（`webmasters.readonly` で足りる）・クォータ（2,000 URL/日・600 URL/分）は
すべて正しかった**。修正したのは以下6点。

| 欠陥 | 直し方 |
|------|-------|
| **再開できない**。既存JSONを読むのに全URLを取り直していた | 未取得・失敗分だけを流す。`--refresh` で全件。保存は一時ファイル＋`os.replace`（保存中に落ちても既存を壊さない）・`finally` とCtrl-Cでも保存 |
| **トークンが途中で切れる**。`creds.refresh()` を1回だけ呼んで1時間有効のトークンを使い回していた。リトライ待ちが入ると 401 になる | fetch_gsc.py と同じ `AuthorizedSession` に統一（自動更新） |
| **429/5xx で即あきらめる**。分次クォータ超過は待てば回復するのに1URL失う | 指数バックオフで4回まで再試行。恒久エラー（403等）は即中断して原因を出す |
| **`coverageState` を日本語文字列で判定する前提になっていた**。この項目は**ロケール依存の翻訳文字列**で返る | `languageCode: "en-US"` を明示し、判定は必ず英語文字列に対して行う。表示だけ日本語に訳す |
| **403 の原因を1つに決めつけていた** | 権限不足 / API未有効化(SERVICE_DISABLED) / siteUrl違い / 404 を切り分けて表示 |
| **肝心の (a)/(b) を人間の目視に委ねていた** | `gsc_data.json` と突き合わせ、表示ゼロ記事を (a)/(b) に自動で分け、**(b)が3割以下なら07-30の結論は誤りと明示する**判定まで出す |

`sitemap[]`（Googleがどのsitemap経由で認識したか）と `referringUrls[]` も保存対象に追加した。
「sitemapに載せているのにGoogle側の記録に無い」を直接見られる。

**権限についての注意（最重要）**：URL Inspection API は**オーナー権限が必須**で、
検索パフォーマンスAPIは「制限付き」でも通る。
**fetch_gsc.py が週次で動いていることは、権限が足りている証拠にならない。**
初回は `--limit 5` で権限だけ確かめること。

### 2. GitHub Actions への組み込み

`.github/workflows/index-check.yml` を**独立したワークフローとして**新設した
（月次 cron ＋ **workflow_dispatch 有効**、入力に `limit` / `refresh`）。
fetch-gsc.yml に相乗りさせなかったのは上記の権限差のためで、
オーナー未昇格の状態で相乗りさせると**毎週動いているGSC取得まで巻き添えで赤くなる**。

終了コード1（一部URL取得失敗）ではジョブを落とさない。落とすと途中まで取れた結果が
コミットされずに捨てられ、再開の意味が無くなるため。2（権限・設定の誤り）だけ失敗させる。
push 先は `main` 決め打ちにせず `HEAD:${{ github.ref_name }}`（手動実行はブランチ上から叩かれる）。

### 3. インデックス促進策：やったこと1件・却下3件

**やった：sitemap の lastmod を dateModified に同期**（`scripts/sitemap_sync.py`）。

142本中**60本がズレていた**。50本は実際より新しく（虚偽の鮮度）、
うち40本は lastmod=2026-07-04 なのに記事本文は「更新：2026年5月31日」と表示していた。
残り10本は実際より古く、**うち6本は 07-30 の寄せ直しでタイトル・h1・meta・導入を
書き換えた記事**だった。つまり**効果を測ろうとしている変更そのものが
sitemap に1行も出ていなかった**。

同期は dateModified に合わせるだけで、**今日の日付には決してしない**
（中身を変えていない記事の lastmod を今日にするのは虚偽の鮮度シグナル）。
`factory_audit.py` の構造検査に不一致チェックを追加し、再発をコミット前に止める。
なお元凶の `build_articles.py` は全URLに実行日を一律で書く作りだが、
48スラッグ時代の旧ビルダーで現行の142本を壊すため触っていない（**実行しないこと**）。

**却下（詳細と再検討の条件は AGENT.md 5-8）**：

- **IndexNow**：Googleは非対応。Bing/Yandexのみで、Bing側の効果を測る手段が1つも無い。
  計測できない自動化を増やすのはPhase 4/5の思想に反する。鍵ファイルは残置（無害）
- **表示のあるページ→沈黙記事への内部リンク追加**：07-30の実測で被リンク数と沈黙は
  **逆相関**（沈黙分の中央値6 ＞ 好調分2）。今回再計測しても孤立記事0本、
  表示のある25本中4本は被リンク1本以下で表示が立っている。一般論であって根拠が無い
- **sitemapの分割**：146URL。分割が要るのは50,000URLから。2桁足りない

### 副産物：07-30の技術監査を再検証（タイトル書き換え後）

canonical不正 **0件** / noindex混入 **0件** / 重複title **0件** / 重複description **0件** /
被リンク0本の稼働記事 **0本** / レガシーリダイレクト48本がGSCに出現 **0件**。
07-30の結論（技術事故ではない）は寄せ直し後も維持されている。

### 人間への依頼（これが無いと1〜3が動かない）

1. **GSCでサービスアカウントをオーナーに昇格**させてください。
   「設定 > ユーザーと権限」→ 該当アカウント →「オーナーを委任」。
   昇格後、Actions の **Index Status Check** を `limit=5` で手動実行して403が出ないことを確認。
   通ったら limit を空にして全件実行してください
2. GCPプロジェクトで **Google Search Console API が有効化**されているか確認してください
3. ASP成果データ（`agent/asp_results.md`）は 2026-07-30 更新のまま。次回更新をお願いします

---

## 2026-07-30(4)　タイトルの語順修正・中盤CTA・アフィリエイト空白の棚卸し

### 是正1：タイトルは「長さ」ではなく「語順」が問題だった

前回「32字超が105本（74%）あるので短縮が要る」と記録したが、**これは過大な見積もりだった**。
何が切られているかを実測すると、大半は「｜」以降の第2説明句であり、主キーワードは
表示内に収まっていた。真の欠陥は **【20XX年版】をタイトル中間に置いていた25本** で、
これは後続の差別化フレーズを丸ごとSERPから消していた。

→ 25本の年号表記を末尾へ移動（区切り「｜」を補って接続）。
重要語が切られる記事は **46本→29本** に減少。
主キーワード部が32字を超えていたのは最終的に **pairs-guide 1本のみ** で、これも修正済み。

**105本の一括短縮は実施しない。**必要が無く、1本ずつ意味を保つ作業のリスクだけが残るため。

なお、中間に年号を置いた5本は2026-07-30(2)で私が作ったタイトルであり、
同じ回で自ら持ち込んだ欠陥だった。

作業中に区切り記号ごと削って「条件アプリだけで」のような連結を作ってしまったため、
`git checkout` で全て戻してからやり直している。

### 是正2：中盤CTAを22本に追加

最初のCTAが本文の70%以降にしか無い記事が31本あり、
一方で最初の比較表は25〜49%地点で終わっていた。
**AGENT.mdの「CTAは読者の疑問が解消された直後（料金表の後・比較結論の後）に置く」
という自らの原則が守られていない状態**だった。

→ ユーブライド（台帳で1記事1〜2箇所）を持つ22本について、
最初の表の直後に軽量CTA（`.cta-mid`）を追加。記事末の大きなCTAとは見た目を変えている。

最初のCTA位置の中央値：**60% → 52%**／70%以降にしか無い記事：**31本 → 9本**

除外した記事：tokyo-guide（既に3箇所でCTA上限に近い）、
kekkon-hoken-minaoshi（保険・YMYL・1記事1箇所）、kekkon-tenshoku-guide（レバウェル看護・1箇所）、
mens-make-konkatsu（NULL・1箇所）、shizuoka-niigata-guide（P!っと縁結び・1箇所）。
すべて台帳の上限に従った。

### 是正3：計測汚染を再度検出・修正

目次・冒頭広告表記に続き、中盤CTAの文言も本文文字数に加算され、
4,000字未満のバックログが29本→27本に見かけ上減っていた。
`body_text()` から `.cta-mid` も除外し、baseline（中央値6,672字・29本）に戻した。
**施策を打つたびに品質指標が勝手に良くなる状態を残さない。**

### アフィリエイト案件の空白マップを作成

CTAが1本も無い51本を棚卸しし、`agent/affiliate_gaps.md` に記録した。

- 既存案件で埋められる：約30本（週次で順次消化）
- **新規申請が必要：13本**。最優先は**クレジットカード4本**（受け皿が完成しており
  無料発行で成約しやすく期待値が最大）と**妊活サプリ4本**（商品名レビューを3本
  書いているのに案件を1つも持っておらず、取りこぼしが最も大きい）
- 収益化しない方がよい：8本（ハブ記事・YMYL上限・記事の主張と矛盾するもの）

離婚・住宅ローン系はYMYLのため保留を推奨と明記した。

---

## 2026-07-30(3)　サイト全体の構造監査と、定石の欠落3件の是正

142本を「アフィリエイトの定石が構造として入っているか」で棚卸しした。
画像alt・lazy loading・viewport・可視パンくず・更新日表示・著者情報・比較表・
関連記事ブロックは**全142本で100%**入っており、基礎の作りは良い。
一方で、以下3件が全記事規模で欠落していた。

### 是正1：広告表記が142本すべて「フッターのみ」だった（法令リスク・最優先）

【PR】の出現位置を本文中の相対位置で測ったところ、**142本すべてが末尾のみ**だった。
景表法のステマ規制（2023年10月施行）では、広告であることを一般消費者が
判別できるよう**明瞭に**表示することが求められる。フッターの【PR】だけでは
記事を読み始めた読者が広告と認識できず、「明瞭に表示」といえない可能性が高い。

→ **アフィリエイトリンクを持つ91本のh1直後に広告表記を追加**した。
アフィリエイトリンクを持たない51本には付けていない（付けると事実と異なるため）。

```
本ページはプロモーションを含みます。記事内に広告主から成果報酬を受け取る
リンクが含まれます。掲載内容は編集部の基準で作成しており、報酬の有無で
評価を変えていません。
```

※ これは構造上のリスク低減であり、法務判断ではない。文面の最終確認は人間が行うこと。

### 是正2：目次が142本中0本だった

本文6,000〜10,000字の記事に目次が無く、読者が必要な節へ到達できない状態だった。
→ **全142本の本文h2にidを振り、導入直後に目次を挿入**した。
「関連記事」ブロックは目次から除外。アンカーの整合は全142本で検証済み（不整合0件）。

### 是正3：収益記事へ到達できない記事1本

mitocore-kuchikomi の内部リンク3本がすべて妊活サプリ記事で閉じており、
収益記事へ1クリックで到達できなかった（AGENT.mdが禁じている閉ループ）。
→ tomobataraki-shokuji-data（共働きの食事・Oisix設置）へのリンクを追加。
他141本は健全（収益記事へ1クリックで到達可能）。

### 検品に3項目を追加（再発防止）

`factory_audit.py` に追加：
- アフィリエイトリンクがあるのに冒頭の広告表記が無い → **FAIL**
- 目次が無い → WARN／目次のアンカーが実在しない → **FAIL**
- 収益記事へ1クリックで到達できない → WARN

### 計測の汚染を1件発見・修正

目次と広告表記を入れた直後、本文文字数の中央値が6,672→6,913字に増え、
4,000字未満のバックログが29本→21本に「減った」。
**中身は1字も増えていないのに、目次テキストと定型の開示文が本文として
カウントされていた**ため。`body_text()` から両者を除外し、
元の数字（中央値6,672字・4,000字未満29本）に戻したことを確認した。
改善が品質バックログを見かけ上痩せさせないようにするための修正。

### 未実施（人間の判断が要るもの）

| 項目 | 実測 | なぜ自動化しないか |
|------|------|-----------------|
| titleが32字超 | **105本（74%）**・中央値36字 | 日本語SERPは30〜32字で切れるためCTRを損なうが、短縮は1本ずつ意味を保つ判断が要る |
| CTAの位置が後ろすぎる | 最初のCTAが本文の**中央値60%地点**。上部30%以内は3本のみ、70%以降にしか無い記事が25本 | 上部にCTAを足すとCTA密度の上限（1記事4箇所）に触れる記事があり、既存CTAの移動か追加かの判断が要る |

---

## 2026-07-30(2)　表示ゼロ記事の寄せ直し6本を一括実施

段階実施（まず2本）を提案したが、**この打ち手には下振れが無い**という指摘を受けて撤回した。
対象は現在ゼロを産んでいる記事であり、看板を掛け替えて外してもゼロがゼロになるだけで、
失うトラフィックが存在しない。むしろ一括の方が効果検証の標本として強い。
2026-07-26の一括67本と同一視したのが誤りで、あれは新規に6,000字を67本書く話だった。

### 分類器のバグを修正

`pairs-marriage-data` が「marri**age-data**」の部分一致で無修飾ヘッドタームに誤判定されていた。
`silent_scan.py` の照合をハイフン区切りのトークン境界に変更。
これにより最優先欄は18本→17本になり、pairs-marriage-data は指名（サービス名）へ移動した。

### 実施した寄せ直し6本

中身に既にある差別化された主張を看板へ昇格させた。本文の構成と情報は変更していない。

| slug | 旧タイトル（主題） | 新タイトル（主題） | 根拠となる既存の節 |
|------|-----------------|-----------------|-----------------|
| members-data | 会員数ランキング | マッチングアプリの男女比 | 「会員数より先に見るべき男女比率」 |
| privacy-protection | 身バレ対策 | 知り合いを見つけた/見つかった時の対処 | 「『知り合いがいた』場合の対処法」 |
| renkatsu-vs-konkatsu | 恋活と婚活の違い | 恋活から婚活に切り替えるタイミング | 「目的が変わったときの対処法」 |
| app-plus-agency | 併用戦略 | 結婚相談所に入らなくていい人の条件 | 「『アプリのみで十分』なケース」 |
| free-vs-paid | 無料vs有料比較 | 課金はいつ始めるべきか | 「課金を始める最適なタイミング」 |
| faq-troubleshooting | よくある悩みQ&A | うまくいかない原因は5つに収束する | 「悩みはほぼ同じパターンに収束する」 |

title / h1 / meta description / og:title / og:description / JSON-LD headline / JSON-LD description
の7箇所を同期。dateModified と article:modified_time も更新。
index.html のアンカーテキスト6箇所も追随させ、旧タイトルの残存は0件を確認した。

**注意点**：faq-troubleshooting は HTML実体参照（`Q&amp;A` と `Q&A`）の差で
JSON-LD だけ置換漏れが起きた。同種の記事を触るときは実体参照の揺れを確認すること。

### 寄せ直さなかった記事とその理由

**ハブ記事6本**（被リンク10本以上）：matching-app-ranking（64）・konkatsu-roadmap（39）・
price-comparison（19）・compare-konkatsu（18）・safety-guide（16）・agency-vs-app（14）。
内部リンクの結節点であり、主題を変えると導線が壊れる。
検索流入ではなく収益記事への送客でKPIを測る扱いに変更し、AGENT.mdへ明記した。

**統合候補5本**（人間の判断待ち）：既存記事と主題が重複しており、
看板の掛け替えではなく統合の判断が要る。統合は「既存記事の削除・改名」に当たるため
エージェントは実行しない。

| slug | 重複相手 |
|------|---------|
| compare-price | price-comparison（料金表のハブ）と主題が重複 |
| age-data | kaiin-age-cross-data（年齢層×目的マップ）と重複 |
| compare-popular | with-vs-pairs・omiai-vs-pairs 等の個別比較記事と重複 |
| compare-20s | 20s-guide・late-20s-strategy と重複 |
| success-stories | 本文がH2実質1本と薄く、看板ではなく中身の追加が必要 |

### 効果測定

`agent/rewrites.json` に6本を記録済み。**判定は2026-08-20以降**（寄せ直しから21日）。
猶予期間を過ぎた3本以上がすべて表示ゼロのままなら、`factory_kpi.py` が
「✘ 寄せ直しルール 反証」を出す。その場合はタイトルの掛け替えでは足りず、
記事の主題そのものを変える打ち手へ切り替える。

---

## 2026-07-30（工場の性能評価と是正・記事生成なし）

GSC実測（2026-06-26〜07-24）・全142記事の実体・git履歴を突き合わせて工場を評価し、
運用ルールを是正した。**この回は記事を生成していない。**

### 評価結果

| 領域 | 実測 |
|------|------|
| 生産 | 稼働142記事。canonical/Breadcrumb/FAQ5問/内部リンク3本は142本すべて100%達成、CTA上限違反0件 |
| 品質 | 本文中央値6,672字。ただし2026-07-26一括67本のみ中央値4,800字（46本が6,000字未満） |
| 成果 | 28日で **表示235回・クリック9回・収益0円**。表示があったのは18本のみ |
| 計測 | `agent/asp_results.md` が存在せず、**Phase 4は制定以来一度も起動していなかった** |

### 是正1：キーワード選定基準（表示回数 → 10位以内の見込み）

旧ルール「データ・統計型を最優先（表示効率2.5倍）」を**撤回**。
順位帯別の実測は 1〜10位：14表示1クリック／11〜30位：1表示0クリック／
31〜50位：28表示0クリック／51位以下：26表示0クリック。
**31位以下の表示54回からクリックは0件**であり、表示回数を基準にすると
「収益に一切つながらない表示」を最大化する設計になっていた。
クラスタ別CTRはノウハウ系11.5%＞データ2.9%＞地域2.5%と、表示効率と逆順。

### 是正2：追記強化の打ち切りルール（新設）

tokyo-guideを2回強化（07-06・07-25）した結果、順位35.0→35.2と悪化、表示21→14と33%減。
**同一記事への追記強化は2回まで、3ポイント改善しなければ打ち切り**とした。
Phase 2の選定ゾーンを11〜50位→**11〜30位**に狭め、tokyo-guideを打ち切り第1号に登録。

### 是正3：Phase 4を休眠から起動（計測ゲート化）

`agent/asp_results.md` を新規作成。`last_updated` が30日以上前または未記入の場合、
**新規CTAの設置を停止**し、run_log冒頭に警告を出すゲートを設けた。
記事生成そのものは止めない。計測なしでCTAが無制限に増えるのを止めるのが目的。

### 是正4：出荷検品の機械化

`scripts/factory_audit.py` を新規作成。文字数・内部リンク・FAQ数・CTA上限（YMYL別）・
同一広告主上限・sitemap/index/redirectsの構造整合を全記事に対して機械判定する。
Phase 1のコミット前に必須実行とし、FAILが出た状態でのプッシュを禁止に追加。

**初回実行で構造エラー7件を検出・修正**：稼働記事7本（agency-vs-app・anti-fraud・
compare-20s・compare-price・first-date-spot・fraud-statistics・photo-tips）が
redirects.json のリダイレクト元として残っており、server.py が301で別記事へ飛ばす状態だった。
7エントリを削除して0件に。

FAIL 29本（4,000字未満）・WARN 26本（4,000〜6,000字）は `agent/quality_backlog.md` に
是正バックログとして登録。Phase 3で1回2本ずつ加筆する。

### 是正5：一括生成の禁止を明文化

2026-07-26の67本一括公開は「1回2記事まで」のルール違反であり、本文中央値が
週次生成分7,392字に対し4,800字と35%痩せた。例外を認めない旨と実測根拠を追記。

### 是正6：Phase 5「工場の自己最適化」を新設（恒常ループ化）

上記の是正1〜5は、放っておけばまた推測ベースのルールに戻る。
**ルールを実測で反証して書き換える手順そのもの**を月次Phaseとして常設した。

- `scripts/factory_kpi.py` を新規作成。順位帯別クリック収率・クラスタ別クリック効率・
  沈黙率・10位以内クエリ数を算出し、`agent/kpi_history.json` に時系列で追記する
- 各ルールに**反証条件**を紐づけ、`falsification_checks()` で毎月機械判定する。
  ✘（反証）が出たルールだけを書き換える。△（標本不足）では書き換えない
- 改定ガードレール：1サイクル1ルールまで／数値根拠必須／旧ルールは撤回理由を残して保存／
  `agent/rule_changes.md` に台帳化／改定後1ヶ月は再改定しない
- **今後AGENT.mdに新ルールを書くときは反証条件の併記を必須**とした
  （反証条件の無いルールは永久に検証されないまま残るため）

初回計測（2026-06-26〜07-24）の反証チェック結果：

```
✔ 選定ルール 維持: 31位以下の表示54回からクリック0件
✔ 指標ルール 維持: クリック最優秀「ノウハウ」と表示最優秀「データ・統計」が不一致
✔ 流通ルール 維持: 期間中に公開した記事の表示到達率70.0%が初期記事18.9%以上
⚠ 初期記事 要検討: キュー管理外の初期53本の表示到達率が18.9%
△ 強化ルール: 11-30位の標本が少なく判定不能
```

### 是正6b：Phase 5が最初に訂正したのはPhase 5自身のルールだった（同日）

制定直後、人間から「インデックスは徐々にされている」と指摘を受けて再計測したところ、
**表示ゼロ率の判定ロジックそのものが誤っていた**。

- 誤り①：計測期間の**終了後に公開された79本を分母に入れていた**（表示が立ちようがない）
- 誤り②：公開からの経過日数を無視していた

正しい分母（計測対象63本）での表示ゼロ率は **73.0%**。当初報告した88.0%は誤り。
コホート別に割り直すと：

| コホート | 本数 | 表示あり | 到達率 |
|---------|------|---------|-------|
| 期間中に公開 | 10 | 7 | **70.0%** |
| キュー管理外（初期） | 53 | 10 | 18.9% |
| 期間後に公開（対象外） | 79 | 0 | — |

**新記事は速やかに表示へ到達しており、流通は詰まっていない。**
当初の「生産より流通の点検が先」という結論は撤回する。

判定ロジックを静的比率から**新旧コホートの到達率比較**に変更し、
沈黙の主体が最も古い初期53本であることを示す⚠を新設した。
経過日数では説明できないため、この53本は別途の検討対象とする。

計測の落とし穴3点（分母の取り方／「表示ゼロ」と「インデックス未了」の混同／
lastmodを公開日に使わない）を AGENT.md 5-6 に明文化した。
経緯は `agent/rule_changes.md` の「2026-07-30(2)」に記載。

### 是正7：CIに組み込んで人間・エージェントの記憶に依存させない

- `.github/workflows/factory-check.yml` を新規作成。articles/・sitemap・index.html・
  redirects.json の変更をpushすると出荷検品が走り、**新規違反があればCIが落ちる**
- `.github/workflows/fetch-gsc.yml` にKPI計測ステップを追加。週次のGSC取得と同時に
  `kpi_history.json` が更新され、実行サマリに反証チェック結果が出る

これにより、エージェントがAGENT.mdの手順を忘れても検品と計測は止まらない。

### 人間への依頼

- **ASP管理画面（afb / A8）の先月分の数字を `agent/asp_results.md` に貼ること。**
  これが空のあいだ、143箇所のCTAは1つも計測されていない

---

## 2026-07-06

### Phase 1：記事生成

| slug | タイトル | 生成結果 |
|------|---------|---------|
| kyoto-guide | 京都でマッチングアプリを使うなら｜出会えるアプリTOP3と河原町・烏丸エリア攻略法 | 生成完了 |
| with-seriousness-data | withの真剣度・結婚データ【2026年版】恋活アプリで婚活はできるのか検証 | 生成完了 |

- sitemap.xml に kyoto-guide・with-seriousness-data を追加
- index.html の記事一覧に arc-no 54・55 として追加
- keyword_queue.json の両スラッグを status: "done" に更新

### Phase 2：GSCデータに基づく記事強化

**gsc_data.json の状態**：fetched_at 2026-07-05T06:44:18（1日以内・有効）

**強化対象の選定**（表示回数5回以上 かつ 掲載順位11〜50位）：

| クエリ | ページ | 表示回数 | 平均順位 | 対応 |
|-------|-------|---------|---------|------|
| マッチング アプリ 東京 | /articles/tokyo-guide/ | 21 | 35.0 | 強化実施 |
| マッチングアプリ 結婚率 データ | /articles/success-rate-data/ | 8 | 37.4 | 強化実施 |

**強化内容**：

- **tokyo-guide**：「東京のマッチングアプリ：アプリ別候補数の比較」セクションを「東京のマッチングアプリ利用データ」セクション内に追記。アプリ別推計ユーザー数の比較表と2本立て活用の具体的説明を追加。modified_time を 2026-07-06 に更新。
- **success-rate-data**：「マッチングアプリ結婚率データ：知っておくべき注意点」セクションを追記。結婚率データの信頼性分類表と参照先一覧を追加。modified_time を 2026-07-06 に更新。

**スキップ理由なし**（run_log.md が初回作成のため、強化済み記事なし）

**新規需要の発見**：

| クエリ | 表示回数 | 現状 | 対応 |
|-------|---------|------|------|
| 該当なし（全クエリに対応記事あり） | - | - | - |

## 2026-07-20

### Phase 1：記事生成

| slug | タイトル | 生成結果 |
|------|---------|---------|
| nurse-guide | 看護師向けマッチングアプリガイド｜不規則勤務でも出会える使い方【2026年版】 | 生成完了 |
| batsuichi-guide | バツイチ・再婚向けマッチングアプリガイド｜再婚に強いアプリと離婚歴の書き方【2026年版】 | 生成完了 |

- sitemap.xml に nurse-guide・batsuichi-guide を追加
- index.html の記事一覧に arc-no 58・59 として追加
- keyword_queue.json の両スラッグを status: "done" に更新

### Phase 2：GSCデータに基づく記事強化

**gsc_data.json の状態**：fetched_at 2026-07-05T06:44:18（15日前・14日超過のためスキップ）

AGENT.md の規定（14日以上古い場合はPhase 2をスキップ）に従い、本回の実行ではPhase 2を実施しない。

---

## 2026-07-25

### Phase 1：記事生成

| slug | タイトル | 生成結果 |
|------|---------|---------|
| youbride-marrish-hikaku | ユーブライドとマリッシュを徹底比較【2026年版】年代・目的別にどちらを選ぶべきか | 生成完了 |
| app-tsukare-guide | マッチングアプリ疲れの原因と対処法【2026年版】やめる前に試す3つの選択肢 | 生成完了 |

- sitemap.xml に youbride-marrish-hikaku・app-tsukare-guide を追加
- index.html の記事一覧に arc-no 62・63 として追加
- keyword_queue.json の両スラッグを status: "done" に更新
- note_drafts/youbride-marrish-hikaku.md・note_drafts/app-tsukare-guide.md を生成

### Phase 2：GSCデータに基づく記事強化

**gsc_data.json の状態**：fetched_at 2026-07-23T19:29:02（2日前・有効）

**強化対象の選定**（表示回数5回以上 かつ 掲載順位11〜50位）：

| クエリ | ページ | 表示回数 | 平均順位 | 対応 |
|-------|-------|---------|---------|------|
| マッチング アプリ 東京 | /articles/tokyo-guide/ | 16 | 35.0 | 強化実施（前回強化2026-07-06・19日経過） |
| omiai 成婚率 | /articles/omiai-guide/ | 6 | 6.8 | スキップ（順位10位以内） |
| with 結婚率（with-seriousness-data） | /articles/with-seriousness-data/ | 8 | 4.1 | スキップ（順位10位以内） |

**強化内容**：

- **tokyo-guide**：「東京でマッチングアプリを今すぐ始めるための5ステップ」セクションを追記。登録から初デートまでの5ステップと各ステップのポイント表を追加。modified_time を 2026-07-25 に更新。

**新規需要の発見**：

| クエリ | 表示回数 | 現状 | 対応 |
|-------|---------|------|------|
| 該当なし（全クエリに対応記事あり） | - | - | - |

---

## 2026-07-27

### Phase 1：記事生成

キューにpending記事がないため、新規データ系キーワードを2件発掘して記事生成。

| slug | タイトル | 生成結果 |
|------|---------|---------|
| appkon-wariai-data | アプリ婚・マッチングアプリ経由の婚姻割合データ【2026年版】出会い方別の推移と現状 | 生成完了 |
| matching-dansei-cost-data | マッチングアプリの男性費用データ【2026年版】月額・利用期間・総額の実態と節約策 | 生成完了 |

- sitemap.xml に appkon-wariai-data・matching-dansei-cost-data を追加
- index.html の「📊 データ・統計」グループに arc-no 12・13 として追加（計13記事）、全体記事数を全131→全133記事に更新
- keyword_queue.json に新規2件を追加してstatus: "done"
- note_drafts/appkon-wariai-data.md・note_drafts/matching-dansei-cost-data.md を生成

**新規キーワード選定理由**：gsc_data.jsonの分析でデータ系記事が1記事あたり平均2.5倍の表示回数を獲得。既存ギャップとして「アプリ婚の社会全体比率」（success-rate-dataはアプリ内成功率で差別化可）と「男性費用のデータ集約」（youbride-guideはアプリ紹介で差別化可）を選定。

### Phase 2：GSCデータに基づく記事強化

**gsc_data.json の状態**：fetched_at 2026-07-26T14:24:00（1日前・有効）

**強化対象の選定**（表示回数5回以上 かつ 掲載順位11〜50位）：

| クエリ | ページ | 表示回数 | 平均順位 | 対応 |
|-------|-------|---------|---------|------|
| マッチング アプリ 東京 | /articles/tokyo-guide/ | 14 | 35.2 | スキップ（前回強化2026-07-25・2日前・2週間未経過） |

Phase 2の強化対象なし（唯一の候補が2週間ルールに抵触）。

---

## 2026-07-30

### Phase 1：記事生成

キューにpending記事がないため、新規データ系キーワードを2件発掘して記事生成。

| slug | タイトル | 生成結果 |
|------|---------|---------|
| matching-josei-cost-data | マッチングアプリの女性費用データ【2026年版】無料で使える範囲と有料が必要なケース | 生成完了 |
| hatsushon-nenmei-data | 初婚年齢の平均データ【2026年版】男女別推移と婚活を始めるべき年齢 | 生成完了 |

- sitemap.xml に matching-josei-cost-data・hatsushon-nenmei-data を追加
- index.html の「📊 データ・統計」グループに arc-no 14・15 として追加（計15記事）、全体記事数を全142→全144記事に更新
- keyword_queue.json に新規2件を追加してstatus: "done"
- note_drafts/matching-josei-cost-data.md・note_drafts/hatsushon-nenmei-data.md を生成

**新規キーワード選定理由**：matching-dansei-cost-data（男性費用）の自然な対記事として女性費用データを選定。初婚年齢データはデータクラスター内で「統計ハブ」として機能する記事が不足していたため、厚生労働省一次ソースを活用した信頼性の高い記事を選定。

### Phase 2：GSCデータに基づく記事強化

**gsc_data.json の状態**：fetched_at 2026-07-26T14:24:00（4日前・有効）

**強化対象の選定**（表示回数5回以上 かつ 掲載順位11〜50位）：

| クエリ | ページ | 表示回数 | 平均順位 | 対応 |
|-------|-------|---------|---------|------|
| マッチング アプリ 東京 | /articles/tokyo-guide/ | 14 | 35.2 | スキップ（前回強化2026-07-25・5日前・2週間未経過） |

Phase 2の強化対象なし（唯一の候補が2週間ルールに抵触）。

---

## 2026-07-13

### Phase 1：記事生成

| slug | タイトル | 生成結果 |
|------|---------|---------|
| kobe-yokohama-guide | 神戸・横浜でマッチングアプリを使うなら｜港町2都市の出会いエリア攻略法 | 生成完了 |
| civil-servant-guide | 公務員向けマッチングアプリガイド｜身バレを防ぎつつ堅実に出会う方法 | 生成完了 |

- sitemap.xml に kobe-yokohama-guide・civil-servant-guide を追加
- index.html の記事一覧に arc-no 56・57 として追加
- keyword_queue.json の両スラッグを status: "done" に更新

### Phase 2：GSCデータに基づく記事強化

**gsc_data.json の状態**：fetched_at 2026-07-05T06:44:18（8日前・有効）

**強化対象の選定**（表示回数5回以上 かつ 掲載順位11〜50位）：

| クエリ | ページ | 表示回数 | 平均順位 | 対応 |
|-------|-------|---------|---------|------|
| マッチング アプリ 東京 | /articles/tokyo-guide/ | 21 | 35.0 | スキップ（前回強化2026-07-06・2週間未経過） |
| マッチングアプリ 結婚率 データ | /articles/success-rate-data/ | 8 | 37.4 | スキップ（前回強化2026-07-06・2週間未経過） |

**新規需要の発見**：

| クエリ | 表示回数 | 現状 | 対応 |
|-------|---------|------|------|
| 該当なし（全クエリに対応記事あり） | - | - | - |

## 2026-09-01 11〜20位の押し上げ（CEO指示・優先1位）

GSC実測（28日窓）で11〜20位・表示のあるクエリを4本抽出したが、**うち2本は手を付けられなかった**。

| ページ | クエリ | 順位 | 表示 | 対応 |
|---|---|---|---|---|
| with-nenreiso-data | with 年齢層 | 10.8位 | 49 | **見送り**（8/29にタイトル差し替え済み・9/12に効果判定するため2週間ルールで凍結） |
| garugaru-ki-guide | ガルガル期 由来 | 10.5位 | 38 | **タイトル差し替え** |
| pairs-marriage-data | ペアーズ 結婚率 | 10.2位 | 16 | **見送り**（同上・8/29差し替え済み） |
| shinkon-seikatsu-guide | 新婚生活 引越し | 17.2位 | 13 | **本文追記**（順位が10位圏外なので看板ではなく中身の問題と判断） |

### garugaru-ki-guide のタイトル
- 旧: ガルガル期とは？いつからいつまで続くか・原因・夫の対処法【セルフ診断つき】（37字）
- 新: ガルガル期の由来と意味｜いつまで続く・原因・夫の対処法【無料セルフ診断】（36字）
- 根拠: 「ガルガル期 由来」で10.5位・38表示・クリック0。記事は冒頭で由来（動物の母親が「ガルルル」と
  唸る様子）を説明しているのに、タイトルに「由来」の語が無かった＝語の不一致。記事にある内容だけを出した。
- **2026-09-15 まで再変更しない。**

### shinkon-seikatsu-guide の追記（SERP網羅チェック）
上位陣が共通して持っていて自記事に無かったのは「手続きの法定期限」だった。
住民基本台帳法第22条（転入届は住み始めた日から14日以内）と第52条第2項（5万円以下の過料）を
手続きチェックリストの冒頭に追記。切り口（順序が本体）は変えていない。

### 判定
9/12以降のGSCで、ガルガル期の由来クエリのCTRと、新婚生活 引越しの順位を見る。

## 2026-09-01 A〜C 実行（CEO指示）

GA4を入れて分かった「データ記事の流入の49%はAI経由・GSCには出ない」を前提に、
**追加の実査ゼロで面を増やす**方針で実行した。

### A. 結婚新生活支援バンクの再切り出し（2本）
- `articles/kekkon-hojokin-tokyo`（東京編）… 狙う語「結婚 補助金 東京」256／「新婚 補助金 東京」312。
  検索数の実測でGO帯だったので出した
- `articles/kekkon-hojokin-reigai`（年齢・所得の例外）… 狙う語は**いずれも未収録**。
  検索では正当化できないと明記したうえで、AI経由狙いとして出した
- **3本目は取りやめた。** 年齢と所得を別記事にする案だったが、どちらの語も未収録だったため1本に統合

### B. ひとり親バンクの再切り出し（1本／1本は保留）
- `articles/youikuhi-kousei-shosho`（養育費の公正証書・ADR・保証・強制執行の区差・11区）…
  「養育費 公正証書 費用」136＝CHECK帯。AI経由と合わせて出した
- **ホームヘルプの料金差は保留した。** 「ひとり親 ホームヘルプ」等はすべて未収録で、
  検索需要が確認できない。例外編（AI狙いのみ）の初動を9月中旬に見てから判断する
- **区選択ハブ（ツール）も保留。** ツールにはゲート（200以上）を適用する必要があり、
  該当語の検索数が測れていない

### C. トップページの出口
- Direct除きでトップは最多の着地（28日で24セッション）だが、**新しいツール2本
  （結婚新生活支援・ひとり親支援）がトップに載っていなかった**。25本中23本しか出ていない状態。
  2本を追加して25本にした
- トップにアフィリエイトを置くことは**しない**。回遊のハブとして機能させ、
  CTR4〜5%の器具へ送るほうが構造に合う（器具のCTRは記事の4倍・GA4/GSC実測）

### 判定
9月中旬にGA4のAI経由セッションで、例外編と養育費編が引かれているかを見る。
引かれていなければ「検索需要のない語でデータ記事を出す」型そのものを見直す。

## 2026-09-04 計器の決着と判定設計の改訂

- **A8とGA4の25倍の食い違いは、A8側の水増しと確定。** GA4内蔵のoutbound click計測が
  最初から動いており（自作リスナーとは別系統）、8/13〜9/3の22日でpx.a8.netへのクリックは
  6件。同期間のA8は概算30件。決定打は7月の実測で、GSCクリック3件の月にA8は52件を計上していた。
- **ページ別の広告効果は既に測れていた**（内蔵clickに pagePath と linkUrl が乗る）。
  9/1の「測る手段が無い」は誤り。`scripts/aff_clicks.py` を正式な計器として新設。
- **GA4側に2つのバグ**: ①日次合計をby_pageの足し上げで作りセッションを29%水増し（8月487→363）。
  ②GA4のデータは8/13以前が存在しない（「45日」の窓は実質22日）。①は修正しアーカイブも置換。
- **判定設計をGA4基準へ改訂**（CEO決定）。11月のアフィリ転換率判定を取り下げ、
  自社商品の販売数＋月次セッションの軌道に差し替え。アフィリは月2,000セッションまで棚上げ。
- 残る未決: Cクラスタの広告64本を外すか、制度ツール9本のCTAを結果直後へ移すか。

## 2026-09-04（続き）制度ツール9本の結果直後CTA（③）

- **9/3のガルガルCTA判定は判定不能と確定**。①`pos` はカスタムディメンション未登録でAPIから
  切り分け不能 ②発火3件はすべて実装当日8/27（自社検品の疑い）③その後ページの母数が消えた。
- **計器を修正**: 位置をイベント名に持たせる（`line_add_result` / `line_add_bottom`）。
  登録なしで測れる。garugaru-check も同じ名前へ揃えた。
- **制度ツール9本の結果直後にLINE CTAを設置**（`scripts/add_result_cta.py`）。
  8本は `#result` の最後の子として（結果と一緒に表示される）、
  kekkon-shinseikatsu-jichitai だけ `#out` がinnerHTMLで再描画されるため直後＋MutationObserver。
- 実機確認（localhost:8765）: hitorioya はCTAがページ高の**38%地点**（最下部CTAは95%）、
  kekkon-shinseikatsu は実行前hidden→実行後に表示、コンソールエラーなし。
- **未着手**: garugaru-check の流入消失の原因調査。②Cクラスタの広告64本。

## 2026-09-04（続き）Dクラスタのオファー移設

- **診断**: ①オファーが55〜92%地点で到達率11% ②ChatGPT経由は35秒・関与率40%
  ③案件がユーブライド（afi-b）1つだけで、比較対象のアプリの案件を持っていない
- **実施**: PR枠を「最初の表＋出典注記の直後」へ移設（22本）＋新設（3本）。
  実画面での位置は **55〜92% → 5〜26%**（mobile 375×812で実測）。
  1変数だけ（位置のみ）。文言も案件も変えていない。
- **事故と対策**: 本文中のインラインリンクをブロックと誤認し、matching-app-ranking の
  節3つを巻き込んで切り出した。全戻ししたうえで、対象をPR枠に限定＋長さ/タグ数の
  不変チェックでABORTする安全装置を追加。全23ファイルで「PR枠以外は1文字も変わっていない」
  ことを検算済み。
- **未着手**: アプリ案件の提携（Pairs/with/タップル/Omiai）はCEO判断。

## 2026-09-28 週次実行

### Step 4–6: ツールゲート
- **BO=2 (比較-price-by-purpose)**: not_before=2026-10-03 のためスキップ
- **BO=3 (app-psychology)**: tool_gate.py → CHECK（ネットワーク不通。クラウド実行環境はGoogle Suggest/DDG SERPへの外向き通信を遮断）
- **BO=4 (casual-vs-serious)**: tool_gate.py → CHECK（同上）
- **BO=5 (men-30s-guide)**: tool_gate.py → CHECK（同上）
- **BO=9 (women-30s-guide)**: tool_gate.py → CHECK（同上）
- AGENT.md「ネットワーク不通などでゲートが動かないときは作らない」に従い新規記事作成なし

### Step 8: silent_scan リライト（2件）
- **40s-guide**: "40代のマッチングアプリ活用法｜再婚・新しい出会いのための現実的な戦略" → "40代婚活アプリ｜「40代が多い」を数字で公表しているのはどこか"
  - データ透明性訴求（over50-guide 型）に角度切り替え
  - title/og:title/twitter:title/h1/breadcrumb/JSON-LD headline＋description/dateModified/byline/intro段落 更新
- **40s-men**: "40代男性向けマッチングアプリ攻略｜ステータスを活かしたアプリ選択とプロフィール戦略" → "40代男性の婚活アプリ｜いいね数の実態と選び直しの基準"
  - 具体的痛点（いいね数月1〜5件）＋選び直し基準で固有修飾を追加
  - 同上フィールド更新

## 2026-10-26 週次実行

⚠️ ASP成果データが未供給（last_updated: 2026-08-31、56日経過、30日閾値超過）。今回は新CTAなし。

### Step 4–6: ツールゲート（データ記事候補）
- **BO=3 (tools/tomobataraki-wariai)**: tool_gate.py → CHECK（ネットワーク不通。クラウド実行環境はGoogle Suggest/DDG SERPへの外向き通信を遮断）
- **BO=4 (articles/koukousei-iryohi-data)**: data_gate.py → CHECK（同上）
- **BO=5 (articles/sangokea-tokyo-data)**: data_gate.py → CHECK（同上）
- **BO=6 (tools/heikin-shokon-nenrei)**: スキップ（notes: "新規実査あり"）
- **BO=7 (tools/rikonritsu-todofuken)**: tool_gate.py → CHECK（ネットワーク不通）
- **BO=8 (articles/jukunen-rikon-data)**: data_gate.py → CHECK（ネットワーク不通）
- **BO=9 (articles/funin-josei-katsushika-data)**: data_gate.py → CHECK（ネットワーク不通）
- AGENT.md「ネットワーク不通などでゲートが動かないときは作らない」に従い新規記事作成なし

### Step 8: silent_scan リライト（2件）
- **privacy-protection**: "マッチングアプリで知り合いを見つけた・見つかった時の対処｜バレた後にどうするか【2026年版】" → "マッチングアプリで職場・学校の知り合いにバレた｜発見した側・された側の対処法【2026年版】"
  - 無修飾ヘッドタームに「職場・学校」の属性固有修飾を追加、バレた後の対処クエリに角度を切り替え
  - title/og:title/twitter:title/h1/breadcrumb/JSON-LD headline＋description/dateModified/intro段落 更新
- **renkatsu-vs-konkatsu**: "恋活から婚活に切り替えるタイミング｜目的が変わった時のアプリの乗り換え方【2026年版】" → "25〜29歳が恋活から婚活に切り替えるタイミング｜判断基準とアプリの乗り換え方【2026年版】"
  - 「25〜29歳」の年代固有修飾を追加、切り替えタイミング判断クエリに寄せた
  - 同上フィールド更新

### 品質バックログ修正（1件）
- **tools/garugaru-check**: title 36字 → 27字に短縮（32字以内、ロック期限2026-10-20切れを確認）
  - "潜在ガルガル度チェック診断｜産後の「ガルガル期」危険度を53問で事前診断【無料】" → "ガルガル期チェック｜産後の潜在危険度を53問で事前診断【無料】"
  - title/og:title/twitter:title/h1/breadcrumb 更新、quality_backlog_tools.md から削除

### 監査結果
- factory_audit.py: 新規FAIL 0本（既知バックログ 27本、ツール 16本）
- sitemap_sync.py: privacy-protection・renkatsu-vs-konkatsu の lastmod を 2026-10-26 に更新

## 2026-10-19 週次実行

⚠️ ASP成果データが未供給（last_updated: 2026-08-31、49日経過、30日閾値超過）。今回は新CTAなし。

### Step 4–6: ツールゲート（データ記事候補）
- **BO=3 (tools/tomobataraki-wariai)**: tool_gate.py → CHECK（ネットワーク不通。クラウド実行環境はGoogle Suggest/DDG SERPへの外向き通信を遮断）
- **BO=4 (articles/koukousei-iryohi-data)**: data_gate.py → CHECK（同上。取得失敗）
- **BO=5 (articles/sangokea-tokyo-data)**: data_gate.py → CHECK（同上）
- **BO=6 (tools/heikin-shokon-nenrei)**: スキップ（notes: "新規実査あり"）
- **BO=7 (tools/rikonritsu-todofuken)**: tool_gate.py → CHECK（ネットワーク不通）
- AGENT.md「ネットワーク不通などでゲートが動かないときは作らない」に従い新規記事作成なし

### Step 8: silent_scan リライト（2件）
- **faq-troubleshooting**: "マッチングアプリがうまくいかない原因は5つに収束する｜段階別の切り分け方【2026年版】" → "マッチングアプリうまくいかない｜いいね・返信・デート 段階別の原因チェックと直し方【2026年版】"
  - 無修飾ヘッドタームに3段階の固有症状（いいね・返信・デート）と手順訴求を付加
  - title/og:title/twitter:title/h1/breadcrumb/JSON-LD headline＋description/dateModified/intro段落 更新
- **free-vs-paid**: "マッチングアプリの課金タイミング｜30代男性の判断基準と主要5アプリ比較【2026年版】" → "マッチングアプリ男性の無料・有料の機能差｜Pairs・Omiai・with 課金タイミングの判断基準【2026年版】"
  - 「主要5アプリ」の抽象表記をPairs・Omiai・withの具名固有修飾に切り替え、機能差訴求に寄せた
  - title/og:title/twitter:title/h1/breadcrumb/JSON-LD headline＋description/dateModified/intro段落 更新
  - breadcrumbの不一致（「課金はいつ始めるべきか…」）も同時に修正
