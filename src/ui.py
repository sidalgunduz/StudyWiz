import streamlit as st


def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    * {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: #f3f7ff;
        color: #0f172a;
    }

    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 2rem;
        max-width: 1380px;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        visibility: hidden;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e2e8f0;
    }

    .sidebar-logo {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 12px 4px 20px 4px;
        margin-bottom: 18px;
        border-bottom: 1px solid #e2e8f0;
    }

    .sidebar-logo-icon {
        width: 48px;
        height: 48px;
        background: linear-gradient(135deg, #2563eb, #0ea5e9);
        color: white;
        border-radius: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 25px;
        box-shadow: 0 10px 25px rgba(37,99,235,0.25);
    }

    .sidebar-title {
        font-size: 28px;
        font-weight: 900;
        color: #1d4ed8;
        line-height: 1;
    }

    .sidebar-subtitle {
        font-size: 12px;
        color: #64748b;
        margin-top: 5px;
    }

    .nav-item-active {
        background: #eff6ff;
        color: #1d4ed8;
        border-left: 4px solid #2563eb;
        border-radius: 12px;
        padding: 12px 14px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .nav-item {
        color: #334155;
        border-radius: 12px;
        padding: 12px 14px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .sidebar-section {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 16px;
        margin-top: 18px;
        box-shadow: 0 8px 22px rgba(15, 23, 42, 0.04);
    }

    .sidebar-section-title {
        font-size: 15px;
        font-weight: 900;
        color: #0f172a;
        margin-bottom: 12px;
    }

    .sidebar-small {
        font-size: 13px;
        color: #64748b;
        line-height: 1.55;
    }

    .status-pill {
        display: inline-block;
        background: #dcfce7;
        color: #15803d;
        border-radius: 999px;
        padding: 5px 10px;
        font-size: 12px;
        font-weight: 800;
        margin-left: 8px;
    }

    /* Hero */
    .studywiz-hero {
        background: linear-gradient(135deg, #0f3a9e 0%, #2563eb 55%, #0ea5e9 100%);
        padding: 34px 40px;
        border-radius: 24px;
        color: white;
        margin-bottom: 22px;
        box-shadow: 0 18px 42px rgba(37, 99, 235, 0.30);
        position: relative;
        overflow: hidden;
    }

    .studywiz-hero::after {
        content: "";
        position: absolute;
        right: -70px;
        top: -85px;
        width: 270px;
        height: 270px;
        background: rgba(255,255,255,0.13);
        border-radius: 999px;
    }

    .studywiz-badge {
        display: inline-block;
        background: rgba(255,255,255,0.16);
        padding: 8px 15px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 800;
        margin-bottom: 15px;
        border: 1px solid rgba(255,255,255,0.28);
    }

    .studywiz-title-row {
        display: flex;
        align-items: center;
        gap: 16px;
        position: relative;
        z-index: 2;
    }

    .studywiz-hero-icon {
        width: 60px;
        height: 60px;
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.28);
        border-radius: 18px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 34px;
    }

    .studywiz-title {
        font-size: 46px;
        font-weight: 900;
        letter-spacing: -1px;
        margin: 0;
    }

    .studywiz-subtitle {
        font-size: 17px;
        line-height: 1.65;
        opacity: 0.96;
        max-width: 780px;
        margin-top: 14px;
        position: relative;
        z-index: 2;
    }

    .hero-chip {
        position: absolute;
        right: 38px;
        top: 54px;
        background: rgba(255,255,255,0.14);
        border: 1px solid rgba(255,255,255,0.25);
        border-radius: 999px;
        padding: 12px 18px;
        font-size: 14px;
        font-weight: 800;
        z-index: 3;
    }

    /* Upload */
    .upload-card {
        background: #ffffff;
        border: 1px dashed #93c5fd;
        border-radius: 20px;
        padding: 24px;
        min-height: 145px;
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
    }

    .upload-title {
        font-size: 20px;
        font-weight: 900;
        color: #0f172a;
        margin-bottom: 7px;
    }

    .upload-desc {
        color: #64748b;
        font-size: 14px;
        margin-bottom: 12px;
    }

    .file-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 20px;
        padding: 20px;
        min-height: 145px;
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
    }

    .file-card-title {
        font-size: 14px;
        font-weight: 900;
        color: #334155;
        margin-bottom: 14px;
    }

    .file-row {
        display: flex;
        align-items: center;
        gap: 14px;
    }

    .file-icon {
        width: 46px;
        height: 46px;
        border-radius: 14px;
        background: #fee2e2;
        color: #dc2626;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 900;
        font-size: 13px;
    }

    .file-name {
        font-size: 15px;
        font-weight: 900;
        color: #0f172a;
    }

    .file-meta {
        color: #64748b;
        font-size: 13px;
        margin-top: 4px;
    }

    .file-status {
        margin-left: auto;
        background: #dcfce7;
        color: #15803d;
        border-radius: 999px;
        padding: 7px 12px;
        font-size: 12px;
        font-weight: 900;
    }

    /* Metric cards */
.metric-card {
    background: #ffffff;
    border-radius: 20px;
    padding: 18px 20px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
    height: 118px;
    min-height: 118px;
    max-height: 118px;
    display: flex;
    align-items: center;
    gap: 16px;
    overflow: hidden;
    transition: all 0.2s ease;
}

.metric-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 16px 30px rgba(15, 23, 42, 0.10);
}

.metric-icon {
    width: 54px;
    height: 54px;
    min-width: 54px;
    min-height: 54px;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 25px;
    flex-shrink: 0;
}

.metric-icon-blue {
    background: #dbeafe;
    color: #1d4ed8;
}

.metric-icon-green {
    background: #dcfce7;
    color: #15803d;
}

.metric-icon-purple {
    background: #ede9fe;
    color: #7c3aed;
}

.metric-icon-orange {
    background: #ffedd5;
    color: #ea580c;
}

.metric-label {
    color: #334155;
    font-size: 13px;
    font-weight: 900;
    margin-bottom: 4px;
    white-space: nowrap;
}

.metric-value {
    color: #0f172a;
    font-size: 34px;
    font-weight: 900;
    line-height: 1;
}

.metric-desc {
    color: #64748b;
    font-size: 12px;
    margin-top: 6px;
    line-height: 1.25;
    height: 16px;
    overflow: hidden;
    white-space: nowrap;
}

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background: #ffffff;
        padding: 9px;
        border-radius: 20px 20px 0 0;
        gap: 8px;
        border: 1px solid #e2e8f0;
        border-bottom: none;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.04);
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 13px;
        padding: 11px 18px;
        font-weight: 900;
        color: #334155;
    }

    .stTabs [aria-selected="true"] {
        background: #eff6ff !important;
        color: #1d4ed8 !important;
        border-bottom: 3px solid #2563eb;
    }

    /* Panels */
    .panel-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 0 0 22px 22px;
        padding: 24px;
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
        margin-bottom: 18px;
    }

    .panel-title {
        font-size: 22px;
        font-weight: 900;
        color: #0f172a;
        margin-bottom: 7px;
    }

    .panel-desc {
        font-size: 14px;
        color: #64748b;
        line-height: 1.6;
    }

    .workspace-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 20px;
        padding: 22px;
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
        min-height: 360px;
    }

    .quiz-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 20px;
        padding: 22px;
        margin-bottom: 18px;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.06);
    }

    .stButton > button {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        color: white !important;
        border: none;
        border-radius: 13px;
        padding: 0.7rem 1.3rem;
        font-weight: 900;
        box-shadow: 0 8px 18px rgba(37, 99, 235, 0.25);
        transition: 0.2s ease-in-out;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%);
        color: white !important;
    }

    textarea, input {
        border-radius: 14px !important;
    }

    div[data-baseweb="select"] > div {
        border-radius: 14px;
    }

    .stRadio > div {
        background: #f8fafc;
        padding: 14px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
    }

    div[data-testid="stAlert"] {
        border-radius: 16px;
    }

    div[data-testid="stMetric"] {
        background: #ffffff;
        padding: 18px;
        border-radius: 18px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.06);
    }

    .footer-line {
        color: #64748b;
        font-size: 13px;
        text-align: center;
        padding: 18px;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)


