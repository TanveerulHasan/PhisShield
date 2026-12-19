
import streamlit as st
import joblib
import pandas as pd

from url_validator import validate_url
from feature_extraction import extract_all_features


# 1. Page configuration
st.set_page_config(
    page_title="PhishShield 2.0",
    page_icon="🛡️",
    layout="centered"
)


# 2. Load trained ML model
@st.cache_resource
def load_model():
    return joblib.load("phishshield_model.pkl")


try:
    model = load_model()

except Exception as error:
    st.error(f"Unable to load the trained model: {error}")
    st.stop()


# 3. Dashboard heading
st.title("🛡️ PhishShield 2.0")

st.subheader(
    "Phishing URL Detection and Risk Analysis System"
)

st.write(
    "Analyze a website URL using Machine Learning "
    "and URL-based risk indicators."
)

st.warning(
    "Predictions are estimates, not guarantees. "
    "Never enter sensitive information on an untrusted website."
)


# 4. URL input
url = st.text_input(
    "Enter Website URL",
    placeholder="https://example.com"
).strip()


# 5. Initialize session state
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None


# 6. Analyze URL
if st.button("🔍 Analyze URL", width="stretch"):

    if not validate_url(url):

        st.session_state.analysis_result = None

        st.error(
            "Invalid URL. Enter a complete URL beginning "
            "with http:// or https://"
        )

    else:

        try:
            # Extract URL indicators
            features = extract_all_features(url)

            # Predict URL class
            prediction = int(model.predict([url])[0])

            # Get model-generated scores
            probabilities = model.predict_proba([url])[0]

            classes = list(model.classes_)

            phishing_score = (
                probabilities[classes.index(0)] * 100
            )

            legitimate_score = (
                probabilities[classes.index(1)] * 100
            )

            # Store analysis results
            st.session_state.analysis_result = {
                "url": url,
                "prediction": prediction,
                "phishing_score": phishing_score,
                "legitimate_score": legitimate_score,
                "features": features
            }

        except Exception as error:

            st.session_state.analysis_result = None

            st.error(f"Analysis failed: {error}")


# 7. Display analysis results
result = st.session_state.analysis_result

if result is not None:

    st.divider()

    st.header("Analysis Result")

    # Display prediction
    if result["prediction"] == 0:

        st.error("⚠️ Model Prediction: Likely Phishing")

    else:

        st.success("✅ Model Prediction: Likely Legitimate")

    # Display estimated scores
    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Estimated Phishing Score",
            f"{result['phishing_score']:.2f}%"
        )

    with col2:

        st.metric(
            "Estimated Legitimate Score",
            f"{result['legitimate_score']:.2f}%"
        )

    st.caption(
        "These are model-generated scores, not verified "
        "probabilities of actual website safety."
    )

    # Display URL indicators
    st.header("URL Risk Indicators")

    indicator_names = {
        "url_length": "URL Length",
        "hostname_length": "Hostname Length",
        "dot_count": "Dot Count",
        "hyphen_count": "Hyphen Count",
        "https": "HTTPS Indicator",
        "has_ip": "IP Address Indicator"
    }

    indicator_data = [
        {
            "Indicator": indicator_names.get(key, key),
            "Extracted Value": value
        }
        for key, value in result["features"].items()
    ]

    indicator_df = pd.DataFrame(indicator_data)

    st.dataframe(
        indicator_df,
        hide_index=True,
        width="stretch"
    )

    # Security information
    st.info(
        "HTTPS alone does not guarantee that a website "
        "is legitimate. Always verify unfamiliar websites "
        "independently."
    )


# 8. Footer
st.divider()

st.caption(
    "PhishShield 2.0 | Machine Learning Based "
    "Phishing URL Analysis"
)
