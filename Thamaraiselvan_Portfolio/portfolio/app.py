import base64, json
from html import escape
from pathlib import Path

import streamlit as st
import content as c

ASSETS = Path(__file__).parent / "assets"
st.set_page_config(page_title=f"{c.NAME} | AI/ML Engineer", page_icon="⚡", layout="wide")

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;800&family=DM+Sans:wght@400;500;700&display=swap');
.stApp{font-family:'DM Sans',sans-serif;background:radial-gradient(900px 500px at 90% -5%,#17382d 0,transparent 60%),#0B1210}
h1,h2,h3{font-family:'Bricolage Grotesque',sans-serif!important;letter-spacing:-.02em}
.block-container{max-width:1100px;padding-top:2.5rem}
.card{background:#131D1A;border:1px solid #24342E;border-radius:18px;padding:20px 22px;margin-bottom:14px;transition:.25s}
.card:hover{border-color:#C6F432;transform:translateY(-4px)}
.card h4{margin:0 0 4px;font-family:'Bricolage Grotesque',sans-serif}
.muted{color:#93A89E;font-size:.9rem}
.chip{display:inline-block;padding:5px 12px;margin:4px 4px 0 0;border-radius:99px;border:1px solid #2E443B;font-size:.85rem}
.status{float:right;font-size:.75rem;color:#0B1210;background:#FFB454;border-radius:99px;padding:2px 10px;font-weight:700}
.flow span{display:inline-block;background:#0B1210;border:1px dashed #3E5A4E;border-radius:8px;padding:4px 10px;margin:3px 0;font-size:.8rem}
.flow b{color:#C6F432;margin:0 5px}
[data-testid="stTab"] p{font-size:1.02rem;font-weight:700}
[data-testid="stBaseButton-primary"] p{color:#0B1210;font-weight:700}
</style>""", unsafe_allow_html=True)


def card(body):
    st.markdown(f'<div class="card">{body}</div>', unsafe_allow_html=True)


def chips(items):
    return "".join(f'<span class="chip">{escape(i)}</span>' for i in items)


# ---------- Hero: particle network that follows the mouse + typewriter ----------
photo = base64.b64encode((ASSETS / "photo.jpg").read_bytes()).decode()
HERO = """<!doctype html><meta charset="utf-8">
<style>@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@800&family=DM+Sans&display=swap');
body{margin:0;color:#E8F1EC;font-family:'DM Sans',sans-serif}
.h{position:relative;height:418px;border:1px solid #24342E;border-radius:26px;overflow:hidden;background:#101916;display:flex;align-items:center;justify-content:space-between;padding:0 6%;box-sizing:border-box}
canvas{position:absolute;inset:0}
.t,.p{position:relative}
h1{font:800 clamp(34px,6vw,66px)/1 'Bricolage Grotesque',sans-serif;margin:14px 0}
.r{font-size:clamp(18px,2.6vw,28px);color:#C6F432;height:36px}
.b{display:inline-block;border:1px solid #2E443B;border-radius:99px;padding:6px 14px;font-size:13px;background:#0B1210}
.b i{display:inline-block;width:8px;height:8px;border-radius:50%;background:#C6F432;margin-right:8px;animation:k 1.4s infinite}
@keyframes k{50%{opacity:.2}}
.p{width:250px;aspect-ratio:4/5;flex:none;border-radius:125px 125px 24px 24px;border:3px solid #C6F432;box-shadow:14px 14px 0 #1D4738;object-fit:cover;transition:.3s}
.p:hover{transform:rotate(-2deg) scale(1.03)}
@media(max-width:640px){.h{flex-direction:column-reverse;justify-content:center;text-align:center;gap:14px}.p{width:150px}h1{margin:8px 0}}
</style>
<div class="h"><canvas></canvas><div class="t"><span class="b"><i></i>Open to AI/ML roles</span>
<h1>__NAME__</h1><div class="r">&gt; <span id="r"></span>▌</div><p>__LOC__</p></div>
<img class="p" src="data:image/jpeg;base64,__PHOTO__" alt="__NAME__"></div>
<script>
const r=document.getElementById('r'),R=__ROLES__;let a=0,n=0,d=1;
(function type(){const w=R[a];n+=d;r.textContent=w.slice(0,n);let t=d>0?80:35;
if(n==w.length){d=-1;t=1400}else if(n==0){d=1;a=(a+1)%R.length}setTimeout(type,t)})();
const v=document.querySelector('canvas'),x=v.getContext('2d'),h=document.querySelector('.h');
let W,H,P,m={x:-999,y:-999};
function size(){W=v.width=h.clientWidth;H=v.height=h.clientHeight;P=Array.from({length:Math.min(70,W/14)},()=>({x:Math.random()*W,y:Math.random()*H,u:Math.random()-.5,v:Math.random()-.5}))}
size();onresize=size;h.onmousemove=e=>{const b=h.getBoundingClientRect();m={x:e.clientX-b.left,y:e.clientY-b.top}};
(function draw(){x.clearRect(0,0,W,H);for(const p of P){p.x=(p.x+p.u*.5+W)%W;p.y=(p.y+p.v*.5+H)%H;x.fillStyle='#C6F43288';x.fillRect(p.x,p.y,2,2);
for(const q of [...P,m]){const l=Math.hypot(p.x-q.x,p.y-q.y),M=q===m?170:100;if(l<M){x.strokeStyle=`rgba(198,244,50,${(1-l/M)*(q===m?.6:.18)})`;x.beginPath();x.moveTo(p.x,p.y);x.lineTo(q.x,q.y);x.stroke()}}}requestAnimationFrame(draw)})();
</script>"""
hero = HERO
for key, val in {"__NAME__": escape(c.NAME), "__LOC__": escape(c.LOCATION),
                 "__PHOTO__": photo, "__ROLES__": json.dumps(c.ROLES)}.items():
    hero = hero.replace(key, val)
st.iframe(hero, height=440)

# ---------- Quick actions ----------
cols = st.columns(4)
cols[0].download_button("📄 Download résumé", (ASSETS / "resume.pdf").read_bytes(),
                        "Thamaraiselvan_Resume.pdf", "application/pdf", type="primary", width="stretch")
cols[1].link_button("🐙 GitHub", c.GITHUB, width="stretch")
cols[2].link_button("✉️ Email me", f"mailto:{c.EMAIL}", width="stretch")
# if c.LINKEDIN:
cols[3].link_button("🔗 LinkedIn", c.LINKEDIN, width="stretch")
# else:
#cols[3].button("🔗 LinkedIn soon", disabled=True, width="stretch")

about, projects, skills, roadmap, journey, contact = st.tabs(
    ["About", "Projects", "Skills", "Roadmap", "Journey", "Contact"])

with about:
    st.subheader("Hello 👋")
    st.write(c.ABOUT)
    m = st.columns(3)
    m[0].metric("Projects", len(c.PROJECTS), border=True)
    m[1].metric("Certifications", len(c.CERTS), border=True)
    m[2].metric("Internship", "4 months", border=True)

with projects:
    tags = ["All"] + list(dict.fromkeys(p["tag"] for p in c.PROJECTS))
    pick = st.pills("Filter", tags, default="All", label_visibility="collapsed") or "All"
    shown = [p for p in c.PROJECTS if pick in ("All", p["tag"])]
    grid = st.columns(2)
    for i, p in enumerate(shown):
        with grid[i % 2], st.container(border=True):
            st.markdown(f"### {p['icon']} {p['title']}")
            st.caption(f"{p['tag']} · {p['when']}")
            st.markdown("\n".join(f"- {x}" for x in p["points"]))
            st.markdown(chips(p["stack"]), unsafe_allow_html=True)
            with st.expander("How it flows"):
                st.markdown('<div class="flow">' + "<b>→</b>".join(
                    f"<span>{escape(s)}</span>" for s in p["flow"]) + "</div>", unsafe_allow_html=True)
            links = st.columns(2)
            for col, key, label in ((links[0], "github", "Code"), (links[1], "demo", "Live demo")):
                if p[key]:
                    col.link_button(label, p[key], width="stretch")
                else:
                    col.button(f"{label} · soon", key=f"{p['title']}-{key}", disabled=True, width="stretch")

with skills:
    q = st.text_input("Search my skills", placeholder="Try: RAG, Python, YOLO").strip().lower()
    found = False
    for group, items in c.SKILLS.items():
        hits = [s for s in items if q in s.lower()]
        if hits:
            found = True
            card(f"<h4>{escape(group)}</h4>{chips(hits)}")
    if not found:
        st.info("Not in my current skills yet. Check the Roadmap tab.")

with roadmap:
    st.subheader("What I'm learning next")
    st.caption("Goals for growing as an AI engineer. These are not yet part of my skill set.")
    done = sum(r[3] == "Learned" for r in c.ROADMAP)
    st.progress(done / len(c.ROADMAP), text=f"{done} of {len(c.ROADMAP)} completed")
    grid = st.columns(2)
    for i, (title, tools, why, status) in enumerate(c.ROADMAP):
        with grid[i % 2]:
            card(f'<span class="status">{status}</span><h4>{escape(title)}</h4>'
                 f'<div>{escape(tools)}</div><div class="muted">{escape(why)}</div>')

with journey:
    left, right = st.columns(2)
    with left:
        st.subheader("Experience")
        for role, org, when, pts in c.EXPERIENCE:
            card(f"<h4>{role}</h4><div class='muted'>{org} · {when}</div><ul>"
                 + "".join(f"<li>{x}</li>" for x in pts) + "</ul>")
        st.subheader("Education")
        for deg, school, when in c.EDUCATION:
            card(f"<h4>{escape(deg)}</h4><div>{school}</div><div class='muted'>{when}</div>")
    with right:
        st.subheader("Certifications")
        for name, issuer in c.CERTS:
            card(f"<h4>🏅 {name}</h4><div class='muted'>{issuer}</div>")

with contact:
    st.subheader("Let's build something")
    phone = f"<p>📞 {c.PHONE}</p>" if c.PHONE else ""
    card(f"<p>✉️ <a href='mailto:{c.EMAIL}'>{c.EMAIL}</a></p>{phone}"
         f"<p>📍 {c.LOCATION}</p><p>🐙 <a href='{c.GITHUB}'>{c.GITHUB}</a></p>")

st.caption(f"© 2026 {c.NAME} · Built with Python and Streamlit")
