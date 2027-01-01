<div align="center">

# 🌿 AgriSense AI

### *Smart Plant Disease Detection & Farm Assistant*

![Python](https://img.shields.io/badge/PYTHON-LANGUAGE-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TENSORFLOW-DEEP_LEARNING-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Streamlit](https://img.shields.io/badge/STREAMLIT-WEB_APP-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

![scikit-learn](https://img.shields.io/badge/SCIKIT--LEARN-DOCUMENT_SEARCH-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Gemini](https://img.shields.io/badge/GEMINI-CHATBOT-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLITE-DATABASE-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

**Spot crop disease early, from a single leaf photo.**

AgriSense AI detects possible plant diseases, answers farming questions from documents, and keeps track of farm reminders and crop observations.

</div>

---

## 📌 Table of Contents
- [The Problem](#-the-problem)
- [Our Solution](#-our-solution)
- [Key Features](#-key-features)
- [How It Works](#-how-it-works)
- [Model Performance](#-model-performance)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
- [Safety and Limitations](#-safety-and-limitations)

---

## ⚡ The Problem
Farmers may find it hard to identify crop diseases early. Information and records are often spread across different places.

## 💡 Our Solution
One web app for disease detection, document-based answers, reminders and crop history.

## 🎯 Key Features
| Feature | Description |
|---|---|
| 🍃 Disease detection | 14 crops, 38 healthy and disease classes |
| 💬 Chatbot | Answers from documents and lists the files searched |
| ⏰ Reminders | Irrigation, spraying, fertilizing and inspection |
| 📒 Crop history | Dated notes for each crop or field |

## 🧠 How It Works
```mermaid
flowchart LR
    A[Leaf photo] --> B[MobileNetV2] --> C[Disease and confidence]
    D[Question] --> E[Search documents] --> F[Gemini] --> G[Answer]
```

## 📊 Model Performance
| Metric (PlantVillage test images) | Score |
|---|---|
| Accuracy | **94.6%** |
| Accuracy on PlantDoc internet photos | **57.6%** |

> Accuracy on real farm photos has not yet been measured.

## 🧰 Tech Stack
| Layer | Technology |
|---|---|
| Frontend and backend | Streamlit (Python) |
| Model | TensorFlow, MobileNetV2 |
| Chatbot | TF-IDF search, Gemini API |
| Database | SQLite |

## 🚀 Getting Started
```bash
git clone https://github.com/QuantMindLabs/AgriSense-AI.git
cd AgriSense-AI
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
For the chatbot, add `GEMINI_API_KEY = "your-key"` to `.streamlit/secrets.toml` and put PDF or TXT files in `docs`.

## 🔒 Safety and Limitations
- Results are not a confirmed diagnosis. Consult an agriculture expert.
- The chatbot is instructed not to give chemical names or doses.
- Plants outside the 14 supported crops give wrong results.
