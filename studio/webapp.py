"""App web của video-studio: một trang HTML xem trạng thái 3 kênh và bấm nút chạy quy trình.

python3 -m studio webapp [thư mục ra]  -> index.html (có sẵn bản chụp dữ liệu) + data.json

An toàn với repo công khai: trang KHÔNG chứa khoá hay link webhook nào. Mỗi nút mở trang "New issue" của GitHub đã
điền sẵn lệnh (vd "studio: run tgtn 00_qua-oi pack"). Leo bấm Submit trong GitHub đã đăng nhập; workflow command.yml
chỉ chạy lệnh khi người mở issue là chủ repo, rồi trả lời kết quả ngay trong issue.
Trên GitHub Pages trang đọc data.json mới nhất và các lần chạy gần đây; ở nơi không tải được (trang Claude) thì dùng bản chụp.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from . import core

STEP_VI = {"idea": "Ý tưởng", "script": "Kịch bản", "voiced": "Giọng", "drafted": "Nháp", "rendered": "Dựng",
           "packed": "Đóng gói", "approved": "Duyệt", "published": "Đăng"}


def snapshot() -> dict:
    chans = []
    order = {"tgtn": 0, "san-dinh": 1, "mechacraft": 2}
    for name in sorted(core.list_channels(), key=lambda n: order.get(n, 9)):
        ch = core.Channel(name)
        eps = []
        for ep in ch.episodes():
            d = ep.data
            log = [{"step": r.get("step"), "sec": r.get("sec"), "ok": r.get("ok"), "start": r.get("start")} for r in d.get("log") or []]
            rnd = d.get("render") or {}
            lines, who = [], {}
            lp = ep.dir / "lines.json"
            if lp.exists() and ep.status in ("idea", "script"):
                try:
                    raw = json.loads(lp.read_text(encoding="utf-8"))
                    lines = [{"k": l.get("k") or str(i), "who": l.get("who", ""), "text": l.get("text", "")} for i, l in enumerate(raw)][:120]
                except Exception:
                    lines = []
                kb = ep.dir / "kich-ban.yaml"
                if kb.exists():
                    try:
                        import yaml
                        who = (yaml.safe_load(kb.read_text(encoding="utf-8")) or {}).get("vai") or {}
                    except Exception:
                        who = {}
            chk = d.get("check") or {}
            eps.append({"id": ep.id, "title": d.get("title"), "status": ep.status, "note": d.get("note"),
                        "lines": lines, "who": who, "script_approved": d.get("script_approved"),
                        "check": {"ok": chk.get("ok"), "items": (chk.get("items") or [])[:20]} if chk else None,
                        "reference": bool(d.get("reference")), "issues": (d.get("pack") or {}).get("issues") or [],
                        "approved": d.get("approved"), "published": d.get("published") or {}, "log": log[-8:],
                        "render": {k: v for k, v in rnd.items() if k in ("duration", "lufs", "width", "height", "gs")}
                        if "duration" in rnd else {k: {"duration": v.get("duration"), "lufs": v.get("lufs")} for k, v in rnd.items() if isinstance(v, dict)}})
        cat = {}
        cp = ch.dir / "catalog.yaml"
        if cp.exists():
            import yaml
            cat = yaml.safe_load(cp.read_text(encoding="utf-8")) or {}
        dx = core.ROOT / "agents" / "de-xuat" / f"{name}.md"
        ab = [{"id": e.id, "title": e.data.get("title"), "ab": e.data.get("ab")} for e in ch.episodes() if e.data.get("ab")]
        chans.append({"id": name, "title": ch.cfg.get("title"), "catalog": cat.get("tap") or [], "schedule": cat.get("lich") or [],
                      "next": cat.get("ke_tiep") or [], "catalog_src": cat.get("nguon"), "ab": ab,
                      "proposals": dx.read_text(encoding="utf-8")[:6000] if dx.exists() else "", "aspect": ch.cfg.get("format", {}).get("aspect"),
                      "platforms": ch.cfg.get("platforms", []), "gaps": ch.cfg.get("gaps") or [], "episodes": eps})
    return {"updated": core.now(), "repo": os.environ.get("GITHUB_REPOSITORY", "HieuDoan188/video-studio"),
            "stages": [[k, v] for k, v in STEP_VI.items()], "channels": chans}


PAGE = r"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#1f2a33">
<title>Video Studio</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f4f1ea,#12161b);--card:light-dark(#fffdf8,#1b2128);--ink:light-dark(#1d232b,#e8ebef);--mut:light-dark(#5f6670,#a3acb6);--line:light-dark(#e4ddd0,#2b333d);--ac:light-dark(#c2410c,#ff8a4c);--ok:light-dark(#2f7d4f,#5fcf8c);--warn:light-dark(#a15c00,#f2b35b);--band:#1f2a33}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 "Be Vietnam Pro",system-ui,sans-serif;overflow-x:clip;padding-bottom:env(safe-area-inset-bottom)}
header{background:var(--band);color:#f6f2ea;padding:16px;display:flex;align-items:center;gap:12px}
header h1{font-size:26px;margin:0;font-weight:800;flex:1}
.sub{color:#c9d4dd;font-size:13px}
nav{display:flex;gap:8px;overflow-x:auto;padding:10px 12px;position:sticky;top:0;background:var(--bg);z-index:3;border-bottom:1px solid var(--line)}
nav button{flex:none;font:inherit;font-size:15px;font-weight:600;padding:10px 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);min-height:48px}
nav button[aria-pressed=true]{background:var(--ac);border-color:var(--ac);color:#fff}
.cnt{display:inline-block;min-width:22px;padding:0 6px;margin-left:6px;border-radius:11px;background:var(--ac);color:#fff;font-size:13px;text-align:center}
nav button[aria-pressed=true] .cnt{background:#fff;color:var(--ac)}
main{max-width:760px;margin:0 auto;padding:8px 12px 80px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;margin:12px 0}
.k{font-size:13px;font-weight:700;letter-spacing:.02em;color:var(--ac);text-transform:uppercase}
.t{font-weight:800;font-size:19px;line-height:1.3;margin:2px 0}
.n{color:var(--mut);font-size:15px}
.steps{display:grid;grid-template-columns:repeat(8,1fr);gap:4px;margin:12px 0 4px}
.steps i{height:8px;border-radius:4px;background:var(--line)}.steps i.on{background:var(--ok)}.steps i.now{background:var(--ac)}
.stl{font-size:14px;font-weight:600}
.row{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.btn,select,input,textarea{font:inherit;font-size:16px;min-height:48px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:var(--ink);padding:10px 14px}
textarea{width:100%;min-height:72px}
.btn{font-weight:700;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;cursor:pointer}
.btn.pri{background:var(--ac);border-color:var(--ac);color:#fff}
.btn.wide{flex:1 1 100%}
.btn:disabled{opacity:.5}
.btn:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible,nav button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
.ln{display:grid;grid-template-columns:1fr auto;gap:8px;align-items:start;padding:10px 0;border-top:1px solid var(--line)}
.ln b{display:block;font-size:13px;color:var(--mut)}
.ln .e{font-size:14px;padding:6px 10px;min-height:40px}
.ed{grid-column:1/-1}
.bad{color:var(--ac)}.warn{color:var(--warn)}.good{color:var(--ok)}
ul.c{margin:8px 0 0;padding-left:20px;font-size:15px}
video,img.th{width:100%;border-radius:12px;margin-top:10px;background:#000}
pre{white-space:pre-wrap;font:15px/1.5 "Be Vietnam Pro",system-ui,sans-serif;background:var(--bg);border-radius:12px;padding:12px;margin:8px 0;max-height:260px;overflow:auto}
details{margin-top:12px;border-top:1px solid var(--line);padding-top:10px}summary{cursor:pointer;font-weight:600;font-size:16px;min-height:40px;display:flex;align-items:center}
table{width:100%;border-collapse:collapse;font-size:14px}td{padding:6px 0;border-top:1px solid var(--line)}
#toast{position:fixed;left:12px;right:12px;bottom:calc(16px + env(safe-area-inset-bottom));max-width:560px;margin:0 auto;background:var(--band);color:#fff;border-radius:14px;padding:14px 16px;font-size:15px;display:none;z-index:9}
#toast a{color:#ffd8bf}
.gear{background:none;border:1px solid #4a5a67;color:#fff;border-radius:12px;min-height:44px;padding:0 12px;font:inherit;font-size:14px}
dialog{border:none;border-radius:16px;background:var(--card);color:var(--ink);max-width:520px;width:calc(100% - 24px);padding:18px}
dialog::backdrop{background:rgba(0,0,0,.5)}
.empty{text-align:center;padding:28px 12px}
</style></head><body>
<header><div style="flex:1"><h1>Video Studio</h1><div class="sub" id="upd">Đang tải…</div></div><button class="gear" id="setb" aria-haspopup="dialog">Cài đặt</button></header>
<nav id="tabs" aria-label="Màn hình"></nav>
<main id="main"></main>
<div id="toast" role="status" aria-live="polite"></div>
<dialog id="setd" aria-labelledby="sett">
<div class="t" id="sett">Bấm một lần là chạy</div>
<p class="n">Dán mã GitHub (fine-grained token) để các nút chạy ngay, không phải mở trang GitHub. Mã chỉ lưu trên máy này, không gửi đi đâu ngoài GitHub.</p>
<ol class="n" style="padding-left:20px"><li>Mở github.com, vào Settings, Developer settings, Fine-grained tokens, Generate new token.</li>
<li>Repository access: Only select repositories, chọn video-studio.</li><li>Permissions: Actions đặt Read and write. Không cần quyền nào khác.</li><li>Tạo, rồi dán mã vào ô dưới.</li></ol>
<input id="tok" type="password" autocomplete="off" placeholder="github_pat_…" aria-label="Mã GitHub" style="width:100%">
<p class="n" id="tokst"></p>
<div class="row"><button class="btn pri" id="toks">Lưu</button><button class="btn" id="tokx">Xóa mã</button><button class="btn" id="setc">Đóng</button></div>
<p class="n">Chưa có mã thì nút vẫn chạy được: app mở trang GitHub đã điền sẵn lệnh, cậu bấm Submit.</p>
</dialog>
<script id="snap" type="application/json">__SNAPSHOT__</script>
<script>
{
const $=i=>document.getElementById(i);
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
let D=JSON.parse($("snap").textContent), tab="inbox";
const LS={g:k=>{try{return localStorage.getItem(k)}catch(e){return null}},s:(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}}};
tab=LS.g("vs-tab")||"inbox";
const API="https://api.github.com/repos/";
const gh=()=>"https://github.com/"+D.repo;
const raw=(c,e,f)=>`https://raw.githubusercontent.com/${D.repo}/previews/${encodeURIComponent(c)}/${encodeURIComponent(e)}/${encodeURIComponent(f)}`;
const WHO0={T:"Chú Tễu",D:"Tiếng đế",E:"Em bé"};
const PLAT={youtube:"YouTube",youtube_short:"YouTube Short",facebook:"Facebook",tiktok:"TikTok"};
const STEP8=["Ý tưởng","Lời","Duyệt lời","Giọng","Dựng","Gói đăng","Duyệt tập","Đăng"];
const RUN=[["voice","tới Giọng"],["draft","tới Nháp"],["render","tới Dựng"],["pack","tới Gói đăng"]];
function stepOf(e){
  if(Object.keys(e.published||{}).length) return 7;
  return {approved:6,packed:5,rendered:4,drafted:4,voiced:3}[e.status] ?? (e.script_approved?2:(e.lines&&e.lines.length?1:0));
}
function waits(c,e){
  const w=[];
  if(e.lines&&e.lines.length&&!e.script_approved) w.push(["Lời chờ duyệt","Đọc lời từng câu, sửa nếu cần, rồi bấm Duyệt lời.",0]);
  if(e.status==="packed"&&!e.approved) w.push(["Video chờ xem và duyệt","Xem video, đọc gói đăng, rồi bấm Duyệt tập.",1]);
  if(e.issues&&e.issues.length) w.push(["Gói đăng cần sửa",e.issues[0],2]);
  if(e.check&&e.check.ok===false) w.push(["Tự soát có lỗi chặn","Xem mục Tự soát bên dưới.",2]);
  const last=(e.log||[]).slice(-1)[0]; if(last&&last.ok===false) w.push(["Bước "+(last.step||"")+" bị dừng","Mở lần chạy gần nhất để xem lỗi.",2]);
  return w;
}
function toast(h,ms){const t=$("toast");t.innerHTML=h;t.style.display="block";clearTimeout(t._t);t._t=setTimeout(()=>t.style.display="none",ms||6000)}
const PREVIEW="__MODE__"==="preview";
if(PREVIEW){document.getElementById("setb").style.display="none"}
async function act(wf,inputs,fallback){
  if(PREVIEW){toast("Đây là bản xem thử: nút chỉ chạy thật trong app trên GitHub Pages.");return}
  const tok=LS.g("vs-tok");
  if(!tok){location.href=fallback;return}
  try{
    const r=await fetch(API+D.repo+"/actions/workflows/"+wf+"/dispatches",{method:"POST",headers:{Authorization:"Bearer "+tok,Accept:"application/vnd.github+json"},body:JSON.stringify({ref:"main",inputs})});
    if(r.status===204) toast(`Đã gửi lệnh. Theo dõi ở <a href="${gh()}/actions" target="_blank" rel="noopener">Actions</a>.`);
    else if(r.status===401||r.status===403) toast("Mã GitHub hết hạn hoặc thiếu quyền Actions. Mở Cài đặt để dán mã mới.",9000);
    else toast("GitHub trả lỗi "+r.status+". Thử lại, hoặc xóa mã để dùng cách mở trang GitHub.",9000);
  }catch(x){toast("Không gửi được lệnh: mạng có vấn đề. Thử lại sau.",9000)}
}
const issue=(cmd,body)=>gh()+"/issues/new?title="+encodeURIComponent("studio: "+cmd)+"&body="+encodeURIComponent(body||"Lệnh từ app Video Studio. Bấm Submit new issue để chạy.");
function linesBox(c,e){
  if(!e.lines||!e.lines.length) return "";
  const who=k=>e.who[k]||WHO0[k]||k;
  const rows=e.lines.map(l=>`<div class="ln" id="ln-${esc(e.id)}-${esc(l.k)}"><div><b>${esc(who(l.who))}</b>${esc(l.text)}</div>
   <button class="btn e" data-a="edit" data-c="${esc(c.id)}" data-e="${esc(e.id)}" data-k="${esc(l.k)}">Sửa</button></div>`).join("");
  const ok=e.script_approved?`<p class="good">Đã duyệt lời: ${esc(e.script_approved.by)} · ${esc(String(e.script_approved.at).slice(0,16).replace("T"," "))}</p>`:
   `<div class="row"><button class="btn pri wide" data-a="appr-script" data-c="${esc(c.id)}" data-e="${esc(e.id)}">Duyệt lời và thu giọng</button></div>`;
  return `<details ${e.script_approved?"":"open"}><summary>Lời (${e.lines.length} câu)</summary>${rows}${ok}</details>`;
}
function card(c,e,inbox){
  const s=stepOf(e), w=waits(c,e);
  const steps=STEP8.map((n,i)=>`<i class="${i<s?"on":i===s?"now":""}" title="${esc(n)}"></i>`).join("");
  const chk=e.check?`<details><summary>Tự soát gói đăng: ${e.check.ok?'<span class="good">&nbsp;đạt</span>':'<span class="bad">&nbsp;có lỗi chặn</span>'}</summary><ul class="c">${(e.check.items||[]).map(x=>`<li>${esc(x)}</li>`).join("")||"<li>Không thấy vấn đề.</li>"}</ul></details>`:"";
  const iss=e.issues&&e.issues.length?`<ul class="c bad">${e.issues.map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`:"";
  const log=(e.log||[]).length?`<details><summary>Thời gian từng bước</summary><table>${e.log.map(l=>`<tr><td>${esc(l.step)}</td><td>${l.ok?"xong":"dừng"}</td><td>${l.sec!=null?Math.round(l.sec/6)/10+" phút":""}</td></tr>`).join("")}</table></details>`:"";
  const prev=s>=3?`<details data-prev="${esc(c.id)}|${esc(e.id)}"><summary>Xem video, thumbnail, gói đăng</summary><div class="pv n">Đang tải…</div></details>`:"";
  const sel=`<select id="to-${esc(c.id)}-${esc(e.id)}" aria-label="Chạy tới bước">${RUN.map(r=>`<option value="${r[0]}" ${r[0]==="pack"?"selected":""}>${r[1]}</option>`).join("")}</select>`;
  const psel=`<select id="pf-${esc(c.id)}-${esc(e.id)}" aria-label="Nền tảng">${c.platforms.map(p=>`<option value="${esc(p)}">${esc(PLAT[p]||p)}</option>`).join("")}</select>`;
  const appr=e.status==="packed"&&!e.approved?`<button class="btn pri" data-a="approve" data-c="${esc(c.id)}" data-e="${esc(e.id)}">Duyệt tập</button>`:"";
  const pub=e.approved?`${psel}<button class="btn" data-a="publish" data-c="${esc(c.id)}" data-e="${esc(e.id)}">Đăng</button>`:"";
  const head=inbox&&w.length?`<div class="k">${esc(c.title)} · ${esc(w[0][0])}</div>`:`<div class="k">${esc(STEP8[s])}</div>`;
  return `<article class="card">${head}<div class="t">${esc(e.title||e.id)}</div>
   ${inbox&&w.length?`<p class="n">${esc(w[0][1])}</p>`:(e.note?`<p class="n">${esc(e.note)}</p>`:"")}
   <div class="steps">${steps}</div><div class="stl">${s+1}/8 · ${esc(STEP8[s])}</div>${iss}
   ${linesBox(c,e)}${prev}${chk}
   <div class="row">${appr}${e.script_approved||s>=3?`${sel}<button class="btn" data-a="run" data-c="${esc(c.id)}" data-e="${esc(e.id)}">Chạy</button>`:""}${pub}</div>${log}</article>`;
}
function render(){
  const all=[];D.channels.forEach(c=>c.episodes.forEach(e=>{const w=waits(c,e);if(w.length)all.push([w[0][2],c,e])}));
  all.sort((a,b)=>a[0]-b[0]);
  $("tabs").innerHTML=`<button data-tab="inbox" aria-pressed="${tab==="inbox"}">Việc chờ cậu${all.length?`<span class="cnt">${all.length}</span>`:""}</button>`+
    D.channels.map(c=>`<button data-tab="${esc(c.id)}" aria-pressed="${tab===c.id}">${esc(c.title)}</button>`).join("");
  $("upd").textContent="Cập nhật "+String(D.updated).replace("T"," ").slice(0,16)+(LS.g("vs-tok")?" · bấm một lần":" · chưa có mã GitHub");
  let h="";
  if(tab==="inbox"){
    h=all.length?all.map(x=>card(x[1],x[2],true)).join(""):`<section class="card empty"><div class="t">Không có việc nào chờ cậu</div><p class="n">Khi có lời chờ duyệt hoặc video chờ xem, chúng hiện ở đây.</p></section>`;
  }else{
    const c=D.channels.find(x=>x.id===tab)||D.channels[0];
    const gaps=c.gaps.length?`<section class="card"><div class="k">Còn thiếu để kênh chạy đủ</div><ul class="c">${c.gaps.map(g=>`<li>${esc(g)}</li>`).join("")}</ul></section>`:"";
    const sch=c.schedule.length?`<section class="card"><div class="k">Lịch tự chạy ở dự án khác</div><table>${c.schedule.map(x=>`<tr><td>${esc(x.noi)}</td><td>${esc(x.viec)}</td><td>${esc(x.gio)}</td><td class="${x.trang_thai==="đang chạy"?"good":"n"}">${esc(x.trang_thai)}</td></tr>`).join("")}</table><p class="n">Repo không làm trùng các tập này.</p></section>`:"";
    const nx=c.next.length?`<section class="card"><div class="k">Tập kế tiếp theo kế hoạch</div><ul class="c">${c.next.map(x=>`<li>${esc(x)}</li>`).join("")}</ul></section>`:"";
    const ab=c.ab.length?`<section class="card"><div class="k">So A/B: repo và skill</div>${c.ab.map(a=>`<div class="t">${esc(a.title)}</div><table>${Object.entries(a.ab).map(([k,v])=>`<tr><td>${esc(k)}</td><td>${esc(typeof v==="object"?JSON.stringify(v):v)}</td></tr>`).join("")}</table>`).join("")}</section>`:"";
    const dx=c.proposals?`<details class="card"><summary>Đề xuất chủ đề của agent trend</summary><pre>${esc(c.proposals)}</pre><p class="n">Muốn làm đề xuất nào thì tạo tập mới ở cuối trang.</p></details>`:"";
    const cat=c.catalog.length?`<details class="card"><summary>Danh mục tập đã làm (${c.catalog.length})</summary><table>${c.catalog.map(x=>`<tr><td>${esc(x.so)}</td><td>${esc(x.ten)}</td><td class="n">${esc(x.noi)}</td><td class="n">${esc(x.trang_thai)}</td></tr>`).join("")}</table><p class="n">${esc(c.catalog_src||"")}</p></details>`:"";
    h=gaps+ab+c.episodes.filter(e=>!e.reference).map(e=>card(c,e,false)).join("")+nx+sch+cat+dx+
      `<details class="card"><summary>Tập mẫu và tập tham chiếu</summary>${c.episodes.filter(e=>e.reference).map(e=>card(c,e,false)).join("")||'<p class="n">Không có.</p>'}</details>`+
      `<section class="card"><div class="k">Tạo tập mới</div><form class="row" data-new="${esc(c.id)}"><input name="slug" placeholder="tên ngắn, vd su-tich-ho-guom" required pattern="[a-z0-9-]+" aria-label="Tên ngắn" style="flex:1 1 200px"><input name="title" placeholder="Tên tập" required aria-label="Tên tập" style="flex:1 1 200px"><button class="btn pri" type="submit">Tạo tập</button></form></section>`;
  }
  $("main").innerHTML=h;
}
async function loadPrev(d){
  const [c,e]=d.dataset.prev.split("|"), box=d.querySelector(".pv"); if(d._done)return; d._done=1;
  try{
    const r=await fetch(`${API}${D.repo}/contents/${encodeURIComponent(c)}/${encodeURIComponent(e)}?ref=previews`);
    if(!r.ok){box.textContent="Chưa có bản xem trước cho tập này.";return}
    const fs=(await r.json()).map(f=>f.name);
    const vid=fs.filter(f=>f.endsWith(".mp4")), img=fs.filter(f=>/thumb|bia|cover/.test(f)&&/\.(jpg|png)$/.test(f)), grid=fs.filter(f=>/luoi/.test(f));
    let h="";
    vid.forEach(v=>h+=`<p class="n">${esc(v)}</p><video controls preload="metadata" playsinline src="${raw(c,e,v)}"></video>`);
    (img.length?img:grid).forEach(i=>h+=`<img class="th" loading="lazy" alt="${esc(i)}" src="${raw(c,e,i)}">`);
    const nd=fs.find(f=>/noi-dung-dang\.md$/.test(f));
    if(fs.includes("post.json")){
      const p=await (await fetch(raw(c,e,"post.json"))).json(); const y=(p.targets&&p.targets.youtube)||p.youtube||p;
      const parts=[["Tiêu đề",(y.titles&&y.titles[0])||y.title],["Mô tả",y.description||y.desc],["Thẻ",Array.isArray(y.tags)?y.tags.join(", "):y.tags]].filter(x=>x[1]);
      h+=parts.map(([n,t],i)=>`<div class="row" style="align-items:center"><b style="flex:1">${esc(n)}</b><button class="btn e" data-a="copy" data-i="${i}">Chép</button></div><pre>${esc(t)}</pre>`).join("");
    }
    if(nd) h+=`<a class="btn" href="${raw(c,e,nd)}" target="_blank" rel="noopener">Mở file nội dung đăng</a>`;
    vid.forEach(v=>h+=` <a class="btn" href="${raw(c,e,v)}" download>Tải video</a>`);
    box.innerHTML=h||"Bản xem trước chưa có file nào.";
  }catch(x){box.textContent="Không tải được bản xem trước."}
}
document.addEventListener("toggle",ev=>{const d=ev.target;if(d.open&&d.dataset&&d.dataset.prev)loadPrev(d)},true);
document.addEventListener("click",ev=>{
  const t=ev.target.closest("[data-tab]"); if(t){tab=t.dataset.tab;LS.s("vs-tab",tab);render();scrollTo(0,0);return}
  const b=ev.target.closest("[data-a]"); if(!b)return;
  const c=b.dataset.c,e=b.dataset.e,a=b.dataset.a;
  if(a==="copy"){const pre=b.parentElement.nextElementSibling;navigator.clipboard&&navigator.clipboard.writeText(pre.textContent).then(()=>toast("Đã chép."));return}
  if(a==="edit"){const row=$(`ln-${e}-${b.dataset.k}`);if(row.querySelector(".ed"))return;const cur=row.querySelector("div").lastChild.textContent;
    row.insertAdjacentHTML("beforeend",`<div class="ed"><textarea aria-label="Câu mới" maxlength="400">${esc(cur)}</textarea><div class="row"><button class="btn pri" data-a="save" data-c="${esc(c)}" data-e="${esc(e)}" data-k="${esc(b.dataset.k)}">Lưu câu này</button><button class="btn" data-a="cancel">Thôi</button></div></div>`);return}
  if(a==="cancel"){b.closest(".ed").remove();return}
  if(a==="save"){const tx=b.closest(".ed").querySelector("textarea").value.trim();if(!tx)return;
    act("app.yml",{cmd:"fix-line",channel:c,episode:e,key:b.dataset.k,text:tx},issue(`fix-line ${c} ${e} ${b.dataset.k}`,tx));b.closest(".ed").remove();return}
  if(a==="appr-script"){if(!confirm("Duyệt lời tập này và bắt đầu thu giọng?"))return;act("app.yml",{cmd:"approve-script",channel:c,episode:e},issue(`approve-script ${c} ${e}`));return}
  if(a==="run"){const to=$(`to-${c}-${e}`).value;act("studio-run.yml",{channel:c,episode:e,to},issue(`run ${c} ${e} ${to}`));return}
  if(a==="approve"){if(!confirm("Cậu đã xem video và gói đăng, và duyệt tập này?"))return;act("approve.yml",{channel:c,episode:e,note:"bấm Duyệt tập trong app",by:""},issue(`approve ${c} ${e}`,"Tôi đã xem và duyệt tập này. (Lệnh từ app Video Studio)"));return}
  if(a==="publish"){const pf=$(`pf-${c}-${e}`).value;if(!confirm("Gửi lệnh đăng lên "+(PLAT[pf]||pf)+"? Bài tải lên ở chế độ riêng tư."))return;act("publish.yml",{channel:c,episode:e,platform:pf},issue(`publish ${c} ${e} ${pf}`));return}
});
document.addEventListener("submit",ev=>{const f=ev.target.closest("form[data-new]");if(!f)return;ev.preventDefault();
  const s=f.slug.value.trim(),ti=f.title.value.trim();if(!s||!ti)return;act("app.yml",{cmd:"new",channel:f.dataset.new,episode:s,text:ti},issue(`new ${f.dataset.new} ${s}`,ti))});
$("setb").onclick=()=>{$("tokst").textContent=LS.g("vs-tok")?"Đã có mã trên máy này.":"Chưa có mã.";$("setd").showModal()};
$("setc").onclick=()=>$("setd").close();
$("toks").onclick=()=>{const v=$("tok").value.trim();if(!v)return;LS.s("vs-tok",v);$("tok").value="";$("setd").close();render();toast("Đã lưu mã trên máy này.")};
$("tokx").onclick=()=>{LS.s("vs-tok",null);$("setd").close();render();toast("Đã xóa mã.")};
render();
fetch("data.json",{cache:"no-store"}).then(r=>r.ok?r.json():null).then(j=>{if(j){D=j;render()}}).catch(()=>{});
}
</script>
</body></html>
"""


def build(out_dir: Path) -> Path:
    data = snapshot()
    out_dir.mkdir(parents=True, exist_ok=True)
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = PAGE.replace("__MODE__", os.environ.get("STUDIO_APP_MODE", "live"))
    (out_dir / "index.html").write_text(page.replace("__SNAPSHOT__", js), encoding="utf-8")
    (out_dir / "data.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return out_dir / "index.html"
