import io
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from math import sqrt

st.set_page_config(page_title="Live / Work / Visit Triangle", page_icon="🔺", layout="centered")

# ---------- Core math ----------
def ternary_to_xy(L, W, V):
    # LIVE=(0,0), WORK=(1,0), VISIT=(0.5, sqrt(3)/2)
    x = W + 0.5 * V
    y = (sqrt(3) / 2) * V
    return x, y

def palette_rgb(L, W, V):
    # Paper-like palette: corners saturated, center pale/whitish
    L = np.clip(L, 0, 1)
    W = np.clip(W, 0, 1)
    V = np.clip(V, 0, 1)

    base = np.stack([L, V, W], axis=-1)  # R=Live, G=Visit, B=Work
    m = np.maximum.reduce([L, W, V])
    whiten = 0.85 * (1 - m)  # more white toward balanced center
    rgb = base * (1 - whiten[..., None]) + 1.0 * whiten[..., None]
    rgb = np.clip(rgb, 0, 1) ** 0.95
    return rgb

def normalize_props(L, W, V):
    L = np.nan_to_num(L, nan=0.0)
    W = np.nan_to_num(W, nan=0.0)
    V = np.nan_to_num(V, nan=0.0)
    s = L + W + V
    s[s == 0] = 1.0
    L, W, V = L / s, W / s, V / s
    return np.clip(L, 0, 1), np.clip(W, 0, 1), np.clip(V, 0, 1)

def clip_points_to_triangle(L, W, V, eps=1e-12):
    L = np.clip(L, 0, 1)
    W = np.clip(W, 0, 1)
    V = np.clip(V, 0, 1)
    s = L + W + V
    s[s < eps] = 1.0
    return L / s, W / s, V / s

def triangle_mosaic(ax, n=22, alpha=0.92):
    pts = {}
    for i in range(n + 1):
        for j in range(n + 1 - i):
            k = n - i - j
            L = i / n
            W = j / n
            V = k / n
            x, y = ternary_to_xy(L, W, V)
            pts[(i, j)] = (x, y, L, W, V)

    def P(i, j):
        return pts[(i, j)]

    for i in range(n):
        for j in range(n - i):
            if (i + 1, j) in pts and (i, j + 1) in pts:
                p1, p2, p3 = P(i, j), P(i + 1, j), P(i, j + 1)
                Lc = (p1[2] + p2[2] + p3[2]) / 3
                Wc = (p1[3] + p2[3] + p3[3]) / 3
                Vc = (p1[4] + p2[4] + p3[4]) / 3
                col = palette_rgb(np.array([Lc]), np.array([Wc]), np.array([Vc]))[0]
                ax.add_patch(Polygon([(p1[0], p1[1]), (p2[0], p2[1]), (p3[0], p3[1])],
                                     closed=True, facecolor=col, edgecolor="none", alpha=alpha))

            if (i + 1, j) in pts and (i, j + 1) in pts and (i + 1, j + 1) in pts:
                p1, p2, p3 = P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)
                Lc = (p1[2] + p2[2] + p3[2]) / 3
                Wc = (p1[3] + p2[3] + p3[3]) / 3
                Vc = (p1[4] + p2[4] + p3[4]) / 3
                col = palette_rgb(np.array([Lc]), np.array([Wc]), np.array([Vc]))[0]
                ax.add_patch(Polygon([(p1[0], p1[1]), (p2[0], p2[1]), (p3[0], p3[1])],
                                     closed=True, facecolor=col, edgecolor="none", alpha=alpha))

def add_small_center_hole(ax, side=0.10, alpha=1.0):
    if side <= 0:
        return
    cx, cy = 0.5, sqrt(3) / 6
    h = (sqrt(3) / 2) * side
    v1 = (cx, cy - 2 * h / 3)
    v2 = (cx - side / 2, cy + h / 3)
    v3 = (cx + side / 2, cy + h / 3)
    ax.add_patch(Polygon([v1, v2, v3], closed=True, facecolor="white", edgecolor="none", alpha=alpha))

def make_triangle_figure(df, col_live, col_work, col_visit, title,
                         dot_size=55, subdiv=22, hole_side=0.10, outline_width=2.2):
    L = df[col_live].to_numpy(float)
    W = df[col_work].to_numpy(float)
    V = df[col_visit].to_numpy(float)

    L, W, V = normalize_props(L, W, V)
    L, W, V = clip_points_to_triangle(L, W, V)

    x, y = ternary_to_xy(L, W, V)

    fig = plt.figure(figsize=(8, 7), facecolor="white")
    ax = fig.add_subplot(111, facecolor="white")

    triangle_mosaic(ax, n=subdiv, alpha=0.92)
    add_small_center_hole(ax, side=hole_side, alpha=1.0)

    tri_x = [0, 1, 0.5, 0]
    tri_y = [0, 0, sqrt(3) / 2, 0]
    ax.plot(tri_x, tri_y, color="white", linewidth=outline_width)

    ax.scatter(x, y, s=dot_size, c="black", edgecolors="none", zorder=10)

    ax.text(0.0, -0.06, "LIVE", ha="left", va="top", fontsize=14)
    ax.text(1.0, -0.06, "WORK", ha="right", va="top", fontsize=14)
    ax.text(0.5, sqrt(3) / 2 + 0.05, "VISIT", ha="center", va="bottom", fontsize=14)
    ax.set_title(title, fontsize=18, pad=14)

    ax.set_aspect("equal")
    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(-0.10, sqrt(3) / 2 + 0.12)
    ax.axis("off")
    plt.tight_layout()
    return fig

# ---------- UI ----------
st.title("🔺 Live / Work / Visit Triangle Generator")
st.write("Upload a CSV, choose the columns for **Live**, **Work**, **Visit**, set a title, and export a PNG.")

uploaded = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)

    st.subheader("1) Select columns")
    cols = list(df.columns)

    c1, c2, c3 = st.columns(3)
    with c1:
        col_live = st.selectbox("LIVE column", cols)
    with c2:
        col_work = st.selectbox("WORK column", cols)
    with c3:
        col_visit = st.selectbox("VISIT column", cols)

    st.subheader("2) Title")
    title = st.text_input("Triangle title", value="Live/Work/Visit Functional Mix Triangle")

    st.subheader("3) Style options")
    dot_size = st.slider("Dot size", 10, 150, 55)
    subdiv = st.slider("Background smoothness", 10, 40, 22)
    hole_side = st.slider("Center white hole size", 0.0, 0.25, 0.10, step=0.01)

    if st.button("Generate triangle"):
        try:
            fig = make_triangle_figure(
                df=df,
                col_live=col_live,
                col_work=col_work,
                col_visit=col_visit,
                title=title,
                dot_size=dot_size,
                subdiv=subdiv,
                hole_side=hole_side
            )

            st.pyplot(fig)

            # Export to PNG for download
            buf = io.BytesIO()
            fig.savefig(buf, format="png", dpi=300, facecolor="white")
            buf.seek(0)

            st.download_button(
                label="Download PNG",
                data=buf,
                file_name="live_work_visit_triangle.png",
                mime="image/png"
            )
            plt.close(fig)

        except Exception as e:
            st.error(f"Error generating triangle: {e}")
else:
    st.info("Upload a CSV file to begin.")
