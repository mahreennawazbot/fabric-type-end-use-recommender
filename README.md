# Fabric Type & End-Use Recommender

A simple, interactive Streamlit application for a Textile Engineering project. It helps users explore fabric options based on season, garment type, comfort preference and preferred fabric feel.

The application compares five fabrics:

- Poplin
- Denim
- Jersey
- Fleece
- Linen

It uses a weighted, rule-based scoring system to rank the top three fabric matches and explain why each fabric may suit the selected requirements.

## Project objectives

- Introduce five common fabrics and their general textile characteristics.
- Connect fabric construction and comfort properties with garment end-uses.
- Demonstrate a simple and explainable recommendation algorithm.
- Help users compare fabric options using a clear interface.
- Support basic textile learning and fabric selection.

## Main features

- Home page with project introduction and instructions.
- Fabric selection form with four questions:
  - Season: Summer, Winter or All Season.
  - Garment type: Shirt, T-shirt, Jeans, Hoodie, Dress, Jacket or Trousers.
  - Comfort preference: Soft, Breathable, Stretchable, Warm or Lightweight.
  - Fabric feel: Smooth, Structured, Cozy or Soft.
- Rule-based scoring for all five fabrics.
- Top three recommendations in descending score order.
- Compatibility percentage and score breakdown.
- Explanation of why each fabric is recommended.
- Fabric details covering construction, properties, fibre composition, end-uses, season and comfort.
- Comparison table for all five fabrics.
- Qualitative comparison chart.
- Reset button to clear selections and results.
- About Project section.

## Recommendation method

The application uses a weighted rule-based scoring method. Each fabric receives points for the four user selections:

| Input | Maximum points |
|---|---:|
| Season | 25 |
| Garment type | 35 |
| Comfort preference | 25 |
| Fabric feel | 15 |
| **Total** | **100** |

The four scores are added to create a compatibility score out of 100. All five fabrics are sorted from highest to lowest, and the top three are displayed.

The scores are project rules designed for learning and demonstration. They are not laboratory measurements or universal performance ratings. Actual fabric properties depend on fibre content, yarn, construction, GSM and finishing.

## Technologies used

- **Python** – application logic and recommendation calculations.
- **Streamlit** – interactive web application.
- **Pandas** – comparison tables and chart data.

## Installation instructions

### 1. Install Python

Install Python 3.9 or later from [python.org](https://www.python.org/downloads/).

### 2. Create a project folder

Create a folder named:

```text
Fabric_Recommender
```

Place the three project files inside it:

```text
Fabric_Recommender/
├── app.py
├── requirements.txt
└── README.md
```

### 3. Open a terminal in the project folder

Create and activate a virtual environment (recommended).

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install the required libraries

```bash
pip install -r requirements.txt
```

## How to run the application locally

In the project folder, run:

```bash
streamlit run app.py
```

Streamlit will open the application in your web browser. If it does not open automatically, copy the local URL shown in the terminal (usually `http://localhost:8501`) into your browser.

## Project structure

```text
Fabric_Recommender/
├── app.py             # Complete Streamlit application
├── requirements.txt   # Required Python libraries
└── README.md          # Project information and instructions
```

## Deployment on Streamlit Community Cloud

1. Create or sign in to your GitHub account.
2. Create a new repository, for example `fabric-type-end-use-recommender`.
3. Upload `app.py`, `requirements.txt` and `README.md` to the root of the repository.
4. Open [Streamlit Community Cloud](https://share.streamlit.io/).
5. Sign in using GitHub and authorize access to the repository if requested.
6. Select **Create app**.
7. Choose your repository, branch (usually `main`) and main file path (`app.py`).
8. Select **Deploy**.
9. Wait for the application to build. Streamlit Community Cloud will install the libraries listed in `requirements.txt`.
10. Open the generated application URL to test your deployed project.

If you update the files in GitHub, Streamlit Community Cloud can redeploy the application from the connected repository.

## Educational note

This application provides general guidance for learning about fabric selection. Fabric names do not define one fixed specification. Fibre composition, yarn, GSM, weave or knit structure, finishing and testing can change the performance of a fabric. The recommendation scores should therefore be treated as an educational compatibility guide, not a substitute for laboratory testing or professional product development.
