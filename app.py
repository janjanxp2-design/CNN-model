import numpy as np
from PIL import Image
import streamlit as st
import tensorflow as tf

st.set_page_config(
    page_title="Flower Classifier",
    page_icon="🌸",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("🌸 Flower Classifier")
classes = ["Lilly", "Lotus", "Orchid", "Sunflower", "Tulip"]

st.info(
    "**This model is only for five flowers:** Lilly, Lotus, Orchid,"
    " Sunflower, Tulip *(Supported formats: JPG, JPEG, PNG)*"
)


@st.cache_resource
def get_model():
  return tf.keras.models.load_model("flower_cnn_model.keras")


model = get_model()

file = st.file_uploader(
    "Tasveer Drag & Drop karein ya select karein", type=["jpg", "jpeg", "png"]
)

if file is not None:
  img = Image.open(file).convert("RGB")
  st.image(img, width=250)

  arr = np.array(img.resize((128, 128)), dtype=np.float32) / 255.0
  arr = np.expand_dims(arr, axis=0)

  pred = model.predict(arr, verbose=0)[0]
  idx = int(np.argmax(pred))
  confidence = float(pred[idx])

  # Agar yakin 75% (0.75) se kam ho to reject kar dein
  if confidence < 0.75:
    st.error(
        "❌ Yeh tasveer in 5 phoolon (Lilly, Lotus, Orchid, Sunflower, Tulip)"
        " mein se nahi hai!"
    )
  else:
    st.success(f"✅ Result: **{classes[idx]}** ({confidence*100:.1f}% perfect match)")