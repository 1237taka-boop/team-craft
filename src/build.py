import json,re,sys
src=open('src/base.html').read()
L=src.split('\n'); CI=2591
assert L[CI].startswith('const CONTENT = ')
c=L[CI]; a=c.index('{'); z=c.rstrip().rindex('}')+1
j=json.loads(c[a:z]); L[CI]=c[:a]+json.dumps({'basketball':j['basketball']},ensure_ascii=False,separators=(',',':'))+c[z:]
# sports: basketball only
L=[l for l in L if not (re.match(r'\s*\{key:"(?!basketball)[a-z]+", name:',l))]
s='\n'.join(L)
s=s.replace('levels:["Youth","High school","College","Pro"]},\n];','levels:["Youth","High school","College","Pro"]}\n];')
def rep(o,n,cnt=1):
    global s
    k=s.count(o)
    if k<1 or (cnt and k!=cnt): print('!! count',k,'for',o[:70]); sys.exit(1)
    s=s.replace(o,n)
# ---- head / brand
head_end=s.index('<style>\n/* The look')
s='''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>TEAM craft</title>
<meta name="description" content="TEAM craft：バスケットボールの戦術を動く作戦ボードで見て、作って、共有するアプリ。">
<meta name="theme-color" content="#0A0F1C">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23FFB020'/%3E%3Ccircle cx='10' cy='22' r='3.4' fill='%231A1000'/%3E%3Cpath d='M12.5 19.5C16 14 18 12.5 22 11.5' fill='none' stroke='%231A1000' stroke-width='2.6' stroke-linecap='round'/%3E%3Cpath d='M18.6 7.6l6.4 3.2-4.6 5.4z' fill='%231A1000'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Sans+JP:wght@400;500;700&family=Barlow+Condensed:wght@600;700&display=swap">
<style>html,body{margin:0;padding:0}:root{box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style>
</head><body>
'''+s[head_end:]
rep('--shell:#0D0E0D; --card:#161816; --card-2:#1D201D; --field:#0F110F;','--shell:#0A0F1C; --card:#111829; --card-2:#182238; --field:#0C1322;')
rep('--acc:#4FD534; --acc-ink:#071803; --acc-soft:rgba(79,213,52,.14); --click:#7BE35F;','--acc:#FFB020; --acc-ink:#1A1000; --acc-soft:rgba(255,176,32,.14); --click:#FFC65C;')
rep('--ink:#ECEFEA; --muted:#98A096;','--ink:#EEF1F7; --muted:#97A1B5;')
rep('--bg:#0D0E0D; --panel:#161816; --line:rgba(255,255,255,.15); --focus:#4FD534; --head:#FF6B5E; --mark:#4FD534;','--bg:#0A0F1C; --panel:#111829; --line:rgba(255,255,255,.15); --focus:#FFB020; --head:#FF6B5E; --mark:#FFB020;')
for o,n in [('"Inter","Barlow",system-ui','"Inter","Noto Sans JP",system-ui')]:
    s=s.replace(o,n)
for o,n in [('#262A26','#202C47'),('#2B302B','#24314F'),('#1D201D;color:#ECEFEA','#182238;color:#EEF1F7'),('#3A3F39','#34405C'),('#62E048','#FFC247'),('#2E8A1C','#B87400'),('rgba(79,213,52,.5)','rgba(255,176,32,.5)'),('color:#0D0E0D','color:#0A0F1C'),('#6F776D','#6B7690'),('background:#0B0C0B','background:#070B15'),('var(--surround,#0B0C0B)','var(--surround,#070B15)'),('rgba(4,5,4,.72)','rgba(3,6,14,.74)'),('rgba(16,18,16,.88)','rgba(10,15,28,.88)')]:
    if o not in s: print('!! missing color',o); sys.exit(1)
    s=s.replace(o,n)
rep(""".brand::before{content:"";width:24px;height:24px;flex:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M16 3.5l10.8 6.25v12.5L16 28.5 5.2 22.25V9.75z' fill='%234FD534' stroke='%234FD534' stroke-width='2' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat}""",
""".brand::before{content:"";width:26px;height:26px;flex:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23FFB020'/%3E%3Ccircle cx='10' cy='22' r='3.4' fill='%231A1000'/%3E%3Cpath d='M12.5 19.5C16 14 18 12.5 22 11.5' fill='none' stroke='%231A1000' stroke-width='2.6' stroke-linecap='round'/%3E%3Cpath d='M18.6 7.6l6.4 3.2-4.6 5.4z' fill='%231A1000'/%3E%3C/svg%3E") center/contain no-repeat}""")
rep('.brand b{font:400 22px/1 "Anton",Impact,"Haettenschweiler","Arial Narrow Bold",sans-serif;letter-spacing:.02em;text-transform:uppercase;white-space:nowrap;display:block}',
    '.brand b{font:800 20px/1 "Inter",system-ui,sans-serif;letter-spacing:.05em;white-space:nowrap;display:block}\n.brand b span{font-weight:500;letter-spacing:0;color:var(--acc);margin-left:.3em}')
