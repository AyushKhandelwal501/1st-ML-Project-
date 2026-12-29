
import os
import streamlit as st
import pandas as pd

from src.mlproject.utils import load_object


# Project paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "artifacts", "model.pkl"
)

PREPROCESSOR_PATH = os.path.join(
    BASE_DIR, "artifacts", "preprocessor.pkl"
)


# Input features
FEATURES = [
    "gender",
    "race_ethnicity",
    "parental_level_of_education",
    "lunch",
    "test_preparation_course",
    "reading_score",
    "writing_score"
]


# Load model and preprocessor
@st.cache_resource
def load_artifacts():

    model = load_object(MODEL_PATH)
    preprocessor = load_object(PREPROCESSOR_PATH)

    return model, preprocessor


# Page configuration
st.set_page_config(
    page_title="Student Math Score Predictor",
    page_icon="🎓",
    layout="wide"
)


# App heading
st.title("🎓 Student Math Score Predictor")

st.write(
    "Enter student details below to predict the math score."
)


# Load artifacts
try:

    model, preprocessor = load_artifacts()

except Exception as e:

    st.error(f"Error loading model: {e}")
    st.stop()


# Sidebar
st.sidebar.title("About Project")

st.sidebar.info(
    """
    This is a Machine Learning Regression Project.

    It predicts a student's math score
    using reading and writing scores
    along with other student information.
    """
)


# Tabs
tab1, tab2 = st.tabs([
    "Single Prediction",
    "Bulk CSV Prediction"
])


# SINGLE PREDICTION
with tab1:

    st.subheader("Enter Student Information")

    with st.form("student_form"):

        col1, col2 = st.columns(2)

        with col1:

            gender = st.selectbox(
                "Gender",
                ["male", "female"]
            )

            race_ethnicity = st.selectbox(
                "Race / Ethnicity",
                [
                    "group A",
                    "group B",
                    "group C",
                    "group D",
                    "group E"
                ]
            )

            parental_level = st.selectbox(
                "Parental Education",
                [
                    "some high school",
                    "high school",
                    "some college",
                    "associate's degree",
                    "bachelor's degree",
                    "master's degree"
                ]
            )

            lunch = st.selectbox(
                "Lunch",
                ["standard", "free/reduced"]
            )

        with col2:

            preparation = st.selectbox(
                "Test Preparation Course",
                ["none", "completed"]
            )

            reading_score = st.number_input(
                "Reading Score",
                min_value=0,
                max_value=100,
                value=70
            )

            writing_score = st.number_input(
                "Writing Score",
                min_value=0,
                max_value=100,
                value=70
            )

        submit = st.form_submit_button(
            "Predict Math Score"
        )

    if submit:

        input_data = pd.DataFrame(
            [[
                gender,
                race_ethnicity,
                parental_level,
                lunch,
                preparation,
                reading_score,
                writing_score
            ]],
            columns=FEATURES
        )

        try:

            transformed_data = preprocessor.transform(
                input_data
            )

            prediction = model.predict(
                transformed_data
            )

            st.success(
                f"Predicted Math Score: {prediction[0]:.2f}"
            )

        except Exception as e:

            st.error(f"Prediction Error: {e}")


# BULK CSV PREDICTION
with tab2:

    st.subheader("Upload Student CSV File")

    st.write(
        "Upload a CSV containing all seven input features."
    )

    uploaded_file = st.file_uploader(
        "Choose CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            input_df = pd.read_csv(uploaded_file)

            missing_columns = [
                col for col in FEATURES
                if col not in input_df.columns
            ]

            if missing_columns:

                st.error(
                    f"Missing columns: {missing_columns}"
                )

            else:

                input_df = input_df[FEATURES]

                st.write("Uploaded Data")
                st.dataframe(input_df)

                if st.button("Predict All Students"):

                    transformed_data = preprocessor.transform(
                        input_df
                    )

                    predictions = model.predict(
                        transformed_data
                    )

                    result_df = input_df.copy()

                    result_df["predicted_math_score"] = (
                        predictions
                    )

                    st.subheader("Prediction Results")

                    st.dataframe(result_df)

                    csv = result_df.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        label="Download Predictions",
                        data=csv,
                        file_name="student_predictions.csv",
                        mime="text/csv"
                    )

        except Exception as e:

            st.error(f"Error processing CSV: {e}")
