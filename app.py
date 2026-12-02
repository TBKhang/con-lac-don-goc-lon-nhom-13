from __future__ import annotations

import io
import math
import re
import unicodedata
from typing import Any

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# ============================================================================
# 1. CAU HINH TRANG VA NHAN DIEN DU AN
# ============================================================================
APP_TITLE = "Con lắc đơn góc lớn | Nhóm 13"
COURSE_NAME = "Tin học Vật lý Kỹ thuật"
GROUP_NAME = "Nhóm 13"

st.set_page_config(
    page_title=f"{APP_TITLE} · {COURSE_NAME}",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Giao dien dong nhat: font Be Vietnam Pro, fallback Segoe UI/Arial.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

    :root {
        --navy: #102846;
        --blue: #1769a6;
        --blue-dark: #125487;
        --blue-soft: #eaf3fb;
        --ink: #182b43;
        --muted: #62748a;
        --line: #e0e8f1;
        --canvas: #f3f6fa;
        --green: #16856b;
    }

    /* Chỉ đặt font cho vùng văn bản và điều khiển; không ép font lên span/div toàn cục.
       Streamlit dùng Material Symbols trong span để vẽ biểu tượng mũi tên.
       Ghi đè font toàn cục sẽ làm lộ chữ ligature như arrow_drop_down và gây chồng chữ. */
    html, body, .stApp,
    [data-testid="stAppViewContainer"], [data-testid="stMain"],
    [data-testid="stMarkdownContainer"], [data-testid="stWidgetLabel"],
    .stApp p, .stApp li, .stApp label, .stApp input,
    .stApp textarea, .stApp select, .stApp button {
        font-family: "Be Vietnam Pro", "Segoe UI", Arial, sans-serif !important;
    }
    /* Giữ nguyên font biểu tượng Material của Streamlit */
    .material-icons, .material-icons-outlined, .material-symbols-rounded,
    .material-symbols-outlined, [data-testid="stExpander"] svg {
        font-family: inherit;
    }
    html, body { overflow-y: auto !important; scroll-behavior: smooth; }
    .stApp { background: var(--canvas); overflow: visible !important; }
    [data-testid="stAppViewContainer"] { overflow: visible !important; }
    [data-testid="stMain"] { overflow: visible !important; }
    [data-testid="stHeader"] {
        background: rgba(243,246,250,.98) !important;
        height: 2.8rem;
    }
    [data-testid="stToolbar"] { right: 1rem; }
    .block-container {
        max-width: 1480px !important;
        padding-top: 2.35rem !important;
        padding-bottom: 3.5rem !important;
        padding-left: clamp(1rem, 3vw, 2.6rem) !important;
        padding-right: clamp(1rem, 3vw, 2.6rem) !important;
    }

    h1, h2, h3, h4, p, li { color: var(--ink); }
    h1, h2, h3 { letter-spacing: -.025em; }
    [data-testid="stMarkdownContainer"] p { line-height: 1.68; }

    /* Thanh dieu huong */
    [data-testid="stSidebar"] {
        background: var(--navy) !important;
        border-right: 1px solid rgba(255,255,255,.08);
    }
    [data-testid="stSidebar"] * { color: #edf4ff; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #c5d4e7 !important;
    }
    [data-testid="stSidebar"] .stButton button {
        width: 100%;
        min-height: 2.75rem;
        text-align: left;
        border-radius: 11px;
        background: rgba(255,255,255,.065);
        border: 1px solid rgba(255,255,255,.09);
        color: #eef5ff !important;
        font-weight: 600;
        padding: .55rem .85rem;
    }
    [data-testid="stSidebar"] .stButton button:hover {
        background: rgba(67,145,222,.22);
        border-color: rgba(133,190,245,.6);
        color: #ffffff !important;
    }
    [data-testid="stSidebar"] [data-testid="stProgressBar"] > div > div {
        background: #50a1e3 !important;
    }
    .sidebar-brand {
        padding: 12px 5px 20px 5px;
        border-bottom: 1px solid rgba(255,255,255,.13);
        margin-bottom: 18px;
    }
    .sidebar-brand-main { font-size: 1.52rem; line-height: 1.35; font-weight: 800; color: #fff; }
    .sidebar-brand-sub { margin-top: 7px; color: #c0d1e5; font-size: .78rem; line-height: 1.55; }
    .sidebar-section {
        color: #91b4d8; font-size: .72rem; font-weight: 800;
        letter-spacing: .12em; margin: 15px 0 8px 3px;
    }
    .sidebar-note {
        color: #bdcde0; font-size: .76rem; line-height: 1.7;
        background: rgba(255,255,255,.055); border: 1px solid rgba(255,255,255,.09);
        border-radius: 11px; padding: 11px 12px;
    }

    /* Nut bam: dam bao chu trang, ro rang, khong bi chim */
    div.stButton > button,
    div.stFormSubmitButton > button,
    div.stDownloadButton > button {
        border-radius: 11px !important;
        min-height: 2.75rem !important;
        font-size: .92rem !important;
        font-weight: 700 !important;
        line-height: 1.35 !important;
        white-space: normal !important;
        padding: .62rem 1rem !important;
        transition: background .18s ease, border-color .18s ease, transform .18s ease;
    }
    div.stButton > button[kind="primary"],
    div.stFormSubmitButton > button[kind="primary"],
    div.stDownloadButton > button[kind="primary"],
    [data-testid="stBaseButton-primary"] {
        background: var(--blue) !important;
        border: 1px solid var(--blue) !important;
        color: #ffffff !important;
    }
    div.stButton > button[kind="primary"] *,
    div.stFormSubmitButton > button[kind="primary"] *,
    [data-testid="stBaseButton-primary"] * {
        color: #ffffff !important;
        opacity: 1 !important;
    }
    div.stButton > button[kind="primary"]:hover,
    div.stFormSubmitButton > button[kind="primary"]:hover,
    [data-testid="stBaseButton-primary"]:hover {
        background: var(--blue-dark) !important;
        border-color: var(--blue-dark) !important;
        color: #ffffff !important;
        transform: translateY(-1px);
    }
    div.stButton > button:not([kind="primary"]),
    div.stDownloadButton > button:not([kind="primary"]) {
        color: #24415e !important;
        border: 1px solid #cfdae7 !important;
        background: #ffffff !important;
    }
    div.stButton > button:not([kind="primary"]):hover,
    div.stDownloadButton > button:not([kind="primary"]):hover {
        border-color: #7faed7 !important;
        color: var(--blue-dark) !important;
        background: #f7fbff !important;
    }
    /* Điều hướng trong thanh bên luôn dùng nền tối và chữ sáng, không bị quy tắc nút chung ghi đè */
    [data-testid="stSidebar"] div.stButton > button:not([kind="primary"]) {
        background: rgba(255,255,255,.075) !important;
        border: 1px solid rgba(255,255,255,.16) !important;
        color: #f4f8ff !important;
    }
    [data-testid="stSidebar"] div.stButton > button:not([kind="primary"]):hover {
        background: rgba(67,145,222,.24) !important;
        border-color: rgba(170,210,248,.7) !important;
        color: #ffffff !important;
    }
    [data-testid="stSidebar"] div.stButton > button:not([kind="primary"]) p {
        color: inherit !important;
    }

    /* Tiêu đề vùng mở rộng: giữ căn hàng ổn định, tránh chữ biểu tượng chen vào tiêu đề */
    [data-testid="stExpander"] summary {
        display: flex !important;
        align-items: center !important;
        gap: .55rem !important;
        min-height: 2.8rem;
        color: var(--ink) !important;
        font-family: "Be Vietnam Pro", "Segoe UI", Arial, sans-serif !important;
        font-weight: 700 !important;
    }
    [data-testid="stExpander"] summary p {
        margin: 0 !important;
        line-height: 1.45 !important;
    }

    /* Cac khoi noi dung */
    .masthead {
        display: flex; justify-content: space-between; align-items: center;
        gap: 14px; flex-wrap: wrap; margin: 0 0 18px 0;
        padding: 2px 0 13px 0; border-bottom: 1px solid var(--line);
    }
    .masthead-brand { color: var(--navy); font-weight: 800; font-size: .9rem; letter-spacing: .025em; }
    .masthead-meta { color: #687d94; font-size: .77rem; font-weight: 600; }
    .hero {
        padding: clamp(26px, 4vw, 48px);
        border-radius: 22px;
        background: linear-gradient(118deg, #102b50 0%, #174c7d 58%, #2779ad 100%);
        color: #fff; margin: 8px 0 25px 0;
        box-shadow: 0 14px 34px rgba(18,55,94,.14);
        overflow: hidden;
    }
    .hero * { color: #fff !important; }
    .hero-kicker {
        display: inline-block; padding: 7px 12px; border-radius: 999px;
        background: rgba(255,255,255,.13); border: 1px solid rgba(255,255,255,.22);
        font-size: .75rem; font-weight: 800; letter-spacing: .06em;
    }
    .hero h1 { font-size: clamp(1.9rem, 4vw, 2.8rem); line-height: 1.2; margin: 18px 0 12px 0; }
    .hero p { max-width: 900px; color: #e2eef9 !important; font-size: 1rem; line-height: 1.8; margin-bottom: 0; }
    .hero-meta { margin-top: 20px; display: flex; flex-wrap: wrap; gap: 8px; }
    .hero-meta span { display:inline-block; border:1px solid rgba(255,255,255,.25); background:rgba(255,255,255,.09); border-radius:999px; padding:6px 10px; font-size:.77rem; font-weight:600; }

    .section-kicker { color: var(--blue); font-weight: 800; letter-spacing: .10em; font-size: .72rem; text-transform: uppercase; }
    .section-title { margin: 4px 0 5px 0; color: var(--navy); font-size: clamp(1.35rem, 2vw, 1.75rem); font-weight: 800; line-height: 1.3; }
    .section-subtitle { color: var(--muted); margin: 0 0 19px 0; font-size: .91rem; line-height: 1.65; }
    .info-card, .soft-panel, .metric-card, .formula-panel {
        background: #fff; border: 1px solid var(--line); border-radius: 16px;
        box-shadow: 0 4px 16px rgba(20,48,78,.045);
    }
    .info-card { height:100%; padding:20px; }
    .info-card h3 { margin: 8px 0 8px 0; color: var(--navy); font-size: 1.02rem; }
    .info-card p { color: var(--muted); margin: 0; font-size: .88rem; line-height: 1.68; }
    .step-chip { display:inline-block; padding:6px 10px; border-radius:999px; background:var(--blue-soft); color:var(--blue-dark); font-weight:800; font-size:.73rem; }
    .soft-panel { padding:19px 21px; }
    .formula-panel { padding:16px 19px; margin:10px 0 15px 0; background:#f0f6fc; border-color:#d8e7f5; }
    .note-box, .success-box, .warning-box {
        padding: 13px 16px; border-radius: 0 11px 11px 0; margin: 10px 0 16px 0;
        line-height: 1.7; font-size: .88rem;
    }
    .note-box { border-left:4px solid #3986be; background:#edf5fc; color:#38536e; }
    .success-box { border-left:4px solid #1d9a72; background:#eef8f4; color:#315f50; }
    .warning-box { border-left:4px solid #d69b31; background:#fff8e9; color:#725521; }
    .metric-card { padding:16px 17px; min-height:122px; }
    .metric-label { color:#677b91; font-size:.79rem; font-weight:700; margin-bottom:8px; }
    .metric-value { color:#183858; font-size:1.48rem; font-weight:800; line-height:1.25; overflow-wrap:anywhere; }
    .metric-help { color:#8191a3; font-size:.73rem; line-height:1.45; margin-top:7px; }
    .small-muted { color:#7e8fa2; font-size:.8rem; line-height:1.55; }
    .navigation-footer {
        border-top: 1px solid var(--line); margin-top: 28px; padding-top: 18px;
    }
    .optional-banner {
        border:1px solid #d8e5f2; border-radius:12px; background:#f7fafe;
        padding:11px 14px; color:#526c86; font-size:.82rem; line-height:1.6;
    }
    .animation-caption { color:#6d7f92; font-size:.8rem; margin-top:-5px; }
    [data-testid="stExpander"] { background:#fff; border:1px solid var(--line); border-radius:12px; }
    [data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:12px; overflow:hidden; }
    [data-testid="stNumberInput"] input { border-radius:9px; }
    [data-testid="stSlider"] { padding-top:.1rem; }
    hr { border-color: var(--line) !important; }

    @media (max-width: 850px) {
        .block-container { padding-top: 1.6rem !important; }
        .hero { padding: 25px 21px; }
        .masthead { align-items:flex-start; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================================
# 2. MO HINH VAT LY VA THUAT TOAN RUNGE-KUTTA BAC 4
# ============================================================================
def complete_elliptic_k_agm(parameter_m: float) -> float:
    """Tich phan elliptic day du K(m), tinh bang thuat toan AGM."""
    if not 0 <= parameter_m < 1:
        raise ValueError("Tham số elliptic phải thuộc [0, 1).")
    a = 1.0
    b = math.sqrt(1.0 - parameter_m)
    for _ in range(100):
        a_next = 0.5 * (a + b)
        b_next = math.sqrt(a * b)
        if abs(a_next - b_next) < 1e-15:
            a = a_next
            break
        a, b = a_next, b_next
    return math.pi / (2.0 * a)


def exact_large_angle_period(length_m: float, gravity: float, theta0_rad: float) -> float:
    """Chu ky ly thuyet goc lon cho con lac duoc tha tu nghi."""
    k_squared = math.sin(theta0_rad / 2.0) ** 2
    return 4.0 * math.sqrt(length_m / gravity) * complete_elliptic_k_agm(k_squared)


def pendulum_rhs(theta: float, omega: float, gravity: float, length_m: float) -> tuple[float, float]:
    """He bac nhat tu phuong trinh theta'' + (g/L)sin(theta) = 0."""
    return omega, -(gravity / length_m) * math.sin(theta)


def rk4_simulation(
    length_m: float,
    theta0_deg: float,
    gravity: float,
    cycles: int,
    steps_per_period: int,
) -> dict[str, Any]:
    """Giai phuong trinh con lac goc lon bang RK4, khong dung xap xi goc nho."""
    if not 0.05 <= length_m <= 100:
        raise ValueError("Chiều dài dây L phải nằm trong khoảng 0,05–100 m.")
    if not 0.01 <= gravity <= 30:
        raise ValueError("Gia tốc trọng trường g phải nằm trong khoảng 0,01–30 m/s².")
    if not 0.1 <= abs(theta0_deg) < 179.9:
        raise ValueError("Góc ban đầu phải thỏa mãn 0,1° ≤ |θ₀| < 179,9°.")
    if not 1 <= cycles <= 10:
        raise ValueError("Số chu kỳ mô phỏng phải từ 1 đến 10.")
    if not 200 <= steps_per_period <= 10000:
        raise ValueError("Số bước RK4 trên mỗi chu kỳ phải từ 200 đến 10.000.")

    theta0 = math.radians(theta0_deg)
    omega_small = math.sqrt(gravity / length_m)
    small_period = 2.0 * math.pi / omega_small
    exact_period = exact_large_angle_period(length_m, gravity, theta0)

    total_steps = int(cycles * steps_per_period)
    total_time = cycles * exact_period
    dt = total_time / total_steps
    time = np.linspace(0.0, total_time, total_steps + 1)
    theta = np.empty(total_steps + 1, dtype=float)
    omega = np.empty(total_steps + 1, dtype=float)
    theta[0] = theta0
    omega[0] = 0.0  # Dieu kien tha tu nghi.

    for index in range(total_steps):
        th, om = float(theta[index]), float(omega[index])
        k1_th, k1_om = pendulum_rhs(th, om, gravity, length_m)
        k2_th, k2_om = pendulum_rhs(
            th + 0.5 * dt * k1_th, om + 0.5 * dt * k1_om, gravity, length_m
        )
        k3_th, k3_om = pendulum_rhs(
            th + 0.5 * dt * k2_th, om + 0.5 * dt * k2_om, gravity, length_m
        )
        k4_th, k4_om = pendulum_rhs(
            th + dt * k3_th, om + dt * k3_om, gravity, length_m
        )
        theta[index + 1] = th + (dt / 6.0) * (k1_th + 2*k2_th + 2*k3_th + k4_th)
        omega[index + 1] = om + (dt / 6.0) * (k1_om + 2*k2_om + 2*k3_om + k4_om)

    theta_small = theta0 * np.cos(omega_small * time)
    delta_theta = theta - theta_small
    zero_crossings: list[float] = []
    for index in range(len(theta) - 1):
        y1, y2 = float(theta[index]), float(theta[index + 1])
        if y1 == 0.0:
            zero_crossings.append(float(time[index]))
        elif y1 * y2 < 0.0:
            fraction = abs(y1) / (abs(y1) + abs(y2))
            zero_crossings.append(float(time[index] + fraction * dt))
    period_rk4 = 2.0 * float(np.mean(np.diff(zero_crossings))) if len(zero_crossings) >= 2 else float("nan")

    kinetic = 0.5 * (length_m**2) * omega**2
    potential = gravity * length_m * (1.0 - np.cos(theta))
    energy = kinetic + potential
    energy_initial = float(energy[0])
    energy_drift_pct = float(np.max(np.abs(energy - energy_initial)) / max(abs(energy_initial), 1e-15) * 100.0)
    period_error_pct = abs(period_rk4 - exact_period) / exact_period * 100.0 if math.isfinite(period_rk4) else float("nan")
    period_difference = period_rk4 - small_period if math.isfinite(period_rk4) else float("nan")
    period_difference_pct = period_difference / small_period * 100.0 if math.isfinite(period_difference) else float("nan")

    data = pd.DataFrame({
        "time_s": time,
        "theta_RK4_rad": theta,
        "theta_RK4_deg": np.degrees(theta),
        "omega_rad_s": omega,
        "theta_small_deg": np.degrees(theta_small),
        "delta_theta_deg": np.degrees(delta_theta),
        "kinetic_J_per_kg": kinetic,
        "potential_J_per_kg": potential,
        "energy_J_per_kg": energy,
    })
    return {
        "data": data,
        "length_m": length_m,
        "theta0_deg": theta0_deg,
        "gravity": gravity,
        "cycles": cycles,
        "steps_per_period": steps_per_period,
        "total_steps": total_steps,
        "dt": dt,
        "total_time": total_time,
        "omega0": omega_small,
        "small_period": small_period,
        "exact_period": exact_period,
        "rk4_period": period_rk4,
        "period_error_pct": period_error_pct,
        "period_difference": period_difference,
        "period_difference_pct": period_difference_pct,
        "max_angle_difference_deg": float(np.max(np.abs(np.degrees(delta_theta)))),
        "max_energy_drift_pct": energy_drift_pct,
    }


# ============================================================================
# 3. CAC HAM DUNG CHO GIAO DIEN, BIEU DO VA FILE DU LIEU
# ============================================================================
def go_to(page: str) -> None:
    st.session_state.current_page = page


def metric_card(label: str, value: str, help_text: str) -> None:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div><div class="metric-help">{help_text}</div></div>',
        unsafe_allow_html=True,
    )


def section_heading(kicker: str, title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="section-kicker">{kicker}</div><div class="section-title">{title}</div>'
        f'<div class="section-subtitle">{subtitle}</div>',
        unsafe_allow_html=True,
    )


def make_sample_dataframe() -> pd.DataFrame:
    return pd.DataFrame([
        {"Chiều dài dây L (m)": 1.0, "Góc lệch ban đầu θ₀ (độ)": 5, "Gia tốc trọng trường g (m/s²)": 9.81, "Số chu kỳ": 3, "Số bước RK4 trên mỗi chu kỳ": 2000},
        {"Chiều dài dây L (m)": 1.0, "Góc lệch ban đầu θ₀ (độ)": 30, "Gia tốc trọng trường g (m/s²)": 9.81, "Số chu kỳ": 3, "Số bước RK4 trên mỗi chu kỳ": 2000},
        {"Chiều dài dây L (m)": 1.0, "Góc lệch ban đầu θ₀ (độ)": 60, "Gia tốc trọng trường g (m/s²)": 9.81, "Số chu kỳ": 3, "Số bước RK4 trên mỗi chu kỳ": 2000},
        {"Chiều dài dây L (m)": 2.0, "Góc lệch ban đầu θ₀ (độ)": 60, "Gia tốc trọng trường g (m/s²)": 9.81, "Số chu kỳ": 3, "Số bước RK4 trên mỗi chu kỳ": 2000},
    ])


def sample_csv_bytes() -> bytes:
    return make_sample_dataframe().to_csv(index=False).encode("utf-8-sig")


def normalize_column_name(name: Any) -> str:
    text = str(name).strip().lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.replace("đ", "d").replace("Đ", "d")
    text = text.replace("θ", "theta").replace("₀", "0").replace("²", "2")
    return re.sub(r"[^a-z0-9]+", "_", text).strip("_")


def read_uploaded_table(uploaded_file) -> pd.DataFrame:
    raw = uploaded_file.getvalue()
    suffix = uploaded_file.name.lower().rsplit(".", 1)[-1]
    if suffix == "xlsx":
        return pd.read_excel(io.BytesIO(raw))
    if suffix == "csv":
        return pd.read_csv(io.BytesIO(raw), sep=None, engine="python")
    if suffix == "txt":
        try:
            result = pd.read_csv(io.BytesIO(raw), sep=None, engine="python")
            if result.shape[1] == 1:
                result = pd.read_csv(io.BytesIO(raw), sep=r"[\s,;\t]+", engine="python")
            return result
        except Exception:
            return pd.read_csv(io.BytesIO(raw), sep=r"[\s,;\t]+", engine="python")
    raise ValueError("Định dạng tệp không được hỗ trợ. Vui lòng dùng CSV, TXT hoặc XLSX.")


def standardize_batch_columns(frame: pd.DataFrame) -> pd.DataFrame:
    aliases = {
        "L_m": {"l_m", "l", "length", "length_m", "chieu_dai_day", "chieu_dai_day_m", "chieu_dai_day_treo_m", "chieu_dai_day_l_m"},
        "theta0_deg": {"theta0_deg", "theta0", "theta_0", "angle_deg", "angle", "goc_ban_dau", "goc_ban_dau_do", "goc_lech_ban_dau_do", "goc_lech_ban_dau_theta0_do"},
        "g_m_s2": {"g_m_s2", "g", "gravity", "gravity_m_s2", "gia_toc_trong_truong", "gia_toc_trong_truong_m_s2", "gia_toc_trong_truong_g_m_s2"},
        "cycles": {"cycles", "num_cycles", "so_chu_ky"},
        "steps_per_period": {"steps_per_period", "steps", "so_buoc_moi_chu_ky", "so_buoc_rk4_tren_moi_chu_ky"},
    }
    normalized = {column: normalize_column_name(column) for column in frame.columns}
    rename: dict[Any, str] = {}
    for target, accepted_names in aliases.items():
        for original, normalized_name in normalized.items():
            if normalized_name in accepted_names:
                rename[original] = target
                break
    result = frame.rename(columns=rename).copy()
    required = ["L_m", "theta0_deg", "g_m_s2"]
    missing = [column for column in required if column not in result.columns]
    if missing:
        raise ValueError(
            "Tệp còn thiếu thông số bắt buộc: " + ", ".join(missing)
            + ". Hãy tải tệp mẫu để xem đúng cấu trúc dữ liệu."
        )
    if "cycles" not in result.columns:
        result["cycles"] = 3
    if "steps_per_period" not in result.columns:
        result["steps_per_period"] = 2000
    for column in ["L_m", "theta0_deg", "g_m_s2", "cycles", "steps_per_period"]:
        result[column] = pd.to_numeric(result[column], errors="coerce")
    if result[["L_m", "theta0_deg", "g_m_s2", "cycles", "steps_per_period"]].isna().any().any():
        raise ValueError("Tệp có ô trống hoặc dữ liệu không phải số. Hãy kiểm tra lại các dòng dữ liệu.")
    return result[["L_m", "theta0_deg", "g_m_s2", "cycles", "steps_per_period"]]


def run_batch(frame: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    results: list[dict[str, Any]] = []
    errors: list[str] = []
    if len(frame) > 100:
        raise ValueError("Mỗi lần xử lý tối đa 100 bộ điều kiện ban đầu.")
    for index, row in frame.iterrows():
        row_number = int(index) + 1 if isinstance(index, (int, np.integer)) else len(results) + len(errors) + 1
        try:
            result = rk4_simulation(
                float(row["L_m"]), float(row["theta0_deg"]), float(row["g_m_s2"]),
                int(row["cycles"]), int(row["steps_per_period"]),
            )
            results.append({
                "STT": row_number,
                "Chiều dài dây L (m)": result["length_m"],
                "Góc ban đầu θ₀ (°)": result["theta0_deg"],
                "Gia tốc trọng trường g (m/s²)": result["gravity"],
                "Chu kỳ góc nhỏ T₀ (s)": result["small_period"],
                "Chu kỳ RK4 (s)": result["rk4_period"],
                "Chu kỳ lý thuyết góc lớn (s)": result["exact_period"],
                "Độ tăng chu kỳ so với T₀ (%)": result["period_difference_pct"],
                "Sai số chu kỳ RK4 (%)": result["period_error_pct"],
                "Độ lệch góc lớn nhất (°)": result["max_angle_difference_deg"],
            })
        except Exception as exc:
            errors.append(f"Dòng {row_number}: {exc}")
    return pd.DataFrame(results), errors


def dataframe_to_excel(frame: pd.DataFrame) -> bytes:
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        frame.to_excel(writer, index=False, sheet_name="Ket_qua_11A")
    return output.getvalue()


def plot_layout(fig: go.Figure, height: int = 430) -> go.Figure:
    fig.update_layout(
        template="plotly_white", height=height,
        margin=dict(l=18, r=18, t=65, b=18),
        font=dict(family="Be Vietnam Pro, Segoe UI, Arial, sans-serif", color="#243a53", size=12),
        paper_bgcolor="rgba(255,255,255,0)", plot_bgcolor="#fbfdff",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        hoverlabel=dict(font=dict(family="Be Vietnam Pro, Segoe UI, Arial, sans-serif")),
    )
    fig.update_xaxes(showgrid=True, gridcolor="#e8eef5", zerolinecolor="#9aabba")
    fig.update_yaxes(showgrid=True, gridcolor="#e8eef5", zerolinecolor="#9aabba")
    return fig


def render_resettable_chart(
    fig: go.Figure,
    chart_id: str,
    *,
    height: int | None = None,
    scroll_zoom: bool = True,
    help_text: str = "Có thể phóng to bằng cách kéo chọn vùng trên biểu đồ.",
) -> None:
    """Hiển thị biểu đồ với nút khôi phục tỉ lệ; đổi key để tạo lại biểu đồ ở trạng thái ban đầu."""
    counter_key = f"chart_reset_counter_{chart_id}"
    if counter_key not in st.session_state:
        st.session_state[counter_key] = 0

    info_col, reset_col = st.columns([5, 1.45], gap="small", vertical_alignment="center")
    with info_col:
        st.caption(help_text)
    with reset_col:
        if st.button("↺ Đặt lại biểu đồ", key=f"reset_chart_{chart_id}", width="stretch"):
            st.session_state[counter_key] += 1
            st.rerun()

    config = {
        "displaylogo": False,
        "scrollZoom": scroll_zoom,
        "responsive": True,
        "modeBarButtonsToAdd": ["resetScale2d"],
    }
    if height is not None:
        fig.update_layout(height=height)
    st.plotly_chart(
        fig,
        width="stretch",
        config=config,
        key=f"plot_{chart_id}_{st.session_state[counter_key]}",
    )


def make_result_charts(result: dict[str, Any]) -> tuple[go.Figure, go.Figure, go.Figure, go.Figure]:
    data = result["data"]

    angle = go.Figure()
    angle.add_trace(go.Scatter(
        x=data["time_s"], y=data["theta_RK4_deg"], mode="lines",
        name="Nghiệm số RK4 (góc lớn)", line=dict(color="#1769a6", width=3),
        hovertemplate="Thời gian: %{x:.3f} s<br>Góc RK4: %{y:.3f}°<extra></extra>",
    ))
    angle.add_trace(go.Scatter(
        x=data["time_s"], y=data["theta_small_deg"], mode="lines",
        name="Nghiệm xấp xỉ góc nhỏ", line=dict(color="#ed8b28", width=2.5, dash="dash"),
        hovertemplate="Thời gian: %{x:.3f} s<br>Góc xấp xỉ: %{y:.3f}°<extra></extra>",
    ))
    for cycle_index in range(1, result["cycles"]):
        angle.add_vline(x=cycle_index * result["exact_period"], line_width=1, line_dash="dot", line_color="#8795a5")
    angle.update_layout(title="Góc lệch θ theo thời gian", xaxis_title="Thời gian t (s)", yaxis_title="Góc lệch θ (độ)", hovermode="x unified")
    plot_layout(angle, 455)

    delta = go.Figure()
    delta.add_trace(go.Scatter(
        x=data["time_s"], y=data["delta_theta_deg"], mode="lines",
        name="Độ chênh lệch Δθ", line=dict(color="#d64242", width=2.5),
        hovertemplate="Thời gian: %{x:.3f} s<br>Δθ: %{y:.3f}°<extra></extra>",
    ))
    delta.add_hline(y=0, line_color="#64748b", line_width=1)
    delta.update_layout(title="Độ chênh lệch giữa hai nghiệm", xaxis_title="Thời gian t (s)", yaxis_title="Δθ = θRK4 − θgóc nhỏ (độ)")
    plot_layout(delta, 340)

    phase = go.Figure()
    phase.add_trace(go.Scatter(
        x=data["theta_RK4_deg"], y=data["omega_rad_s"], mode="lines",
        name="Quỹ đạo pha", line=dict(color="#29866e", width=2.5),
        hovertemplate="Góc lệch: %{x:.2f}°<br>Vận tốc góc: %{y:.3f} rad/s<extra></extra>",
    ))
    phase.add_trace(go.Scatter(
        x=[data["theta_RK4_deg"].iloc[0]], y=[data["omega_rad_s"].iloc[0]], mode="markers",
        name="Trạng thái ban đầu", marker=dict(size=10, color="#16a36f"),
    ))
    phase.update_layout(title="Giản đồ pha ω theo θ", xaxis_title="Góc lệch θ (độ)", yaxis_title="Vận tốc góc ω (rad/s)")
    plot_layout(phase, 365)

    energy = go.Figure()
    energy.add_trace(go.Scatter(x=data["time_s"], y=data["kinetic_J_per_kg"], mode="lines", name="Động năng trên một đơn vị khối lượng", line=dict(color="#e49a2b", width=2)))
    energy.add_trace(go.Scatter(x=data["time_s"], y=data["potential_J_per_kg"], mode="lines", name="Thế năng trên một đơn vị khối lượng", line=dict(color="#16a078", width=2)))
    energy.add_trace(go.Scatter(x=data["time_s"], y=data["energy_J_per_kg"], mode="lines", name="Cơ năng toàn phần", line=dict(color="#2458c6", width=2.5, dash="dash")))
    energy.update_layout(title="Sự biến thiên năng lượng theo thời gian", xaxis_title="Thời gian t (s)", yaxis_title="Năng lượng riêng (J/kg)")
    plot_layout(energy, 365)
    return angle, delta, phase, energy


def make_pendulum_animation(result: dict[str, Any]) -> go.Figure:
    """Tao hoat anh Plotly cho chuyen dong con lac, co nut Chay/Tam dung."""
    data = result["data"]
    length_m = float(result["length_m"])
    theta_values = data["theta_RK4_rad"].to_numpy()
    times = data["time_s"].to_numpy()
    # Giam so khung de hoat anh muot va khong lam trang web qua nang.
    frame_count = min(90, max(36, len(theta_values)))
    indices = np.unique(np.linspace(0, len(theta_values) - 1, frame_count).astype(int))
    frame_list = []
    for frame_number, index in enumerate(indices):
        theta_value = float(theta_values[index])
        bob_x = length_m * math.sin(theta_value)
        bob_y = -length_m * math.cos(theta_value)
        frame_list.append(go.Frame(
            name=str(frame_number),
            data=[
                go.Scatter(x=[0, bob_x], y=[0, bob_y]),
                go.Scatter(x=[bob_x], y=[bob_y]),
                go.Scatter(x=[-0.98 * length_m, -0.55 * length_m], y=[0.12 * length_m, 0.12 * length_m], text=[f"t = {times[index]:.2f} s", f"θ = {math.degrees(theta_value):.1f}°"]),
            ],
            traces=[1, 2, 4],
        ))

    initial_theta = float(theta_values[0])
    initial_x = length_m * math.sin(initial_theta)
    initial_y = -length_m * math.cos(initial_theta)
    arc_theta = np.linspace(-abs(math.radians(result["theta0_deg"])), abs(math.radians(result["theta0_deg"])), 90)
    arc_x = length_m * np.sin(arc_theta)
    arc_y = -length_m * np.cos(arc_theta)

    fig = go.Figure(
        data=[
            go.Scatter(x=arc_x, y=arc_y, mode="lines", name="Quỹ đạo vật nặng", line=dict(color="#cbd6e2", width=2, dash="dot"), hoverinfo="skip"),
            go.Scatter(x=[0, initial_x], y=[0, initial_y], mode="lines", name="Dây treo", line=dict(color="#1769a6", width=5), hoverinfo="skip"),
            go.Scatter(x=[initial_x], y=[initial_y], mode="markers", name="Vật nặng", marker=dict(size=24, color="#ed8b28", line=dict(color="#ffffff", width=2)), hovertemplate="Vật nặng<extra></extra>"),
            go.Scatter(x=[0], y=[0], mode="markers", name="Điểm treo", marker=dict(size=13, color="#173b5e", line=dict(color="#ffffff", width=2)), hoverinfo="skip"),
            go.Scatter(x=[-0.98 * length_m, -0.55 * length_m], y=[0.12 * length_m, 0.12 * length_m], mode="text", text=["t = 0.00 s", f"θ = {result['theta0_deg']:.1f}°"], textposition="middle left", textfont=dict(size=12, color="#52677f"), showlegend=False, hoverinfo="skip"),
            go.Scatter(x=[0, 0], y=[-1.12 * length_m, 0.08 * length_m], mode="lines", name="Phương thẳng đứng", line=dict(color="#93a4b8", width=1.5, dash="dash"), hoverinfo="skip"),
        ],
        frames=frame_list,
    )
    fig.update_layout(
        title="Mô phỏng chuyển động của con lắc đơn",
        xaxis=dict(title="Vị trí ngang (m)", range=[-1.22 * length_m, 1.22 * length_m], zeroline=False, showgrid=True, gridcolor="#edf1f6"),
        yaxis=dict(title="Vị trí đứng (m)", range=[-1.2 * length_m, 0.22 * length_m], scaleanchor="x", scaleratio=1, showgrid=True, gridcolor="#edf1f6"),
        template="plotly_white", height=470, margin=dict(l=20, r=20, t=75, b=25),
        font=dict(family="Be Vietnam Pro, Segoe UI, Arial, sans-serif", color="#243a53"),
        paper_bgcolor="rgba(255,255,255,0)", plot_bgcolor="#fbfdff",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        updatemenus=[{
            "type": "buttons", "showactive": False, "x": 1, "y": 1.16, "xanchor": "right", "yanchor": "top",
            "buttons": [
                {"label": "▶ Chạy chuyển động", "method": "animate", "args": [None, {"frame": {"duration": 55, "redraw": True}, "transition": {"duration": 0}, "fromcurrent": True, "mode": "immediate"}]},
                {"label": "Ⅱ Tạm dừng", "method": "animate", "args": [[None], {"frame": {"duration": 0, "redraw": False}, "mode": "immediate", "transition": {"duration": 0}}]},
            ],
        }],
        sliders=[{
            "active": 0, "x": 0.08, "y": -0.08, "len": 0.84, "currentvalue": {"prefix": "Khung chuyển động: ", "visible": True},
            "steps": [{"label": str(i + 1), "method": "animate", "args": [[str(i)], {"mode": "immediate", "frame": {"duration": 0, "redraw": True}, "transition": {"duration": 0}}]} for i in range(len(frame_list))],
        }],
    )
    return fig


# ============================================================================
# 4. BA BUOC CHINH CUA WEBSITE
# ============================================================================
def render_intro() -> None:
    st.markdown(
        f"""
        <div class="hero">
          <span class="hero-kicker">PHÒNG THÍ NGHIỆM MÔ PHỎNG VẬT LÝ · {GROUP_NAME.upper()}</span>
          <h1>Mô phỏng con lắc đơn<br>dao động góc lớn</h1>
          <p>Khảo sát chuyển động của con lắc đơn bằng phương pháp Runge–Kutta bậc 4 (RK4),
          sau đó đối chiếu nghiệm góc lớn với mô hình dao động điều hòa góc nhỏ thông qua
          hoạt ảnh chuyển động, đồ thị và các đại lượng định lượng.</p>
          <div class="hero-meta"><span>{COURSE_NAME}</span><span>{GROUP_NAME}</span><span>Bài tập 11A</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    section_heading("BƯỚC 1 / 3 · GIỚI THIỆU", "Mục tiêu và phạm vi đề tài", "Trang này giới thiệu ngắn gọn nội dung mô phỏng và hướng dẫn cách sử dụng website.")

    c1, c2, c3 = st.columns(3, gap="medium")
    cards = [
        ("MỤC TIÊU", "Khảo sát dao động góc lớn", "Tính chuyển động của con lắc đơn khi góc lệch ban đầu không còn nhỏ; xác định chu kỳ và độ sai khác so với mô hình góc nhỏ."),
        ("PHƯƠNG PHÁP", "Runge–Kutta bậc 4", "Giải số phương trình vi phân phi tuyến bằng RK4. Hàm sin(θ) được giữ nguyên, không thay bằng θ trong phép tính chính."),
        ("ĐỐI TƯỢNG", "Sinh viên và người học vật lý", "Dành cho người học muốn quan sát chuyển động, đọc hiểu các thông số và so sánh hai mô hình dao động."),
    ]
    for col, (chip, title, description) in zip([c1, c2, c3], cards):
        with col:
            st.markdown(f'<div class="info-card"><span class="step-chip">{chip}</span><h3>{title}</h3><p>{description}</p></div>', unsafe_allow_html=True)

    st.markdown("### Cơ sở lý thuyết")
    left, right = st.columns([1.1, 1], gap="large")
    with left:
        st.markdown('<div class="soft-panel">', unsafe_allow_html=True)
        st.markdown("**Phương trình vi phân của con lắc góc lớn**")
        st.latex(r"\frac{d^2\theta}{dt^2}+\frac{g}{L}\sin\theta=0")
        st.markdown("**Phương trình xấp xỉ khi góc nhỏ**")
        st.latex(r"\frac{d^2\theta}{dt^2}+\frac{g}{L}\theta=0")
        st.markdown("Với điều kiện thả từ trạng thái nghỉ, nghiệm góc nhỏ là:")
        st.latex(r"\theta_{nhỏ}(t)=\theta_0\cos\left(\sqrt{\frac{g}{L}}\,t\right)")
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        st.markdown(
            """<div class="soft-panel"><h3>Những nội dung cần quan sát</h3>
            <p>• Sự thay đổi góc lệch theo thời gian của nghiệm RK4 và nghiệm góc nhỏ.</p>
            <p>• Sự khác nhau giữa chu kỳ dao động góc lớn và chu kỳ xấp xỉ góc nhỏ.</p>
            <p>• Độ chênh lệch góc, giản đồ pha và mức độ bảo toàn cơ năng trong mô hình lý tưởng.</p>
            <div class="note-box"><b>Giả thiết mô hình:</b> dây không dãn, bỏ qua lực cản và ma sát; con lắc được thả từ trạng thái nghỉ nên vận tốc góc ban đầu bằng 0 rad/s.</div>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("### Quy trình sử dụng")
    steps = st.columns(3, gap="medium")
    guide = [
        ("BƯỚC 01", "Đọc giới thiệu", "Nắm mục tiêu, phương trình và giả thiết của mô hình."),
        ("BƯỚC 02", "Thiết lập điều kiện", "Nhập chiều dài dây, góc ban đầu, gia tốc trọng trường và độ phân giải tính toán."),
        ("BƯỚC 03", "Xem kết quả", "Quan sát hoạt ảnh, đọc các chỉ số, đối chiếu đồ thị và tải dữ liệu."),
    ]
    for col, (number, title, description) in zip(steps, guide):
        with col:
            st.markdown(f'<div class="info-card"><span class="step-chip">{number}</span><h3>{title}</h3><p>{description}</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="navigation-footer"></div>', unsafe_allow_html=True)
    _, next_col = st.columns([3.5, 1.5])
    with next_col:
        if st.button("Tiếp theo: Thiết lập thông số  →", type="primary", width="stretch", key="intro_next"):
            go_to("Nhập thông số")
            st.rerun()


def render_inputs() -> None:
    # Luu gia tri mac dinh trong Session State de cac nut chon nhanh co the cap nhat goc.
    st.session_state.setdefault("input_length", 1.0)
    st.session_state.setdefault("input_theta", 60.0)
    st.session_state.setdefault("input_gravity", 9.81)
    st.session_state.setdefault("input_cycles", 3)
    st.session_state.setdefault("input_steps", 2000)
    section_heading("BƯỚC 2 / 3 · THIẾT LẬP", "Thiết lập điều kiện ban đầu", "Nhập các đại lượng vật lý và thông số tính toán. Đơn vị đã được ghi ngay trong tên trường.")
    st.markdown(
        """<div class="note-box"><b>Mục đích:</b> cung cấp điều kiện ban đầu cho phương trình vi phân để chương trình tính chuyển động của con lắc.
        Bạn không cần tự đổi độ sang radian; website sẽ tự thực hiện chuyển đổi khi tính toán.</div>""",
        unsafe_allow_html=True,
    )

    st.markdown("#### Chọn nhanh góc khảo sát")
    preset_columns = st.columns(4, gap="small")
    for preset_col, (preset_label, preset_angle) in zip(
        preset_columns,
        [("Góc nhỏ · 5°", 5.0), ("Góc trung bình · 30°", 30.0), ("Góc lớn · 60°", 60.0), ("Góc rất lớn · 90°", 90.0)],
    ):
        with preset_col:
            if st.button(preset_label, key=f"preset_angle_{int(preset_angle)}", width="stretch"):
                st.session_state.input_theta = preset_angle
                st.rerun()
    st.caption("Các nút trên chỉ điền nhanh góc ban đầu; bạn vẫn có thể tự chỉnh mọi thông số trong biểu mẫu bên dưới.")

    with st.form("pendulum_parameters", clear_on_submit=False):
        st.markdown("#### A. Các đại lượng vật lý")
        col1, col2 = st.columns(2, gap="large")
        with col1:
            length_m = st.number_input(
                "1. Chiều dài dây treo, L (m)", min_value=0.05, max_value=100.0,
                step=0.1, format="%.2f", key="input_length",
                help="Khoảng cách từ điểm treo đến tâm vật nặng. Ví dụ: nhập 1.00 nếu dây dài 1 mét.",
            )
            st.caption("Ý nghĩa: chiều dài dây ảnh hưởng trực tiếp đến chu kỳ dao động. Phạm vi: 0,05–100 m.")
            theta0_deg = st.number_input(
                "2. Góc lệch ban đầu, θ₀ (độ)", min_value=0.1, max_value=179.9,
                step=1.0, format="%.1f", key="input_theta",
                help="Góc tạo bởi dây treo và phương thẳng đứng tại thời điểm thả. Ví dụ 60 độ.",
            )
            st.caption("Ý nghĩa: xác định vị trí thả ban đầu. Bài này khảo sát góc lớn; góc phải lớn hơn 0° và nhỏ hơn 180°.")
        with col2:
            gravity = st.number_input(
                "3. Gia tốc trọng trường, g (m/s²)", min_value=0.01, max_value=30.0,
                step=0.01, format="%.2f", key="input_gravity",
                help="Giá trị gần mặt đất thường lấy 9,81 m/s².",
            )
            st.caption("Ý nghĩa: gia tốc do trọng trường tại nơi khảo sát. Giá trị tham khảo: 9,81 m/s².")
            st.markdown(
                """<div class="info-card"><span class="step-chip">ĐIỀU KIỆN BAN ĐẦU</span>
                <h3>Thả con lắc từ trạng thái nghỉ</h3>
                <p>Góc ban đầu bằng θ₀; vận tốc góc ban đầu ω(0) = 0 rad/s. Chương trình không yêu cầu nhập khối lượng vì khối lượng triệt tiêu trong phương trình con lắc đơn lý tưởng.</p></div>""",
                unsafe_allow_html=True,
            )

        st.markdown("#### B. Thông số tính toán số")
        col3, col4 = st.columns(2, gap="large")
        with col3:
            cycles = st.number_input(
                "4. Số chu kỳ cần khảo sát", min_value=1, max_value=10,
                step=1, key="input_cycles",
                help="Số dao động toàn phần được tính và hiển thị. Giá trị đề xuất: 3 chu kỳ.",
            )
            st.caption("Ý nghĩa: thời lượng khảo sát. Phạm vi: 1–10 chu kỳ.")
        with col4:
            steps_per_period = st.number_input(
                "5. Số bước tính RK4 trên mỗi chu kỳ (bước/chu kỳ)", min_value=200, max_value=10000,
                step=100, key="input_steps",
                help="Số khoảng chia thời gian trong một chu kỳ. Nhiều bước hơn thường tăng độ phân giải nhưng cần nhiều phép tính hơn.",
            )
            st.caption("Ý nghĩa: độ phân giải của phép tính số. Phạm vi: 200–10.000 bước/chu kỳ.")

        st.markdown(
            """<div class="formula-panel"><b>Bộ thông số gợi ý cho lần thử đầu tiên</b><br>
            L = 1,00 m &nbsp;·&nbsp; θ₀ = 60° &nbsp;·&nbsp; g = 9,81 m/s²<br>
            3 chu kỳ &nbsp;·&nbsp; 2.000 bước RK4 trên mỗi chu kỳ<br>
            <span class="small-muted">Bộ thông số này giúp quan sát rõ độ lệch pha giữa nghiệm góc lớn và nghiệm xấp xỉ góc nhỏ.</span></div>""",
            unsafe_allow_html=True,
        )
        submitted = st.form_submit_button("OK – TÍNH TOÁN VÀ HIỂN THỊ KẾT QUẢ", type="primary", width="stretch")

    if submitted:
        try:
            with st.spinner("Đang giải phương trình vi phân bằng Runge–Kutta bậc 4…"):
                computed = rk4_simulation(float(length_m), float(theta0_deg), float(gravity), int(cycles), int(steps_per_period))
            st.session_state.simulation_result = computed
            st.session_state.current_page = "Kết quả"
            st.rerun()
        except Exception as exc:
            st.error(f"Không thể thực hiện phép tính: {exc}")

    st.markdown('<div class="navigation-footer"></div>', unsafe_allow_html=True)
    left, right = st.columns([1, 1])
    with left:
        if st.button("← Quay lại phần giới thiệu", width="stretch", key="input_back"):
            go_to("Giới thiệu")
            st.rerun()
    with right:
        st.caption("Sau khi nhấn nút tính toán, website sẽ chuyển sang Bước 3 – Kết quả và phân tích.")


def result_commentary(result: dict[str, Any]) -> tuple[str, str, str, str]:
    angle_value = result["theta0_deg"]
    if angle_value <= 5:
        angle_note = "Ở góc ban đầu nhỏ, hai nghiệm thường gần trùng nhau. Đây là vùng mà giả thiết sin(θ) ≈ θ cho kết quả xấp xỉ tốt."
    elif angle_value <= 30:
        angle_note = "Ở góc ban đầu trung bình, sự khác nhau giữa mô hình góc lớn và mô hình góc nhỏ bắt đầu thể hiện rõ hơn."
    else:
        angle_note = "Ở góc ban đầu lớn, tính phi tuyến của sin(θ) có ảnh hưởng đáng kể; nghiệm RK4 có chu kỳ dài hơn dự đoán góc nhỏ và hai nghiệm dần lệch pha."

    if result["period_difference"] > 0:
        period_note = (
            f"Chu kỳ ước lượng từ nghiệm RK4 lớn hơn chu kỳ góc nhỏ khoảng {result['period_difference']:.5f} s, "
            f"tương ứng mức tăng {result['period_difference_pct']:.3f}%."
        )
    else:
        period_note = "Không ghi nhận chu kỳ RK4 lớn hơn chu kỳ góc nhỏ trong trường hợp này. Hãy kiểm tra lại điều kiện đầu và dữ liệu tính toán."

    if result["period_error_pct"] < 0.01:
        accuracy_note = "Sai lệch giữa chu kỳ ước lượng bằng RK4 và chu kỳ lý thuyết góc lớn nhỏ hơn 0,01%. Nên tiếp tục kiểm tra với số bước khác nhau để đánh giá tính hội tụ."
    else:
        accuracy_note = "Sai lệch giữa kết quả RK4 và chu kỳ lý thuyết còn đáng kể. Có thể tăng số bước trên mỗi chu kỳ rồi thực hiện lại để kiểm tra độ hội tụ."

    energy_note = (
        f"Độ biến thiên cơ năng tương đối lớn nhất là {result['max_energy_drift_pct']:.3e}%. "
        "Với mô hình lý tưởng không có lực cản, cơ năng cần gần như được bảo toàn; độ trôi nhỏ là dấu hiệu tích cực về độ ổn định của phép tính số."
    )
    return angle_note, period_note, accuracy_note, energy_note


def render_results() -> None:
    result = st.session_state.get("simulation_result")
    if result is None:
        section_heading("BƯỚC 3 / 3 · KẾT QUẢ", "Chưa có dữ liệu mô phỏng", "Hãy hoàn thành bước thiết lập điều kiện ban đầu trước khi xem kết quả.")
        if st.button("Đến bước thiết lập thông số  →", type="primary", width="stretch"):
            go_to("Nhập thông số")
            st.rerun()
        return

    section_heading("BƯỚC 3 / 3 · KẾT QUẢ", "Kết quả tính toán và phân tích", "Các chỉ số và đồ thị dưới đây được tạo từ điều kiện ban đầu bạn đã nhập.")
    st.markdown(
        f"<div class='note-box'><b>Điều kiện mô phỏng:</b> L = {result['length_m']:.3f} m &nbsp;·&nbsp; "
        f"θ₀ = {result['theta0_deg']:.2f}° &nbsp;·&nbsp; g = {result['gravity']:.3f} m/s² &nbsp;·&nbsp; "
        f"{result['cycles']} chu kỳ &nbsp;·&nbsp; {result['steps_per_period']:,} bước/chu kỳ. "
        "Vận tốc góc ban đầu bằng 0 rad/s.</div>",
        unsafe_allow_html=True,
    )

    st.markdown("### Các đại lượng đặc trưng")
    row1 = st.columns(4, gap="medium")
    values1 = [
        ("Chu kỳ xấp xỉ góc nhỏ, T₀", f"{result['small_period']:.5f} s", "T₀ = 2π√(L/g)"),
        ("Chu kỳ ước lượng từ RK4", f"{result['rk4_period']:.5f} s", "Xác định từ các lần qua vị trí cân bằng"),
        ("Chu kỳ lý thuyết góc lớn", f"{result['exact_period']:.5f} s", "Tính bằng tích phân elliptic đầy đủ"),
        ("Mức tăng chu kỳ so với T₀", f"{result['period_difference_pct']:.3f}%", "(TRK4 − T₀) / T₀ × 100%"),
    ]
    for col, (label, value, help_text) in zip(row1, values1):
        with col:
            metric_card(label, value, help_text)

    row2 = st.columns(4, gap="medium")
    values2 = [
        ("Tần số góc riêng ω₀", f"{result['omega0']:.4f} rad/s", "ω₀ = √(g/L), theo mô hình góc nhỏ"),
        ("Bước thời gian Δt", f"{result['dt']:.3e} s", "Khoảng thời gian giữa hai bước tính"),
        ("Độ lệch góc cực đại", f"{result['max_angle_difference_deg']:.3f}°", "max |θRK4 − θgóc nhỏ|"),
        ("Sai số chu kỳ RK4", f"{result['period_error_pct']:.3e}%", "So với chu kỳ lý thuyết góc lớn"),
    ]
    for col, (label, value, help_text) in zip(row2, values2):
        with col:
            metric_card(label, value, help_text)

    st.markdown("### 1. Hoạt ảnh chuyển động của con lắc")
    st.markdown("<div class='small-muted'>Nhấn <b>Chạy chuyển động</b> trên biểu đồ để quan sát vật nặng dao động; dùng thanh trượt để xem vị trí ở từng thời điểm.</div>", unsafe_allow_html=True)
    animation = make_pendulum_animation(result)
    render_resettable_chart(
        animation, "animation", scroll_zoom=False,
        help_text="Dùng nút Chạy/Tạm dừng và thanh trượt thời gian trong hoạt ảnh để quan sát chuyển động.",
    )
    st.caption("Đường chấm thể hiện quỹ đạo của vật nặng; đường thẳng đứng là phương cân bằng. Hoạt ảnh được dựng từ nghiệm RK4, không phải chuyển động minh họa độc lập.")

    angle_chart, delta_chart, phase_chart, energy_chart = make_result_charts(result)
    st.markdown("### 2. Đồ thị góc lệch theo thời gian θ(t)")
    render_resettable_chart(angle_chart, "angle", height=455)
    st.caption("Đường liền: nghiệm số RK4 của phương trình góc lớn. Đường nét đứt: nghiệm xấp xỉ góc nhỏ. Các đường dọc chấm là mốc chu kỳ lý thuyết.")

    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("### 3. Độ chênh lệch góc Δθ")
        render_resettable_chart(delta_chart, "delta", height=340)
        st.caption("Δθ = θRK4 − θgóc nhỏ. Đơn vị: độ.")
    with right:
        st.markdown("### 4. Giản đồ pha")
        render_resettable_chart(phase_chart, "phase", height=365)
        st.caption("Biểu diễn vận tốc góc ω theo góc lệch θ, giúp quan sát quỹ đạo trạng thái của hệ.")

    st.markdown("### 5. Kiểm tra sự bảo toàn cơ năng")
    render_resettable_chart(energy_chart, "energy", height=365)
    st.caption("Do chưa nhập khối lượng vật, đồ thị thể hiện động năng, thế năng và cơ năng trên một đơn vị khối lượng (J/kg).")

    st.markdown("### Nhận xét kết quả")
    angle_note, period_note, accuracy_note, energy_note = result_commentary(result)
    st.markdown(
        f"""<div class="soft-panel">
        <p><b>1. Ảnh hưởng của góc ban đầu:</b> {angle_note}</p>
        <p><b>2. So sánh chu kỳ:</b> {period_note}</p>
        <p><b>3. Độ chính xác của phép tính số:</b> {accuracy_note}</p>
        <p><b>4. Cơ năng:</b> {energy_note}</p>
        </div>""",
        unsafe_allow_html=True,
    )

    st.markdown("### Bảng dữ liệu theo thời gian")
    export_data = result["data"].rename(columns={
        "time_s": "Thời gian t (s)",
        "theta_RK4_rad": "Góc lệch RK4 (rad)",
        "theta_RK4_deg": "Góc lệch RK4 (độ)",
        "omega_rad_s": "Vận tốc góc (rad/s)",
        "theta_small_deg": "Góc xấp xỉ góc nhỏ (độ)",
        "delta_theta_deg": "Độ chênh lệch góc (độ)",
        "kinetic_J_per_kg": "Động năng riêng (J/kg)",
        "potential_J_per_kg": "Thế năng riêng (J/kg)",
        "energy_J_per_kg": "Cơ năng riêng (J/kg)",
    })
    st.dataframe(export_data.head(20), width="stretch", hide_index=True)
    st.caption(f"Bảng đang hiển thị 20 dòng đầu trong tổng số {len(export_data):,} dòng. Tệp tải xuống chứa toàn bộ dữ liệu.")
    st.download_button(
        "Tải toàn bộ dữ liệu mô phỏng (CSV)",
        data=export_data.to_csv(index=False).encode("utf-8-sig"),
        file_name="du_lieu_mo_phong_con_lac_nhom_13_11A.csv",
        mime="text/csv", type="primary",
    )

    st.markdown('<div class="navigation-footer"></div>', unsafe_allow_html=True)
    st.markdown("**Quy trình chính đã hoàn tất: 3/3 bước.**")
    left, right = st.columns([1, 1.35], gap="medium")
    with left:
        if st.button("← Quay lại thiết lập thông số", width="stretch", key="result_back"):
            go_to("Nhập thông số")
            st.rerun()
    with right:
        if st.button("Tiếp theo: Đối chiếu nhiều trường hợp (tùy chọn)  →", type="primary", width="stretch", key="result_next"):
            go_to("Đối chiếu dữ liệu")
            st.rerun()
    st.markdown(
        '<div class="optional-banner">Phần đối chiếu nhiều trường hợp là <b>công cụ bổ sung</b>, không thuộc ba bước bắt buộc và không được tính vào thanh tiến trình chính của bài 11A.</div>',
        unsafe_allow_html=True,
    )


# ============================================================================
# 5. CONG CU BO SUNG: DOI CHIEU NHIEU BO DIEU KIEN DAU
# ============================================================================
def render_multiple_cases() -> None:
    section_heading("CÔNG CỤ BỔ SUNG · KHÔNG THUỘC QUY TRÌNH CHÍNH", "Đối chiếu nhiều bộ điều kiện ban đầu", "Chức năng này dành cho trường hợp cần khảo sát nhiều bộ dữ liệu từ tệp. Có thể bỏ qua nếu chỉ thực hiện mô phỏng một con lắc.")
    st.markdown(
        """<div class="optional-banner"><b>Lưu ý:</b> Đây là chức năng mở rộng để hỗ trợ yêu cầu đọc dữ liệu từ tệp và lưu kết quả so sánh.
        Nó không phải bước thứ tư của quy trình mô phỏng chính và không làm thay đổi điểm tiến trình 3/3 ở trang kết quả.</div>""",
        unsafe_allow_html=True,
    )
    with st.expander("1. Cấu trúc tệp dữ liệu cần chuẩn bị", expanded=True):
        sample_df = make_sample_dataframe()
        st.dataframe(sample_df, width="stretch", hide_index=True)
        st.download_button(
            "Tải tệp dữ liệu mẫu (CSV)", data=sample_csv_bytes(),
            file_name="mau_dieu_kien_ban_dau_nhom_13_11A.csv", mime="text/csv",
        )
        st.markdown(
            """Các cột bắt buộc là **Chiều dài dây L (m)**, **Góc lệch ban đầu θ₀ (độ)** và **Gia tốc trọng trường g (m/s²)**.
            Hai cột **Số chu kỳ** và **Số bước RK4 trên mỗi chu kỳ** là tùy chọn; nếu bỏ trống, chương trình sử dụng lần lượt 3 chu kỳ và 2.000 bước/chu kỳ.
            Có thể giữ nguyên tên cột trong tệp mẫu hoặc dùng các tên kỹ thuật `L_m`, `theta0_deg`, `g_m_s2`, `cycles`, `steps_per_period`."""
        )

    st.markdown("### 2. Chọn tệp dữ liệu")
    uploaded = st.file_uploader(
        "Tải tệp CSV, TXT hoặc XLSX",
        type=["csv", "txt", "xlsx"],
        help="Tệp cần có ít nhất ba cột bắt buộc: chiều dài dây, góc ban đầu và gia tốc trọng trường.",
        key="multiple_cases_upload",
    )
    if uploaded is not None:
        try:
            raw = read_uploaded_table(uploaded)
            clean = standardize_batch_columns(raw)
            preview = clean.rename(columns={
                "L_m": "Chiều dài dây L (m)",
                "theta0_deg": "Góc lệch ban đầu θ₀ (độ)",
                "g_m_s2": "Gia tốc trọng trường g (m/s²)",
                "cycles": "Số chu kỳ",
                "steps_per_period": "Số bước RK4 trên mỗi chu kỳ",
            })
            st.markdown("#### Kiểm tra dữ liệu đã đọc")
            st.dataframe(preview, width="stretch", hide_index=True)
            st.info(f"Đã nhận diện {len(clean)} bộ điều kiện ban đầu. Mỗi tệp được xử lý tối đa 100 dòng.")
            if st.button("Thực hiện đối chiếu các trường hợp", type="primary", width="stretch", key="run_multiple_cases"):
                with st.spinner("Đang tính toán từng trường hợp bằng RK4…"):
                    output, errors = run_batch(clean)
                st.session_state.multiple_case_results = output
                st.session_state.multiple_case_errors = errors
                st.rerun()
        except Exception as exc:
            st.error(f"Không thể đọc tệp dữ liệu: {exc}")

    batch_results = st.session_state.get("multiple_case_results")
    batch_errors = st.session_state.get("multiple_case_errors", [])
    if batch_results is not None:
        st.markdown("### 3. Bảng kết quả đối chiếu")
        if not batch_results.empty:
            st.success(f"Đã tính toán thành công {len(batch_results)} trường hợp.")
            st.dataframe(batch_results, width="stretch", hide_index=True)
            chart = go.Figure()
            chart.add_trace(go.Scatter(
                x=batch_results["Góc ban đầu θ₀ (°)"], y=batch_results["Chu kỳ RK4 (s)"],
                mode="markers+lines", name="Chu kỳ RK4", marker=dict(size=10, color="#1769a6"),
                line=dict(color="#1769a6", width=2),
            ))
            chart.add_trace(go.Scatter(
                x=batch_results["Góc ban đầu θ₀ (°)"], y=batch_results["Chu kỳ góc nhỏ T₀ (s)"],
                mode="markers+lines", name="Chu kỳ góc nhỏ", marker=dict(size=9, color="#ed8b28"),
                line=dict(color="#ed8b28", width=2, dash="dash"),
            ))
            chart.update_layout(title="Đối chiếu chu kỳ theo góc ban đầu", xaxis_title="Góc ban đầu θ₀ (độ)", yaxis_title="Chu kỳ (s)")
            plot_layout(chart, 420)
            render_resettable_chart(chart, "batch_periods", height=420)
            c1, c2 = st.columns(2)
            with c1:
                st.download_button(
                    "Tải bảng đối chiếu (CSV)", data=batch_results.to_csv(index=False).encode("utf-8-sig"),
                    file_name="bang_doi_chieu_nhom_13_11A.csv", mime="text/csv", type="primary", width="stretch",
                )
            with c2:
                st.download_button(
                    "Tải bảng đối chiếu (Excel)", data=dataframe_to_excel(batch_results),
                    file_name="bang_doi_chieu_nhom_13_11A.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", width="stretch",
                )
        if batch_errors:
            st.warning("Một số dòng chưa thể xử lý:")
            for error in batch_errors:
                st.write(f"• {error}")

    st.markdown('<div class="navigation-footer"></div>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left:
        if st.button("← Quay lại kết quả mô phỏng", width="stretch", key="optional_back"):
            go_to("Kết quả")
            st.rerun()
    with right:
        if st.button("Về trang giới thiệu", width="stretch", key="optional_home"):
            go_to("Giới thiệu")
            st.rerun()


# ============================================================================
# 6. DIEU HUONG: 3 BUOC CHINH + 1 CONG CU BO SUNG RIENG BIET
# ============================================================================
if "current_page" not in st.session_state:
    st.session_state.current_page = "Giới thiệu"
if "simulation_result" not in st.session_state:
    st.session_state.simulation_result = None
if "multiple_case_results" not in st.session_state:
    st.session_state.multiple_case_results = None
if "multiple_case_errors" not in st.session_state:
    st.session_state.multiple_case_errors = []

main_steps = ["Giới thiệu", "Nhập thông số", "Kết quả"]
optional_page = "Đối chiếu dữ liệu"

with st.sidebar:
    st.markdown(
        f"""<div class="sidebar-brand">
        <div class="sidebar-brand-main">🧭 PHÒNG THÍ NGHIỆM VẬT LÝ</div>
        <div class="sidebar-brand-sub">MÔ PHỎNG VẬT LÝ · BÀI 11A<br>{GROUP_NAME.upper()} · {COURSE_NAME.upper()}</div>
        </div>""",
        unsafe_allow_html=True,
    )
    st.markdown('<div class="sidebar-section">QUY TRÌNH CHÍNH · 3 BƯỚC</div>', unsafe_allow_html=True)
    nav_items = [
        ("Giới thiệu", "01  ·  Giới thiệu đề tài"),
        ("Nhập thông số", "02  ·  Thiết lập điều kiện"),
        ("Kết quả", "03  ·  Kết quả và phân tích"),
    ]
    for page, label in nav_items:
        marker = "● " if st.session_state.current_page == page else "　"
        if st.button(marker + label, key=f"nav_{page}", width="stretch"):
            if page == "Kết quả" and st.session_state.simulation_result is None:
                st.session_state.current_page = "Nhập thông số"
            else:
                st.session_state.current_page = page
            st.rerun()

    st.markdown('<div class="sidebar-section">CÔNG CỤ BỔ SUNG</div>', unsafe_allow_html=True)
    marker = "● " if st.session_state.current_page == optional_page else "　"
    if st.button(marker + "Đối chiếu nhiều trường hợp", key="nav_optional", width="stretch"):
        st.session_state.current_page = optional_page
        st.rerun()

    st.markdown("<hr style='border-color:rgba(255,255,255,.15);margin:20px 0;'>", unsafe_allow_html=True)
    st.markdown("**Tiến trình thực hiện**")
    if st.session_state.current_page in main_steps:
        progress_value = (main_steps.index(st.session_state.current_page) + 1) / 3
        st.progress(progress_value)
        st.caption(f"Bước {main_steps.index(st.session_state.current_page) + 1}/3 của quy trình chính")
    else:
        st.progress(1.0)
        st.caption("Quy trình chính đã hoàn tất · 3/3 bước")
        st.markdown('<div class="sidebar-note">Trang đang mở là công cụ bổ sung, không thuộc ba bước bắt buộc.</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    st.markdown(
        f"<div class='sidebar-note'><b>Phương pháp:</b> Runge–Kutta bậc 4<br><b>Mô hình:</b> Con lắc đơn góc lớn<br><b>Nhóm:</b> {GROUP_NAME}<br><b>Môn học:</b> {COURSE_NAME}</div>",
        unsafe_allow_html=True,
    )

# Header noi dung duoc giu trong luong cuon, khong chen len tieu de trang.
st.markdown(
    f"""<div class="masthead">
    <div class="masthead-brand">Phòng thí nghiệm mô phỏng Vật lý</div>
    <div class="masthead-meta">{COURSE_NAME} &nbsp;·&nbsp; {GROUP_NAME} &nbsp;·&nbsp; Bài 11A</div>
    </div>""",
    unsafe_allow_html=True,
)

if st.session_state.current_page == "Giới thiệu":
    render_intro()
elif st.session_state.current_page == "Nhập thông số":
    render_inputs()
elif st.session_state.current_page == "Kết quả":
    render_results()
else:
    render_multiple_cases()

st.markdown(
    f"<div style='border-top:1px solid #e0e8f1;margin-top:42px;padding-top:15px;color:#8191a3;font-size:.77rem;text-align:center;'>"
    f"{APP_TITLE} &nbsp;·&nbsp; {COURSE_NAME} &nbsp;·&nbsp; Bài 11A</div>",
    unsafe_allow_html=True,
)
