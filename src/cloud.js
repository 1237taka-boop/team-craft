
/* ================= TEAM craft: sign-in, cloud save, share links, AI ================= */
const SB_URL = "__SB_URL__", SB_KEY = "__SB_KEY__";
const UID_KEY = "teamcraft.uid", DIRTY_KEY = "teamcraft.dirty";
const Cloud = {sb:null, user:null, timer:0, mute:false, state:"", last:0};
const rawGet = k => { try { return localStorage.getItem(k) || ""; } catch (e) { return ""; } };
const rawSet = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} };
const authBtn = $("#authBtn");
function authPaint(){
  authBtn.textContent = Cloud.user ? "アカウント" : "ログイン";
  authBtn.classList.toggle("in", !!Cloud.user);
  authBtn.title = Cloud.user ? (Cloud.user.email || "") + (Cloud.state ? "（" + Cloud.state + "）" : "") : "ログインするとプレーをクラウドに保存できます";
  const st = document.getElementById("tcSyncSay"); if (st) st.textContent = Cloud.state || "";
}
/* every change to the plays or the playbooks is noted, and sent up a moment later */
window.__tcTouch = k => {
  if (Cloud.mute || (k !== MADE_KEY && k !== BOOK_KEY)) return;
  rawSet(DIRTY_KEY, "1");
  if (!Cloud.user) return;
  clearTimeout(Cloud.timer); Cloud.timer = setTimeout(cloudPush, 1500);
};
async function cloudPush(){
  const u = Cloud.user; if (!u || !Cloud.sb) return false;
  clearTimeout(Cloud.timer);
  Cloud.state = "保存中…"; authPaint();
  const data = {made: lsGet(MADE_KEY, []), books: lsGet(BOOK_KEY, [])};
  const {error} = await Cloud.sb.from("tc_store").upsert({user_id: u.id, data, updated_at: new Date().toISOString()});
  if (error) { Cloud.state = "クラウドに保存できませんでした"; authPaint(); return false; }
  rawSet(DIRTY_KEY, ""); rawSet(UID_KEY, u.id); Cloud.last = Date.now();
  Cloud.state = "クラウドに保存済み"; authPaint(); return true;
}
async function cloudPull(){
  const u = Cloud.user; if (!u || !Cloud.sb) return;
  Cloud.state = "同期中…"; authPaint();
  const {data, error} = await Cloud.sb.from("tc_store").select("data").eq("user_id", u.id).maybeSingle();
  if (error) { Cloud.state = "クラウドを読み込めませんでした"; authPaint(); return; }
  if (Cloud.user !== u) return;
  const owner = rawGet(UID_KEY), dirty = !!rawGet(DIRTY_KEY);
  const local = {made: lsGet(MADE_KEY, []), books: lsGet(BOOK_KEY, [])};
  if (!Array.isArray(local.made)) local.made = []; if (!Array.isArray(local.books)) local.books = [];
  if (!data) {
    /* a new account: what is in this browser becomes its first save (unless it is another account's) */
    if (owner && owner !== u.id) { Cloud.mute = true; lsSet(MADE_KEY, []); lsSet(BOOK_KEY, []); Cloud.mute = false; }
    await cloudPush(); cloudRefresh(); return;
  }
  const c = data.data || {}; let made = Array.isArray(c.made) ? c.made : [], books = Array.isArray(c.books) ? c.books : [], merged = false;
  /* this browser has plays the cloud has not seen (made before signing in, or while offline): keep both, the newer of a pair */
  if ((!owner || owner === u.id) && (dirty || !owner)) {
    const by = new Map(made.map(m => [m.id, m]));
    local.made.forEach(m => { if (!m || typeof m.id !== "string") return; const o = by.get(m.id); if (!o) { made.push(m); by.set(m.id, m); merged = true; } else if (num(m.at, 0) > num(o.at, 0)) { made[made.indexOf(o)] = m; by.set(m.id, m); merged = true; } });
    const has = new Set(books.map(b => b.sport + ":" + b.id));
    local.books.forEach(b => { if (b && !has.has(b.sport + ":" + b.id)) { books.push(b); merged = true; } });
  }
  Cloud.mute = true; lsSet(MADE_KEY, made); lsSet(BOOK_KEY, books); Cloud.mute = false;
  rawSet(UID_KEY, u.id); Cloud.last = Date.now();
  if (merged || dirty) await cloudPush(); else { rawSet(DIRTY_KEY, ""); Cloud.state = "クラウドに保存済み"; authPaint(); }
  cloudRefresh();
}
function cloudRefresh(){
  try { if (state.screen === "books") renderBooks(); else if (state.screen === "board" && !Maker.drag) renderLib(); } catch (e) {}
}
function cloudInit(){
  if (!window.supabase || SB_URL.indexOf("http") !== 0) { authBtn.hidden = true; return; }
  Cloud.sb = window.supabase.createClient(SB_URL, SB_KEY);
  Cloud.sb.auth.onAuthStateChange((ev, session) => {
    const u = (session && session.user) || null, was = Cloud.user && Cloud.user.id;
    Cloud.user = u; if (!u) Cloud.state = ""; authPaint();
    if (u && u.id !== was) setTimeout(cloudPull, 0);
  });
  document.addEventListener("visibilitychange", () => { if (!document.hidden && Cloud.user && !rawGet(DIRTY_KEY) && Date.now() - Cloud.last > 60000) cloudPull(); });
  addEventListener("pagehide", () => { if (Cloud.user && rawGet(DIRTY_KEY)) cloudPush(); });
}
const AUTH_ERR = [[/Invalid login credentials/i, "メールアドレスまたはパスワードが違います。"], [/Email not confirmed/i, "メールアドレスの確認がまだです。届いた確認メールのリンクを開いてから、もう一度ログインしてください。"], [/already registered/i, "このメールアドレスはすでに登録されています。ログインしてください。"], [/at least 6/i, "パスワードは6文字以上にしてください。"], [/rate limit|too many/i, "短時間に操作が集中しました。少し待ってからもう一度お試しください。"], [/valid email|invalid format/i, "メールアドレスの形式を確認してください。"]];
const authErr = e => { const m = String((e && e.message) || e || ""); const hit = AUTH_ERR.find(([re]) => re.test(m)); return hit ? hit[1] : "うまくいきませんでした：" + m; };
function openAuth(why){
  ioBox.dataset.mode = "auth";
  if (Cloud.user) {
    const h = ioShell("アカウント", "");
    const p = elOf("p", "note", ""); p.append("ログイン中：", elOf("b", "", Cloud.user.email || ""));
    const st = elOf("p", "note", Cloud.state || ""); st.id = "tcSyncSay";
    const row = elOf("div", "mk-row");
    row.append(mkBtn("今すぐ同期", "mk-btn", async () => { await cloudPush(); await cloudPull(); }),
      mkBtn("ログアウト", "mk-btn", async () => { if (rawGet(DIRTY_KEY)) await cloudPush(); await Cloud.sb.auth.signOut(); closeIo(); mkNote("ログアウトしました。"); }));
    ioBox.append(p, st, elOf("p", "note", "作ったプレーとプレーブックは自動でクラウドに保存され、別の端末でも同じアカウントでログインすると表示されます。"), row);
    h.focus({preventScroll:true}); return;
  }
  const h = ioShell("ログイン", why || "ログインすると、プレーをクラウドに保存して別の端末でも使えます。共有リンクの作成と、AIによるプレー作成にもログインが必要です。");
  const form = document.createElement("form"); form.className = "tc-form"; form.noValidate = true;
  const mail = document.createElement("input"); mail.type = "email"; mail.autocomplete = "email"; mail.required = true;
  const pass = document.createElement("input"); pass.type = "password"; pass.autocomplete = "current-password"; pass.minLength = 6; pass.required = true;
  const l1 = document.createElement("label"); l1.append("メールアドレス", mail); const l2 = document.createElement("label"); l2.append("パスワード（6文字以上）", pass);
  const row = elOf("div", "mk-row");
  const go = document.createElement("button"); go.type = "submit"; go.className = "mk-go"; go.textContent = "ログイン";
  const busy = on => { go.disabled = up.disabled = on; };
  const vals = () => { const e = mail.value.trim(), p = pass.value; if (!e || !p) { ioNote("メールアドレスとパスワードを入力してください。", true); return null; } return {email:e, password:p}; };
  const up = mkBtn("新規登録", "mk-btn", async () => {
    const v = vals(); if (!v) return; busy(true);
    const {data, error} = await Cloud.sb.auth.signUp({...v, options:{emailRedirectTo: location.origin + "/"}}); busy(false);
    if (error) { ioNote(authErr(error), true); return; }
    if (data && data.session) { closeIo(); mkNote("登録してログインしました。"); }
    else ioNote("確認メールを送りました。メール内のリンクを開いてから、ここでログインしてください。");
  });
  form.addEventListener("submit", async e => {
    e.preventDefault(); const v = vals(); if (!v) return; busy(true);
    const {error} = await Cloud.sb.auth.signInWithPassword(v); busy(false);
    if (error) { ioNote(authErr(error), true); return; }
    closeIo(); mkNote("ログインしました。");
  });
  row.append(go, up); form.append(l1, l2, row); ioBox.appendChild(form);
  mail.focus({preventScroll:true});
}
authBtn.addEventListener("click", () => openAuth());

