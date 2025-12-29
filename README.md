# 💊 Pharmacy Safety Explainer Bot

The **Pharmacy Safety Explainer Bot** is a responsible AI-powered web application designed to provide **educational explanations** about pharmacy safety and operational practices.  
Built using **Streamlit** and **Google Gemini**, this project demonstrates how generative AI can be safely applied in **regulated healthcare environments** without replacing licensed professionals.

---

## 🎯 Project Objective

The goal of this project is to:
- Educate users about pharmacy safety rules and standard operations
- Prevent misuse of AI for medical advice or prescriptions
- Demonstrate ethical and compliant use of generative AI in healthcare

---

## 🔐 Safety & Compliance

This system is **strictly limited to explanation-only content**.

### ✅ Allowed Topics
- Prescription handling rules  
- Medicine storage guidelines  
- Expiry date importance  
- Pharmacist responsibilities  

### ❌ Not Allowed
- Medical diagnosis  
- Medicine recommendations  
- Dosage instructions  
- Treatment advice  

If a restricted query is asked, the bot **politely refuses** and advises the user to consult a **licensed pharmacist or doctor**.

---

## ✨ Features

- AI-powered explanations using Google Gemini
- Strict safety rules enforced through prompt engineering
- Controlled response length (300–500 words)
- Clean and professional healthcare-focused UI
- Secure API key handling using environment variables
- Streamlit-based interactive web application

---

## 🛠️ Tech Stack

- **Programming Language:** Python  
- **Frontend Framework:** Streamlit  
- **AI Model:** Google Gemini (Flash series)  
- **Environment Management:** python-dotenv  

---

## 🧠 How It Works

1. The user enters a pharmacy-related safety question.
2. The system applies strict prompt rules to limit the scope.
3. Google Gemini generates an explanation-only response.
4. Unsafe medical advice requests are politely refused.
5. The final response is displayed in a clean Streamlit UI.


## 🚀 How to Run the Project Locally

### 1️⃣ Clone the Repository
```bash
git clone <your-repository-url>
cd pharmacy-safety-explainer-bot
