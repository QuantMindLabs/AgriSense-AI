import json
from pathlib import Path

import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps

MODEL_DIR = Path(__file__).parent / "model"

st.set_page_config(page_title="AgriSense AI", page_icon="🌿")


@st.cache_resource
def load_model():
    model = tf.keras.models.load_model(MODEL_DIR / "final.keras")
    classes = json.loads((MODEL_DIR / "classes.json").read_text())
    return model, classes


def predict(image):
    model, classes = load_model()
    # Same resizing as training. The model does its own rescaling.
    x = tf.image.resize(np.array(image), (224, 224))
    probs = model.predict(x[None], verbose=0)[0]
    top = np.argsort(probs)[::-1][:3]
    return [(classes[i], float(probs[i])) for i in top]


def readable(name):
    crop, condition = name.split("___")
    return crop.replace("_", " "), condition.replace("_", " ").strip()


st.title("🌿 AgriSense AI")
st.write("Upload a clear photo of a single leaf.")
st.caption(
    "Supports: apple, blueberry, cherry, corn, grape, orange, peach, bell pepper, "
    "potato, raspberry, soybean, squash, strawberry and tomato. "
    "Other plants or objects will give wrong results."
)

file = st.file_uploader("Leaf photo", type=["jpg", "jpeg", "png"])

if file:
    image = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
    st.image(image, width=300)

    results = predict(image)
    name, confidence = results[0]
    crop, condition = readable(name)

    st.subheader(f"Crop: {crop}")
    if condition.lower() == "healthy":
        st.success(f"Looks healthy (model confidence {confidence:.0%})")
    else:
        st.error(f"Possible disease: {condition} (model confidence {confidence:.0%})")

    if confidence < 0.70:
        st.warning("The model is not sure. Try a clearer photo or ask an expert.")

    with st.expander("Other possibilities"):
        for other, p in results[1:]:
            c, d = readable(other)
            st.write(f"{c}: {d} ({p:.0%})")

    st.info(
        "This is not a confirmed diagnosis. Consult an agriculture expert "
        "before applying any chemical."
    )