rep('<b id="brandWord">Sportifacts Playbook</b>','<b id="brandWord">TEAM<span>craft</span></b>')
s=s.replace('/* The look is the Sportifacts studio:','/* TEAM craft:').replace('shared by every Sportifacts sim','shared by the board')
s=s.replace('Sportifacts Playbook','TEAM craft')
assert 'Sportifacts' not in s
# ---- home
rep('<h1>すべてのプレーを、目で見てわかる形に</h1>','<h1>チームの戦術を、<br>動く作戦ボードに。</h1>')
rep('<p>プレーをステップごとに動かして確認し、AIアシスタントに自分のプレーを書かせて、共有できるプレーブックにまとめましょう。</p>','<p>プレーをステップごとに動かして確認。自分で描くか、AIに言葉で伝えて作成し、プレーブックにまとめてチームと共有できます。</p>')
rep('<h2 class="hub-lab">競技を選ぶ</h2>','<h2 class="hub-lab">プレーを選ぶ</h2>')
rep('aria-label="次のプレー（別の競技）"','aria-label="次のプレー"')
rep('''      <button type="button" class="ribbon-link" id="booksBtn">マイプレーブック</button>''','''      <button type="button" class="ribbon-link" id="booksBtn">マイプレーブック</button>
      <button type="button" class="ribbon-link" id="authBtn" aria-haspopup="dialog">ログイン</button>''')
a=s.index('function renderHome(){'); z=s.index('/* each sport names its own levels',a)
s=s[:a]+'''function renderHome(){
  heroStop(); dropThumbJobs();
  const g = $("#sportGrid"); g.innerHTML = ""; $("#sportChips").innerHTML = "";
  const sp = SPORTS[0], C = CONTENT[sp.key];
  (C.tabs || []).forEach(tab => {
    const list = (C.topics[tab.key] || []).filter(t => t.lesson && t.lesson.board); if (!list.length) return;
    const h = document.createElement("h3"); h.className = "hub-group"; h.textContent = tab.title; g.appendChild(h);
    list.forEach(tp => {
      const b = document.createElement("button"); b.type = "button"; b.className = "sport";
      const art = document.createElement("div"); art.className = "art empty";
      const t = document.createElement("b"); t.textContent = tp.title; const n = document.createElement("span"); n.textContent = tp.desc || "";
      b.append(art, t, n); b.addEventListener("click", () => pickSport(sp.key, tp)); g.appendChild(b);
      wantThumb(art, "home:" + tp.id, sp.key, atLevel(tp.lesson.board, levelOf(sp, tp)));
    });
  });
  if (!thumbJobs.length) heroStart();
}

'''+s[z:]
rep('.hub-lab{margin:0;font:500 13px/1.2 var(--f-label);color:var(--muted)}','''.hub-lab{margin:0;font:500 13px/1.2 var(--f-label);color:var(--muted)}
.hub-group{grid-column:1/-1;margin:14px 0 0;font:700 19px/1.2 var(--f-display);color:var(--ink)}
.hub-group:first-child{margin-top:2px}
.sport span{line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.io input[type=email],.io input[type=password]{font:inherit;font-size:16px;color:var(--ink);background:var(--shell);border:1px solid var(--hair-2);border-radius:var(--r);padding:9px 11px;min-width:0;width:100%}
.io input[type=email]:focus,.io input[type=password]:focus{outline:none;border-color:var(--acc);box-shadow:0 0 0 1px var(--acc)}
.tc-form{display:flex;flex-direction:column;gap:10px;max-width:420px}
.tc-form label{display:flex;flex-direction:column;gap:6px;font:500 13px/1 var(--f-label);color:var(--muted)}
.tc-ai textarea{font:400 15.5px/1.5 var(--f-body)!important}
.tc-link{font:500 13px/1.4 ui-monospace,Menlo,monospace!important;width:100%}
.tc-spin::before{content:"";display:inline-block;width:13px;height:13px;margin-right:8px;border:2px solid var(--acc);border-right-color:transparent;border-radius:50%;vertical-align:-2px;animation:tcspin .8s linear infinite}
@keyframes tcspin{to{transform:rotate(360deg)}}
#authBtn.in{color:var(--click)}''')
# ---- storage hook
rep('function lsSet(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }',
    'function lsSet(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); if (window.__tcTouch) window.__tcTouch(k); return true; } catch (e) { return false; } }')
rep('const MADE_KEY = "filmroom.made", BOOK_KEY = "filmroom.books"','const MADE_KEY = "teamcraft.made", BOOK_KEY = "teamcraft.books"')
s=s.replace('"filmroom.lib.hidden"','"teamcraft.lib.hidden"').replace('"filmroom.tip.claude"','"teamcraft.tip.ai"')
# file download on the plain web
rep('let saver = null;','let saver = {save: async ({filename, data}) => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([data], {type:"application/json"})); a.download = filename; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); }};')
a=s.index('(async () => { try { const d = window.claude'); z=s.index('\n',a); s=s[:a]+s[z+1:]
# ---- dialogs
rep('''    ioTake(lessonCode(it), fileName(it.title, "play") + ".json", "テキスト形式のプレー");''','''    ioTake(lessonCode(it), fileName(it.title, "play") + ".json", "テキスト形式のプレー");
    tcShareRow(() => lessonCode(it));''')
