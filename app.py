import streamlit as st
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# -----------------------------
# LOAD IRIS DATASET
# -----------------------------

iris = load_iris()

X = iris.data
y = iris.target


# -----------------------------
# SPLIT THE DATASET
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# -----------------------------
# CREATE MACHINE LEARNING MODEL
# -----------------------------

model = RandomForestClassifier()


# -----------------------------
# TRAIN THE MODEL
# -----------------------------

model.fit(X_train, y_train)


# -----------------------------
# TEST THE MODEL
# -----------------------------

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)


# -----------------------------
# STREAMLIT WEB APP
# -----------------------------

st.title("🌸 Iris Flower Classification")

st.write(
    "Enter the flower measurements below and click the Predict button."
)


# Show model accuracy
st.write("Model Accuracy:", round(accuracy * 100, 2), "%")


# -----------------------------
# USER INPUTS
# -----------------------------

sepal_length = st.number_input(
    "Sepal Length (cm)",
    min_value=0.0,
    max_value=10.0,
    value=5.1,
    step=0.1,
    key="sepal_length"
)

sepal_width = st.number_input(
    "Sepal Width (cm)",
    min_value=0.0,
    max_value=10.0,
    value=3.5,
    step=0.1,
    key="sepal_width"
)

petal_length = st.number_input(
    "Petal Length (cm)",
    min_value=0.0,
    max_value=10.0,
    value=1.4,
    step=0.1,
    key="petal_length"
)

petal_width = st.number_input(
    "Petal Width (cm)",
    min_value=0.0,
    max_value=10.0,
    value=0.2,
    step=0.1,
    key="petal_width"
)


# -----------------------------
# PREDICT BUTTON
# -----------------------------

if st.button("Predict Flower"):

    # Create input data
    input_data = [[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]]

    # Make prediction
    prediction = model.predict(input_data)

    # Convert number into flower name
    flower_name = iris.target_names[prediction[0]]

    # Display result
    st.success(f"🌸 Predicted Flower: {flower_name.upper()}")