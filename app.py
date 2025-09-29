import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt

# === 1. Load Dataset ===
df = pd.read_csv("dataset.csv")

st.title("🌳 Decision Tree - Cancer Dataset")

st.subheader("Data Asli")
st.dataframe(df.head())

# === 2. Tentukan Target ===
# Asumsi target kolom bernama "stroke" (sesuai dataset minggu 6)
# Jika target berbeda, ubah di sini
TARGET = "stroke"

X = df.drop(columns=[TARGET])
y = df[TARGET]

# === 3. Preprocessing ===
# Isi missing values
for col in X.columns:
    if X[col].dtype.kind in "biufc":  # numeric
        X[col] = X[col].fillna(X[col].mean())
    else:  # categorical
        X[col] = X[col].fillna(X[col].mode().iloc[0])

# Encode categorical jika ada
obj_cols = X.select_dtypes(include=["object", "category"]).columns.tolist()
for c in obj_cols:
    le = LabelEncoder()
    X[c] = le.fit_transform(X[c].astype(str))

# === 4. Split Data ===
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

st.subheader("Data Training vs Testing")
st.write("Training size:", X_train.shape[0], "rows")
st.write("Testing size :", X_test.shape[0], "rows")

# === 5. Train Decision Tree ===
clf = DecisionTreeClassifier(random_state=42, max_depth=5)
clf.fit(X_train, y_train)

# === 6. Evaluasi ===
y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred)

st.subheader("Evaluasi Model")
st.write("Accuracy:", round(acc*100, 2), "%")
st.text("Classification Report:\n" + classification_report(y_test, y_pred))
st.write("Confusion Matrix:")
st.write(confusion_matrix(y_test, y_pred))

# === 7. Visualisasi Pohon ===
st.subheader("Visualisasi Decision Tree")
fig, ax = plt.subplots(figsize=(16, 10))
plot_tree(
    clf,
    feature_names=X.columns,
    class_names=[str(c) for c in np.unique(y)],
    filled=True,
    ax=ax,
)
st.pyplot(fig)

# === 8. Prediksi Manual ===
st.subheader("Coba Prediksi Manual")

# Buat input untuk tiap fitur (slider/text)
input_data = []
for col in X.columns:
    if X[col].dtype.kind in "biufc":
        val = st.number_input(
            f"{col}", float(X[col].min()), float(X[col].max()), float(X[col].mean())
        )
    else:
        val = st.selectbox(f"{col}", sorted(X[col].unique()))
    input_data.append(val)

if st.button("Prediksi"):
    input_array = np.array([input_data])
    pred = clf.predict(input_array)[0]
    st.success(f"Hasil Prediksi: {pred}")
