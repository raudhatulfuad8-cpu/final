import streamlit as st

st.set_page_config(
    page_title="SIPEKA — Sistem Pendeteksi Ketahanan Pangan",
    page_icon="🌾",
    layout="centered",
)

# ── External font & icon CDN ──────────────────────────────────────────────────
st.markdown(
    """
    <link rel="stylesheet"
          href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@latest/tabler-icons.min.css">
    """,
    unsafe_allow_html=True,
)

# ── Inline CSS (identical to original, colour tokens mapped to light theme) ───
st.markdown(
    """
    <style>
    /* Reset & tokens */
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    :root {
      --g1:#064e2e; --g2:#0f6e4e; --g3:#1d9e75; --g4:#5dcaa5; --g5:#9fe1cb; --g6:#e1f5ee;
      --y3:#ef9f27;
      --tx:#111827; --ts:#4b5563; --tm:#9ca3af;
      --bd:#e5e7eb;
      --surface-1:#f9fafb; --surface-2:#ffffff;
      --font-sans: 'Inter', 'Segoe UI', sans-serif;
      --r: 12px;
    }

    /* Streamlit overrides */
    .stApp { background: var(--surface-1) !important; }
    .block-container { padding: 0 !important; max-width: 660px !important; }

    /* ── Component styles ── */
    .wrap { font-family: var(--font-sans); width: 100%; overflow: hidden; }

    .hero { background: var(--g1); padding: 40px 28px 0; position: relative; overflow: hidden; }
    .hero-bg-circle { position: absolute; border-radius: 50%; opacity: .06; background: white; }
    .hero-badge {
      display: inline-flex; align-items: center; gap: 6px;
      background: rgba(255,255,255,.12); border: 0.5px solid rgba(255,255,255,.25);
      border-radius: 20px; padding: 4px 12px; font-size: 11px; font-weight: 500;
      color: #9fe1cb; margin-bottom: 12px; letter-spacing: .04em;
    }
    .hero h1 { font-size: 26px; font-weight: 500; color: #fff; margin-bottom: 4px; line-height: 1.2; }
    .hero h1 span { color: var(--g4); }
    .hero-sub { font-size: 13px; color: #6ee7b7; margin-bottom: 8px; font-weight: 500; letter-spacing: .02em; }
    .hero p { font-size: 13px; color: #a7f3d0; line-height: 1.6; max-width: 420px; margin-bottom: 20px; }
    .hero-stats { display: flex; gap: 0; border-top: 0.5px solid rgba(255,255,255,.1); margin: 0 -28px; }
    .hero-stat { flex: 1; padding: 14px 0; text-align: center; border-right: 0.5px solid rgba(255,255,255,.08); }
    .hero-stat:last-child { border-right: none; }
    .hs-num { font-size: 20px; font-weight: 500; color: #fff; }
    .hs-lbl { font-size: 10px; color: #6ee7b7; margin-top: 2px; letter-spacing: .03em; }
    .hero-art { position: absolute; right: 24px; top: 20px; width: 130px; height: 130px; opacity: .9; }

    .content { padding: 20px 20px 32px; max-width: 660px; margin: 0 auto; }
    .sec-lbl {
      font-size: 11px; font-weight: 500; color: var(--g2);
      letter-spacing: .06em; text-transform: uppercase; margin: 0 0 10px;
    }

    .kat-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 10px; margin-bottom: 20px; }
    .kat-card { border-radius: var(--r); padding: 14px 12px; border: 0.5px solid; }
    .kat-aman { background: var(--g6); border-color: var(--g5); }
    .kat-cukup { background: #fffbeb; border-color: #fcd34d; }
    .kat-rawan { background: #fff7ed; border-color: #fdba74; }
    .kat-icon-wrap {
      width: 36px; height: 36px; border-radius: 10px;
      display: flex; align-items: center; justify-content: center; margin-bottom: 8px;
    }
    .ki-aman  { background: #d1fae5; } .ki-cukup { background: #fef3c7; } .ki-rawan { background: #ffedd5; }
    .ki-aman  i { color: var(--g2); } .ki-cukup i { color: #92400e; } .ki-rawan i { color: #9a3412; }
    .kat-card i { font-size: 18px; }
    .kat-title { font-size: 12px; font-weight: 500; margin-bottom: 3px; }
    .kat-aman .kat-title { color: var(--g1); } .kat-cukup .kat-title { color: #92400e; } .kat-rawan .kat-title { color: #9a3412; }
    .kat-desc { font-size: 11px; color: var(--ts); line-height: 1.5; }

    .form-card {
      background: var(--surface-2); border: 0.5px solid var(--bd);
      border-radius: var(--r); padding: 18px 20px; margin-bottom: 16px;
    }
    .form-title { font-size: 14px; font-weight: 500; color: var(--tx); margin-bottom: 2px; }
    .form-sub { font-size: 12px; color: var(--ts); margin-bottom: 16px; }
    .form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 12px; }
    .field { display: flex; flex-direction: column; gap: 5px; }
    .field-label { font-size: 12px; color: var(--ts); display: flex; align-items: center; gap: 6px; }
    .badge-wajib {
      font-size: 10px; background: var(--g6); color: var(--g2);
      border: 0.5px solid var(--g5); border-radius: 10px; padding: 1px 7px; font-weight: 500;
    }
    .badge-opt {
      font-size: 10px; background: var(--surface-1); color: var(--tm);
      border: 0.5px solid var(--bd); border-radius: 10px; padding: 1px 7px;
    }
    .input-wrap { position: relative; display: flex; align-items: center; }
    .input-wrap input {
      width: 100%; height: 36px; border: 0.5px solid var(--bd); border-radius: 8px;
      padding: 0 40px 0 10px; font-size: 13px; background: var(--surface-2); color: var(--tx);
    }
    .input-wrap input.has-val { border-color: var(--g4); background: var(--g6); }
    .input-unit { position: absolute; right: 10px; font-size: 11px; color: var(--tm); pointer-events: none; }

    .info-box {
      background: var(--g6); border-left: 3px solid var(--g3);
      border-radius: 0 8px 8px 0; padding: 9px 12px; font-size: 12px; color: var(--g1);
      margin-bottom: 14px; display: flex; gap: 8px; align-items: flex-start;
    }
    .info-box i { font-size: 15px; color: var(--g2); flex-shrink: 0; margin-top: 1px; }

    .model-row { display: grid; grid-template-columns: repeat(4,1fr); gap: 8px; margin: 12px 0 14px; }
    .mchip {
      border: 0.5px solid var(--bd); border-radius: 8px;
      padding: 8px 4px; text-align: center; background: var(--surface-1);
    }
    .mchip.active { border-color: var(--g3); background: var(--g6); }
    .mchip-label { font-size: 12px; font-weight: 500; color: var(--tx); }
    .mchip-sub { font-size: 10px; color: var(--tm); margin-top: 2px; }
    .mchip.active .mchip-label { color: var(--g1); }
    .mchip.active .mchip-sub  { color: var(--g2); }

    .btn-detect {
      width: 100%; height: 42px; background: var(--g2); color: #fff; border: none;
      border-radius: 10px; font-size: 14px; font-weight: 500; cursor: pointer;
      display: flex; align-items: center; justify-content: center; gap: 8px;
    }
    .btn-detect:active { transform: scale(.98); }
    .btn-detect i { font-size: 17px; }

    .hasil-wrap { border-radius: var(--r); padding: 20px; margin-bottom: 14px; border: 0.5px solid; }
    .h-aman  { background: linear-gradient(135deg, var(--g6), #d1fae5); border-color: var(--g5); }
    .h-cukup { background: linear-gradient(135deg, #fffbeb, #fef3c7); border-color: #fcd34d; }
    .h-rawan { background: linear-gradient(135deg, #fff7ed, #ffedd5); border-color: #fdba74; }

    .hasil-top { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 12px; }
    .hasil-model { font-size: 10px; font-weight: 500; letter-spacing: .05em; margin-bottom: 3px; }
    .hm-aman { color: var(--g2); } .hm-cukup { color: #92400e; } .hm-rawan { color: #9a3412; }
    .hasil-title { font-size: 22px; font-weight: 500; color: var(--tx); }
    .hasil-icon-box {
      width: 48px; height: 48px; border-radius: 12px;
      display: flex; align-items: center; justify-content: center; flex-shrink: 0;
    }
    .hib-aman  { background: #d1fae5; } .hib-cukup { background: #fef3c7; } .hib-rawan { background: #ffedd5; }
    .hib-aman  i { color: var(--g2);   font-size: 26px; }
    .hib-cukup i { color: #b45309;     font-size: 26px; }
    .hib-rawan i { color: #c2410c;     font-size: 26px; }

    .recap-grid { display: grid; grid-template-columns: repeat(2,1fr); gap: 8px; margin-bottom: 14px; }
    .recap-chip {
      background: rgba(255,255,255,.65); border: 0.5px solid rgba(0,0,0,.07);
      border-radius: 8px; padding: 9px 12px;
    }
    .rc-lbl { font-size: 11px; color: var(--ts); margin-bottom: 2px; }
    .rc-val { font-size: 14px; font-weight: 500; color: var(--tx); }

    .ciri-list { padding-top: 12px; }
    .ciri-title { font-size: 11px; font-weight: 500; color: var(--ts); margin-bottom: 8px; }
    .ciri-item {
      display: flex; gap: 8px; font-size: 12px; color: var(--ts);
      margin-bottom: 6px; line-height: 1.5; align-items: flex-start;
    }
    .ciri-dot { width: 6px; height: 6px; border-radius: 50%; margin-top: 4px; flex-shrink: 0; }
    .cd-aman { background: var(--g3); } .cd-cukup { background: var(--y3); } .cd-rawan { background: #f97316; }

    .saran-box {
      background: rgba(255,255,255,.5); border: 0.5px solid rgba(0,0,0,.07);
      border-radius: 8px; padding: 10px 12px; margin-top: 10px;
    }
    .saran-lbl { font-size: 10px; font-weight: 500; letter-spacing: .04em; color: var(--ts); margin-bottom: 4px; }
    .saran-text { font-size: 12px; color: var(--ts); line-height: 1.5; }

    .footer {
      text-align: center; font-size: 11px; color: var(--tm);
      padding: 16px 0 4px; border-top: 0.5px solid var(--bd); margin-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Session state ─────────────────────────────────────────────────────────────
if "show_result" not in st.session_state:
    st.session_state.show_result = False

# ── Helper: determine active model ───────────────────────────────────────────
def get_model(has_luas, has_suhu):
    if has_luas and has_suhu:
        return 4, "semua variabel"
    if has_luas:
        return 2, "+ luas panen"
    if has_suhu:
        return 3, "+ suhu"
    return 1, "2 var wajib"

# ── Helper: classify ──────────────────────────────────────────────────────────
def classify(produksi, curah_hujan, luas_panen=None, suhu=None):
    """
    Sederhana — ambang batas ilustratif (ganti dengan model K-Medoids PAM asli).
    """
    score = 0
    if produksi >= 100_000:  score += 2
    elif produksi >= 40_000: score += 1

    if 1500 <= curah_hujan <= 3000: score += 2
    elif curah_hujan > 0:            score += 1

    if luas_panen is not None:
        if luas_panen >= 20_000: score += 1
    if suhu is not None:
        if 24 <= suhu <= 30: score += 1

    max_score = 4 + (1 if luas_panen is not None else 0) + (1 if suhu is not None else 0)
    ratio = score / max_score

    if ratio >= 0.65:
        return "Aman"
    elif ratio >= 0.35:
        return "Cukup Aman"
    else:
        return "Rawan"

# ── Page layout ───────────────────────────────────────────────────────────────
st.markdown('<div class="wrap">', unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero">
      <div class="hero-bg-circle" style="width:220px;height:220px;top:-60px;right:-60px"></div>
      <div class="hero-bg-circle" style="width:120px;height:120px;bottom:20px;left:10px"></div>

      <svg class="hero-art" viewBox="0 0 130 130" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <line x1="90" y1="120" x2="90" y2="30" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
        <ellipse cx="90" cy="38" rx="7" ry="4" fill="rgba(255,255,255,0.7)" transform="rotate(-25 90 38)"/>
        <ellipse cx="90" cy="50" rx="7" ry="4" fill="rgba(255,255,255,0.65)" transform="rotate(-20 90 50)"/>
        <ellipse cx="90" cy="62" rx="7" ry="4" fill="rgba(255,255,255,0.6)" transform="rotate(-30 90 62)"/>
        <ellipse cx="90" cy="74" rx="7" ry="4" fill="rgba(255,255,255,0.55)" transform="rotate(-20 90 74)"/>
        <ellipse cx="83" cy="44" rx="7" ry="4" fill="rgba(255,255,255,0.5)" transform="rotate(25 83 44)"/>
        <ellipse cx="83" cy="56" rx="7" ry="4" fill="rgba(255,255,255,0.45)" transform="rotate(20 83 56)"/>
        <ellipse cx="83" cy="68" rx="7" ry="4" fill="rgba(255,255,255,0.4)" transform="rotate(25 83 68)"/>
        <line x1="68" y1="120" x2="72" y2="40" stroke="rgba(255,255,255,0.25)" stroke-width="1.5"/>
        <ellipse cx="72" cy="48" rx="6" ry="3.5" fill="rgba(255,255,255,0.5)" transform="rotate(-20 72 48)"/>
        <ellipse cx="72" cy="60" rx="6" ry="3.5" fill="rgba(255,255,255,0.45)" transform="rotate(-25 72 60)"/>
        <ellipse cx="72" cy="72" rx="6" ry="3.5" fill="rgba(255,255,255,0.4)" transform="rotate(-18 72 72)"/>
        <ellipse cx="66" cy="54" rx="6" ry="3.5" fill="rgba(255,255,255,0.35)" transform="rotate(20 66 54)"/>
        <ellipse cx="66" cy="66" rx="6" ry="3.5" fill="rgba(255,255,255,0.3)" transform="rotate(22 66 66)"/>
        <path d="M90 80 Q110 65 105 45" stroke="rgba(255,255,255,0.35)" stroke-width="2" fill="none"/>
        <path d="M90 95 Q70 75 75 55" stroke="rgba(255,255,255,0.25)" stroke-width="1.5" fill="none"/>
        <circle cx="28" cy="30" r="14" fill="rgba(250,199,117,0.25)"/>
        <circle cx="28" cy="30" r="9"  fill="rgba(250,199,117,0.4)"/>
        <line x1="28" y1="10" x2="28" y2="15" stroke="rgba(250,199,117,0.5)" stroke-width="1.5" stroke-linecap="round"/>
        <line x1="28" y1="45" x2="28" y2="50" stroke="rgba(250,199,117,0.5)" stroke-width="1.5" stroke-linecap="round"/>
        <line x1="8"  y1="30" x2="13" y2="30" stroke="rgba(250,199,117,0.5)" stroke-width="1.5" stroke-linecap="round"/>
        <line x1="43" y1="30" x2="48" y2="30" stroke="rgba(250,199,117,0.5)" stroke-width="1.5" stroke-linecap="round"/>
        <line x1="14" y1="16" x2="18" y2="20" stroke="rgba(250,199,117,0.4)" stroke-width="1.5" stroke-linecap="round"/>
        <line x1="38" y1="40" x2="42" y2="44" stroke="rgba(250,199,117,0.4)" stroke-width="1.5" stroke-linecap="round"/>
        <ellipse cx="20" cy="65" rx="3" ry="4" fill="rgba(93,202,165,0.6)"/>
        <ellipse cx="30" cy="75" rx="2.5" ry="3.5" fill="rgba(93,202,165,0.5)"/>
        <ellipse cx="40" cy="60" rx="2" ry="3" fill="rgba(93,202,165,0.45)"/>
        <ellipse cx="14" cy="80" rx="2" ry="3" fill="rgba(93,202,165,0.35)"/>
        <path d="M30 120 Q60 116 100 120" stroke="rgba(255,255,255,0.2)" stroke-width="1.5" fill="none"/>
      </svg>

      <!-- ✏️ REVISI: 2025 → 2026 di pojok kiri atas -->
      <div class="hero-badge">
        <i class="ti ti-leaf" aria-hidden="true"></i>
        SATRIA DATA 2026
      </div>
      <h1>SIPEKA</h1>
      <div class="hero-sub">Sistem Pendeteksi Ketahanan Pangan</div>
      <p>Sistem prediksi berbasis K-Medoids PAM dari data BPS &amp; BMKG 2025 — masukkan data wilayah untuk mengetahui status ketahanan pangan.</p>

      <div class="hero-stats">
        <div class="hero-stat"><div class="hs-num">514</div><div class="hs-lbl">Kab/Kota</div></div>
        <div class="hero-stat"><div class="hs-num">4</div><div class="hs-lbl">Model adaptif</div></div>
        <div class="hero-stat"><div class="hs-num">IKP</div><div class="hs-lbl">Acuan Bapanas</div></div>
        <div class="hero-stat"><div class="hs-num">2025</div><div class="hs-lbl">Data terbaru</div></div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── CONTENT ───────────────────────────────────────────────────────────────────
st.markdown('<div class="content">', unsafe_allow_html=True)

# Kategori cards
st.markdown(
    """
    <div class="sec-lbl">Kategori ketahanan pangan</div>
    <div class="kat-grid">
      <div class="kat-card kat-aman">
        <div class="kat-icon-wrap ki-aman"><i class="ti ti-shield-check"></i></div>
        <div class="kat-title">Aman</div>
        <div class="kat-desc">Produksi tinggi, curah hujan optimal. Wilayah surplus pangan.</div>
      </div>
      <div class="kat-card kat-cukup">
        <div class="kat-icon-wrap ki-cukup"><i class="ti ti-shield-half"></i></div>
        <div class="kat-title">Cukup aman / waspada</div>
        <div class="kat-desc">Produksi menengah, perlu pemantauan berkala.</div>
      </div>
      <div class="kat-card kat-rawan">
        <div class="kat-icon-wrap ki-rawan"><i class="ti ti-shield-exclamation"></i></div>
        <div class="kat-title">Rawan pangan</div>
        <div class="kat-desc">Produksi rendah atau iklim ekstrem. Perlu intervensi segera.</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── INPUT FORM ────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="sec-lbl">Input data wilayah</div>
    <div class="form-card">
      <div class="form-title">Masukkan data kabupaten/kota</div>
      <div class="form-sub">Produksi padi dan curah hujan wajib diisi. Luas panen dan suhu bersifat opsional.</div>
      <div class="info-box">
        <i class="ti ti-bulb"></i>
        <span>Sistem otomatis memilih Model 1–4 sesuai kelengkapan data yang kamu isi.</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)