/* ----- a link that opens a play or a playbook for anyone ----- */
function tcShareRow(getText){
  if (!Cloud.sb) return;
  const wrap = elOf("div", "io-aside"); const line = elOf("div", "io-step");
  const say = elOf("span", "", "リンクを知っている人なら誰でも、このプレーを開いて自分のプレーブックに加えられます。");
  const out = document.createElement("input"); out.type = "text"; out.readOnly = true; out.className = "tc-link"; out.hidden = true; out.setAttribute("aria-label", "共有リンク"); out.addEventListener("focus", () => out.select());
  const btn = mkBtn("共有リンクを作成", "mk-go", async () => {
    if (!Cloud.user) { openAuth("共有リンクを作るにはログインが必要です。"); return; }
    let payload; try { payload = JSON.parse(getText()); } catch (e) { ioNote("このプレーは共有できませんでした。", true); return; }
    btn.disabled = true; btn.classList.add("tc-spin");
    const {data, error} = await Cloud.sb.from("tc_shares").insert({payload}).select("id").single();
    btn.disabled = false; btn.classList.remove("tc-spin");
    if (error || !data) { ioNote("共有リンクを作れませんでした。", true); return; }
    const url = location.origin + "/?share=" + data.id; out.value = url; out.hidden = false;
    let ok = false; try { await navigator.clipboard.writeText(url); ok = true; } catch (e) {}
    ioNote(ok ? "共有リンクをコピーしました。" : "共有リンクを作成しました。下のリンクをコピーしてください。"); out.focus();
  });
  line.append(say, btn); wrap.append(line, out); ioBox.appendChild(wrap);
}
async function tcOpenShared(){
  let id = ""; try { id = new URLSearchParams(location.search).get("share") || ""; } catch (e) {}
  if (!/^[0-9a-f-]{36}$/i.test(id) || !Cloud.sb) return;
  try { history.replaceState(null, "", location.pathname); } catch (e) {}
  const {data, error} = await Cloud.sb.rpc("tc_get_share", {share_id: id});
  openIo("open");
  const box = document.getElementById("openText");
  if (error || !data) { ioNote("共有リンクのプレーが見つかりませんでした。", true); return; }
  if (box) { box.value = JSON.stringify(data); box.dispatchEvent(new Event("input")); }
  const t = document.getElementById("ioTitle"); if (t) t.textContent = "共有されたプレーを開く";
}

