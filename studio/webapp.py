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
            eps.append({"id": ep.id, "title": d.get("title"), "status": ep.status, "note": d.get("note"),
                        "reference": bool(d.get("reference")), "issues": (d.get("pack") or {}).get("issues") or [],
                        "approved": d.get("approved"), "published": d.get("published") or {}, "log": log[-8:],
                        "render": {k: v for k, v in rnd.items() if k in ("duration", "lufs", "width", "height", "gs")}
                        if "duration" in rnd else {k: {"duration": v.get("duration"), "lufs": v.get("lufs")} for k, v in rnd.items() if isinstance(v, dict)}})
        chans.append({"id": name, "title": ch.cfg.get("title"), "aspect": ch.cfg.get("format", {}).get("aspect"),
                      "platforms": ch.cfg.get("platforms", []), "gaps": ch.cfg.get("gaps") or [], "episodes": eps})
    return {"updated": core.now(), "repo": os.environ.get("GITHUB_REPOSITORY", "HieuDoan188/video-studio"),
            "stages": [[k, v] for k, v in STEP_VI.items()], "channels": chans}


PAGE = r"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Video Studio</title>
<meta name="claude:search" content="App quản lý quy trình làm video của ba kênh: xem từng tập đang ở bước nào, video xem trước, lỗi cần sửa, và các nút dựng, duyệt, đăng, tạo tập mới. Mỗi nút mở trang GitHub đã điền sẵn lệnh để chủ repo xác nhận. Giao diện thẻ dọc hợp điện thoại, giống bảng theo dõi sản xuất.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f4f1ea,#12161b);--card:light-dark(#fffdf8,#1b2128);--ink:light-dark(#1d232b,#e8ebef);--mut:light-dark(#6b7280,#9aa3ae);--line:light-dark(#e4ddd0,#2b333d);--ac:light-dark(#d9480f,#ff8a4c);--ok:light-dark(#2f9e44,#51cf66);--band:light-dark(#1d3b53,#0c2233)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Be Vietnam Pro",system-ui,sans-serif;overflow-x:clip}
header{background:var(--band);color:#f6f2ea;padding:18px 16px 14px}
h1{font-size:30px;line-height:1.05;margin:0 0 6px;font-weight:800}
.sub{color:#c9d4dd;font-size:14px}
nav{display:flex;gap:8px;overflow-x:auto;padding:12px 16px;position:sticky;top:0;background:var(--bg);z-index:2;border-bottom:1px solid var(--line)}
nav button{flex:none;font:inherit;font-weight:600;padding:10px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);min-height:44px}
nav button[aria-pressed=true]{background:var(--ac);border-color:var(--ac);color:#fff}
main{max-width:860px;margin:0 auto;padding:12px 14px 60px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:12px 0}
.t{font-weight:800;font-size:18px;line-height:1.25}.id{color:var(--mut);font-size:13px}
.n{color:var(--mut);font-size:14px}.bad{color:var(--ac);font-size:14px;margin:6px 0 0;padding-left:18px}
.bar{display:flex;gap:4px;margin:10px 0 4px}.s{flex:1;height:8px;border-radius:4px;background:var(--line)}.s.on{background:var(--ok)}
.st{font-size:14px;font-weight:600}
.row{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.btn,select,input{font:inherit;min-height:44px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);padding:8px 12px}
.btn{font-weight:600;text-decoration:none;display:inline-flex;align-items:center;cursor:pointer}
.btn.pri{background:var(--ac);border-color:var(--ac);color:#fff}
.btn:focus-visible,select:focus-visible,input:focus-visible,nav button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
.tag{font-size:12px;border:1px solid var(--line);border-radius:6px;padding:1px 6px;color:var(--mut);margin-left:6px}
details{margin-top:10px}summary{cursor:pointer;color:var(--mut);font-size:14px}
table{width:100%;border-collapse:collapse;font-size:14px}td{padding:4px 0;border-top:1px solid var(--line)}
.runs a{display:block;padding:8px 0;border-top:1px solid var(--line);color:inherit;text-decoration:none;font-size:14px}
.how{font-size:14px;color:var(--mut)}
@media (prefers-reduced-motion:no-preference){.btn{transition:filter .15s}.btn:active{filter:brightness(.9)}}
</style></head><body>
<header><h1>Video Studio</h1><div class="sub" id="upd">Đang tải…</div></header>
<nav id="tabs" aria-label="Kênh"></nav>
<main>
<section class="card" id="newbox"><div class="t">Tạo tập mới</div>
<p class="how">Tạo khung tập trong repo. Lời, nguồn và cảnh do Claude viết tiếp khi cậu nhờ.</p>
<form id="newf" class="row"><input id="nslug" placeholder="tên ngắn, vd tui-ba-gang" required pattern="[a-z0-9-]+" aria-label="Tên ngắn">
<input id="ntitle" placeholder="Tên tập" required aria-label="Tên tập"><button class="btn pri" type="submit">Tạo tập</button></form></section>
<div id="eps"></div>
<section class="card"><div class="t">Lần chạy gần đây</div><div class="runs" id="runs"><p class="n">Chỉ hiện khi mở app trên GitHub Pages.</p></div></section>
<section class="card how"><b>Cách nút hoạt động.</b> Mỗi nút mở trang GitHub đã điền sẵn lệnh. Cậu bấm <b>Submit new issue</b> là lệnh chạy;
chỉ tài khoản chủ repo mới chạy được. Kết quả hiện ngay trong issue đó và ở tab Actions. Nút Đăng chưa đăng gì cho tới khi có Zap và tài khoản đích.</section>
</main>
<script id="snap" type="application/json">__SNAPSHOT__</script>
<script>
{
const $=i=>document.getElementById(i);
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
let D=JSON.parse($("snap").textContent), cur=null;
try{cur=localStorage.getItem("vs-ch")}catch(e){}
const gh=()=>"https://github.com/"+D.repo;
const issue=(cmd,body)=>gh()+"/issues/new?title="+encodeURIComponent("studio: "+cmd)+"&body="+encodeURIComponent(body||"Lệnh từ app Video Studio. Bấm Submit new issue để chạy.");
const STEPS=[["script","Kịch bản"],["voice","Giọng"],["draft","Nháp"],["render","Dựng"],["pack","Đóng gói"]];
const PLAT={youtube:"YouTube",youtube_short:"YouTube Short",facebook:"Facebook",tiktok:"TikTok"};
function card(c,e){
  const idx=D.stages.findIndex(s=>s[0]===e.status);
  const bar=D.stages.map((s,i)=>`<span class="s ${i<=idx?"on":""}" title="${esc(s[1])}"></span>`).join("");
  const st=(D.stages[idx]||[0,e.status])[1];
  const iss=e.issues.length?`<ul class="bad">${e.issues.map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`:"";
  const ap=e.approved?`<div class="n">Đã duyệt: ${esc(e.approved.by)} · ${esc(e.approved.at)}</div>`:"";
  const pub=Object.keys(e.published||{}).length?`<div class="n">Đã gửi đăng: ${esc(Object.keys(e.published).map(k=>PLAT[k]||k).join(", "))}</div>`:"";
  const log=e.log.length?`<details><summary>Thời gian từng bước</summary><table>${e.log.map(l=>`<tr><td>${esc(l.step)}</td><td>${l.ok?"xong":"dừng"}</td><td>${l.sec!=null?esc(l.sec)+" giây":""}</td></tr>`).join("")}</table></details>`:"";
  const sel=`<select id="to-${esc(c.id)}-${esc(e.id)}" aria-label="Chạy tới bước">${STEPS.map(s=>`<option value="${s[0]}" ${s[0]==="pack"?"selected":""}>tới ${s[1]}</option>`).join("")}</select>`;
  const psel=`<select id="pf-${esc(c.id)}-${esc(e.id)}" aria-label="Nền tảng">${c.platforms.map(p=>`<option value="${esc(p)}">${esc(PLAT[p]||p)}</option>`).join("")}</select>`;
  return `<article class="card"><div class="t">${esc(e.title||e.id)}${e.reference?'<span class="tag">mẫu</span>':""}</div>
  <div class="id">${esc(e.id)}</div>${e.note?`<p class="n">${esc(e.note)}</p>`:""}
  <div class="bar">${bar}</div><div class="st">${esc(st)}</div>${iss}${ap}${pub}
  <div class="row">${sel}<a class="btn pri" data-k="run" data-c="${esc(c.id)}" data-e="${esc(e.id)}" href="#">Chạy</a>
  <a class="btn" href="${gh()}/tree/previews/${esc(c.id)}/${esc(e.id)}">Xem trước</a></div>
  <div class="row"><a class="btn" data-k="approve" data-c="${esc(c.id)}" data-e="${esc(e.id)}" href="#">Duyệt tập này</a>
  ${psel}<a class="btn" data-k="publish" data-c="${esc(c.id)}" data-e="${esc(e.id)}" href="#">Đăng</a></div>${log}</article>`;
}
function render(){
  const ch=D.channels.find(c=>c.id===cur)||D.channels.find(c=>c.id==="tgtn")||D.channels[0]; cur=ch.id;
  $("tabs").innerHTML=D.channels.map(c=>`<button data-ch="${esc(c.id)}" aria-pressed="${c.id===cur}">${esc(c.title)}</button>`).join("");
  $("upd").textContent=`Cập nhật ${D.updated.replace("T"," ").slice(0,16)} · ${ch.aspect} · ${ch.platforms.map(p=>PLAT[p]||p).join(", ")}`;
  const gaps=ch.gaps.length?`<section class="card"><div class="t">Còn thiếu để kênh chạy đủ</div><ul>${ch.gaps.map(g=>`<li class="n">${esc(g)}</li>`).join("")}</ul></section>`:"";
  $("eps").innerHTML=gaps+(ch.episodes.map(e=>card(ch,e)).join("")||'<p class="n">Chưa có tập.</p>');
}
document.addEventListener("click",ev=>{
  const t=ev.target.closest("[data-ch]"); if(t){cur=t.dataset.ch;try{localStorage.setItem("vs-ch",cur)}catch(e){};render();return}
  const b=ev.target.closest("a[data-k]"); if(!b)return;
  const c=b.dataset.c,e=b.dataset.e,k=b.dataset.k;let cmd;
  if(k==="run")cmd=`run ${c} ${e} ${$(`to-${c}-${e}`).value}`;
  if(k==="approve")cmd=`approve ${c} ${e}`;
  if(k==="publish")cmd=`publish ${c} ${e} ${$(`pf-${c}-${e}`).value}`;
  b.href=issue(cmd, k==="approve"?"Tôi đã xem và duyệt tập này. (Lệnh từ app Video Studio)":undefined); b.target="_blank"; b.rel="noopener";
});
$("newf").addEventListener("submit",ev=>{ev.preventDefault();const s=$("nslug").value.trim(),t=$("ntitle").value.trim();if(!s||!t)return;
  const a=document.createElement("a");a.href=issue(`new ${cur} ${s}`,t);a.target="_blank";a.rel="noopener";document.body.appendChild(a);a.click();a.remove()});
render();
fetch("data.json",{cache:"no-store"}).then(r=>r.ok?r.json():null).then(j=>{if(j){D=j;render()}}).catch(()=>{});
fetch(`https://api.github.com/repos/${D.repo}/actions/runs?per_page=8`).then(r=>r.ok?r.json():null).then(j=>{if(!j)return;
  $("runs").innerHTML=j.workflow_runs.map(r=>`<a href="${esc(r.html_url)}">${esc(r.display_title)} · ${r.status==="completed"?(r.conclusion==="success"?"xong":"lỗi"):"đang chạy"} · ${esc(r.created_at.slice(0,16).replace("T"," "))} UTC</a>`).join("")}).catch(()=>{});
}
</script>
<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>
</body></html>"""


def build(out_dir: Path) -> Path:
    data = snapshot()
    out_dir.mkdir(parents=True, exist_ok=True)
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    (out_dir / "index.html").write_text(PAGE.replace("__SNAPSHOT__", js), encoding="utf-8")
    (out_dir / "data.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return out_dir / "index.html"
