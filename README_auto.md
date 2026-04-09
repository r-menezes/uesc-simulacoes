# Ecological Community Simulator

Stochastic two-species Lotka–Volterra with environmental noise.

## Equation

```
dx/dt = r·x + A·x + ε·dW/dt
```

- **r** = [1,  1 + r_e]
- **A** = [[-α, -1], [-1, -α]]
- **ε** = noise amplitude (controls additive Gaussian white noise)

Integrated with the Euler–Maruyama scheme.

---

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501

---

## Deploy online (Streamlit Community Cloud) — free, ~2 minutes

1. Create a free account at https://share.streamlit.io
2. Push this folder to a **public GitHub repo**
3. On Streamlit Cloud → "New app" → select your repo + `app.py`
4. Click **Deploy** — done, you get a public URL

That's it. No server, no Docker, no config files needed.

---

## Controls

| Control | Description |
|---|---|
| **α** | Diagonal of A; intra-specific competition strength |
| **log₁₀ \|r_e\|** | Log-scale slider for fitness asymmetry magnitude |
| **r_e > 0 toggle** | Flips sign of r_e (which species has the advantage) |
| **ε** | Environmental noise amplitude |
| **T** | Simulation duration |
| **dt** | Euler time step |
| **Run / Re-run** | Draws 500 fresh realisations |

## Plot legend

| Style | Meaning |
|---|---|
| Light grey lines | All 500 individual realisations |
| **Thick white line** | Ensemble mean |
| **Dark orange line** | Realisation #1 (single highlighted trajectory) |
