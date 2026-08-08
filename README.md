# AI-Food-Recipe-Generator
AI Food Recipe Generator is a Python-based application that recognizes food images, identifies dishes, generates recipes, and provides nutritional information using artificial intelligence and machine learning.
# 🍽️ AI Food Recipe Generator

An AI-powered food recognition and recipe generation application built using **Python** and **Streamlit**. The application analyzes an uploaded food image, identifies the dish, and generates a recipe along with nutritional information.

## ✨ Features

* 📷 Upload a food image
* 🤖 AI-based food recognition
* 🍛 Supports recognition of various dishes, including Indian foods
* 📝 Automatically generates recipes
* 🥗 Provides nutritional information such as calories, protein, and fat
* 🎨 Simple and user-friendly Streamlit interface
* ⚡ Fast and interactive results

## 🛠️ Technologies Used

* **Python**
* **Streamlit** – Web application interface
* **Machine Learning / AI** – Food image recognition
* **Hugging Face Transformers** – Image classification
* **Groq / LLM** – Recipe generation
* **PIL (Pillow)** – Image processing
* **python-dotenv** – Environment variable management

## 📂 Project Structure

```text
AI_FOOD_RECIPE_GENERATOR/
│
├── app.py
├── recipe_generator.py
├── requirements.txt
├── .env
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-link>
cd AI_FOOD_RECIPE_GENERATOR
```

### 2. Install the required libraries

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project folder and add your API key:

```env
GROQ_API_KEY=your_api_key_here
```

> ⚠️ Never upload your `.env` file or API keys to GitHub.

### 4. Run the application

Open the terminal in the project folder and run:

```bash
streamlit run app.py
```

The application will open in your browser.

## 🚀 How It Works

1. Upload an image of a food item.
2. The AI model analyzes the image.
3. The application identifies the food.
4. The identified dish is sent to the AI recipe generator.
5. The application generates the recipe and nutritional information.
6. The results are displayed through the Streamlit interface.

## 🎯 Objective

The main objective of this project is to use artificial intelligence and machine learning to make food identification and recipe generation easier and more interactive.

## 🔮 Future Enhancements

* 🌎 Support for more international cuisines
* 📊 More detailed nutritional analysis
* 🎤 Voice-based recipe instructions
* ❤️ Save favorite recipes
* 🔍 Improved food recognition accuracy
* 📱 Mobile-friendly interface

## 👩‍💻 Developed With

**Python + Artificial Intelligence + Machine Learning + Streamlit**

---

⭐ If you find this project useful, consider giving the repository a star!
