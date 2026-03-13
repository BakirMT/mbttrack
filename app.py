import streamlit as st
import pandas as pd
import os, json, hashlib
import base64
from PIL import Image
import io
from datetime import date, datetime

st.set_page_config(
    page_title="MbtTrack – Indian Account Tracker",
    page_icon="icon.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700&display=swap');
:root {
    --bg:#0b0e14;--surface:#111420;--card:#151822;--card2:#1a1f2e;
    --border:#1e2332;--border2:#262b3d;--text:#f1f5f9;--muted:#64748b;
    --soft:#94a3b8;--blue:#3b82f6;--green:#10b981;--red:#ef4444;
    --amber:#f59e0b;--purple:#8b5cf6;--cyan:#06b6d4;
    --radius:12px;--radius-sm:8px;
}
*,*::before,*::after{box-sizing:border-box;}
html,body,[class*="css"]{font-family:'DM Sans',system-ui,sans-serif!important;background-color:var(--bg)!important;color:var(--text)!important;-webkit-font-smoothing:antialiased;}
header,footer{visibility:hidden;height:0;}
section[data-testid="stSidebar"]{display:none!important;}
.block-container{padding:20px!important;max-width:100%!important;}
div[role="radiogroup"]{display:flex!important;gap:2px;justify-content:center;background:transparent!important;}
div[role="radiogroup"]>label>div:first-child{display:none!important;}
div[role="radiogroup"]>label{padding:8px 18px!important;border-radius:var(--radius-sm)!important;cursor:pointer;font-weight:500!important;font-size:14px!important;color:var(--muted)!important;background:transparent!important;transition:color 0.15s,background 0.15s;white-space:nowrap;}
div[role="radiogroup"]>label:hover{color:var(--text)!important;background:rgba(255,255,255,0.04)!important;}
div[role="radiogroup"]>label[data-checked="true"]{color:var(--text)!important;background:var(--card2)!important;border:1px solid var(--border2)!important;}
div[data-testid="stMetric"]{background:var(--card)!important;border:1px solid var(--border)!important;border-radius:var(--radius)!important;padding:20px 22px!important;}
[data-testid="stMetricLabel"]{color:var(--muted)!important;font-size:12px!important;font-weight:500!important;text-transform:uppercase!important;letter-spacing:0.5px!important;}
[data-testid="stMetricValue"]{font-size:24px!important;font-weight:700!important;letter-spacing:-0.5px!important;}
[data-testid="stMetricDelta"]{font-size:12px!important;}
[data-testid="stTextInput"] input,[data-testid="stNumberInput"] input,[data-testid="stDateInput"] input,textarea{background:var(--surface)!important;border:1px solid var(--border2)!important;border-radius:var(--radius-sm)!important;color:var(--text)!important;font-size:14px!important;font-family:inherit!important;}
[data-testid="stSelectbox"]>div>div{background:var(--surface)!important;border:1px solid var(--border2)!important;border-radius:var(--radius-sm)!important;color:var(--text)!important;font-size:14px!important;}
[data-testid="stWidgetLabel"] p,label{color:var(--soft)!important;font-size:13px!important;}
[data-testid="stButton"]>button,[data-testid="stDownloadButton"]>button{background:var(--card2)!important;border:1px solid var(--border2)!important;color:var(--text)!important;border-radius:var(--radius-sm)!important;font-weight:600!important;font-size:13px!important;font-family:inherit!important;padding:9px 18px!important;transition:background 0.15s,border-color 0.15s!important;}
[data-testid="stButton"]>button:hover,[data-testid="stDownloadButton"]>button:hover{background:#222840!important;border-color:var(--blue)!important;}
[data-testid="stFormSubmitButton"]>button{background:var(--blue)!important;border:none!important;color:#fff!important;width:100%!important;border-radius:var(--radius-sm)!important;font-weight:700!important;font-size:14px!important;padding:10px 18px!important;margin-top:6px;}
[data-testid="stDataFrame"]{border-radius:var(--radius-sm)!important;border:1px solid var(--border)!important;overflow:hidden;}
[data-testid="stDataFrame"] th{background:#0d1017!important;color:var(--muted)!important;font-size:11px!important;font-weight:600!important;text-transform:uppercase!important;letter-spacing:0.5px!important;}
[data-testid="stTabs"] [role="tablist"]{border-bottom:1px solid var(--border)!important;}
[data-testid="stTabs"] [role="tab"]{background:transparent!important;color:var(--muted)!important;border:none!important;font-weight:500!important;font-size:14px!important;padding:10px 20px!important;border-radius:0!important;}
[data-testid="stTabs"] [role="tab"][aria-selected="true"]{color:var(--text)!important;border-bottom:2px solid var(--blue)!important;font-weight:600!important;}
[data-testid="stTabs"] [data-baseweb="tab-panel"]{background:transparent!important;padding-top:20px!important;}
[data-testid="stExpander"]{background:var(--card)!important;border:1px solid var(--border)!important;border-radius:var(--radius-sm)!important;}
[data-testid="stExpander"] summary{color:var(--soft)!important;font-size:13px!important;padding:12px 16px!important;}
hr{border:none!important;border-top:1px solid var(--border)!important;margin:0 0 0!important;}
[data-testid="stAlert"]{background:rgba(59,130,246,0.07)!important;border:1px solid rgba(59,130,246,0.18)!important;border-radius:var(--radius-sm)!important;color:var(--soft)!important;font-size:13px!important;}
.ft-card{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:22px 24px;height:100%;}
.ft-card-title{font-size:14px;font-weight:600;color:var(--text);margin:0 0 4px;letter-spacing:-0.2px;}
.ft-card-sub{font-size:12px;color:var(--muted);margin:0 0 18px;}
.ft-page-title{font-size:22px;font-weight:700;letter-spacing:-0.4px;margin:0 0 4px;}
.ft-page-sub{font-size:13px;color:var(--muted);margin:0;}
.sec-heading{font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:1px;color:var(--muted);margin:0 0 14px;}
.tx-row{display:flex;justify-content:space-between;align-items:center;padding:11px 0;border-bottom:1px solid #0f1117;}
.tx-row:last-child{border-bottom:none;}
.tx-icon{width:34px;height:34px;border-radius:9px;background:var(--card2);display:flex;align-items:center;justify-content:center;font-size:15px;flex-shrink:0;}
.tx-desc{font-size:13px;font-weight:600;line-height:1.3;}
.tx-meta{font-size:11px;color:var(--muted);margin-top:2px;}
.acc-card{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:18px 20px;margin-bottom:8px;}
.acc-card-active{border-color:var(--blue)!important;background:#131929!important;}
.acc-dot{width:34px;height:34px;border-radius:50%;color:#fff;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center;}
.bar-wrap{background:var(--card2);border-radius:4px;height:5px;margin-top:5px;overflow:hidden;}
.bar-fill{height:100%;border-radius:4px;transition:width 0.3s ease;}
.tag-pill{display:inline-flex;align-items:center;gap:6px;background:var(--card2);border:1px solid var(--border2);border-radius:20px;padding:5px 13px;font-size:12px;font-weight:500;margin:3px;}
.ft-avatar-lg{width:72px;height:72px;border-radius:50%;background:var(--blue);color:#fff;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center;border:3px solid var(--border2);margin:0 auto 20px;}
.health-ring{width:84px;height:84px;border-radius:50%;border:5px solid var(--green);display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:700;color:var(--green);margin:0 auto 8px;}
.health-label{text-align:center;font-size:11px;color:var(--muted);}
.stat-card{background:var(--card);border:1px solid var(--border);border-radius:var(--radius-sm);padding:20px 16px;text-align:center;height:100%;}
.stat-label{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:0.5px;margin-bottom:8px;}
.stat-value{font-size:20px;font-weight:700;letter-spacing:-0.4px;}
.gap-sm{height:12px;}.gap-md{height:24px;}.gap-lg{height:36px;}.gap-xl{height:48px;}
.ft-avatar{width:36px;height:36px;border-radius:50%;background:var(--blue);color:#fff;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center;border:2px solid var(--border2);flex-shrink:0;}

/* ═══════════════════════════════
   MOBILE BOTTOM NAV
═══════════════════════════════ */
@media (max-width: 768px) {
    div[role="radiogroup"] { display: none !important; }
    .block-container { padding: 10px !important; padding-bottom: 100px !important; }
    .ft-nav-name-text { display: none !important; }
    /* Force top navbar to stay horizontal on mobile */
    div[data-testid="stHorizontalBlock"]:first-of-type {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        align-items: center !important;
        justify-content: space-between !important;
    }
    /* Stop columns from expanding to 100% width */
    div[data-testid="stHorizontalBlock"]:first-of-type > div[data-testid="column"] {
        width: auto !important;
        min-width: 0 !important;
    }
    /* Hide the empty middle column completely on mobile */
    div[data-testid="stHorizontalBlock"]:first-of-type > div[data-testid="column"]:nth-child(2) {
        display: none !important;
    }
    /* Remove the huge 40px padding on mobile */
    .top-logo-wrap {
        padding: 5px 0 0 5px !important;
    }
    .top-avatar-wrap {
        padding: 5px 5px 0 0 !important;
    }

    #ft-bottom-nav {
        position: fixed;
        bottom: 14px;
        left: 50%;
        transform: translateX(-50%);
        z-index: 99999;
        background: #151822;
        border: 1px solid #262b3d;
        border-radius: 40px;
        padding: 7px 10px;
        display: flex !important;
        align-items: center;
        gap: 3px;
        box-shadow: 0 8px 40px rgba(0,0,0,0.65), 0 2px 8px rgba(0,0,0,0.4);
        width: calc(100vw - 24px);
        max-width: 440px;
        justify-content: space-between;
    }
    .ft-nav-item {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 6px;
        padding: 9px 8px;
        border-radius: 30px;
        cursor: pointer;
        transition: all 0.22s cubic-bezier(0.4,0,0.2,1);
        color: #64748b;
        font-size: 13px;
        font-weight: 500;
        white-space: nowrap;
        flex: 1;
        text-align: center;
        border: none;
        background: transparent;
        font-family: 'DM Sans', system-ui, sans-serif;
        -webkit-tap-highlight-color: transparent;
        outline: none;
        min-width: 0;
        text-decoration: none;
    }
    .ft-nav-item.ft-active {
        background: #3b82f6;
        color: #ffffff !important;
        font-weight: 700;
        flex: 2.2;
        box-shadow: 0 2px 14px rgba(59,130,246,0.45);
    }
    .ft-nav-item .nav-icon { font-size: 18px; flex-shrink: 0; line-height: 1; }
    .ft-nav-item .nav-label { display: none; font-size: 13px; font-weight: 700; letter-spacing: -0.2px; }
    .ft-nav-item.ft-active .nav-icon { font-size: 16px; }
    .ft-nav-item.ft-active .nav-label { display: inline; }
    
}
@media (min-width: 769px) { #ft-bottom-nav { display: none !important; } }

/* Hide the invisible nav trigger buttons */
#ft-hidden-nav { display: none !important; height: 0 !important; overflow: hidden !important; }
</style>
""", unsafe_allow_html=True)

USER_DIR = "user_data"
SESSION_FILE = os.path.join(USER_DIR, "session.json")
os.makedirs(USER_DIR, exist_ok=True)

DEFAULT_ACCOUNTS = ["Cash", "HDFC Bank", "SBI Bank", "UPI/GPay"]
DEFAULT_CATEGORIES = ["Food & Dining", "Rent", "Salary", "Shopping", "EMI",
                      "Investment", "Utilities", "Healthcare", "Transport", "Entertainment"]
ACC_COLORS = {"HDFC Bank": "#3b82f6", "SBI Bank": "#10b981", "UPI/GPay": "#f59e0b", "Cash": "#8b5cf6"}
CAT_ICONS = {"Food & Dining": "🍔", "Rent": "🏠", "Salary": "💼", "Shopping": "🛍️",
             "EMI": "🏦", "Investment": "📈", "Utilities": "⚡", "Healthcare": "❤️",
             "Transport": "🚗", "Entertainment": "🎬"}
CAT_COLORS = ["#ef4444","#3b82f6","#f59e0b","#10b981","#8b5cf6","#06b6d4","#ec4899","#84cc16"]

def acc_color(a): return ACC_COLORS.get(a, "#64748b")
def cat_icon(c): return CAT_ICONS.get(c, "💰")
def fmt_inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        last3 = s[-3:]; rest = s[:-3]; parts = []
        while len(rest) > 2: parts.append(rest[-2:]); rest = rest[:-2]
        if rest: parts.append(rest)
        s = ",".join(reversed(parts)) + "," + last3
    return ("₹" if n >= 0 else "-₹") + s

def hash_pwd(p): return hashlib.sha256(p.encode()).hexdigest()
def create_user(username, email, name, password):
    f = os.path.join(USER_DIR, f"{username}_creds.json")
    if os.path.exists(f): return False
    json.dump({"username":username,"email":email,"name":name,"password":hash_pwd(password)}, open(f,"w"))
    return True
def check_user(identifier, password):
    for fn in os.listdir(USER_DIR):
        if fn.endswith("_creds.json"):
            c = json.load(open(os.path.join(USER_DIR, fn)))
            if (c.get("username")==identifier or c.get("email")==identifier) and c["password"]==hash_pwd(password):
                return True, c["username"]
    return False, None
def get_user_info(u):
    f = os.path.join(USER_DIR, f"{u}_creds.json")
    return json.load(open(f)) if os.path.exists(f) else {}
def save_profile_pic(u, img_bytes):
    with open(os.path.join(USER_DIR, f"{u}_avatar.png"), "wb") as f: f.write(img_bytes)
def load_profile_pic(u):
    path = os.path.join(USER_DIR, f"{u}_avatar.png")
    if os.path.exists(path):
        with open(path, "rb") as f: return base64.b64encode(f.read()).decode()
    return None
def delete_profile_pic(u):
    path = os.path.join(USER_DIR, f"{u}_avatar.png")
    if os.path.exists(path): os.remove(path)
def update_user_profile(u, d):
    f = os.path.join(USER_DIR, f"{u}_creds.json")
    c = json.load(open(f)); c.update(d); json.dump(c, open(f,"w"))
def save_session(u):
    try: json.dump({"username": u}, open(SESSION_FILE,"w"))
    except: pass
def load_session():
    if os.path.exists(SESSION_FILE):
        try: return json.load(open(SESSION_FILE)).get("username")
        except: pass
    return None
def clear_session():
    if os.path.exists(SESSION_FILE):
        try: os.remove(SESSION_FILE)
        except: pass
def get_paths(u):
    return {"csv": os.path.join(USER_DIR, f"{u}_data.csv"),
            "settings": os.path.join(USER_DIR, f"{u}_settings.json")}
def load_settings(u):
    p = get_paths(u)
    return json.load(open(p["settings"])) if os.path.exists(p["settings"]) \
           else {"accounts": list(DEFAULT_ACCOUNTS), "categories": list(DEFAULT_CATEGORIES)}
def save_settings(u):
    json.dump({"accounts": st.session_state.accounts, "categories": st.session_state.categories},
              open(get_paths(u)["settings"],"w"))
def load_data(u):
    p = get_paths(u)
    if os.path.exists(p["csv"]):
        df = pd.read_csv(p["csv"])
        if "Entry Timestamp" not in df.columns:
            df["Entry Timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        df["Date"] = pd.to_datetime(df["Date"]).dt.date
        return df
    return pd.DataFrame(columns=["Date","Entry Timestamp","Account","Category","Description","Amount","Type"])
def save_data(u, df):
    df[["Date","Entry Timestamp","Account","Category","Description","Amount","Type"]].to_csv(get_paths(u)["csv"], index=False)

def gap(size="md"): st.markdown(f'<div class="gap-{size}"></div>', unsafe_allow_html=True)
def prog_bar(pct, color="#3b82f6"):
    pct = min(max(pct, 0), 100)
    st.markdown(f'<div class="bar-wrap"><div class="bar-fill" style="width:{pct:.1f}%;background:{color};"></div></div>', unsafe_allow_html=True)
def card_open(title="", sub=""):
    t = f'<p class="ft-card-title">{title}</p>' if title else ""
    s = f'<p class="ft-card-sub">{sub}</p>' if sub else ""
    st.markdown(f'<div class="ft-card">{t}{s}', unsafe_allow_html=True)
def card_close(): st.markdown('</div>', unsafe_allow_html=True)
def page_header(title, sub):
    st.markdown(f'<div style="padding:0 40px 0;"><h2 class="ft-page-title">{title}</h2><p class="ft-page-sub">{sub}</p></div>', unsafe_allow_html=True)
def wrap_open(): st.markdown('<div style="padding:0 40px;">', unsafe_allow_html=True)
def wrap_close(): st.markdown('</div>', unsafe_allow_html=True)

# ── Session bootstrap ──
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False; st.session_state.username = ""
if not st.session_state.logged_in:
    persisted = load_session()
    if persisted:
        st.session_state.logged_in = True; st.session_state.username = persisted

# ── Login / Signup ──
if not st.session_state.logged_in:
    st.markdown("<div style='height:60px'></div>", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        try:
            with open("icon.png", "rb") as f: logo_b64 = base64.b64encode(f.read()).decode()
            st.markdown(f'<div style="background:#151822;border:1px solid #1e2332;border-radius:16px;padding:36px 32px;"><div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;"><img src="data:image/png;base64,{logo_b64}" style="width:34px;height:34px;border-radius:9px;object-fit:cover;" /><span style="font-size:20px;font-weight:700;letter-spacing:-0.4px;"><span style="color:#1e3d76;">Fin</span><span style="color:#ffffff;">Track</span></span></div></div>', unsafe_allow_html=True)
        except Exception:
             st.markdown(f'<div style="background:#151822;border:1px solid #1e2332;border-radius:16px;padding:36px 32px;"><div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;"><span style="font-size:20px;font-weight:700;letter-spacing:-0.4px;"><span style="color:#1e3d76;">Fin</span><span style="color:#ffffff;">Track</span></span></div></div>', unsafe_allow_html=True)

        gap("sm")
        tab_l, tab_s = st.tabs(["🔑  Login", "📝  Sign Up"])
        with tab_l:
            gap("sm")
            uid = st.text_input("Username or Email", key="login_id")
            upwd = st.text_input("Password", type="password", key="login_pwd")
            gap("sm")
            if st.button("Login →", use_container_width=True, key="btn_login"):
                ok, found = check_user(uid, upwd)
                if ok:
                    st.session_state.logged_in = True; st.session_state.username = found
                    save_session(found); st.rerun()
                else: st.error("Invalid credentials.")
        with tab_s:
            gap("sm")
            rn = st.text_input("Full Name", key="reg_name"); re = st.text_input("Email", key="reg_email")
            ru = st.text_input("Username", key="reg_user"); rp = st.text_input("Password", type="password", key="reg_pwd")
            gap("sm")
            if st.button("Create Account →", use_container_width=True, key="btn_reg"):
                if ru and rp and re:
                    if create_user(ru, re, rn, rp): st.success("Created! Please login.")
                    else: st.error("Username already exists.")
                else: st.error("Please fill in all fields.")
    st.stop()

# ── Data init ──
cu = st.session_state.username; uinfo = get_user_info(cu); settings = load_settings(cu)
if "transactions" not in st.session_state: st.session_state.transactions = load_data(cu)
if "accounts"     not in st.session_state: st.session_state.accounts     = settings["accounts"]
if "categories"   not in st.session_state: st.session_state.categories   = settings["categories"]
df = st.session_state.transactions
total_bal = df["Amount"].sum()                        if not df.empty else 0
income    = df[df["Amount"] > 0]["Amount"].sum()      if not df.empty else 0
expenses  = abs(df[df["Amount"] < 0]["Amount"].sum()) if not df.empty else 0

# ══════════════════════════════════════════════════════
#  PAGE ROUTING — reads from query_params first, then session_state
# ══════════════════════════════════════════════════════
NAV_PAGES   = ["Dashboard", "Account View", "Transaction Analytics", "Settings"]
NAV_KEYS    = ["dashboard", "accounts", "analytics", "settings"]
KEY_TO_PAGE = dict(zip(NAV_KEYS, NAV_PAGES))
PAGE_TO_KEY = dict(zip(NAV_PAGES, NAV_KEYS))

# Check if query_param was set by mobile nav JS
qp = st.query_params.get("page", "")
if qp in KEY_TO_PAGE:
       st.session_state["_active_page"] = KEY_TO_PAGE[qp]
       st.query_params.clear()

if "_active_page" not in st.session_state:
    st.session_state["_active_page"] = "Dashboard"

active_page = st.session_state["_active_page"]
active_idx  = NAV_PAGES.index(active_page)
active_key  = PAGE_TO_KEY.get(active_page, "dashboard")

# ── Navbar (desktop) ──
# ── Navbar (desktop) ──
nav_l, nav_c, nav_r = st.columns([1, 2, 1])
with nav_l:
    try:
        with open("icon.png", "rb") as f: logo_b64 = base64.b64encode(f.read()).decode()
        st.markdown(f'<div class="top-logo-wrap" style="display:flex;align-items:center;gap:10px;padding:14px 0 0 40px;"><img src="data:image/png;base64,{logo_b64}" style="width:34px;height:34px;border-radius:9px;object-fit:cover;" /><span style="font-size:17px;font-weight:700;letter-spacing:-0.3px;"><span style="color:#1e3d76;">Fin</span><span style="color:#ffffff;">Track</span></span></div>', unsafe_allow_html=True)
    except Exception:
         st.markdown(f'<div class="top-logo-wrap" style="display:flex;align-items:center;gap:10px;padding:14px 0 0 40px;"><span style="font-size:17px;font-weight:700;letter-spacing:-0.3px;"><span style="color:#1e3d76;">Fin</span><span style="color:#ffffff;">Track</span></span></div>', unsafe_allow_html=True)

with nav_c:
    desktop_page = st.radio("nav", NAV_PAGES, horizontal=True,
                            label_visibility="collapsed", index=active_idx)
    if desktop_page != active_page:
        st.session_state["_active_page"] = desktop_page
        st.rerun()
with nav_r:
    name = uinfo.get("name", cu) or cu
    avatar_b64 = load_profile_pic(cu); initial = name[0].upper()
    avatar_html = f'<img src="data:image/png;base64,{avatar_b64}" style="width:36px;height:36px;border-radius:50%;object-fit:cover;border:2px solid #262b3d;" />' if avatar_b64 else f'<div class="ft-avatar">{initial}</div>'
    st.markdown(f'<div class="top-avatar-wrap" style="display:flex;align-items:center;gap:12px;justify-content:flex-end;padding:10px 40px 0 0;"><div class="ft-nav-name-text" style="text-align:right;"><div style="font-size:13px;font-weight:600;">{name}</div><div style="font-size:11px;color:#10b981;">● Live</div></div>{avatar_html}</div>', unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════
#  MOBILE BOTTOM NAV — uses an anchor tag to set ?page=xxx
#  Streamlit detects the query param change and reruns automatically.
# ══════════════════════════════════════════════════════
NAV_ITEMS = [
    ("dashboard", "🏠", "Dashboard"),
    ("accounts",  "🏦", "Accounts"),
    ("analytics", "📊", "Analytics"),
    ("settings",  "⚙️",  "Settings"),
]

def _nav_btn(key, icon, label, is_active):
    ac = "ft-active" if is_active else ""
    # Added style="text-decoration: none;" to force the underline to disappear
    return (
        f'<a href="?page={key}" target="_self" class="ft-nav-item {ac}" style="text-decoration: none;">'
        f'<span class="nav-icon">{icon}</span>'
        f'<span class="nav-label">{label}</span>'
        f'</a>'
    )

nav_html = "".join([_nav_btn(key, icon, label, key == active_key) for key, icon, label in NAV_ITEMS])
st.markdown(f'<div id="ft-bottom-nav">{nav_html}</div>', unsafe_allow_html=True)

# Final active page
page = active_page

# ══════════════════════════════════════════════════════
#  DASHBOARD
# ══════════════════════════════════════════════════════
if page == "Dashboard":
    gap("md")
    wrap_open()
    ph_l, ph_r = st.columns([3, 1])
    with ph_l: page_header("Financial Overview", f"Last synced: {datetime.now().strftime('%d %b %Y, %I:%M %p')} IST")
    with ph_r:
        gap("sm")
        with st.popover("➕  Add Transaction", use_container_width=True):
            st.markdown("**New Transaction**")
            with st.form("add_tx", clear_on_submit=True):
                c1, c2 = st.columns(2)
                with c1: td = st.date_input("Date", date.today())
                with c2: ttype = st.radio("Type", ["Expense","Income"], horizontal=True)
                ta = st.selectbox("Account", st.session_state.accounts)
                tc = st.selectbox("Category", st.session_state.categories)
                tdesc = st.text_input("Description", placeholder="e.g. Swiggy Order")
                tamt = st.number_input("Amount (₹)", min_value=0.0, step=1.0, format="%.0f")
                if st.form_submit_button("💾  Save Transaction"):
                    amt = tamt if ttype == "Income" else -tamt
                    row = pd.DataFrame([{"Date": td, "Entry Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                         "Account": ta, "Category": tc, "Description": tdesc or tc, "Amount": amt, "Type": ttype}])
                    st.session_state.transactions = pd.concat([st.session_state.transactions, row], ignore_index=True)
                    save_data(cu, st.session_state.transactions); st.rerun()
    wrap_close(); gap("lg")
    wrap_open()
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("💰  Total Balance", fmt_inr(total_bal), f"Across {len(st.session_state.accounts)} accounts")
    m2.metric("📈  Monthly Income", fmt_inr(income), "All-time income")
    m3.metric("📉  Monthly Expenses", fmt_inr(expenses), "All-time expenses")
    m4.metric("💳  Active Accounts", str(len(st.session_state.accounts)), "All active")
    wrap_close(); gap("xl")
    wrap_open()
    st.markdown('<p class="sec-heading" style="padding:0;">Trends &amp; Activity</p>', unsafe_allow_html=True)
    gap("sm"); r1_l, r1_r = st.columns([3, 2], gap="large")
    with r1_l:
        card_open("Income vs Expense Trend", "Monthly comparison of credits and debits")
        if not df.empty:
            df2 = df.copy(); df2["Month"] = pd.to_datetime(df2["Date"]).dt.to_period("M").astype(str)
            trend = df2.groupby("Month").apply(lambda g: pd.Series({"Income": g[g["Amount"]>0]["Amount"].sum(), "Expense": abs(g[g["Amount"]<0]["Amount"].sum())})).reset_index()
            st.bar_chart(trend.set_index("Month")[["Income","Expense"]], color=["#3b82f6","#ef4444"], height=240)
        else: st.info("Add transactions to see your trend.")
        card_close()
    with r1_r:
        card_open("Recent Transactions", "Latest 8 entries")
        if not df.empty:
            recent = df.sort_values("Entry Timestamp", ascending=False).head(8)
            for _, row in recent.iterrows():
                pos = row["Amount"] > 0; sign = "+" if pos else ""; color = "#10b981" if pos else "#ef4444"
                st.markdown(f'<div class="tx-row"><div style="display:flex;align-items:center;gap:10px;"><div class="tx-icon">{cat_icon(row["Category"])}</div><div><div class="tx-desc">{row["Description"]}</div><div class="tx-meta">{row["Account"]} · {row["Date"]}</div></div></div><div style="color:{color};font-weight:700;font-size:13px;white-space:nowrap;">{sign}{fmt_inr(row["Amount"])}</div></div>', unsafe_allow_html=True)
        else: st.info("No transactions yet. Add one above.")
        card_close()
    wrap_close(); gap("xl")
    wrap_open()
    st.markdown('<p class="sec-heading" style="padding:0;">Breakdown</p>', unsafe_allow_html=True)
    gap("sm"); r2_l, r2_r = st.columns(2, gap="large")
    with r2_l:
        card_open("Account-wise Balance Distribution", "Balance breakdown across connected accounts")
        if not df.empty:
            acc_bal = df.groupby("Account")["Amount"].sum().reset_index(); acc_bal.columns = ["Account","Balance"]
            st.bar_chart(acc_bal.set_index("Account"), color="#3b82f6", height=200)
            legend_html = "".join([f'<span style="display:inline-flex;align-items:center;gap:5px;font-size:12px;color:#94a3b8;margin-right:14px;"><span style="width:7px;height:7px;border-radius:50%;background:{acc_color(r["Account"])};display:inline-block;"></span>{r["Account"]}&nbsp;<strong style="color:#f1f5f9;">{fmt_inr(r["Balance"])}</strong></span>' for _, r in acc_bal.iterrows()])
            st.markdown(f"<div style='margin-top:10px;'>{legend_html}</div>", unsafe_allow_html=True)
        else: st.info("No account data yet.")
        card_close()
    with r2_r:
        card_open("Category-wise Spending", "Top spending categories")
        if not df.empty and expenses > 0:
            cat_exp = df[df["Amount"]<0].groupby("Category")["Amount"].sum().abs().sort_values(ascending=False).head(6)
            for i, (cat, val) in enumerate(cat_exp.items()):
                pct = val/expenses*100; col_hex = CAT_COLORS[i%len(CAT_COLORS)]
                c_l, c_r = st.columns([3, 1])
                with c_l: st.markdown(f"<div style='font-size:13px;font-weight:500;margin-bottom:2px;'>{cat_icon(cat)}  {cat}</div>", unsafe_allow_html=True); prog_bar(pct, col_hex)
                with c_r: st.markdown(f"<div style='text-align:right;padding-top:2px;'><div style='font-size:13px;font-weight:700;'>{fmt_inr(val)}</div><div style='font-size:11px;color:#64748b;'>{pct:.1f}%</div></div>", unsafe_allow_html=True)
                gap("sm")
        else: st.info("No expense data yet.")
        card_close()
    wrap_close(); gap("xl")
    wrap_open()
    st.markdown('<p class="sec-heading" style="padding:0;">Financial Health Score</p>', unsafe_allow_html=True)
    gap("sm")
    savings_rate = ((income-expenses)/income*100) if income>0 else 0
    expense_ratio = (expenses/income*100) if income>0 else 100
    health_score = max(0, min(100, int(savings_rate*0.6+(100-expense_ratio)*0.4)))
    hs_cols = st.columns(5, gap="medium")
    with hs_cols[0]:
        st.markdown(f'<div class="ft-card" style="text-align:center;padding:28px 16px;"><div class="health-ring">{health_score}</div><div class="health-label">out of 100</div><div style="font-size:12px;color:#64748b;margin-top:6px;">{datetime.now().strftime("%d %b %Y")}</div></div>', unsafe_allow_html=True)
    for col, (label, val, color) in zip(hs_cols[1:], [("Savings Rate",f"{savings_rate:.1f}%","#10b981"),("Expense Ratio",f"{expense_ratio:.1f}%","#ef4444"),("Transactions",str(len(df)),"#3b82f6"),("Active Accounts",str(len(st.session_state.accounts)),"#8b5cf6")]):
        with col: st.markdown(f'<div class="stat-card"><div class="stat-label">{label}</div><div class="stat-value" style="color:{color};">{val}</div></div>', unsafe_allow_html=True)
    wrap_close(); gap("xl")

# ══════════════════════════════════════════════════════
#  ACCOUNT VIEW
# ══════════════════════════════════════════════════════
elif page == "Account View":
    gap("md"); wrap_open(); page_header("Account Analysis", "Detailed balance and transaction history per account"); wrap_close(); gap("lg")
    wrap_open(); st.markdown('<p class="sec-heading">Select Account</p>', unsafe_allow_html=True); gap("sm")
    if "sel_acc" not in st.session_state: st.session_state.sel_acc = st.session_state.accounts[0]
    acc_cols = st.columns(len(st.session_state.accounts), gap="medium")
    for col, acc in zip(acc_cols, st.session_state.accounts):
        bal = df[df["Account"]==acc]["Amount"].sum() if not df.empty else 0
        txn_c = len(df[df["Account"]==acc]) if not df.empty else 0
        color = acc_color(acc); active = st.session_state.sel_acc==acc; act_cls = "acc-card-active" if active else ""
        with col:
            st.markdown(f'<div class="acc-card {act_cls}"><div style="display:flex;justify-content:space-between;align-items:flex-start;"><div class="acc-dot" style="background:{color};">{acc[0]}</div><span style="font-size:11px;color:#10b981;font-weight:600;">● Active</span></div><div style="font-size:12px;color:#94a3b8;margin:10px 0 2px;">{acc}</div><div style="font-size:20px;font-weight:700;letter-spacing:-0.5px;">{fmt_inr(bal)}</div><div style="font-size:11px;color:#64748b;margin-top:3px;">{txn_c} transactions</div></div>', unsafe_allow_html=True)
            if st.button("View →", key=f"sel_{acc}", use_container_width=True): st.session_state.sel_acc = acc; st.rerun()
    wrap_close(); gap("xl")
    sel = st.session_state.sel_acc; df_acc = df[df["Account"]==sel] if not df.empty else pd.DataFrame()
    wrap_open(); st.markdown(f'<p class="sec-heading">{sel} — Overview</p>', unsafe_allow_html=True); gap("sm")
    a1,a2,a3,a4 = st.columns(4)
    a_bal=df_acc["Amount"].sum() if not df_acc.empty else 0; a_inc=df_acc[df_acc["Amount"]>0]["Amount"].sum() if not df_acc.empty else 0
    a_exp=abs(df_acc[df_acc["Amount"]<0]["Amount"].sum()) if not df_acc.empty else 0; a_txns=len(df_acc)
    a1.metric("Current Balance",fmt_inr(a_bal)); a2.metric("Total Credits",fmt_inr(a_inc)); a3.metric("Total Debits",fmt_inr(a_exp)); a4.metric("Transactions",str(a_txns))
    wrap_close()
    if not df_acc.empty:
        gap("xl"); wrap_open(); st.markdown('<p class="sec-heading">Charts</p>', unsafe_allow_html=True); gap("sm")
        ch_l,ch_r = st.columns([3,2],gap="large")
        with ch_l:
            card_open("Balance History",f"Cumulative balance for {sel}")
            df_s = df_acc.sort_values("Date").copy(); df_s["Cumulative"] = df_s["Amount"].cumsum()
            st.line_chart(df_s.set_index("Date")["Cumulative"],color="#3b82f6",height=210); card_close()
        with ch_r:
            card_open("Top Spending Categories","Where your money goes")
            top_cats = df_acc[df_acc["Amount"]<0].groupby("Category")["Amount"].sum().abs().sort_values(ascending=False).head(5)
            if not top_cats.empty:
                for i,(cat,val) in enumerate(top_cats.items()):
                    pct=val/top_cats.sum()*100; col_hex=CAT_COLORS[i%len(CAT_COLORS)]; tl,tr=st.columns([3,1])
                    with tl: st.markdown(f"<div style='font-size:13px;'>{cat_icon(cat)}  {cat}</div>",unsafe_allow_html=True); prog_bar(pct,col_hex)
                    with tr: st.markdown(f"<div style='text-align:right;font-size:12px;font-weight:700;padding-top:2px;'>{fmt_inr(val)}</div>",unsafe_allow_html=True)
                    gap("sm")
            else: st.info("No expense data.")
            card_close()
        wrap_close()
    gap("xl"); wrap_open(); st.markdown('<p class="sec-heading">Transaction History</p>',unsafe_allow_html=True); gap("sm")
    card_open(f"{sel} — All Transactions",f"{len(df_acc)} records")
    if not df_acc.empty:
        disp = df_acc.sort_values("Date",ascending=False).reset_index()
        st.dataframe(disp[["Date","Description","Category","Type","Amount"]],use_container_width=True,hide_index=True,
                     column_config={"Amount":st.column_config.NumberColumn("Amount (₹)",format="%.0f")})
        gap("sm")
        del_idx = st.selectbox("Select transaction to delete",disp.index,format_func=lambda i:f"{disp.loc[i,'Date']}  |  {disp.loc[i,'Description']}  |  {fmt_inr(disp.loc[i,'Amount'])}")
        if st.button("🗑️  Delete Selected",type="primary"):
            orig=disp.loc[del_idx,"index"]; st.session_state.transactions=st.session_state.transactions.drop(orig).reset_index(drop=True)
            save_data(cu,st.session_state.transactions); st.rerun()
    else: st.info("No transactions recorded for this account.")
    card_close(); wrap_close(); gap("xl")

# ══════════════════════════════════════════════════════
#  TRANSACTION ANALYTICS
# ══════════════════════════════════════════════════════
elif page == "Transaction Analytics":
    gap("md"); wrap_open(); page_header("Transaction Analytics","Explore spending patterns and transaction behaviours"); wrap_close(); gap("lg")
    wrap_open()
    avg_exp = expenses/max(len(df[df["Amount"]<0]),1) if not df.empty else 0
    t1,t2,t3,t4,t5 = st.columns(5)
    t1.metric("Total Income",fmt_inr(income)); t2.metric("Total Expenses",fmt_inr(expenses))
    t3.metric("Net Cash Flow",fmt_inr(income-expenses)); t4.metric("Transactions",str(len(df))); t5.metric("Avg Expense",fmt_inr(avg_exp))
    wrap_close(); gap("xl")
    if df.empty:
        wrap_open(); st.info("Add some transactions to unlock analytics."); wrap_close()
    else:
        df2 = df.copy(); df2["Month"] = pd.to_datetime(df2["Date"]).dt.to_period("M").astype(str)
        wrap_open(); st.markdown('<p class="sec-heading">Monthly Trends</p>',unsafe_allow_html=True); gap("sm")
        an1,an2 = st.columns([3,2],gap="large")
        with an1:
            card_open("Monthly Trend","Income vs expense over time")
            trend = df2.groupby("Month").apply(lambda g: pd.Series({"Income":g[g["Amount"]>0]["Amount"].sum(),"Expense":abs(g[g["Amount"]<0]["Amount"].sum())})).reset_index()
            st.line_chart(trend.set_index("Month"),color=["#10b981","#ef4444"],height=230); card_close()
        with an2:
            card_open("Category Breakdown","Expenses by category")
            cat_exp2 = df2[df2["Amount"]<0].groupby("Category")["Amount"].sum().abs().sort_values(ascending=False).head(8)
            if not cat_exp2.empty: st.bar_chart(cat_exp2.rename("Expense"),color="#3b82f6",height=230)
            else: st.info("No expense data.")
            card_close()
        wrap_close(); gap("xl")
        wrap_open(); st.markdown('<p class="sec-heading">Payment Methods &amp; Rankings</p>',unsafe_allow_html=True); gap("sm")
        an3,an4 = st.columns(2,gap="large")
        with an3:
            card_open("Payment Method Distribution","Debits by account")
            acc_dist = df2.groupby("Account")["Amount"].apply(lambda x: abs(x[x<0].sum())).reset_index(); acc_dist.columns=["Account","Debits"]
            st.bar_chart(acc_dist.set_index("Account"),color="#06b6d4",height=210); card_close()
        with an4:
            card_open("Top Categories — All Time","Ranked by total spend")
            top_all = df2[df2["Amount"]<0].groupby("Category")["Amount"].sum().abs().sort_values(ascending=False).head(8)
            if not top_all.empty:
                total_all = top_all.sum()
                for i,(cat,val) in enumerate(top_all.items()):
                    pct=val/total_all*100; col_hex=CAT_COLORS[i%len(CAT_COLORS)]; tl,tr=st.columns([3,1])
                    with tl: st.markdown(f"<div style='font-size:13px;'><span style='color:#64748b;font-size:11px;'>{i+1}.</span> {cat_icon(cat)} {cat}</div>",unsafe_allow_html=True); prog_bar(pct,col_hex)
                    with tr: st.markdown(f"<div style='text-align:right;'><div style='font-size:13px;font-weight:700;'>{fmt_inr(val)}</div><div style='font-size:11px;color:#64748b;'>{pct:.1f}%</div></div>",unsafe_allow_html=True)
                    gap("sm")
            else: st.info("No expense data.")
            card_close()
        wrap_close(); gap("xl")
        wrap_open(); st.markdown('<p class="sec-heading">Transaction Details</p>',unsafe_allow_html=True); gap("sm")
        card_open(f"All Transactions",f"{len(df)} records")
        s_l,s_r = st.columns([3,1])
        with s_l: search = st.text_input("",placeholder="🔍  Search by description, category or account…",label_visibility="collapsed")
        with s_r:
            csv_bytes = df2.to_csv(index=False).encode()
            st.download_button("📤  Export CSV",csv_bytes,"transactions.csv","text/csv",use_container_width=True)
        gap("sm")
        df_show = df2.sort_values("Date",ascending=False)
        if search:
            mask=(df_show["Description"].str.contains(search,case=False,na=False)|df_show["Category"].str.contains(search,case=False,na=False)|df_show["Account"].str.contains(search,case=False,na=False))
            df_show=df_show[mask]
        st.dataframe(df_show[["Date","Description","Category","Account","Type","Amount"]].reset_index(drop=True),use_container_width=True,hide_index=True,
                     column_config={"Amount":st.column_config.NumberColumn("Amount (₹)",format="%.0f")})
        st.markdown(f"<p style='color:#64748b;font-size:12px;margin-top:8px;'>{len(df_show)} transactions shown</p>",unsafe_allow_html=True)
        card_close(); wrap_close()
    gap("xl")

# ══════════════════════════════════════════════════════
#  SETTINGS
# ══════════════════════════════════════════════════════
elif page == "Settings":
    gap("md"); wrap_open(); page_header("Settings & Preferences","Manage your profile, accounts, and categories"); wrap_close(); gap("lg")
    wrap_open(); s_l,s_r = st.columns([1,2],gap="large")
    with s_l:
        card_open("👤  Profile Info")
        avatar_b64 = load_profile_pic(cu); gap("sm")
        with st.expander("📷  Change Profile Picture"):
            uploaded = st.file_uploader("Upload image",type=["png","jpg","jpeg","webp"],key="avatar_upload",label_visibility="collapsed")
            if uploaded:
                img = Image.open(uploaded).convert("RGB"); w,h=img.size; side=min(w,h); left=(w-side)//2; top=(h-side)//2
                img = img.crop((left,top,left+side,top+side)).resize((256,256),Image.LANCZOS)
                buf = io.BytesIO(); img.save(buf,format="PNG"); save_profile_pic(cu,buf.getvalue())
                st.success("Profile picture updated!"); st.rerun()
            if avatar_b64:
                gap("sm")
                if st.button("🗑️  Remove Picture",use_container_width=True,key="del_avatar"): delete_profile_pic(cu); st.success("Picture removed."); st.rerun()
        with st.form("profile_form"):
            u_name=st.text_input("Full Name",value=uinfo.get("name","")); u_email=st.text_input("Email",value=uinfo.get("email",""))
            if st.form_submit_button("💾  Save Profile",use_container_width=True): update_user_profile(cu,{"name":u_name,"email":u_email}); st.success("Profile updated!"); st.rerun()
        gap("sm")
        if st.button("➜  Logout",use_container_width=True):
            for k in list(st.session_state.keys()): del st.session_state[k]
            clear_session(); st.rerun()
        card_close()
    with s_r:
        card_open("🏦  Bank Accounts","Manage your connected accounts")
        pills_a = "".join([f'<span class="tag-pill"><span style="width:7px;height:7px;border-radius:50%;background:{acc_color(a)};display:inline-block;"></span>{a}</span>' for a in st.session_state.accounts])
        st.markdown(f"<div style='margin-bottom:16px;'>{pills_a}</div>",unsafe_allow_html=True)
        aa1,aa2 = st.columns(2)
        with aa1:
            with st.expander("➕  Add Account"):
                na=st.text_input("Account name",key="new_acc_input")
                if st.button("Add",key="btn_add_acc",use_container_width=True):
                    if na and na not in st.session_state.accounts: st.session_state.accounts.append(na); save_settings(cu); st.rerun()
        with aa2:
            with st.expander("🗑️  Remove Account"):
                da=st.selectbox("Select",st.session_state.accounts,key="del_acc_sel")
                if st.button("Remove",key="btn_del_acc",use_container_width=True):
                    if len(st.session_state.accounts)>1: st.session_state.accounts.remove(da); save_settings(cu); st.rerun()
        card_close(); gap("md")
        card_open("🏷️  Categories","Manage your transaction labels")
        pills_c = "".join([f'<span class="tag-pill">{cat_icon(c)}  {c}</span>' for c in st.session_state.categories])
        st.markdown(f"<div style='margin-bottom:16px;'>{pills_c}</div>",unsafe_allow_html=True)
        ca1,ca2 = st.columns(2)
        with ca1:
            with st.expander("➕  Add Category"):
                nc=st.text_input("Category name",key="new_cat_input")
                if st.button("Add",key="btn_add_cat",use_container_width=True):
                    if nc and nc not in st.session_state.categories: st.session_state.categories.append(nc); save_settings(cu); st.rerun()
        with ca2:
            with st.expander("🗑️  Remove Category"):
                dc=st.selectbox("Select",st.session_state.categories,key="del_cat_sel")
                if st.button("Remove",key="btn_del_cat",use_container_width=True):
                    if len(st.session_state.categories)>1: st.session_state.categories.remove(dc); save_settings(cu); st.rerun()
        card_close()
    wrap_close(); gap("xl")