with col1:
    produksi = st.number_input(
        "🌾 Produksi padi (ton) *wajib*",
        min_value=0.0, value=165764.0, step=1.0, format="%.0f",
    )
    luas_panen_raw = st.number_input(
        "🗺️ Luas panen (ha) — opsional  [kosongkan = 0]",
        min_value=0.0, value=0.0, step=1.0, format="%.0f",
    )
with col2:
    curah_hujan = st.number_input(
        "🌧️ Curah hujan (mm) *wajib*",
        min_value=0.0, value=2491.0, step=1.0, format="%.0f",
    )
    suhu_raw = st.number_input(
        "🌡️ Suhu rata-rata (°C) — opsional  [kosongkan = 0]",
        min_value=0.0, value=0.0, step=0.1, format="%.1f",
    )

luas_panen = luas_panen_raw if luas_panen_raw > 0 else None
suhu       = suhu_raw       if suhu_raw > 0       else None

model_num, model_desc = get_model(luas_panen is not None, suhu is not None)

# Active model chips
chips_html = ""
for m, lbl in [(4, "semua variabel"), (2, "+ luas panen"), (3, "+ suhu"), (1, "2 var wajib")]:
    active = "active" if m == model_num else ""
    chips_html += f'<div class="mchip {active}"><div class="mchip-label">Model {m}</div><div class="mchip-sub">{lbl}</div></div>'

