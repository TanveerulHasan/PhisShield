
# 🛡️ PhishShield 2.0
### Machine Learning-Based Phishing URL Detection and Risk Analysis

PhishShield 2.0 is a Python-based machine learning project designed to classify URLs as potentially phishing or legitimate using URL text patterns.

The project combines a machine learning pipeline with URL validation and URL-based risk indicators to provide an easy-to-use analysis interface through Streamlit.

## 🚀 Features

- Phishing and legitimate URL classification.
- Character-level TF-IDF feature extraction.
- Logistic Regression classification model.
- URL validation before analysis.
- URL risk indicator extraction:
  - URL Length
  - Hostname Length
  - Dot Count
  - Hyphen Count
  - HTTPS Indicator
  - IP Address Indicator
- Model-generated phishing and legitimate scores.
- Interactive Streamlit dashboard.

## 🧠 Machine Learning Approach

PhishShield uses a Scikit-learn Pipeline consisting of:

1. **TF-IDF Vectorization**
   - Character-level analyzer
   - N-gram range: 3–5
   - Maximum features: 50,000
   - Sublinear term frequency enabled

2. **Logistic Regression**
   - Maximum iterations: 1,000
   - Balanced class weights

The model is trained using labelled URL data and evaluated on a hostname-separated test set to reduce hostname overlap between training and testing data.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Git and GitHub

## 📂 Project Structure

```text
PhishShield/
│
├── app.py
├── train_model.py
├── feature_extraction.py
├── url_analyzer.py
├── url_validator.py
├── phishshield_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

The training dataset (`phiusiil_urls.csv`) is not included in the repository.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/TanveerulHasan/PhisShield.git
cd PhisShield
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The Streamlit dashboard will open in your browser.

## 🔄 Model Training

To retrain the machine learning model:

1. Place the labelled dataset `phiusiil_urls.csv` in the project root directory.
2. Ensure the dataset contains the required columns: `URL` and `label`.
3. Run:

```bash
python train_model.py
```

The trained model will be saved as:

```text
phishshield_model.pkl
```

## ⚠️ Disclaimer

PhishShield provides machine learning-based URL classification and risk indicators for educational and research purposes.

Predictions are estimates and do not guarantee that a website is safe or malicious. The application does not perform a live security scan of the website.

Always verify unfamiliar websites before sharing sensitive information.

## 👨‍💻 Author

**Tanveerul Hasan Ansari**

- GitHub: https://github.com/TanveerulHasan
- LinkedIn: https://www.linkedin.com/in/tanveer-hasan-ansari/

---

**PhishShield 2.0 | Machine Learning-Based Phishing URL Analysis**