rep('''  ioTake(bookCode(sportKey, book.name, plays), fileName(book.name, "playbook") + "-playbook.json", "テキスト形式のプレーブック");''','''  ioTake(bookCode(sportKey, book.name, plays), fileName(book.name, "playbook") + "-playbook.json", "テキスト形式のプレーブック");
  tcShareRow(() => bookCode(sportKey, book.name, plays));''')
rep('"ラインナップ、全ステップとタイミング、ラベル、説明文まで、プレー全体が含まれます。どの端末でも、ページ上部の「プレーを開く」で戻せます。"','"ラインナップ、全ステップとタイミング、ラベル、説明文まで、プレー全体が含まれます。共有リンクを送るか、ファイルを渡して「プレーを開く」で開いてもらえます。"')
# ask (change with AI)
rep('const h = ioShell(fresh ? "Claudeでこのプレーを作る" : "Claudeでこのプレーを変更する", "");','''const h = ioShell(fresh ? "AIでこのプレーを作る" : "AIでこのプレーを変更する", "");
    tcAiBox(fresh ? "どんなプレーにしたいかを書いてください。" : "どこをどう変えたいかを書いてください。", fresh ? "例：5番がトップでスクリーン、1番が右へドライブして、コーナーの3番へキックアウト" : "例：最後のステップで、逆サイドの2番がバックドアカットする動きを加えて", sp.key, it);
    { const d = document.createElement("h3"); d.className = "io-part"; d.textContent = "ほかのAIアシスタントを使う場合"; ioBox.appendChild(d); }''')
rep('"Claudeとのチャットに貼り付け、冒頭に作りたいプレーを書きます。" : "Claudeとのチャットに貼り付け、冒頭に変更したい内容を書きます。"','"AIアシスタントとのチャットに貼り付け、冒頭に作りたいプレーを書きます。" : "AIアシスタントとのチャットに貼り付け、冒頭に変更したい内容を書きます。"')
rep('"Claudeが書いたプレーをコピーして、ここに取り込みます。"','"AIが書いたプレーをコピーして、ここに取り込みます。"')
rep('"Claude向けのプレーと形式"','"AI向けのプレーと形式"')
rep('"Claudeにプレーを作ってもらい、書き出された内容を開きましょう。"','"作りたいプレーを言葉で伝えると、AIがボードに描きます。"')
rep('"Claudeにこのプレーを変更してもらい、書き出された内容を開きましょう。"','"変えたい内容を言葉で伝えると、AIがこのプレーを描き直します。"')
rep('<span id="aiTipSay">AIアシスタントにこのプレーを変更してもらい、書き出された内容を開きましょう。</span>','<span id="aiTipSay">変えたい内容を言葉で伝えると、AIがこのプレーを描き直します。</span>')
rep('id="aiTipHow">やり方を見る</button>','id="aiTipHow">AIに頼む</button>')
# create
rep('''    const sport = document.createElement("label"); sport.className = "mk-row io-pick"; sport.append("競技", pick); ioBox.appendChild(sport);
    part("AIアシスタントに書いてもらう");''','''    part("AIに作ってもらう");
    tcAiBox("作りたいプレーを言葉で書いてください。", "例：ホーンズの形から、5番がスクリーンをかけてロール、4番は外へポップして3ポイントを狙うプレー", k, null);
    part("ほかのAIアシスタントを使う場合");''')
rep('`AIアシスタントに貼り付け、作りたい${low}のプレー（またはプレーブック全体）を説明します。`','"AIアシスタントに貼り付け、作りたいプレー（またはプレーブック全体）を説明します。"')
rep('mkBtn(`新しい${low}のプレー`, "mk-btn", () => createIn(k))','mkBtn("新しいプレーを描く", "mk-btn", () => createIn(k))')
rep('''"プレーまたはプレーブックを取り込みます。ファイルを選ぶか、テキストを貼り付けてください。ここで書き出したものや、「プレーを作る」の形式を渡したAIアシスタントが書いたものが使えます。"''','''"プレーまたはプレーブックを取り込みます。ファイルを選ぶか、テキストを貼り付けてください。TEAM craftで書き出したものや、AIアシスタントが書いたものが使えます。"''')
# ---- cloud module, inside the app's closure
cloud=open('src/cloud.js').read()
tail='})();\n</script>\n\n</body></html>'
assert s.rstrip().endswith(tail)
i=s.rstrip().rindex(tail)
s=s[:i]+cloud+'\n'+tail+'\n'
s=s.replace('(() => {\n"use strict";','(() => {\n"use strict";',1)
s=s.replace('<script>\n(() => {','<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>\n<script>\n(() => {',1)
cfg=json.load(open('src/config.json'))
s=s.replace('__SB_URL__',cfg['url']).replace('__SB_KEY__',cfg['key'])
open('index.html','w').write(s)
print('ok',len(s))
