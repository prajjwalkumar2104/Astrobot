# Zodiac & Numerology AI Predictor 🌌

A Python-based application that combines traditional Numerology and Astrology with the power of Google Gemini AI. By providing a Date of Birth (DOB), the app calculates your **Life Path Number**, determines your **Zodiac Sign**, and generates a personalized personality analysis using Generative AI.

## 🚀 Features

* **Life Path Calculation:** Automatically reduces your birth date to its numerological root (including Master Numbers 11, 22, and 33).
* **Zodiac Identification:** Maps your DOB to one of the 12 classic Zodiac signs.
* **AI-Powered Insights:** Connects to the `gemini-1.5-flash` model to provide detailed predictions on:
    * Personality traits & weaknesses.
    * Career strengths & relationship patterns.
    * Famous historical and current figures sharing your profile.
* **Structured Output:** Clean, bulleted reports generated in real-time.

## 🛠️ Technical Skills Learned

Through this project, I explored and implemented:
* **API Integration:** Connecting Python to Google Generative AI (Gemini API).
* **Data Structures:** Using Dictionaries and Lists to map complex astrological traits.
* **DateTime Logic:** Parsing and manipulating user input using the `datetime` module.
* **Prompt Engineering:** Crafting specific instructions for the AI to return structured, concise, and relevant data.

## 📋 Prerequisites

Before running the script, ensure you have:
1.  Python 3.x installed.
2.  A Google Gemini API Key (Get it from [Google AI Studio](https://aistudio.google.com/)).
3.  The required library installed:
    ```bash
    pip install -q -U google-generativeai
    ```

## ⚙️ Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/zodiac-ai-predictor.git](https://github.com/your-username/zodiac-ai-predictor.git)
    cd zodiac-ai-predictor
    ```

2.  **Configure your API Key:**
    Replace the placeholder in the code with your actual key:
    ```python
    genai.configure(api_key="YOUR_ACTUAL_API_KEY")
    ```

3.  **Run the application:**
    ```bash
    python main.py
    ```

4.  **Enter your details:**
    Input your birth date in `YYYY-MM-DD` format when prompted.

## 🧩 Code Structure

* `calculate_numerology(dob)`: Logic to handle iterative digit reduction and Master Numbers.
* `find_Zodiac(dob)`: Conditional logic for date-range mapping.
* `get_zodiac_prediction(...)`: Handles the API call to Gemini for the personalized report.
* `find_similar_people(...)`: A targeted AI search for profile-matching celebrities.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

---
**Disclaimer:** This tool is for educational and entertainment purposes only.
