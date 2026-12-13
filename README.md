# 📩 SMS / Email Spam Detection Web App

An interactive NLP-based web application built using **Python, Scikit-Learn, and Streamlit** that classifies SMS and email messages into **Spam** or **Ham (Not Spam)** using TF-IDF feature extraction and a Multinomial Naive Bayes classifier.

The application provides real-time predictions, confidence scores, probability visualization, and input validation.

---

## 🚀 Features

- **Text Classification:** Predicts whether a message is Spam or Ham.
- **TF-IDF Vectorization:** Converts raw text into numerical feature representations.
- **Multinomial Naive Bayes:** Uses a probabilistic machine learning algorithm for classification.
- **Prediction Confidence:** Displays the probability of each class.
- **Interactive Visualization:** Shows Spam vs. Ham probabilities using a bar chart.
- **Input Validation:** Handles empty, extremely short, and invalid text inputs.
- **Streamlit Interface:** Provides a simple and interactive web interface.
- **Model Persistence:** Loads pre-trained models using Joblib.

---

## 📁 Project Structure

```text
Spam_Detection_App/
│
├── app.py
├── requirements.txt
├── README.md
│
├── screenshots/
│   ├── valid_input.png
│   └── invalid_input.png
│
└── model/
    ├── nb_model.joblib
    └── tfidf_vectorizer.joblib
```

| File / Directory | Description |
|---|---|
| `app.py` | Streamlit application containing input validation and prediction logic. |
| `requirements.txt` | Required Python libraries and dependencies. |
| `model/` | Contains the trained model and fitted TF-IDF vectorizer. |
| `nb_model.joblib` | Serialized Multinomial Naive Bayes classifier. |
| `tfidf_vectorizer.joblib` | Fitted TF-IDF vectorizer used during training. |
| `screenshots/` | Application screenshots demonstrating predictions and input validation. |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-Learn | Machine learning and feature extraction |
| TF-IDF | Text feature extraction |
| Multinomial Naive Bayes | Spam classification |
| Streamlit | Web application interface |
| Pandas | Data handling and probability visualization |
| NumPy | Numerical operations |
| Joblib | Model serialization and loading |
| Regular Expressions | Input validation |

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Spam_Detection_App.git
```

### 2. Navigate to the Project Directory

```bash
cd Spam_Detection_App
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open automatically in your default browser.

---

## 🖥️ Application Screenshots

### 1. Valid Message Prediction

Demonstrates how the application processes a valid SMS/email message and displays its predicted class along with confidence scores.

<img width="1366" height="768" alt="Screenshot (64)" src="https://github.com/user-attachments/assets/211a886c-bf56-4e28-9b98-bd9dc35dc1df" />


### 2. Invalid Input Handling

Demonstrates how the application handles empty messages, extremely short inputs, and text containing only numbers or symbols.

<img width="1366" height="768" alt="Screenshot (65)" src="https://github.com/user-attachments/assets/a7d636dd-4901-4c93-b827-854228ccbb91" />


---

# 🧠 Model Card: SMS / Email Spam Classifier

## 1. Model Overview

| Attribute | Description |
|---|---|
| Model Type | Supervised Machine Learning |
| Problem Type | Binary Text Classification |
| Feature Extraction | TF-IDF Vectorization |
| Classification Algorithm | Multinomial Naive Bayes |
| Framework | Scikit-Learn |
| Deployment | Streamlit |
| Model Format | Joblib |

The application uses a fitted TF-IDF vectorizer to transform incoming messages into numerical feature vectors. These vectors are then passed to the trained Multinomial Naive Bayes classifier to predict whether a message is Spam or Ham.

## 2. Dataset Information

**Dataset:** SMS Spam Collection Dataset

| Attribute | Description |
|---|---|
| Total Messages | 5,572 |
| Ham Messages | Approximately 86.6% |
| Spam Messages | Approximately 13.4% |
| Target Classes | Ham and Spam |
| Input Data | Short English SMS messages |

The dataset contains labeled SMS messages used for training and evaluating the classification model.

## 3. Model Evaluation

| Evaluation Metric | Result |
|---|---|
| Test Accuracy | Approximately 97–98% |
| Spam Precision | Approximately 98–100% |
| Spam Recall | To be updated with actual evaluation results |

> **Note:** These are indicative values, not verified results. Replace them with the actual evaluation metrics obtained from your test dataset.

## 4. Known Limitations

### 4.1 Out-of-Vocabulary (OOV) and Slang Blindness

TF-IDF recognizes tokens based on the vocabulary learned during training. Consequently, unfamiliar words, intentional misspellings, and obfuscated expressions such as `fr33 c@sh` may not be represented effectively.

### 4.2 Bag-of-Words Context Loss

TF-IDF does not inherently understand semantic meaning or sentence context. Additionally, Naive Bayes assumes conditional independence between features.

As a result, legitimate messages containing suspicious-looking words such as `free`, `urgent`, `OTP`, or `claim` may occasionally be misclassified.

### 4.3 English-Only and Short-Message Bias

The model is primarily trained on short English SMS messages. Its performance may decrease when processing:

- Hindi and Hinglish messages.
- Regional languages.
- Long-form marketing emails.
- HTML-heavy email content.
- Modern spam containing emojis and obfuscated text.

## 5. Out-of-Scope Usage

This model is intended for educational and demonstration purposes. It should not be used as a standalone solution for:

**Enterprise Email Security:** The model is not designed to replace enterprise-grade email security systems or production spam gateways.

**Critical Communication Filtering:** Incorrectly classifying legitimate bank OTPs, medical alerts, or legal notifications could have serious consequences.

**Phishing and Malware Detection:** The model analyzes message text and does not independently inspect URLs, sender domains, attachments, or malicious payloads.

**Advanced Threat Detection:** It is not designed to detect sophisticated spear-phishing attacks or emerging social engineering techniques.

---

## 📦 Requirements

The application requires the following Python packages:

```text
streamlit
scikit-learn
joblib
numpy
pandas
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🔮 Future Improvements

- Support for Hindi and Hinglish message classification.
- Advanced text preprocessing and normalization.
- Experimentation with alternative ML algorithms.
- Integration of URL-based phishing detection.
- Improved model evaluation using Precision, Recall, F1-Score, and Confusion Matrix.
- Deployment through Streamlit Community Cloud.

---

## 👨‍💻 Author

**Aditya**

GitHub: https://github.com/imadittyaa

YouTube: Aditya ML Journey

---

## 📜 License

This project is intended for educational and learning purposes. You may modify and use the code for personal learning and experimentation.
