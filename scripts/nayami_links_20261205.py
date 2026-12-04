"""悩み系ツールへの内部リンク（2026-12-05・11/29 決定『症状・状態の名前×チェック／診断』に集中）。
1) 新ツール tools/ene-otto-check（エネ夫チェック）を sitemap 2本・トップのツール一覧・源病ツールの関連欄に登録する。
2) 源病系（saigenbyo/fugenbyo）・ガルガル（garugaru-check）へ、まだリンクしていない関連記事から1文ずつ足す
   （11/29 の genbyo_links_20261129.py の5本とは重ねない）。エネ夫チェックへの導線も同じ段落に入れる。
既存の文面には触らず、見出しの節の末尾に1段落足すだけ。
使い方: python scripts/nayami_links_20261205.py [--dry|--apply|--check]
"""
import re, sys
MARK = 'data-gl="20261205"'
F = '<a href="/tools/fugenbyo-check/">夫源病チェックリスト</a>'
S = '<a href="/tools/saigenbyo-check/">妻源病チェックリスト</a>'
G = '<a href="/tools/garugaru-check/">潜在ガルガル度チェック</a>'
E = '<a href="/tools/ene-otto-check/">エネ夫チェック</a>'
ITEMS = [
 ('articles/garugaru-ki-itsumade', '長引く家庭の共通点', f'長引くあいだに夫の側にも帰宅前の気の重さや不眠が出てきたら、{S}（簡易版15問）で、どの領域に負担が偏っているかを確かめておくと、話し合いの順番を決めやすくなります。'),
 ('articles/gijikka-ikitakunai', '夫が伝える場合の言い方', f'夫が義実家の側に立ちがちで頼みにくいときは、{E}（20問）で困っている場面を整理してから頼むと、伝える内容を1つに絞れます。義実家の予定のたびに頭痛や不眠が出ているなら、{F}で体のサインも確かめておいてください。'),
 ('articles/ikukyu-fuufu-doji', '見落とされやすい落とし穴', f'同時に家にいる時間が増えて、相手といるときだけ頭痛や不眠が出るようになったら、{F}・{S}で、負担がどの領域から来ているかを一度整理しておくと、役割の決め直しに使えます。'),
 ('articles/rikon-okane-genjitsu', '離婚に備えて結婚前後にできること', f'お金の整理と並行して、相手と一緒にいるときだけ体調が崩れるなら、{F}・{S}で、いまの負担がどこから来ているかを先に確かめておく手もある。'),
 ('articles/garugaru-doukyo', '境界を作る', f'夫が義母の側に立ってしまい調整役になっていないと感じたら、{E}で、夫の言動と義実家との距離のどちらに当てはまりが多いかを見ておくと、夫に頼むことを決めやすくなります。同居の負担で体の不調まで出ているなら、{F}も参考になります。'),
 ('articles/sangokea-moshikomi', '申し込みは妊娠中から', f'申し込みと同じ妊娠中の時期に、産後にどれくらい気持ちが張りつめそうかを{G}で見ておくと、宿泊型・日帰り型のどちらを先に押さえるかを決める材料になります。'),
 ('articles/shussan-hiyou-data', '施設の種類別', f'費用の準備と並行して、産後の気持ちの揺れがどれくらい出そうかを{G}で産前に測っておくと、里帰りや産後ケアの段取りを夫婦で話し合うきっかけになります。'),
 ('articles/garugaru-gibo-jitsubo', '夫がやるべき調整の手順', f'夫が調整より義母の側に立ちがちなら、{E}で、夫の言動・義実家との距離・ふたりの話し合いのどこに当てはまりが多いかを見ておくと、夫に頼む順番を決めやすくなります。'),
]
TAIL = re.compile(r'(?:\s|</section>|<section[^>]*>|<hr[^>]*>|</div>)*$')
def point(h, head):
    hs = [m for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', h, re.S)]
    idx = [i for i, m in enumerate(hs) if head in re.sub('<.*?>', '', m.group(1))]
    if len(idx) != 1: raise SystemExit(f'見出し一致 {len(idx)}件: {head}')
    i = idx[0]
    if i + 1 >= len(hs): raise SystemExit(f'次のh2なし: {head}')
    return TAIL.search(h[:hs[i+1].start()]).start()

TOOL = 'https://www.noe-match.com/tools/ene-otto-check/'
SM_ANCHOR = '    <loc>https://www.noe-match.com/tools/saigenbyo-check/</loc>\n    <lastmod>2026-11-05</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n  </url>\n'
SM_NEW = '<url>\n    <loc>' + TOOL + '</loc>\n    <lastmod>2026-12-05</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n  </url>\n'
IDX_ANCHOR = '        <p>帰宅が憂うつな夫のための診断。45問で危険度を天気4段階判定。夫源病診断と夫婦で答え合わせも</p>\n      </a>\n'
IDX_NEW = '      <a href="/tools/ene-otto-check/" class="tool-card">\n        <div class="tool-name">エネ夫チェック</div>\n        <p>義母と意見が分かれると、夫はどちらの側に立つか。20問で義実家寄りの度合いを4段階で整理。夫に渡せる文面つき</p>\n      </a>\n'
REL_LI = '<li><a href="/tools/ene-otto-check/">エネ夫チェック｜夫が義実家側につく度合いを20問で整理（無料）</a></li>\n'
REG = [
 ('sitemap.xml', SM_ANCHOR, SM_NEW),
 ('sitemap-all.xml', SM_ANCHOR, SM_NEW),
 ('index.html', IDX_ANCHOR, IDX_NEW),
 ('tools/fugenbyo-check/index.html', '<li><a href="/tools/garugaru-check/">潜在ガルガル度チェック診断｜産後の攻撃性を産前に測る（無料）</a></li>\n', REL_LI),
 ('tools/saigenbyo-check/index.html', '<li><a href="/tools/garugaru-check/">潜在ガルガル度チェック診断｜産後の攻撃性を産前に測る（無料）</a></li>\n', REL_LI),
]
def main(mode):
    bad = 0
    for f, anchor, new in REG:
        h = open(f, encoding='utf-8').read()
        has = '/tools/ene-otto-check/' in h
        if mode == '--check':
            print(('OK ' if has else 'NG ') + f); bad += (not has); continue
        if has: print('済 ' + f); continue
        if h.count(anchor) != 1: raise SystemExit(f'アンカー一致 {h.count(anchor)}件: {f}')
        if mode == '--dry': print('登録予定 ' + f); continue
        open(f, 'w', encoding='utf-8', newline='').write(h.replace(anchor, anchor + new)); print('登録 ' + f)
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