st.markdown(
    f"""
    <div style="font-size:11px;color:var(--ts);margin:8px 0 4px;font-weight:500">Model aktif</div>
    <div class="model-row">{chips_html}</div>
    """,
    unsafe_allow_html=True,
)

# Detect button
if st.button("🔍  Deteksi status ketahanan pangan", use_container_width=True):
    st.session_state.show_result = True

# ── RESULT ────────────────────────────────────────────────────────────────────
if st.session_state.show_result:
    status = classify(produksi, curah_hujan, luas_panen, suhu)

    if status == "Aman":
        wrap_cls, model_cls, icon_cls, hib_cls, dot_cls = (
            "h-aman", "hm-aman", "ti-shield-check hib-aman", "hib-aman", "cd-aman"
        )
        icon_color = "#1d9e75"
        check_icon = "ti-circle-check"
        ciri = [
            "Produksi padi dan curah hujan berada pada kisaran optimal untuk produktivitas tinggi",
            "Wilayah berpotensi menjadi pemasok pangan bagi daerah sekitar",
            "Kondisi pertanian relatif stabil dan tidak rentan terhadap fluktuasi iklim ringan",
        ]
        saran = (
            "Pertahankan cara bertani yang sudah berjalan. Hasil panen yang lebih bisa dijual "
            "atau disimpan sebagai cadangan. Coba tanam jenis tanaman lain selain padi supaya "
            "penghasilan tidak bergantung satu komoditas saja."
        )
    elif status == "Cukup Aman":
        wrap_cls, model_cls, icon_cls, hib_cls, dot_cls = (
            "h-cukup", "hm-cukup", "ti-shield-half hib-cukup", "hib-cukup", "cd-cukup"
        )
        icon_color = "#b45309"
        check_icon = "ti-alert-circle"
        ciri = [
            "Produksi padi cukup namun masih perlu peningkatan efisiensi lahan",
            "Curah hujan bervariasi — perlu irigasi tambahan di musim kering",
            "Perlu pemantauan rutin agar tidak merosot ke kategori rawan",
        ]
        saran = (
            "Tingkatkan penggunaan pupuk berimbang dan varietas unggul. Pantau curah hujan "
            "secara berkala. Bangun cadangan pangan desa untuk mengantisipasi musim paceklik."
        )
    else:
        wrap_cls, model_cls, icon_cls, hib_cls, dot_cls = (
            "h-rawan", "hm-rawan", "ti-shield-exclamation hib-rawan", "hib-rawan", "cd-rawan"
        )
        icon_color = "#c2410c"
        check_icon = "ti-alert-triangle"
        ciri = [
            "Produksi padi rendah — jauh di bawah kebutuhan konsumsi lokal",
            "Curah hujan ekstrem (terlalu tinggi atau terlalu rendah) mengganggu pertanian",
            "Wilayah membutuhkan intervensi segera dari pemerintah daerah maupun pusat",
        ]
        saran = (
            "Segera lakukan distribusi bantuan pangan. Identifikasi lahan terlantar untuk "
            "diberdayakan. Koordinasi dengan Bapanas dan Bulog untuk penyaluran cadangan pangan "
            "pemerintah ke wilayah ini."
        )

    luas_disp = f"{int(luas_panen):,}".replace(",", ".") + " ha" if luas_panen else "—"
    suhu_disp  = f"{suhu} °C" if suhu else "—"

    ciri_html = "".join(
        f'<div class="ciri-item"><div class="ciri-dot {dot_cls}"></div>{c}</div>'
        for c in ciri
    )

    st.markdown(
        f"""
        <div class="sec-lbl">Hasil deteksi</div>
        <div class="hasil-wrap {wrap_cls}">
          <div class="hasil-top">
            <div>
              <div class="hasil-model {model_cls}">MODEL {model_num} · {model_desc.upper()}</div>
              <div class="hasil-title">
                <i class="ti {check_icon}" style="color:{icon_color};font-size:22px;vertical-align:-3px;margin-right:6px"></i>
                {status}
              </div>
            </div>
            <div class="hasil-icon-box {hib_cls}">
              <i class="ti {icon_cls.split()[0]}"></i>
            </div>
          </div>

          <div class="recap-grid">
            <div class="recap-chip"><div class="rc-lbl">Produksi padi</div><div class="rc-val">{int(produksi):,} ton</div></div>
            <div class="recap-chip"><div class="rc-lbl">Curah hujan</div><div class="rc-val">{int(curah_hujan):,} mm</div></div>
            <div class="recap-chip"><div class="rc-lbl">Luas panen</div><div class="rc-val">{luas_disp}</div></div>
            <div class="recap-chip"><div class="rc-lbl">Suhu rata-rata</div><div class="rc-val">{suhu_disp}</div></div>
          </div>

          <div class="ciri-list">
            <div class="ciri-title">Karakteristik klaster ini</div>
            {ciri_html}
          </div>

          <div class="saran-box">
            <div class="saran-lbl">SARAN UNTUK PETANI &amp; PEMERINTAH DAERAH</div>
            <div class="saran-text">{saran}</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="footer">
      SIPEKA &nbsp;·&nbsp; Satria Data 2026 &nbsp;·&nbsp; Universitas Syiah Kuala<br>
      Metode: K-Medoids PAM &nbsp;·&nbsp; Evaluasi: Silhouette Score &amp; Davies-Bouldin Index
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("</div></div>", unsafe_allow_html=True)
