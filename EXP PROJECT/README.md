# 💰 SpendSense AI

### Intelligent Personal Finance Behaviour Analysis and Unusual Spending Detection System Using Machine Learning

SpendSense AI is a Python-based personal finance analytics application designed to help users understand their spending behaviour, track transactions, analyse expenses and identify unusual spending patterns using Machine Learning.

## 🚀 Features

- **Financial Dashboard:** View total income, expenses and remaining balance.
- **Transaction Management:** Add, view, search and filter transactions.
- **Automatic Categorisation:** Categorise transactions using keyword-based rules.
- **Spending Analytics:** Interactive charts for category-wise and monthly expenses.
- **Smart Financial Insights:** Rule-based spending insights and recommendations.
- **Unusual Spending Detection:** Isolation Forest machine learning algorithm.
- **Model Evaluation:** Accuracy, precision, recall, F1-score and confusion matrix.
- **Model Comparison:** Compare different Isolation Forest contamination settings.
- **CSV Support:** Import and export transaction data.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Matplotlib

## 🧠 Machine Learning

SpendSense AI uses the Isolation Forest algorithm for unsupervised anomaly detection.

The model analyses transaction features to identify potentially unusual spending patterns.

The project also includes a synthetic dataset for model evaluation. The synthetic data is artificially generated and does not represent real bank transactions.

## 📁 Project Structure

```text
SpendSense-AI/
│
├── app.py
├── generate_dataset.py
├── evaluate_model.py
├── compare_models.py
│
├── day1_csv_test.py
├── day2_cleaning.py
├── day3_categorization.py
├── day4_analytics.py
├── day5_anomaly.py
│
├── data/
│   ├── transactions.csv
│   ├── cleaned_transactions.csv
│   ├── categorized_transactions.csv
│   ├── synthetic_transactions.csv
│   ├── confusion_matrix.png
│   └── model_comparison.csv
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd SpendSense-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install streamlit pandas numpy scikit-learn plotly matplotlib
```

### 6. Run the application

```bash
streamlit run app.py
```

## 📊 Model Evaluation

The project evaluates anomaly detection using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

These results are based on an artificially generated dataset and should not be interpreted as proof of real-world financial fraud detection performance.

## ⚠️ Limitations

- Uses synthetic data for model evaluation.
- Unusual spending detection is not fraud detection.
- Model performance may differ on real-world financial data.
- Transaction categorisation currently uses keyword-based rules.

## 🎓 Project Information

**Project Name:** SpendSense AI

**Domain:** Artificial Intelligence, Machine Learning and FinTech

**Project Type:** B.Tech Computer Science and Engineering Final-Year Project

---

*Built with Python and Streamlit.*