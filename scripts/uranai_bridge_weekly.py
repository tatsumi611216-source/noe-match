"""電話占いの橋の週次集計（2026-11-29 CEO マネタイズ施策5・12月末に A案の成否を判定する材料）。
GA4 の日次アーカイブ（agent/ga4_archive/YYYY-MM-DD.json）だけを読む。API は叩かない。

出す数字（週＝月曜はじまり）:
  - uranai_pr_click の件数（サイト全体＝events キー）と、うち温かい3ツールの結果画面から（tool_events のページ別）
  - 温かい3ツールの結果画面の到達数＝ tool_result（tool_events のページ別）。
    ※この3ツールは 2026-11-29 の修正（monetize-1129）まで tool_result が送られていなかった（計測セレクタが .diag-btn を拾わない）。
      3ツールのどれかで tool_result が初めて記録された日（その日を含む）までは、saigenbyo_complete / fugenbyo_complete / garugaru_complete（events キー）で補う。
      表の「源」列は、その週の到達数が tool_result（R）・完了イベント（C）・混在（R+C）のどれかを示す
  - 結果画面→PRクリック率＝ 3ツールの uranai_pr_click ÷ 3ツールの完了数
  - 判定の目安: 「週3件以上が2週続く」（uranai_pr_click サイト全体）
限界: place パラメータ（result-bridge など）は GA4 のカスタム定義が無いと API で取れないので、ページで区別する。
      当日と前日はアーカイブに無い（fetch_ga4 は2日前まで）。自社の検品アクセス（noe_qa=1）は gtag が飛ぶので混ざりうる。
使い方: python scripts/uranai_bridge_weekly.py [--weeks 6] [--since 2026-11-30]
"""
import argparse, collections, datetime as dt, glob, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = {'saigenbyo-check': 'saigenbyo_complete', 'fugenbyo-check': 'fugenbyo_complete', 'garugaru-check': 'garugaru_complete'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--weeks', type=int, default=6)
    ap.add_argument('--since')
    a = ap.parse_args()
    files = sorted(glob.glob(os.path.join(ROOT, 'agent', 'ga4_archive', '*.json')))
    def te(g):
        return g.get('tool_events', []) or []
    cut = None  # 3ツールで tool_result が初めて記録された日
    for f in files:
        g = json.load(open(f, encoding='utf-8'))
        if any(x['event'] == 'tool_result' and any(x['path'].rstrip('/').endswith('/tools/' + t) for t in TOOLS) for x in te(g)):
            cut = dt.date.fromisoformat(os.path.basename(f)[:10]); break
    rows = collections.OrderedDict()
    for f in files:
        d = dt.date.fromisoformat(os.path.basename(f)[:10])
        if a.since and d < dt.date.fromisoformat(a.since):
            continue
        g = json.load(open(f, encoding='utf-8'))
        wk = d - dt.timedelta(days=d.weekday())
        r = rows.setdefault(wk, collections.Counter())
        r['days'] += 1
        ev = g.get('events', {}) or {}
        r['pr_all'] += ev.get('uranai_pr_click', 0)
        use_r = cut is not None and d > cut  # 切替日は反映前の結果が混ざるので *_complete で数える
        r['src_R' if use_r else 'src_C'] += 1
        if not use_r:
            for t, e in TOOLS.items():
                r['done_' + t] += ev.get(e, 0)
        for x in te(g):
            for t in TOOLS:
                if not x['path'].rstrip('/').endswith('/tools/' + t):
                    continue
                if x['event'] == 'uranai_pr_click':
                    r['pr_' + t] += x['count']
                elif x['event'] == 'tool_result' and use_r:
                    r['done_' + t] += x['count']
    weeks = list(rows.items())[-a.weeks:]
    print(f'到達数の切替日（tool_result の初記録）: {cut or "未記録（全期間 *_complete で補完）"}')
    print('週(月曜)    日数 源   PR全体 | 妻源 到達/PR | 夫源 到達/PR | ガルガル 到達/PR | 3ツール率')
    streak = best = 0
    for wk, r in weeks:
        done = sum(r['done_' + t] for t in TOOLS); pr3 = sum(r['pr_' + t] for t in TOOLS)
        rate = f'{pr3 / done * 100:.1f}%' if done else '-'
        src = 'R+C' if r['src_R'] and r['src_C'] else ('R' if r['src_R'] else 'C')
        print(f"{wk}  {r['days']}  {src:<3} {r['pr_all']:>4} | {r['done_saigenbyo-check']:>3}/{r['pr_saigenbyo-check']:<2} | "
              f"{r['done_fugenbyo-check']:>3}/{r['pr_fugenbyo-check']:<2} | {r['done_garugaru-check']:>3}/{r['pr_garugaru-check']:<2} | {rate}")
        streak = streak + 1 if (r['pr_all'] >= 3 and r['days'] == 7) else 0
        best = max(best, streak)
    print(f'判定の目安: 週3件以上（7日そろった週）の最長連続 = {best}週（2週以上で A案成立の目安）')


if __name__ == '__main__':
    main()
