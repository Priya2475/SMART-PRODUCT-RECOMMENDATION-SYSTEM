# SMART-PRODUCT-RECOMMENDATION-SYSTEM
# 🛒 Smart Product Recommendation System

## 📌 Overview

The **Smart Product Recommendation System** is a machine learning project designed to provide personalized product recommendations for users in an e-commerce environment. The system analyzes user interaction data and recommends products based on similar user behavior.

This project solves the problem of **information overload in online shopping**, where customers struggle to find relevant products among thousands of available options.

---

## 🎯 Problem Statement

E-commerce platforms contain millions of products across multiple categories. Showing the same popular products to every user reduces personalization and affects customer engagement.

This project aims to build an AI-powered recommendation system that:

* Analyzes user behavior
* Finds similarities between users
* Recommends personalized products
* Handles cold-start scenarios
* Evaluates recommendation quality using Precision@K

---

## 🚀 Features

✅ Personalized product recommendations
✅ Collaborative filtering approach
✅ Cosine similarity implementation
✅ Cold-start handling using popular products fallback
✅ Precision@5 evaluation metric
✅ Average Precision calculation
✅ Interactive web UI using Streamlit
✅ Real-time recommendation generation

---

## 🧠 Recommendation Logic

The project uses **Collaborative Filtering (User-Based)**.

### Working:

1. Load cleaned user interaction dataset
2. Split data into training and testing sets
3. Create User-Item Matrix
4. Compute Cosine Similarity between users
5. Identify similar users
6. Recommend products liked by similar users
7. Remove already interacted items
8. Handle empty recommendations using popular products
9. Evaluate model using Precision@5

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Git & GitHub

---

## 📂 Project Structure

```text
recommendation-system/
│── cleaned_data.csv
│── recommender.py
│── app.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone <your-github-link>
cd recommendation-system
```

Install dependencies:

```bash
pip install pandas numpy scikit-learn streamlit
```

---

## ▶️ Run Project

### Run backend test:

```bash
python recommender.py
```

### Run UI:

```bash
streamlit run app.py
```

---

## 📊 Model Evaluation

Evaluation metric used:

**Precision@5**

Formula:

Precision@5 = Relevant Recommended Items / 5

The model is also evaluated using **Average Precision@5 across multiple users** for reliable performance measurement.

---

## 🖥️ User Interface

The Streamlit application allows:

* Enter User ID
* Generate recommendations instantly
* View personalized recommended product IDs

---

## 📌 Sample Output

Example:

User ID: 234

Recommended Products:

* 187946
* 5411
* 461686
* 257040
* 219512

Average Precision@5: 0.004

---

## 🔮 Future Enhancements

* Hybrid recommendation system
* Product metadata integration
* Recommendation explainability
* Better ranking algorithms
* Product image display
* Cloud deployment

---

## 👩‍💻 Author

Developed as part of an academic Data Analytics / Machine Learning project.
