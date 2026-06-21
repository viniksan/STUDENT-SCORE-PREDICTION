# Student Marks Prediction Using Machine Learning

## Abstract

This project aims to predict student marks based on study hours using Machine Learning techniques. The project includes data collection, data preprocessing, exploratory data analysis, model training, model comparison, hyperparameter tuning, model saving, and deployment using Streamlit.

## Problem Statement

Students often want to estimate their expected marks based on study effort. This project predicts marks using study hours as the input feature.

## Dataset

The dataset contains:

* StudyHours
* Marks

Sample Data:

| StudyHours | Marks |
| ---------- | ----- |
| 1          | 30    |
| 2          | 35    |
| 3          | 40    |
| 4          | 50    |
| 5          | 55    |

## Data Cleaning

* Checked dataset structure
* Verified no missing values
* Loaded dataset using Pandas

## Exploratory Data Analysis

A scatter plot was generated to visualize the relationship between study hours and marks.

Observation:

* Marks increase as study hours increase.
* Strong positive correlation exists between the variables.

## Feature Engineering

Input Feature (X):

* StudyHours

Target Variable (y):

* Marks

## Machine Learning Models Used

### 1. Linear Regression

R² Score = 0.9984

### 2. Decision Tree Regressor

R² Score = 0.9600

### 3. Random Forest Regressor

R² Score = 0.9937

## Model Comparison

Linear Regression achieved the highest R² score and was selected as the best-performing model.

## Hyperparameter Tuning

GridSearchCV was applied to Random Forest Regressor.

Best Parameters:

* max_depth = 5
* n_estimators = 50

## Model Saving

The trained model was saved using Joblib:

model.pkl

## Deployment

A Streamlit web application was developed to allow users to enter study hours and receive predicted marks.

## Results

The system successfully predicts student marks based on study hours with high accuracy.

Best Model:
Linear Regression

R² Score:
0.9984

## Conclusion

This project demonstrates the complete machine learning workflow from data collection to deployment. The model accurately predicts student marks and provides an easy-to-use web interface.

## Future Scope

* Use larger datasets
* Include attendance and previous scores
* Deploy on cloud platforms
* Add advanced machine learning algorithms

## Technologies Used

* Python
* Pandas
* Matplotlib
* Scikit-Learn
* Joblib
* Streamlit
* VS Code