def render_sidebar_logo():
    st.markdown("""
    <div class="sidebar-logo">
        <div class="sidebar-logo-icon">📘</div>
        <div>
            <div class="sidebar-title">StudyWiz</div>
            <div class="sidebar-subtitle">Akıllı PDF Ders Asistanı</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar_nav():
    st.markdown("""
    <div class="nav-item-active">🏠 Ana Sayfa</div>
    <div class="nav-item">📁 Belgelerim</div>
    <div class="nav-item">💬 Soru-Cevap Geçmişi</div>
    <div class="nav-item">⭐ Favorilerim</div>
    <div class="nav-item">📝 Notlarım</div>
    """, unsafe_allow_html=True)


def render_hero():
    st.markdown("""
    <div class="studywiz-hero">
        <div class="studywiz-badge">✨ NLP • OCR • Embedding • LLM</div>
        <div class="hero-chip">✨ NLP • OCR • Embedding • LLM</div>
        <div class="studywiz-title-row">
            <div class="studywiz-hero-icon">📘</div>
            <div class="studywiz-title">StudyWiz</div>
        </div>
        <div class="studywiz-subtitle">
            PDF ders notlarınızı analiz eden, görsel sayfalarda OCR kullanan,
            özet çıkaran, soru-cevap yapan ve sınavlara hazırlayan akıllı asistanınız.
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_upload_card():
    st.markdown("""
    <div class="upload-card">
        <div class="upload-title">PDF dosyanızı yükleyin veya sürükleyip bırakın</div>
        <div class="upload-desc">Maks. 200MB · PDF · OCR destekli</div>
    </div>
    """, unsafe_allow_html=True)


def render_file_card(file_name, file_size_text, page_count=None):
    page_text = f" · {page_count} sayfa" if page_count else ""
    st.markdown(f"""
    <div class="file-card">
        <div class="file-card-title">Son Yüklenen Dosya</div>
        <div class="file-row">
            <div class="file-icon">PDF</div>
            <div>
                <div class="file-name">{file_name}</div>
                <div class="file-meta">{file_size_text}{page_text}</div>
            </div>
            <div class="file-status">İşleme tamamlandı</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_empty_file_card():
    st.markdown("""
    <div class="file-card">
        <div class="file-card-title">Son Yüklenen Dosya</div>
        <div class="sidebar-small">Henüz bir PDF yüklenmedi.</div>
    </div>
    """, unsafe_allow_html=True)


def render_metric_card(icon, label, value, desc, color_class):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon {color_class}">{icon}</div>
        <div>
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-desc">{desc}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_panel(title, desc):
    st.markdown(f"""
    <div class="panel-card">
        <div class="panel-title">{title}</div>
        <div class="panel-desc">{desc}</div>
    </div>
    """, unsafe_allow_html=True)


def render_footer():
    st.markdown("""
    <div class="footer-line">
        © 2026 StudyWiz · OCR + Embedding + FAISS + Gemini LLM tabanlı PDF Ders Asistanı
    </div>
    """, unsafe_allow_html=True)