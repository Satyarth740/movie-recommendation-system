# Movie Recommendation System using Apriori Algorithm

## 📌 Project Overview
This project implements a **Movie Recommendation System** using the **Apriori algorithm** for association rule mining.  
The system analyzes user–movie interaction data to identify frequent itemsets and generate movie recommendations based on viewing patterns.

The project demonstrates the application of **data mining and machine learning concepts** to solve a real-world recommendation problem.

---

## 🎯 Objectives
- Analyze movie viewing patterns
- Discover frequent movie combinations using Apriori
- Generate meaningful movie recommendations
- Build a simple recommendation pipeline

---

## 📂 Dataset
The dataset used in this project is **large (>25MB)** and therefore not uploaded to GitHub.

### Dataset Source
The dataset can be downloaded from **Kaggle**:
- https://www.kaggle.com/

After downloading, place the dataset inside the `DATA/` folder before running the project.

> ⚠️ Note: Large datasets are typically excluded from GitHub repositories and referenced via external sources. This is standard industry practice.

---

## 🧠 Algorithm Used
### Apriori Algorithm
- Identifies frequent itemsets
- Generates association rules
- Helps discover relationships between movies frequently watched together

---

## 🔍 Project Workflow
1. Load and preprocess movie dataset  
2. Convert user-movie interactions into transactional format  
3. Apply Apriori algorithm to find frequent itemsets  
4. Generate association rules  
5. Build a recommendation logic based on rules  

---

## 🛠️ Technologies & Libraries
- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Mlxtend (Apriori & Association Rules)  
- Google Colab / Jupyter Notebook  

---

## 📁 Project Structure
movie-recommendation-system/
│
├── DATA/ # Dataset folder (dataset not uploaded)
├── templates/ # HTML templates (if applicable)
├── app.py # Main application file
├── apriori_model.ipynb # Model development notebook
├── rules.pkl # Saved association rules
└── README.md


---

## ▶️ How to Run the Project
1. Clone the repository
2. Download the dataset from Kaggle
3. Place the dataset inside the `DATA/` folder
4. Open `apriori_model.ipynb` in Jupyter Notebook or Google Colab
5. Run all cells sequentially

(Optional)
- Run `app.py` if a UI or API is implemented

---

## 🏆 Results & Observations
- The Apriori algorithm successfully identified frequent movie combinations
- Association rules helped generate meaningful recommendations
- The system demonstrates how unsupervised learning can be applied to recommendation systems

---

## 🎓 Learning Outcomes
- Understanding of association rule mining
- Hands-on experience with Apriori algorithm
- Practical exposure to recommendation system design
- Experience handling large datasets in ML projects

---

## 📌 Future Improvements
- Integrate collaborative filtering
- Improve recommendation accuracy
- Deploy as a web application
- Optimize performance for large-scale data

---

## 👤 Author
**Satyarth Pandey**  
Machine Learning Project
