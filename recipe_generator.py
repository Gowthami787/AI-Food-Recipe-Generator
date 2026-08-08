import os
from dotenv import load_dotenv
from groq import Groq
from transformers import pipeline

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

food_classifier = pipeline(
    "image-classification",
    model="nateraw/food"
)


def generate_recipe(image, file_name):

    name_hint = file_name.rsplit(".", 1)[0]

    print("FILE NAME:", name_hint)

    result = food_classifier(image)

    food_name = result[0]["label"]

    print("AI DETECTED:", food_name)


    if len(name_hint) > 3:
        food_name = name_hint.replace("_", " ")


    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": f"""
Create a complete recipe for {food_name}.
Use emojis and this format:
Give:

🍽️ Food Name

🔥 Nutrition per serving
Calories:

Protein:

Carbohydrates:

Fat:

Fiber:

🧂 Ingredients

👨‍🍳 Cooking Steps

💡 Cooking Tips

Make realistic estimates.
"""
            }
        ]
    )

    return food_name, response.choices[0].message.content