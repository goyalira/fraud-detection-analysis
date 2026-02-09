# Credit Card Fraud Pattern Discovery (EDA)

## About the Project

This project is an **exploratory data analysis (EDA)** study on credit card transactions with the aim of understanding **how fraudulent transactions differ from normal ones**. Instead of directly jumping to machine learning, I focused on analyzing user behavior and transaction patterns to answer a simple question:

What kind of transaction behavior is more likely to be fraudulent?

The project helped me understand how real-world fraud detection relies heavily on **patterns, rules, and explainability**, especially when fraud cases are rare.



## Problem Statement

Credit card fraud datasets usually suffer from **class imbalance**, where fraud transactions form only a very small fraction of the data. Because of this:

* Accuracy alone is not a reliable metric
* Understanding transaction behavior becomes more important than prediction

**Objective:**
To explore the dataset and identify transaction characteristics that are strongly associated with fraud.



## Dataset Overview

The dataset was downloaded from Kaggle and contains anonymized credit card transaction records.

### Columns Explained

* `distance_from_home`: Distance between the transaction location and the cardholder’s home
* `distance_from_last_transaction`: Distance from the previous transaction location
* `ratio_to_median_purchase_price`: How expensive the transaction is compared to the user’s usual spending
* `online_order`: Indicates whether the transaction was online (1) or offline (0)
* `used_chip`: Whether the card chip was used
* `used_pin_number`: Whether a PIN was used
* `fraud`: Target column (1 = fraud, 0 = non-fraud)



## Tools Used

* Python
* Pandas and NumPy for data analysis
* Matplotlib and Seaborn for visualization
* Jupyter Notebook
* Git and GitHub for version control



## Analysis Approach

The analysis was done step by step:

1. Understanding the data structure and distributions
2. Checking class imbalance in the fraud column
3. Comparing fraud vs non-fraud transactions using groupby
4. Visualizing key features using boxplots
5. Studying correlations with the fraud column
6. Creating simple rule-based conditions to analyze fraud probability



## Key Observations

* Fraud transactions generally occur **farther from the customer’s home**
* Transactions with a **very high purchase amount compared to the user’s median spend** show a higher fraud rate
* Online transactions combined with abnormal distance patterns are more likely to be fraudulent
* Behavioral indicators provide more insight than raw transaction values

One example insight:

> Online transactions occurring far from home show a fraud probability of more than 60%.



## Why Pattern-Based Analysis?

Due to the heavy class imbalance in the dataset:

* A model predicting all transactions as non-fraud would still achieve high accuracy
* Hence, analyzing **conditional fraud rates and behavioral patterns** is more meaningful at this stage

This approach also makes the results easier to interpret from a business perspective.



## Project Structure


fraud-detection-analysis/
│
├── data/
│   └── credit_card_transactions.csv
│
├── notebooks/
│   └── fraud_eda.ipynb
│
├── images/
│   └── eda_plots.png
│
├── README.md
└── requirements.txt
```



## What I Learned

* How to perform structured EDA on an imbalanced dataset
* How to interpret group-based statistics instead of relying on accuracy
* How to translate data insights into simple, explainable rules
* How real-world fraud detection focuses on behavior rather than just numbers



## Future Improvements

* Creating a simple fraud risk score using key features
* Extending the analysis using SQL
* Deploying the analysis as an interactive dashboard



Author

Ira Goyal
GitHub: [https://github.com/goyalira](https://github.com/goyalira)



If you’re exploring fraud detection or EDA on imbalanced datasets, feel free to check out the notebook.
