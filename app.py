import streamlit as st
from PIL import Image
from recipe_generator import generate_recipe


st.title("🍽️ AI Food Recipe Generator")


uploaded_file = st.file_uploader(
    "Upload food image",
    type=["jpg","jpeg","png"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    file_name = uploaded_file.name

    st.image(image, caption="Uploaded Food")

    if st.button("Generate Recipe"):

        food, recipe = generate_recipe(image, file_name)

        st.success(f"Detected Food: {food}")
        st.write(recipe)