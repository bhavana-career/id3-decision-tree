# 🌳 ID3 Decision Tree Algorithm (Machine Learning Lab)

This project demonstrates the implementation of the **ID3 (Iterative Dichotomiser 3)** algorithm using Python.

---

## 📌 Overview

The ID3 algorithm is used to build a **decision tree** by selecting the attribute with the highest **Information Gain** at each step.

This implementation:
- Trains on the **PlayTennis dataset**
- Constructs a decision tree using entropy
- Classifies new test instances

---

## 🧠 Concepts Used

- Entropy
- Information Gain
- Decision Tree Learning (ID3)
- Supervised Machine Learning

---

## 📂 Project Structure


ID3_DecisionTree/
│── id3.py # Main Python implementation
│── data3.csv # Training dataset
│── data3_test.csv # Test dataset
│── README.md # Project documentation


---

## ▶️ How to Run

1. Open terminal in project folder  
2. Run:

```bash
python id3.py
🌳 Decision Tree Output
Outlook
 ├── Overcast → Yes
 ├── Sunny
 │    └── Humidity
 │         ├── Normal → Yes
 │         └── High → No
 └── Rain
      └── Wind
           ├── Strong → No
           └── Weak → Yes
✅ Sample Test Results
Input:  Rain, Cool, Normal, Strong
Output: No

Input:  Sunny, Mild, Normal, Strong
Output: Yes
