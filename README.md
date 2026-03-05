# 📧 Email & SMS Spam Classifier

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A machine learning web application that classifies **Email and SMS messages** as **Spam** or **Not Spam** in real-time. Built with Python, NLTK, scikit-learn, and deployed using Streamlit.

---

## 🚀 Live Demo

> Run the app locally (see instructions below) or deploy it on [Streamlit Cloud](https://streamlit.io/cloud).

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Installation](#-installation)
- [Usage](#-usage)
- [Dataset](#-dataset)
- [Model Performance](#-model-performance)
- [Tech Stack](#-tech-stack)
- [Author](#-author)

---

## 🧠 Overview

This project uses **Natural Language Processing (NLP)** and a **Machine Learning classifier** to detect spam messages. The user inputs any email or SMS text, and the model predicts whether it's spam or legitimate (ham).

---

## ✨ Features

- 🔍 Real-time spam detection via a clean web UI
- 🧹 Full NLP text preprocessing pipeline (lowercasing, tokenization, stopword removal, stemming, punctuation removal)
- 📊 TF-IDF vectorization for feature extraction
- 🤖 Pre-trained ML model loaded from `model.pkl`
- ⚡ Instant prediction with a single click
- 🌐 Deployable on Streamlit Cloud

---

## 📁 Project Structure

```
email-sms-spam-classifier/
│
├── app.py                  # Streamlit web application
├── spam_detection.ipynb    # Model training & EDA notebook
├── spam.csv                # Dataset (SMS Spam Collection)
├── model.pkl               # Trained ML model (pickled)
├── vectorizer.pkl          # TF-IDF vectorizer (pickled)
├── requirements.txt        # Python dependencies
├── LICENSE.md
└── README.md               # Project documentation
```

---

## ⚙️ How It Works

1. **Input** – User enters an email or SMS message in the text box
2. **Preprocessing** –
   - Convert to lowercase
   - Remove punctuation
   - Tokenize the text
   - Remove stopwords (English)
   - Apply Porter Stemming
3. **Vectorization** – Transform processed text using the saved **TF-IDF vectorizer**
4. **Prediction** – Feed the vector into the trained **ML classifier**
5. **Output** – Displays **"Spam"** or **"Not Spam"**

---

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Namanbansal9414/email-sms-spam-classifier.git
cd email-sms-spam-classifier
```

### 2. Create a Virtual Environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate       # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download NLTK Data

```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
```

---

## ▶️ Usage

```bash
streamlit run app.py
```

Then open your browser at `http://localhost:8501`

**Example Inputs:**

| Message | Prediction |
|--------|-----------|
| "Congratulations! You've won a free iPhone. Click here now!" | 🚫 Spam |
| "Hey, are we meeting tomorrow at 10am?" | ✅ Not Spam |
| "WINNER!! Claim your prize of $1000. Call now." | 🚫 Spam |

---

## 📊 Dataset

The model was trained on the **SMS Spam Collection Dataset** (`spam.csv`), which contains:

- **5,572 messages** labeled as `ham` (legitimate) or `spam`
- Sourced from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/SMS+Spam+Collection)

| Label | Count |
|-------|-------|
| Ham   | ~4,825 |
| Spam  | ~747  |

---

## 📈 Model Performance

| Metric    | Score  |
|-----------|--------|
| Accuracy  | ~97%+  |
| Precision | ~99%   |

> Full training details, EDA, and evaluation metrics are available in `spam_detection.ipynb`.

---

## 🧰 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.8+ | Core language |
| Streamlit | Web UI |
| scikit-learn | ML model & TF-IDF |
| NLTK | NLP preprocessing |
| Pandas | Data manipulation |
| Pickle | Model serialization |

---

## 👤 Author

**Naman Bansal**

[![GitHub](https://img.shields.io/badge/GitHub-Namanbansal9414-181717?style=for-the-badge&logo=github)](https://github.com/Namanbansal9414)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-namanbansal9509-0077B5?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/namanbansal9509/)
[![Email](https://img.shields.io/badge/Email-namanbansal9509%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:namanbansal9509@gmail.com)

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute.

---

> ⭐ If you found this project helpful, please consider giving it a **star** on GitHub!
