"""源病系ツール（夫源病・妻源病）を押し上げるための内部リンク（2026-11-29 CEO マネタイズ施策3）。
産後・夫婦関係・離婚準備の記事5本に、まだリンクの無いほうの源病ツールへ1文ずつ足す。既存の文面には触らず、見出しの節の末尾に1段落足すだけ。
使い方: python scripts/genbyo_links_20261129.py [--dry|--apply|--check]
"""
import re, sys
MARK = 'data-gl="20261129"'
F = '<a href="/tools/fugenbyo-check/">夫源病チェックリスト</a>'
S = '<a href="/tools/saigenbyo-check/">妻源病チェックリスト</a>'
ITEMS = [
 ('articles/sango-crisis-guide', '夫側の不調も起こる', f'妻の言動や家の空気がつらくて帰宅が重い状態が続くなら、{S}（簡易版15問）で、どの領域に負担が偏っているかを確かめられます。'),
 ('articles/garugaru-ki-guide', '夫・パートナーの対処法7つ', f'ガルガル期が長引いて夫の側に頭痛や不眠が出てきたら、{S}で負担の出どころを整理しておくと、受診や話し合いのときに伝えやすくなります。'),
 ('articles/sango-rikon', '切り分けるべき3つ', f'夫といる時間に限って不調が出るなら、決める前に{F}で、体のサインと夫の言動のどちらに当てはまりが多いかを切り分けておくと判断の材料になります。'),
 ('articles/rikon-junbi-jyunban', '話し合いを始める前に', f'相手と一緒にいるときだけ体調が崩れるなら、{F}・{S}で、いまの負担がどこから来ているかを先に整理しておく手もあります。'),
 ('articles/sango-kaji-buntan', '分担が崩れる3つのタイミング', f'分担の話し合いのたびに夫といる時間がつらくなり、頭痛や不眠まで出ているなら、{F}で当てはまる領域を見ておくと、何から話すかを決めやすくなります。'),
]
TAIL = re.compile(r'(?:\s|</section>|<section[^>]*>|<hr[^>]*>|</div>)*$')
def point(h, head):
    hs = [m for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', h, re.S)]
    idx = [i for i, m in enumerate(hs) if head in re.sub('<.*?>', '', m.group(1))]
    if len(idx) != 1: raise SystemExit(f'見出し一致 {len(idx)}件: {head}')
    i = idx[0]
    if i + 1 >= len(hs): raise SystemExit(f'次のh2なし: {head}')
    seg = h[:hs[i+1].start()]
    return TAIL.search(seg).start()
def main(mode):
    bad = 0
    for p, head, s in ITEMS:
        f = p + '/index.html'
        h = open(f, encoding='utf-8').read()
        if mode == '--check':
            n = h.count(MARK); ok = n == 1
            print(('OK ' if ok else 'NG ') + p, n); bad += (not ok); continue
        if MARK in h: print('済 ' + p); continue
        pos = point(h, head)
        nl = '\r\n' if '\r\n' in h else '\n'
        ins = f'{nl}<p {MARK}>{s}</p>'
        if mode == '--dry':
            print('=== ' + p); print(h[pos-160:pos].replace('\r', '').replace('\n', '⏎') + ' ▼INS▼ ' + h[pos:pos+80].replace('\r', '').replace('\n', '⏎'))
        else:
            open(f, 'w', encoding='utf-8', newline='').write(h[:pos] + ins + h[pos:]); print('入れた ' + p)
    sys.exit(1 if bad else 0)
if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '--dry')