/* ----- AI writes the play: the words go to the app's own server, the play comes back and is put on the board ----- */
function tcAiBox(lead, hint, k, base){
  const wrap = elOf("div", "words-form tc-ai");
  const lab = document.createElement("label"); lab.className = "mk-field";
  const box = document.createElement("textarea"); box.rows = 4; box.maxLength = 2000; box.placeholder = hint;
  lab.append(elOf("span", "", lead), box);
  const row = elOf("div", "io-step"); const say = elOf("span", "io-msg", ""); say.setAttribute("role", "status");
  const go = mkBtn(base && !mkEmpty(base) ? "AIで変更" : "AIで作成", "mk-go", async () => {
    const prompt = box.value.trim(); if (!prompt) { say.className = "io-msg bad"; say.textContent = "内容を書いてください。"; box.focus(); return; }
    if (!Cloud.user) { openAuth("AIでプレーを作るにはログインが必要です。"); return; }
    go.disabled = true; say.className = "io-msg tc-spin"; say.textContent = "AIがプレーを描いています（30秒〜1分ほど）…";
    const fail = t => { go.disabled = false; say.className = "io-msg bad"; say.textContent = t; };
    try {
      const ses = (await Cloud.sb.auth.getSession()).data.session; if (!ses) { fail("ログインし直してください。"); return; }
      const res = await fetch("/api/generate", {method:"POST", headers:{"content-type":"application/json", authorization:"Bearer " + ses.access_token},
        body: JSON.stringify({prompt, play: base && !mkEmpty(base) ? lessonCode(base) : "", lineup: base && mkEmpty(base) ? lessonCode(base) : ""})});
      let j = null; try { j = await res.json(); } catch (e) {}
      if (!res.ok || !j || !j.text) { fail((j && j.error) || "AIから応答がありませんでした。少し待ってもう一度お試しください。"); return; }
      const r = checkFile(j.text);
      if (!r.ok || !r.plays || !r.plays.length) { fail("AIの書いたプレーを読み込めませんでした。言い方を変えてもう一度お試しください。"); return; }
      const m = r.plays[0];
      if (base) { m.id = base.id; m.book = base.book || ""; } else m.book = curBook(m.sport);
      m.via = "open";
      closeIo(); closePlay(); openMaker(m, true); Maker.dirty = true; mkSaveNow();
      renderCrumbs(); setLib("mine"); autoPlay(); mkNote(base && !mkEmpty(base) ? "AIがプレーを変更しました。" : "AIがプレーを作成しました。");
    } catch (e) { fail("通信できませんでした。接続を確認してもう一度お試しください。"); }
  });
  row.append(go, say); wrap.append(lab, row); ioBox.appendChild(wrap);
  return box;
}
cloudInit(); authPaint(); tcOpenShared();
