# 📩 Spam Detection System using Machine Learning

A Machine Learning web application that classifies SMS messages as **Spam** or **Not Spam** using **Natural Language Processing (NLP)** and **Multinomial Naive Bayes**. The application is built with **Python**, **Scikit-learn**, and **Streamlit**.

---

## 🚀 Features

- Detects whether an SMS is **Spam** or **Not Spam**
- Uses **CountVectorizer** for text preprocessing
- Trained using the **Multinomial Naive Bayes** algorithm
- Displays **prediction confidence score**
- Interactive **Streamlit web interface**
- High classification accuracy (~98%)
- Simple and user-friendly interface

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- CountVectorizer
- Multinomial Naive Bayes

---

## 📂 Project Structure

```
Spam_Detection_WebApp/
│
├── app.py
├── train_model.py
├── spam_model.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
└── screenshots/
```

---

## 📊 Dataset

The project uses the **SMS Spam Collection Dataset**, which contains thousands of SMS messages labeled as:

- **Spam**
- **Ham (Not Spam)**

Dataset Source:

https://raw.githubusercontent.com/amankharwal/SMS-Spam-Detection/master/spam.csv

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Aneetagrace03/Spam_Detection_WebApp.git
```

### 2. Navigate to the Project Folder

```bash
cd Spam_Detection_WebApp
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 💻 Example

### Input

```
Congratulations!
You have won ₹5000.
Click here to claim.
```

### Output

```
Prediction : SPAM

Confidence : 99.84%
```

---

### Input

```
Are you coming to college tomorrow?
```

### Output

```
Prediction : NOT SPAM

Confidence : 98.67%
```

---

## 🧠 Machine Learning Workflow

```
SMS Message
      │
      ▼
Text Preprocessing
(CountVectorizer)
      │
      ▼
Feature Extraction
      │
      ▼
Multinomial Naive Bayes
      │
      ▼
Prediction
      │
      ▼
Spam / Not Spam
```

---

## 📈 Model Performance

| Metric | Value |
|---------|--------|
| Algorithm | Multinomial Naive Bayes |
| Vectorizer | CountVectorizer |
| Accuracy | ~98% |

---

## 📷 Screenshots

### Home Page

(Add screenshot here)

### Spam Prediction

(Add screenshot here)

### Not Spam Prediction

(Add screenshot here)

---

## 🔮 Future Improvements

- TF-IDF Vectorizer
- Logistic Regression and SVM comparison
- Model deployment on Streamlit Cloud
- Email spam detection
- Confusion Matrix visualization
- Precision, Recall and F1-Score
- Dark Mode UI
- Real-time prediction analytics

---

## 👩‍💻 Author

**Aneeta Grace Abraham**

GitHub: https://github.com/Aneetagrace03

---

## ⭐ If you like this project

Please consider giving this repository a ⭐ on GitHub!
