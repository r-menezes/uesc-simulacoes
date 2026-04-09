"""
Simulação Estocástica de Comunidade Ecológica
Lotka-Volterra de duas espécies com ruído ambiental.

dx/dt = r * x + A @ x + epsilon * dW/dt

Hospedagem: streamlit run app.py
"""

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import streamlit as st

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Simulador de Comunidade Ecológica",
    layout="wide",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@300;400;600&display=swap');

  html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

  .stApp { background: #fafafa; color: #1a1a1a; }

  h1 { font-family: 'DM Mono', monospace !important;
       letter-spacing: -0.04em; color: #1a1a1a !important; }

  .block-container { padding-top: 2rem; }

  /* sidebar */
  section[data-testid="stSidebar"] {
      background: #f0f2f6 !important;
      border-right: 1px solid #e0e0e0;
  }
  section[data-testid="stSidebar"] label,
  section[data-testid="stSidebar"] p,
  section[data-testid="stSidebar"] div { color: #333333 !important; }

  .param-box {
      background: #ffffff;
      border: 1px solid #e0e0e0;
      border-radius: 8px;
      padding: 16px 20px;
      margin-bottom: 10px;
      font-family: 'DM Mono', monospace;
      font-size: 0.82rem;
      color: #555555;
      line-height: 1.8;
  }
  .param-box b { color: #d97706; }
  .param-box .species1 { color: #d94a00; }
  .param-box .species2 { color: #0056b3; }

  div[data-testid="stButton"] button {
      background: #ffffff;
      color: #333333;
      border: 1px solid #cccccc;
      border-radius: 6px;
      font-family: 'DM Mono', monospace;
      font-size: 0.85rem;
      padding: 0.5rem 1.6rem;
      width: 100%;
      transition: all 0.15s;
  }
  div[data-testid="stButton"] button:hover {
      background: #d94a00;
      border-color: #d94a00;
      color: #ffffff;
  }
</style>
""", unsafe_allow_html=True)

# ── Title ──────────────────────────────────────────────────────────────────────
st.markdown("## Simulador de Comunidade Ecológica - Ecologia de Populações e Comunidades - DCB-UESC")
st.markdown(
    "<p style='color:#555555; font-size:0.9rem; margin-top:-10px;'>"
    "Lotka–Volterra estocástico de duas espécies  ·  500 realizações</p>",
    unsafe_allow_html=True,
)

# ── Sidebar controls ───────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### Parâmetros")

    alpha = st.slider(
        "α  (diagonal de auto-inibição)",
        min_value=0.05, max_value=3.0, value=1.0, step=0.05,
        help="Elemento diagonal de A; controla a competição intraespecífica.",
    )

    st.markdown("---")
    st.markdown("**Assimetria de aptidão  r_e**")

    log_re = st.slider(
        "log₁₀ |r_e|",
        min_value=-5.0, max_value=0.0, value=-2.0, step=0.1,
        help="Magnitude da diferença de taxa de crescimento em escala log.",
    )
    re_positive = st.toggle("r_e > 0  (espécie 2 mais rápida)", value=True)
    re = (10.0 ** log_re) * (1.0 if re_positive else -1.0)

    st.markdown("---")
    epsilon = st.slider(
        "ε  (amplitude do ruído)",
        min_value=0.0, max_value=2.0, value=0.1, step=0.01,
        help="Desvio padrão do ruído ambiental aditivo por √dt.",
    )

    st.markdown("---")
    T_end = st.slider(
        "Duração da simulação T",
        min_value=5, max_value=200, value=30, step=5,
    )
    dt = st.selectbox("Passo de tempo dt", [0.001, 0.005, 0.01, 0.05], index=2)

    st.markdown("---")
    run_btn = st.button("▶  Rodar / Reexecutar simulações", use_container_width=True)

# ── Parameter display ──────────────────────────────────────────────────────────
r1, r2 = 1.0, 1.0 + re
A_str = f"[[-{alpha:.2f}, -1], [-1, -{alpha:.2f}]]"

st.markdown(f"""
<div class="param-box">
  <b>Taxas de crescimento</b><br>
  &nbsp;&nbsp;<span class="species1">r₁ = {r1:.5f}</span>  &nbsp;|&nbsp;
  <span class="species2">r₂ = {r2:.7f}</span>
  &nbsp;(r_e = {re:+.2e})<br><br>
  <b>Matriz de interação  A</b><br>
  &nbsp;&nbsp;{A_str}<br><br>
  <b>Ruído ε = {epsilon:.3f}</b>  &nbsp;·&nbsp;  T = {T_end}  &nbsp;·&nbsp;  dt = {dt}
  &nbsp;·&nbsp;  passos = {int(T_end/dt):,}
</div>
""", unsafe_allow_html=True)

# ── Simulation ─────────────────────────────────────────────────────────────────
N_SIM   = 500
N_SPEC  = 2

def run_simulation(alpha, r1, r2, epsilon, T_end, dt):
    """Vectorised Euler–Maruyama over N_SIM realisations."""
    steps   = int(T_end / dt)
    r_vec   = np.array([r1, r2])                       # (2,)
    A_mat   = np.array([[-alpha, -1.0],
                        [-1.0, -alpha]])                # (2,2)

    # Initial conditions: equal abundances, small perturbation
    rng     = np.random.default_rng()
    x0_base = np.array([0.5, 0.5])
    x       = np.tile(x0_base, (N_SIM, 1))
    # + \
    #   rng.normal(0, 0.01, (N_SIM, N_SPEC))
    x       = np.abs(x)

    # Store relative abundance of species 1  (shape: N_SIM × steps+1)
    rel     = np.empty((N_SIM, steps + 1))
    total0  = x.sum(axis=1)
    rel[:, 0] = np.where(total0 > 0, x[:, 0] / total0, 0.5)

    sqrt_dt = np.sqrt(dt)

    for t in range(steps):
        det   = (r_vec * x + x @ A_mat.T) * dt          # (N_SIM,2)
        noise = epsilon * sqrt_dt * rng.standard_normal((N_SIM, N_SPEC))
        x     = np.where(x > 1e-9, x + det + noise, 0.0)
        
        # Threshold for extinction
        x[x < 1e-8] = 0.0

        total = x.sum(axis=1)
        rel[:, t + 1] = np.where(total > 0, x[:, 0] / total, 0.5)

    time = np.linspace(0, T_end, steps + 1)
    return time, rel


# Initialise or re-run
if "results" not in st.session_state or run_btn:
    with st.spinner("Executando 500 realizações estocásticas …"):
        time, rel = run_simulation(alpha, r1, r2, epsilon, T_end, dt)
    st.session_state.results = (time, rel)
    st.session_state.params  = (alpha, r1, r2, epsilon, T_end, dt)

time, rel = st.session_state.results

# ── Plot ───────────────────────────────────────────────────────────────────────
matplotlib.rcParams.update({
    "figure.facecolor":  "#fafafa",
    "axes.facecolor":    "#ffffff",
    "axes.edgecolor":    "#cccccc",
    "axes.labelcolor":   "#555555",
    "xtick.color":       "#555555",
    "ytick.color":       "#555555",
    "grid.color":        "#ececec",
    "grid.linewidth":    0.6,
    "text.color":        "#333333",
    "font.family":       "monospace",
})

fig, ax = plt.subplots(figsize=(11, 5))

# — All realisations (light grey) —
for s in range(1, N_SIM):
    ax.plot(time, rel[s], color="#cccccc", lw=0.35, alpha=0.3)

# — Ensemble mean (black, thick) —
mean_rel = rel.mean(axis=0)
ax.plot(time, mean_rel, color="#1a1a1a", lw=2.2, label="Média do ensemble", zorder=5)

# — Realisation #1 (dark orange) —
ax.plot(time, rel[0], color="#d94a00", lw=1.4, label="Realização #1", zorder=6)

# — Extinct threshold —
ax.axhline(0.0, color="#b0b0b0", lw=0.8, ls="--")
ax.axhline(1.0, color="#b0b0b0", lw=0.8, ls="--")

ax.set_xlabel("Tempo", fontsize=10)
ax.set_ylabel("Abundância relativa  x₁ / (x₁ + x₂)", fontsize=10)
ax.set_ylim(-0.04, 1.04)
ax.set_xlim(0, T_end)
ax.grid(True, which="both")

ax.legend(
    frameon=True,
    facecolor="#ffffff",
    edgecolor="#cccccc",
    labelcolor="#333333",
    fontsize=9,
    loc="upper right",
)

# Annotation: equilibrium & outcome hint
extinct_frac = (rel[:, -1] < 0.05).mean()
coexist_frac = ((rel[:, -1] > 0.05) & (rel[:, -1] < 0.95)).mean()
fix_frac     = (rel[:, -1] > 0.95).mean()

fig.text(
    0.13, 0.91,
    f"t = {T_end}  |  "
    f"sp1 fixada: {fix_frac:.1%}  "
    f"coexistência: {coexist_frac:.1%}  "
    f"sp1 extinta: {extinct_frac:.1%}",
    color="#555555", fontsize=8.5, transform=fig.transFigure,
)

plt.tight_layout()
st.pyplot(fig, use_container_width=True)
plt.close(fig)

# ── Quick stats ────────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Abund. rel. média sp1 (t=T)", f"{rel[:, -1].mean():.3f}")
with col2:
    st.metric("Desvio padrão (sims)", f"{rel[:, -1].std():.3f}")
with col3:
    st.metric("Sp1 fixada (>95%)", f"{fix_frac:.1%}")
with col4:
    st.metric("Sp1 extinta (<5%)", f"{extinct_frac:.1%}")

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("<div style='text-align: center; color: #555555; font-size: 0.8rem;'>© 2026 Rafael Menezes.</div>", unsafe_allow_html=True)
