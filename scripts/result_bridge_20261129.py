"""温かい3ツール（妻源病・夫源病・ガルガル期）の結果画面に「自分でできる整理」と電話占いの橋【PR】を1つずつ入れる（2026-11-29 CEO マネタイズ施策1）。
手本は 676f7833（縁と運・P-59）。リンクは同じ A8 のココナラ電話占い、計測は uranai_pr_click {tool,adv:'coconala',place:'result-bridge'} を1回だけ。
受診をすすめる印・DV の印・こころのカルテの重要フラグが出た結果では、橋（PR）だけを隠す（整理の3行は出す）。
使い方: python scripts/result_bridge_20261129.py [--dry|--apply|--check]
"""
import sys

MARK = 'data-rb="20261129"'
A8 = 'https://px.a8.net/svt/ejp?a8mat=4B8BWW+FJNJQI+2PEO+C28PU'
CSS = """.rb-self{background:var(--bg);border:1px solid var(--border);border-radius:6px;padding:16px 18px;margin:0 0 18px}
.rb-self h3{font-size:.98rem;margin:0 0 8px;font-weight:700;color:var(--ink);border:none;padding:0}
.rb-self ol{margin:0;padding-left:1.3em;font-size:.88rem;line-height:1.85}
.rb-self li{margin:0 0 4px}
.rb-pr{border:1px solid var(--border);border-left:4px solid #7c2e42;border-radius:6px;padding:14px 16px;margin:0 0 22px;background:#fff}
.rb-pr .rb-notice{font-size:.75rem;font-weight:700;color:var(--ink);margin:0 0 6px}
.rb-pr .rb-h{font-weight:700;font-size:.95rem;margin:0 0 4px;color:var(--ink)}
.rb-pr p{margin:0 0 10px;font-size:.85rem;line-height:1.8}
.rb-pr .rb-btn{display:block;text-align:center;background:#7c2e42;color:#fff;font-weight:700;font-size:.85rem;padding:12px 10px;border-radius:2px;text-decoration:none}
.rb-pr .rb-n{font-size:.72rem;color:#8a8f95;margin:10px 0 0}
"""

PR_BODY = '家族や友人には話しにくいことを、身近な人ではない第三者に聞いてもらう方法もあります。ココナラ電話占いでは、占い師ごとの1分あたりの鑑定料を見比べてから選べます。'

T = {
 'saigenbyo-check': dict(
   anchor='<hr class="r-divider">', before=True,
   items=[
     '点数より、どの領域に当てはまりが多かったかを見ます。「からだのサイン」「逃げ場の有無」が多いなら休む時間と距離の確保、「妻の低気圧度」「ふたりの気流」が多いなら伝え方の見直しが先です。',
     '次にやることは1つに絞ります。上の処方箋から、今週できるものを1つだけ選んでください。',
     '2週間ほどたったら同じモードでもう一度測り、点数と当てはまった領域が変わったかを比べます。',
   ],
   js_after='document.getElementById("rDvFlag").style.display = dvFlag ? "" : "none";',
   js='document.getElementById("rbPr").style.display = (medFlag || dvFlag) ? "none" : "";'),
 'fugenbyo-check': dict(
   anchor='<hr class="r-divider">', before=True,
   items=[
     '点数より、どの領域に当てはまりが多かったかを見ます。「からだのサイン」「逃げ場の有無」が多いなら休む時間と距離の確保、「夫の低気圧度」「ふたりの気流」が多いなら伝え方の見直しが先です。',
     '次にやることは1つに絞ります。上の処方箋から、今週できるものを1つだけ選んでください。',
     '2週間ほどたったら同じモードでもう一度測り、点数と当てはまった領域が変わったかを比べます。',
   ],
   js_after='document.getElementById("rDvFlag").style.display = dvFlag ? "" : "none";',
   js='document.getElementById("rbPr").style.display = (medFlag || dvFlag) ? "none" : "";'),
 'garugaru-check': dict(
   anchor='<section id="line-cta-result"', before=True,
   items=[
     '点数より、どの領域に当てはまりが多かったかを見ます。「腹ペコ・寝不足スイッチ」が多いなら睡眠と食事の確保、「縄張りセンサー」「静かなる圧」が多いなら、誰に何を任せるかの線引きが先です。',
     '結果をパートナーに見せて、上のサバイバルガイドから二人でやることを1つだけ決めます。',
     '出産前なら、産後に頼れる人と場所（実家・産後ケアなど）を今のうちに書き出しておきます。',
   ],
   js_after='document.getElementById("rFlag").style.display = flag ? "" : "none";',
   js='document.getElementById("rbPr").style.display = flag ? "none" : "";'),
}


def block(slug, items):
    lis = ''.join(f'<li>{s}</li>' for s in items)
    onclick = ("try{gtag('event','uranai_pr_click',{tool:'%s',adv:'coconala',place:'result-bridge'});}catch(e){}" % slug)
    short = slug.replace('-check', '')
    return (
        f'<div class="rb-self" {MARK}>\n<h3>自分でできる整理（結果の読み方と次にやること）</h3>\n<ol>{lis}</ol>\n</div>\n'
        f'<aside class="rb-pr" id="rbPr" {MARK}>\n'
        f'<p class="pr-notice" style="font-size:10px;color:#a0a4a9;border:none;padding:0;margin:4px 0 0;line-height:1.4">PR</p>\n'
        f'<p class="rb-h">整理しても気持ちが片づかないときは</p>\n'
        f'<p>{PR_BODY}</p>\n'
        f'<a class="rb-btn" id="aff-coconala-{short}-bridge" href="{A8}" rel="nofollow sponsored noopener" target="_blank" onclick="{onclick}">ココナラ電話占いの公式サイトを見る</a>\n'
        f'<p class="rb-n">1分ごとに料金がかかります。料金と新規登録の特典の条件は公式サイトで確認してください。</p>\n'
        f'</aside>\n')


def once(h, s, f):
    i = h.find(s)
    if i < 0:
        raise SystemExit(f'見つからない: {f}: {s[:40]}')
    return i


def main(mode):
    bad = 0
    for slug, c in T.items():
        f = f'tools/{slug}/index.html'
        h = open(f, encoding='utf-8').read()
        if mode == '--check':
            n = h.count(MARK); ok = n == 2 and h.count('uranai_pr_click') == 1 and c['js'] in h
            print(('OK ' if ok else 'NG ') + slug, n); bad += (not ok); continue
        if MARK in h:
            print('済 ' + slug); continue
        # 1) CSS
        i = once(h, '</style>', f); h = h[:i] + CSS + h[i:]
        # 2) 本体（結果セクションの中の最初のアンカーの前）
        r = once(h, '<section id="result"', f)
        j = h.find(c['anchor'], r)
        if j < 0: raise SystemExit(f'アンカーなし: {f}')
        h = h[:j] + block(slug, c['items']) + h[j:]
        # 3) 表示の切り替え
        k = once(h, c['js_after'], f) + len(c['js_after'])
        h = h[:k] + '\n  ' + c['js'] + h[k:]
        if mode == '--dry':
            print('=== ' + slug, len(h)); continue
        open(f, 'w', encoding='utf-8', newline='').write(h); print('入れた ' + slug)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '--dry')
