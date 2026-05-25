# 🧮 MathStep

An AI-powered math tutor that provides step-by-step solutions, with curriculum tagging for NSW HSC and first-year university mathematics.

🔗 **Live Demo:** [coming soon — deploying now]

## ✨ Features

- 📚 **Curriculum-aware** — Tags problems by HSC level (Standard, Advanced, Ext 1, Ext 2) and topic
- 🧠 **Step-by-step reasoning** — Doesn't just give answers; explains the *why*
- ✏️ **Beautiful math rendering** — Proper LaTeX equations, not plain text
- 🇦🇺 **Uses Australian terminology** — e.g., "Null Factor Law" instead of "Zero Product Property"
- ⚡ **Robust to messy input** — Understands "x square minus four" as well as `x² - 4 = 0`

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **AI:** Anthropic Claude API (Claude Sonnet 4.5)
- **Language:** Python 3.9+

## 🚀 Running Locally

1. Clone the repo:
```bash
   git clone https://github.com/YOUR-USERNAME/mathstep.git
   cd mathstep
```

2. Install dependencies:
```bash
   pip3 install -r requirements.txt
```

3. Create a `.env` file with your Anthropic API key:
4. Run the app:
```bash
   python3 -m streamlit run app.py
```

## 🧪 Tested On

MathStep has been verified on problems across:
- Year 11 Advanced Mathematics (quadratics, functions)
- Year 12 Extension 1 (integration by parts, induction)
- Year 12 Extension 2 (complex roots, harder integration)
- First-year university calculus

Verified by a 2025 NSW HSC Extension 2 Band 6 student. 🎓

## 💡 Why I Built This

As a first-year UNSW Maths & CS student who recently completed HSC Extension 2, I wanted to build an AI tutor that:
1. **Understands the NSW curriculum** — not generic American textbook math
2. **Shows reasoning, not just answers** — like a real tutor
3. **Renders math beautifully** — because $\int x \sin(x) dx$ is much clearer than `integral of x sin x dx`

## 🔮 Roadmap

- [ ] Conversation memory (ask follow-up questions)
- [ ] Photo input (upload handwritten problems)
- [ ] Difficulty selector
- [ ] Practice problem generator
- [ ] Native mobile app

## 📄 License

MIT

---

Built by [Ivy](https://www.linkedin.com/in/YOUR-LINKEDIN) · UNSW Maths & CS, Class of 2031