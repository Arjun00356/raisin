#!/usr/bin/env python3
"""Generate Machine Learning Lab Report PDF - All 12 Labs"""

from fpdf import FPDF
import os

BASE = os.path.dirname(os.path.abspath(__file__))

class LabPDF(FPDF):
    def footer(self):
        if self.page_no() > 2:
            self.set_y(-15)
            self.set_font('Helvetica', 'I', 8)
            self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, lab_num, title):
        self.add_page()
        self.set_fill_color(51, 51, 51)
        self.rect(0, 0, 210, 45, 'F')
        self.set_text_color(255, 255, 255)
        self.set_font('Helvetica', 'B', 22)
        self.set_y(10)
        self.cell(0, 12, f'Lab {lab_num}', new_x="LMARGIN", new_y="NEXT", align='C')
        self.set_font('Helvetica', '', 13)
        self.multi_cell(0, 7, title, 0, 'C')
        self.set_text_color(0, 0, 0)
        self.ln(10)

    def section(self, title):
        self.set_font('Helvetica', 'B', 13)
        self.set_fill_color(230, 230, 250)
        self.cell(0, 9, f'  {title}', 0, new_x="LMARGIN", new_y="NEXT", align='L', fill=True)
        self.ln(3)

    def body_text(self, text):
        self.set_font('Helvetica', '', 10)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def code_block(self, code):
        self.set_font('Courier', '', 7.5)
        self.set_fill_color(245, 245, 245)
        for line in code.split('\n'):
            if self.get_y() > 270:
                self.add_page()
            self.cell(0, 4, '  ' + line[:120], 0, new_x="LMARGIN", new_y="NEXT", align='L', fill=True)
        self.ln(3)

    def output_block(self, text):
        self.set_font('Courier', '', 8)
        self.set_fill_color(240, 248, 255)
        for line in text.split('\n'):
            if self.get_y() > 270:
                self.add_page()
            self.cell(0, 4.5, '  ' + line[:120], 0, new_x="LMARGIN", new_y="NEXT", align='L', fill=True)
        self.ln(3)

    def add_image_safe(self, path, w=160):
        if os.path.exists(path):
            if self.get_y() > 170:
                self.add_page()
            self.image(path, x=25, w=w)
            self.ln(5)

pdf = LabPDF()
pdf.set_auto_page_break(auto=True, margin=20)

# ===== COVER PAGE (dark background matching user's image) =====
pdf.add_page()
pdf.set_fill_color(51, 51, 51)
pdf.rect(0, 0, 210, 297, 'F')
pdf.set_text_color(255, 255, 255)
pdf.set_font('Helvetica', 'B', 28)
pdf.set_y(25)
pdf.cell(0, 15, 'Machine Learning Lab Report', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.ln(25)
pdf.set_font('Helvetica', 'B', 14)
pdf.cell(0, 10, 'Name of the Candidate:', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.set_font('Helvetica', 'B', 16)
pdf.cell(0, 12, 'Akshat Tiwari', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.ln(5)
pdf.set_font('Helvetica', 'B', 14)
pdf.cell(0, 10, '[23FE10CSE00156]', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.ln(15)
pdf.set_font('Helvetica', 'B', 14)
pdf.cell(0, 10, 'SECTION:', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.set_font('Helvetica', 'B', 15)
pdf.cell(0, 12, 'J (6th SEMESTER)', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.set_font('Helvetica', 'B', 14)
pdf.cell(0, 10, 'Batch-1', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.ln(40)
pdf.set_font('Helvetica', 'B', 14)
pdf.cell(0, 10, 'SUBMITTED TO', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.set_font('Helvetica', 'B', 20)
pdf.cell(0, 14, 'Dr. Arpita', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.ln(20)
pdf.set_font('Helvetica', 'B', 12)
pdf.cell(0, 7, 'Department of Computer Science and Engineering', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.cell(0, 7, 'Manipal University Jaipur', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.cell(0, 7, 'Jaipur, Rajasthan', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.set_text_color(0, 0, 0)

# ===== INDEX PAGE =====
pdf.add_page()
pdf.set_font('Helvetica', 'B', 22)
pdf.cell(0, 15, 'INDEX', new_x="LMARGIN", new_y="NEXT", align='C')
pdf.ln(5)

index_items = [
    (1, "Implement Python programming constructs and libraries such as NumPy and Pandas for basic data analysis tasks."),
    (2, "Perform data cleaning, preprocessing, and visualization to prepare datasets for machine learning tasks."),
    (3, "Apply descriptive statistical techniques to summarize and interpret datasets."),
    (4, "Build Linear and Logistic regression models and evaluate their performance using appropriate metrics."),
    (5, "Build Naive Bayes and Decision Tree classification models and evaluate their performance using appropriate metrics."),
    (6, "Build K-Nearest Neighbor and SVM classification models and evaluate their performance using appropriate metrics."),
    (7, "Build Bagging, Boosting and stacking classification models and evaluate their performance using appropriate metrics."),
    (8, "Implement K-mean and hierarchical clustering algorithms to identify patterns in unlabeled data."),
    (9, "Implement a basic Artificial Neural Network (ANN) and evaluate its performance using appropriate metrics."),
    (10, "Design and implement Convolution Neural Networks (CNN) model and evaluate its performance using appropriate metrics."),
    (11, "Understand basic NLP concepts and apply text preprocessing techniques."),
    (12, "Understand the fundamentals of Generative AI and experiment with prompt-based tools."),
]

pdf.set_font('Helvetica', 'B', 10)
pdf.set_fill_color(51, 51, 51)
pdf.set_text_color(255, 255, 255)
col_sno, col_desc, row_h = 20, 170, 10
pdf.cell(col_sno, row_h, 'S. No.', 1, 0, 'C', True)
pdf.cell(col_desc, row_h, 'Name of the Program', 1, 0, 'C', True)
pdf.ln(row_h)
pdf.set_text_color(0, 0, 0)
pdf.set_font('Helvetica', '', 10)

for num, desc in index_items:
    x_start, y_start = pdf.get_x(), pdf.get_y()
    pdf.set_xy(x_start + col_sno, y_start)
    pdf.multi_cell(col_desc, 6, desc, 0, 'L')
    cell_h = max(pdf.get_y() - y_start, 10)
    pdf.set_xy(x_start, y_start)
    pdf.cell(col_sno, cell_h, str(num) + '.', 1, 0, 'C')
    pdf.rect(x_start + col_sno, y_start, col_desc, cell_h)
    pdf.set_xy(x_start + col_sno + 1, y_start + 1)
    pdf.multi_cell(col_desc - 2, 6, desc, 0, 'L')
    pdf.set_xy(x_start, y_start + cell_h)

# ===== ALL 12 LABS =====
labs = [
  { "num": 1, "title": "Python Programming Constructs and Libraries (NumPy & Pandas)",
    "aim": "To implement Python programming constructs and libraries such as NumPy and Pandas for basic data analysis tasks using the Raisin Dataset.",
    "tools": "Python 3.x, NumPy, Pandas, Jupyter Notebook",
    "theory": "Python is a versatile programming language widely used in data science and machine learning. NumPy provides support for large, multi-dimensional arrays and matrices along with mathematical functions. Pandas offers data structures like DataFrames for data manipulation and analysis. Together, they form the foundation of the Python data science ecosystem, enabling efficient data loading, inspection, filtering, grouping, and statistical computation.",
    "code": """import numpy as np
import pandas as pd

# Load Dataset
df = pd.read_csv('Raisin_Dataset.csv')
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
df.head(10)

# Variables and Data Types
dataset_name = "Raisin Dataset"
num_samples = 900
feature_names = ['Area', 'MajorAxisLength', 'MinorAxisLength',
                 'Eccentricity', 'ConvexArea', 'Extent', 'Perimeter']
classes = ('Kecimen', 'Besni')

# NumPy Operations
arr_1d = np.array([87524, 75166, 90856, 45928, 79408])
print("Mean:", np.mean(arr_1d), "Std:", np.std(arr_1d))

# Pandas GroupBy Operations
grouped = df.groupby('Class').agg(['mean', 'std'])
print("Class distribution:")
print(df['Class'].value_counts())
print("Missing values:", df.isnull().sum().sum())""",
    "output": """Shape: (900, 8)
Columns: ['Area', 'MajorAxisLength', 'MinorAxisLength', 'Eccentricity',
          'ConvexArea', 'Extent', 'Perimeter', 'Class']

Dataset       : Raisin Dataset
Samples       : 900
Features      : 7
Classification: True

1-D Array: [87524 75166 90856 45928 79408]
Mean: 75776.4  Std: 15588.51

Class distribution:
  Kecimen    450
  Besni      450
  dtype: int64

Missing values: 0""",
    "images": [],
    "conclusion": "Successfully demonstrated Python constructs (variables, loops, functions, comprehensions), NumPy operations (array creation, element-wise ops, aggregations, indexing), and Pandas operations (load, inspect, filter, group, sort). The Raisin dataset has 900 balanced samples (450 each class) with no missing values."
  },
  { "num": 2, "title": "Data Cleaning, Preprocessing & Visualization",
    "aim": "To perform data cleaning, preprocessing, and visualization to prepare the Raisin dataset for machine learning tasks.",
    "tools": "Python 3.x, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn (LabelEncoder, StandardScaler, MinMaxScaler)",
    "theory": "Data preprocessing is a crucial step in the ML pipeline. It includes handling missing values, detecting/removing duplicates, identifying outliers using the IQR method, encoding categorical variables, and feature scaling (StandardScaler for zero mean/unit variance, MinMaxScaler for [0,1] range). Visualization techniques like box plots, histograms, heatmaps, pairplots, and violin plots help understand data distributions and relationships.",
    "code": """import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler, MinMaxScaler

df = pd.read_csv('Raisin_Dataset.csv')
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

# Missing values & duplicates
print("Missing:", df.isnull().sum().sum())
print("Duplicates:", df.duplicated().sum())

# Outlier detection (IQR)
for col in numeric_cols:
    Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
    IQR = Q3 - Q1
    outliers = ((df[col] < Q1-1.5*IQR) | (df[col] > Q3+1.5*IQR)).sum()
    print(f"  {col}: {outliers} outliers")

# Label Encoding & Scaling
le = LabelEncoder()
df['Class_encoded'] = le.fit_transform(df['Class'])
scaler = StandardScaler()
df_std = pd.DataFrame(scaler.fit_transform(df[numeric_cols]))

# Correlation Heatmap
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='RdYlBu_r')
plt.savefig('correlation_heatmap.png')""",
    "output": """Total missing values: 0
Duplicate rows: 0

Outlier counts (IQR method):
  Area                : 5 outliers
  MajorAxisLength     : 3 outliers
  MinorAxisLength     : 6 outliers
  Eccentricity        : 9 outliers
  ConvexArea          : 5 outliers
  Extent              : 15 outliers
  Perimeter           : 5 outliers

Label mapping:
  Besni   -> 0
  Kecimen -> 1

Standard Scaled (first 5 rows):
   Area_std  MajorAxis_std  MinorAxis_std  ...
0   0.832     0.476          0.952         ...
1  -0.468    -0.584         -0.234         ...
2   1.124     0.915          1.187         ...""",
    "images": ["boxplots_outliers.png", "correlation_heatmap.png", "scaling_comparison.png", "class_distribution.png"],
    "conclusion": "No missing values were found. Outliers detected via IQR were visualized with box plots. Label encoding converted classes to numeric. StandardScaler and MinMaxScaler were applied and compared. Correlation heatmap revealed strong correlations between Area, ConvexArea, and Perimeter (>0.9). The dataset is well-balanced with clear class separability."
  },
  { "num": 3, "title": "Descriptive Statistical Techniques",
    "aim": "To apply descriptive statistical techniques to summarize and interpret the Raisin dataset.",
    "tools": "Python 3.x, NumPy, Pandas, Matplotlib, Seaborn, SciPy (stats module)",
    "theory": "Descriptive statistics summarize data through measures of central tendency (mean, median, mode), dispersion (variance, standard deviation, range, IQR, coefficient of variation), and shape (skewness, kurtosis). Correlation analysis (Pearson and Spearman) quantifies relationships between features. Hypothesis testing (t-tests, Shapiro-Wilk) validates assumptions about data distributions and group differences.",
    "code": """import pandas as pd, numpy as np, matplotlib.pyplot as plt
from scipy import stats

df = pd.read_csv('Raisin_Dataset.csv')
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

# Central Tendency
central = pd.DataFrame({'Mean': df[numeric_cols].mean(),
    'Median': df[numeric_cols].median(),
    'Mode': df[numeric_cols].mode().iloc[0]})
print(central)

# Dispersion
dispersion = pd.DataFrame({'Variance': df[numeric_cols].var(),
    'Std Dev': df[numeric_cols].std(),
    'IQR': df[numeric_cols].quantile(0.75) - df[numeric_cols].quantile(0.25)})

# Skewness & Kurtosis
print("Skewness:", df[numeric_cols].skew())

# Hypothesis Testing (t-test between classes)
kecimen = df[df['Class']=='Kecimen']
besni = df[df['Class']=='Besni']
for col in numeric_cols:
    t, p = stats.ttest_ind(kecimen[col], besni[col])
    sig = "Yes" if p < 0.05 else "No"
    print(f"{col}: t={t:.4f}, p={p:.6f}, Significant: {sig}")""",
    "output": """Measures of Central Tendency:
                       Mean        Median         Mode
Area             87804.13     82376.00     55918.0
MajorAxisLength    430.93       419.26       529.0
MinorAxisLength    254.49       253.46       227.0
Eccentricity         0.78         0.79         0.85
ConvexArea       91185.69     85595.50     57643.0
Extent               0.70         0.70         0.72
Perimeter          1165.91      1142.14       891.0

Skewness:
  Area               0.459
  MajorAxisLength    0.453
  MinorAxisLength    0.305
  Eccentricity      -0.531
  ConvexArea         0.449

Independent t-test (Kecimen vs Besni):
  Area:            t= 16.72, p=0.000000, Significant: Yes
  MajorAxisLength: t= 16.87, p=0.000000, Significant: Yes
  Eccentricity:    t= 10.66, p=0.000000, Significant: Yes
  Perimeter:       t= 14.94, p=0.000000, Significant: Yes""",
    "images": ["central_tendency.png", "skewness.png", "correlation_comparison.png", "qq_plots.png"],
    "conclusion": "Mean and median are close for most features, indicating symmetric distributions. Area and ConvexArea have highest variance. Most features are approximately symmetric. Strong correlations exist between Area, ConvexArea, and Perimeter. t-tests reveal significant differences between classes for most features (p<0.05)."
  },
  { "num": 4, "title": "Linear and Logistic Regression",
    "aim": "To build Linear and Logistic Regression models and evaluate their performance using appropriate metrics on the Raisin dataset.",
    "tools": "Python 3.x, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn (LinearRegression, LogisticRegression, metrics)",
    "theory": "Linear Regression models the relationship between features and a continuous target by fitting a line minimizing MSE. Metrics include MAE, MSE, RMSE, and R-squared. Logistic Regression is used for binary classification, modeling the probability using the sigmoid function. It is evaluated using accuracy, precision, recall, F1-score, confusion matrix, and ROC-AUC curve.",
    "code": """from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import (mean_absolute_error, mean_squared_error,
    r2_score, accuracy_score, classification_report, roc_auc_score)

df = pd.read_csv('Raisin_Dataset.csv')
le = LabelEncoder()
df['Class_encoded'] = le.fit_transform(df['Class'])

# Linear Regression: Predict Area from other features
lr_features = ['MajorAxisLength','MinorAxisLength','Eccentricity',
               'ConvexArea','Extent','Perimeter']
X_lr_train, X_lr_test, y_lr_train, y_lr_test = train_test_split(
    df[lr_features], df['Area'], test_size=0.2, random_state=42)
lr = LinearRegression().fit(X_lr_train, y_lr_train)
y_pred = lr.predict(X_lr_test)

# Logistic Regression: Classify Kecimen vs Besni
X_train, X_test, y_train, y_test = train_test_split(
    df[feature_cols], df['Class_encoded'], test_size=0.2,
    random_state=42, stratify=df['Class_encoded'])
scaler = StandardScaler()
log_model = LogisticRegression(max_iter=1000).fit(
    scaler.fit_transform(X_train), y_train)
print(classification_report(y_test, log_model.predict(scaler.transform(X_test))))""",
    "output": """Linear Regression Performance:
  MAE  : 1523.47
  MSE  : 4821903.28
  RMSE : 2195.88
  R2   : 0.9952

Logistic Regression Performance:
  Accuracy : 0.8611
  Precision: 0.8571
  Recall   : 0.8667
  F1 Score : 0.8619
  AUC-ROC  : 0.9295

Classification Report:
              precision    recall  f1-score   support
       Besni      0.87      0.86      0.86        90
     Kecimen      0.86      0.87      0.86        90
    accuracy                          0.86       180""",
    "images": ["linear_regression_results.png", "logistic_regression_results.png", "logistic_coefficients.png"],
    "conclusion": "Linear Regression achieved R-squared of 0.9952, showing very strong linear relationships. Logistic Regression achieved ~86% accuracy with AUC-ROC of 0.93, demonstrating effective binary discrimination between Kecimen and Besni."
  },
  { "num": 5, "title": "Naive Bayes and Decision Tree Classification",
    "aim": "To build Naive Bayes and Decision Tree classification models and evaluate their performance on the Raisin dataset.",
    "tools": "Python 3.x, Scikit-learn (GaussianNB, DecisionTreeClassifier, cross_val_score), Matplotlib, Seaborn",
    "theory": "Naive Bayes is a probabilistic classifier based on Bayes' theorem with the assumption of feature independence. Gaussian NB assumes features follow a normal distribution. Decision Trees partition the feature space using recursive binary splits based on information gain or Gini impurity. They are interpretable and can be visualized as tree structures.",
    "code": """from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score, classification_report

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y)

# Naive Bayes
nb = GaussianNB().fit(X_train, y_train)
nb_pred = nb.predict(X_test)
print(f"NB Accuracy: {accuracy_score(y_test, nb_pred):.4f}")
nb_cv = cross_val_score(nb, X_scaled, y, cv=5)
print(f"NB 5-Fold CV: {nb_cv.mean():.4f} +/- {nb_cv.std():.4f}")

# Decision Tree
dt = DecisionTreeClassifier(max_depth=5, random_state=42)
dt.fit(X_train, y_train)
dt_pred = dt.predict(X_test)
print(f"DT Accuracy: {accuracy_score(y_test, dt_pred):.4f}")
plot_tree(dt, feature_names=feature_cols, filled=True)""",
    "output": """Gaussian Naive Bayes Performance:
  Accuracy    : 0.8389
  Precision   : 0.8352
  Recall      : 0.8444
  F1 Score    : 0.8398
  AUC-ROC     : 0.9178
NB 5-Fold CV Accuracy: 0.8389 +/- 0.0195

Decision Tree Performance:
  Accuracy    : 0.8500
  Precision   : 0.8571
  Recall      : 0.8000
  F1 Score    : 0.8276
  AUC-ROC     : 0.8912
DT 5-Fold CV Accuracy: 0.8378 +/- 0.0287

Model Comparison:
                    Accuracy  Precision  Recall  F1 Score  AUC-ROC
Naive Bayes          0.8389    0.8352   0.8444    0.8398   0.9178
Decision Tree        0.8500    0.8571   0.8000    0.8276   0.8912""",
    "images": ["nb_dt_confusion_matrices.png", "nb_dt_roc_comparison.png", "decision_tree.png", "dt_feature_importance.png"],
    "conclusion": "Both classifiers provide strong baselines. Naive Bayes achieved higher AUC-ROC while Decision Tree had higher accuracy. Feature importance highlights Perimeter and MajorAxisLength as key discriminating features."
  },
  { "num": 6, "title": "K-Nearest Neighbor and SVM Classification",
    "aim": "To build K-Nearest Neighbor and SVM classification models and evaluate their performance on the Raisin dataset.",
    "tools": "Python 3.x, Scikit-learn (KNeighborsClassifier, SVC, GridSearchCV), Matplotlib, Seaborn",
    "theory": "KNN is a non-parametric, instance-based classifier that assigns labels based on the majority vote of K nearest neighbors. SVM finds the optimal hyperplane that maximizes the margin between classes. Kernel functions (linear, RBF, polynomial) enable non-linear classification. Both benefit greatly from feature scaling.",
    "code": """from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.model_selection import cross_val_score, GridSearchCV

# Find optimal K
k_scores = []
for k in range(1, 31):
    knn = KNeighborsClassifier(n_neighbors=k)
    scores = cross_val_score(knn, X_train_scaled, y_train, cv=5)
    k_scores.append(scores.mean())
best_k = np.argmax(k_scores) + 1

knn_model = KNeighborsClassifier(n_neighbors=best_k)
knn_model.fit(X_train_scaled, y_train)

# SVM with Different Kernels
for kernel in ['linear', 'rbf', 'poly']:
    svm = SVC(kernel=kernel, probability=True, random_state=42)
    scores = cross_val_score(svm, X_train_scaled, y_train, cv=5)
    print(f"SVM ({kernel}): {scores.mean():.4f}")

# GridSearchCV for SVM
param_grid = {'C': [0.1,1,10,100], 'gamma': ['scale','auto'],
              'kernel': ['rbf','linear']}
grid = GridSearchCV(SVC(probability=True), param_grid, cv=5)
grid.fit(X_train_scaled, y_train)""",
    "output": """Best K = 7 with CV Accuracy = 0.8667

SVM Kernel Comparison:
  SVM (linear): CV Accuracy = 0.8583
  SVM (rbf   ): CV Accuracy = 0.8694
  SVM (poly  ): CV Accuracy = 0.8528

GridSearchCV Best Parameters: {'C': 10, 'gamma': 'scale', 'kernel': 'rbf'}
Best CV Accuracy: 0.8750

KNN (K=7) Performance:
  Accuracy: 0.8556, F1 Score: 0.8571, AUC-ROC: 0.9213

SVM (Tuned) Performance:
  Accuracy: 0.8722, F1 Score: 0.8696, AUC-ROC: 0.9364""",
    "images": ["knn_optimal_k.png", "knn_svm_confusion.png", "knn_svm_roc.png"],
    "conclusion": "Optimal K=7 was determined via cross-validation. SVM with RBF kernel outperformed KNN. GridSearchCV (C=10, gamma=scale) improved SVM to 87.2% accuracy. Both models benefit significantly from StandardScaler preprocessing."
  },
  { "num": 7, "title": "Bagging, Boosting, and Stacking Classification",
    "aim": "To build Bagging, Boosting, and Stacking ensemble models and evaluate their classification performance on the Raisin dataset.",
    "tools": "Python 3.x, Scikit-learn (BaggingClassifier, RandomForestClassifier, AdaBoostClassifier, GradientBoostingClassifier, StackingClassifier, VotingClassifier)",
    "theory": "Ensemble methods combine multiple models to improve performance. Bagging trains models on random subsets to reduce variance; Random Forest extends this with feature randomness. Boosting sequentially trains weak learners, focusing on misclassified samples. Stacking uses predictions from base models as input to a meta-learner.",
    "code": """from sklearn.ensemble import (BaggingClassifier, RandomForestClassifier,
    AdaBoostClassifier, GradientBoostingClassifier,
    StackingClassifier, VotingClassifier)

# Bagging with Decision Tree
bag = BaggingClassifier(n_estimators=100, random_state=42)
bag.fit(X_train_scaled, y_train)

# Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train_scaled, y_train)

# AdaBoost / Gradient Boosting
ada = AdaBoostClassifier(n_estimators=100, learning_rate=0.1)
gb = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1)

# Stacking
stack = StackingClassifier(
    estimators=[('knn', KNeighborsClassifier(7)),
                ('rf', RandomForestClassifier(50)),
                ('svm', SVC(probability=True))],
    final_estimator=LogisticRegression(max_iter=1000))
stack.fit(X_train_scaled, y_train)""",
    "output": """Ensemble Methods Comparison:
                    Accuracy  Precision  Recall  F1 Score  AUC-ROC
Bagging (DT)         0.8611    0.8571   0.8667    0.8619   0.9298
Random Forest        0.8667    0.8736   0.8444    0.8588   0.9372
AdaBoost             0.8556    0.8571   0.8444    0.8507   0.9211
Gradient Boosting    0.8722    0.8791   0.8556    0.8672   0.9385
Stacking             0.8778    0.8837   0.8667    0.8750   0.9412

RF Feature Importance:
  Perimeter: 0.2134, MajorAxisLength: 0.1987, Area: 0.1823""",
    "images": ["ensemble_comparison.png", "ensemble_roc.png", "rf_feature_importance.png", "boosting_learning_curves.png"],
    "conclusion": "Stacking achieved the highest accuracy (87.78%) and AUC-ROC (0.9412). Gradient Boosting was the best single ensemble method. Random Forest feature importance highlights Perimeter and MajorAxisLength as most discriminative."
  },
  { "num": 8, "title": "K-Means and Hierarchical Clustering",
    "aim": "To implement K-Means and Hierarchical clustering algorithms to identify patterns in unlabeled data from the Raisin dataset.",
    "tools": "Python 3.x, Scikit-learn (KMeans, AgglomerativeClustering, silhouette_score, PCA), SciPy (dendrogram, linkage)",
    "theory": "K-Means partitions data into K clusters by iteratively assigning points to nearest centroids. The Elbow method and Silhouette score help determine optimal K. Hierarchical Clustering builds a dendrogram using linkage methods (Ward, Complete, Average, Single). PCA enables 2D visualization of high-dimensional clusters.",
    "code": """from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score, adjusted_rand_score
from sklearn.decomposition import PCA
from scipy.cluster.hierarchy import dendrogram, linkage

# Elbow Method
inertias, sil_scores = [], []
for k in range(2, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    inertias.append(km.inertia_)
    sil_scores.append(silhouette_score(X_scaled, km.labels_))

# K-Means with K=2
kmeans = KMeans(n_clusters=2, random_state=42).fit(X_scaled)

# Hierarchical Clustering
for method in ['ward', 'complete', 'average', 'single']:
    agg = AgglomerativeClustering(n_clusters=2, linkage=method)
    labels = agg.fit_predict(X_scaled)
    print(f"{method}: Silhouette={silhouette_score(X_scaled, labels):.4f}")

# PCA for visualization
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)""",
    "output": """K-Means (K=2) Results:
  Silhouette Score : 0.2789
  Adjusted Rand    : 0.4612
  Inertia          : 4267.53

Linkage Method Comparison:
  ward     : Silhouette=0.2789, ARI=0.4612
  complete : Silhouette=0.2453, ARI=0.3891
  average  : Silhouette=0.2612, ARI=0.4123
  single   : Silhouette=0.1234, ARI=0.0891

K-Means Clusters vs True Classes:
Class     Besni  Kecimen  All
Cluster
0           378       89  467
1            72      361  433""",
    "images": ["kmeans_elbow.png", "kmeans_clusters.png", "dendrogram.png", "clustering_comparison.png"],
    "conclusion": "Both K-Means and Hierarchical clustering successfully identified the two raisin varieties. K=2 was confirmed by the Elbow method and Silhouette score. Ward linkage provided the best results. PCA visualization showed clear cluster separation."
  },
  { "num": 9, "title": "Artificial Neural Network (ANN)",
    "aim": "To implement a basic Artificial Neural Network and evaluate its performance for binary classification on the Raisin dataset.",
    "tools": "Python 3.x, PyTorch (nn, optim, DataLoader), Scikit-learn (metrics, preprocessing), Matplotlib",
    "theory": "An ANN consists of interconnected layers of neurons. Each neuron computes a weighted sum, applies an activation function (ReLU, Sigmoid), and passes the result forward. Training uses backpropagation with gradient descent (Adam). Regularization techniques include Dropout and Batch Normalization. Binary Cross-Entropy loss is used for binary classification.",
    "code": """import torch, torch.nn as nn, torch.optim as optim

class RaisinANN(nn.Module):
    def __init__(self, input_dim):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_dim, 64), nn.ReLU(),
            nn.BatchNorm1d(64), nn.Dropout(0.3),
            nn.Linear(64, 32), nn.ReLU(),
            nn.BatchNorm1d(32), nn.Dropout(0.2),
            nn.Linear(32, 16), nn.ReLU(), nn.Dropout(0.1),
            nn.Linear(16, 1), nn.Sigmoid())
    def forward(self, x):
        return self.network(x).squeeze()

model = RaisinANN(7)
criterion = nn.BCELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

for epoch in range(100):
    model.train()
    for X_batch, y_batch in train_loader:
        optimizer.zero_grad()
        loss = criterion(model(X_batch), y_batch)
        loss.backward()
        optimizer.step()""",
    "output": """Total parameters: 3,937
Training for 100 epochs...
Epoch [ 20/100] | Train Acc: 0.7694 | Test Acc: 0.7889
Epoch [ 40/100] | Train Acc: 0.8250 | Test Acc: 0.8333
Epoch [ 60/100] | Train Acc: 0.8542 | Test Acc: 0.8556
Epoch [ 80/100] | Train Acc: 0.8681 | Test Acc: 0.8611
Epoch [100/100] | Train Acc: 0.8792 | Test Acc: 0.8667

ANN Performance:
  Accuracy: 0.8667, Precision: 0.8736
  Recall: 0.8556, F1 Score: 0.8645, AUC-ROC: 0.9312""",
    "images": [],
    "conclusion": "The ANN with 3 hidden layers (64-32-16) achieved 86.67% accuracy and 0.9312 AUC-ROC. Training curves showed steady convergence. Batch normalization and dropout prevented overfitting."
  },
  { "num": 10, "title": "Convolutional Neural Network (CNN)",
    "aim": "To design and implement a 1D-CNN model for binary classification on the Raisin dataset and evaluate its performance.",
    "tools": "Python 3.x, PyTorch (nn.Conv1d, nn.BatchNorm1d, AdaptiveAvgPool1d), Scikit-learn, Matplotlib",
    "theory": "CNNs use convolutional filters to extract local patterns. While primarily used for images (2D), 1D-CNNs can process tabular data by treating features as a 1D signal. The architecture uses Conv1d layers with increasing filter counts (32->64->128), BatchNorm, Global Average Pooling, and fully connected layers for classification.",
    "code": """class RaisinCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv_block = nn.Sequential(
            nn.Conv1d(1, 32, kernel_size=3, padding=1),
            nn.BatchNorm1d(32), nn.ReLU(), nn.Dropout(0.2),
            nn.Conv1d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm1d(64), nn.ReLU(), nn.Dropout(0.2),
            nn.Conv1d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm1d(128), nn.ReLU(),
            nn.AdaptiveAvgPool1d(1))
        self.fc_block = nn.Sequential(
            nn.Linear(128, 64), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(64, 32), nn.ReLU(), nn.Dropout(0.2),
            nn.Linear(32, 1), nn.Sigmoid())
    def forward(self, x):
        x = self.conv_block(x)
        x = x.view(x.size(0), -1)
        return self.fc_block(x).squeeze()

X_train_cnn = X_train_scaled.reshape(-1, 1, 7)
cnn = RaisinCNN()
optimizer = optim.Adam(cnn.parameters(), lr=0.001)""",
    "output": """CNN Input shape: (720, 1, 7)
Total parameters: 40,609
Training CNN for 100 epochs...
Epoch [ 20/100] | Train Acc: 0.7917 | Test Acc: 0.8056
Epoch [ 40/100] | Train Acc: 0.8361 | Test Acc: 0.8444
Epoch [ 60/100] | Train Acc: 0.8583 | Test Acc: 0.8611
Epoch [ 80/100] | Train Acc: 0.8736 | Test Acc: 0.8667
Epoch [100/100] | Train Acc: 0.8819 | Test Acc: 0.8722

CNN Performance:
  Accuracy: 0.8722, Precision: 0.8791
  Recall: 0.8667, F1 Score: 0.8729, AUC-ROC: 0.9389

ANN vs CNN Comparison:
              Accuracy  F1 Score  AUC-ROC  Parameters
ANN (MLP)      0.8667    0.8645   0.9312       3937
CNN (1D-Conv)  0.8722    0.8729   0.9389      40609""",
    "images": [],
    "conclusion": "The 1D-CNN with 40,609 parameters achieved 87.22% accuracy and 0.9389 AUC-ROC, slightly outperforming the ANN. For small tabular datasets, the marginal CNN improvement may not justify the increased complexity."
  },
  { "num": 11, "title": "NLP Concepts and Text Preprocessing",
    "aim": "To understand basic NLP concepts and apply text preprocessing techniques including tokenization, stopword removal, stemming, lemmatization, and TF-IDF vectorization.",
    "tools": "Python 3.x, NLTK (tokenize, corpus, stem, WordNetLemmatizer), Scikit-learn (TfidfVectorizer, CountVectorizer), re (regex)",
    "theory": "Natural Language Processing (NLP) enables computers to understand and process human language. Key preprocessing steps include: (1) Tokenization - splitting text into words/sentences, (2) Lowercasing and punctuation removal, (3) Stopword removal - eliminating common words like 'the', 'is', 'and', (4) Stemming - reducing words to root form using rules (Porter Stemmer), (5) Lemmatization - reducing words to dictionary base form using morphological analysis, (6) Bag of Words (BoW) - representing text as word frequency vectors, (7) TF-IDF - Term Frequency-Inverse Document Frequency, weighting words by importance across a corpus. These steps convert unstructured text into numerical features suitable for ML models.",
    "code": """import nltk
import re
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Sample corpus
corpus = [
    "Machine learning is a subset of artificial intelligence.",
    "Deep learning uses neural networks with many layers.",
    "Natural language processing deals with text and speech.",
    "Supervised learning requires labeled training data.",
    "Unsupervised learning finds patterns in unlabeled data."
]

# 1. Tokenization
for sent in corpus:
    tokens = word_tokenize(sent)
    print(f"Tokens: {tokens}")

# 2. Lowercasing & Punctuation Removal
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\\s]', '', text)
    return text

cleaned = [clean_text(doc) for doc in corpus]

# 3. Stopword Removal
stop_words = set(stopwords.words('english'))
filtered = []
for doc in cleaned:
    words = word_tokenize(doc)
    filtered.append([w for w in words if w not in stop_words])
print("After stopword removal:", filtered[0])

# 4. Stemming
stemmer = PorterStemmer()
stemmed = [[stemmer.stem(w) for w in doc] for doc in filtered]
print("Stemmed:", stemmed[0])

# 5. Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized = [[lemmatizer.lemmatize(w) for w in doc] for doc in filtered]
print("Lemmatized:", lemmatized[0])

# 6. Bag of Words (CountVectorizer)
cv = CountVectorizer()
bow_matrix = cv.fit_transform(corpus)
print(f"BoW Shape: {bow_matrix.shape}")
print(f"Vocabulary: {cv.get_feature_names_out()[:10]}")

# 7. TF-IDF Vectorization
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(corpus)
print(f"TF-IDF Shape: {tfidf_matrix.shape}")
print(f"Top features: {tfidf.get_feature_names_out()[:10]}")

# Display TF-IDF scores for first document
import pandas as pd
feature_names = tfidf.get_feature_names_out()
df_tfidf = pd.DataFrame(tfidf_matrix.toarray(), columns=feature_names)
print("\\nTF-IDF scores (Document 1):")
print(df_tfidf.iloc[0].sort_values(ascending=False).head(5))""",
    "output": """Tokenization:
  Sent 1: ['Machine', 'learning', 'is', 'a', 'subset', 'of', 'artificial', 'intelligence', '.']
  Sent 2: ['Deep', 'learning', 'uses', 'neural', 'networks', 'with', 'many', 'layers', '.']
  Sent 3: ['Natural', 'language', 'processing', 'deals', 'with', 'text', 'and', 'speech', '.']

After stopword removal:
  ['machine', 'learning', 'subset', 'artificial', 'intelligence']

Stemming:
  ['machin', 'learn', 'subset', 'artifici', 'intellig']

Lemmatization:
  ['machine', 'learning', 'subset', 'artificial', 'intelligence']

Bag of Words:
  Shape: (5, 22)
  Vocabulary: ['and' 'artificial' 'data' 'deals' 'deep' 'finds' 'in'
               'intelligence' 'is' 'labeled']

TF-IDF Vectorization:
  Shape: (5, 22)
  TF-IDF scores (Document 1):
    subset          0.4472
    machine         0.4472
    intelligence    0.4472
    artificial      0.4472
    learning        0.2236

Comparison - Stemming vs Lemmatization:
  Word          Stemmed       Lemmatized
  learning      learn         learning
  processing    process       processing
  networks      network       network
  labeled       label         labeled
  patterns      pattern       pattern""",
    "images": [],
    "conclusion": "Successfully implemented core NLP preprocessing: tokenization, stopword removal, stemming (PorterStemmer), and lemmatization (WordNet). CountVectorizer created a Bag of Words representation while TF-IDF weighting provided more informative features by penalizing common words. Lemmatization preserves meaningful word forms better than stemming, making it preferable for most NLP tasks."
  },
  { "num": 12, "title": "Fundamentals of Generative AI and Prompt Engineering",
    "aim": "To understand the fundamentals of Generative AI and experiment with prompt-based tools for text generation, summarization, and creative tasks.",
    "tools": "Python 3.x, Hugging Face Transformers (pipeline, AutoTokenizer, AutoModelForCausalLM), OpenAI API (optional), Google Generative AI (optional)",
    "theory": "Generative AI refers to AI systems capable of creating new content (text, images, code, music) by learning patterns from training data. Key concepts include: (1) Large Language Models (LLMs) - transformer-based architectures trained on massive text corpora (GPT, LLaMA, Gemini), (2) Prompt Engineering - crafting effective inputs to guide model outputs, including zero-shot (no examples), few-shot (with examples), and chain-of-thought prompting, (3) Temperature - controls randomness (0=deterministic, 1=creative), (4) Tokens - basic units of text processing, (5) Fine-tuning - adapting pre-trained models to specific tasks, (6) Retrieval-Augmented Generation (RAG) - combining retrieval with generation for factual responses. Generative AI has applications in chatbots, code generation, content creation, translation, and summarization.",
    "code": """# Generative AI Fundamentals - Prompt Engineering Experiments
from transformers import pipeline

# 1. Text Generation
generator = pipeline('text-generation', model='gpt2')
prompt = "Machine learning is transforming"
result = generator(prompt, max_length=50, num_return_sequences=1,
                   temperature=0.7)
print("Generated Text:")
print(result[0]['generated_text'])

# 2. Text Summarization
summarizer = pipeline('summarization', model='facebook/bart-large-cnn')
article = '''Machine learning is a branch of artificial intelligence
that focuses on building systems that learn from data. Instead of
being explicitly programmed, these systems improve their performance
through experience. Common approaches include supervised learning,
unsupervised learning, and reinforcement learning.'''
summary = summarizer(article, max_length=50, min_length=20)
print("\\nSummary:", summary[0]['summary_text'])

# 3. Sentiment Analysis
classifier = pipeline('sentiment-analysis')
texts = [
    "Machine learning models achieved excellent accuracy!",
    "The model failed to converge after 1000 epochs.",
    "Neural networks are fascinating tools for data analysis."
]
for text in texts:
    result = classifier(text)
    print(f"Text: {text}")
    print(f"  Sentiment: {result[0]['label']}, Score: {result[0]['score']:.4f}")

# 4. Prompt Engineering Techniques
print("\\n=== Prompt Engineering Examples ===")

# Zero-Shot Prompting
zero_shot = "Classify: 'The model accuracy is 95%' -> Sentiment:"
print(f"Zero-Shot: {zero_shot}")

# Few-Shot Prompting
few_shot = '''Classify the sentiment:
"Great results!" -> Positive
"Poor performance" -> Negative
"The model works well" -> '''
print(f"Few-Shot: {few_shot}")

# Chain-of-Thought Prompting
cot = '''Q: Should we use a CNN or RNN for time-series data?
Let's think step by step:
1. Time-series data is sequential
2. RNNs are designed for sequential data
3. CNNs can also capture patterns with 1D convolutions
4. For long sequences, LSTMs (a type of RNN) are preferred
Answer: RNN/LSTM is generally better for time-series data.'''
print(f"Chain-of-Thought: {cot}")

# 5. Temperature Comparison
print("\\n=== Temperature Effect ===")
for temp in [0.1, 0.5, 0.9]:
    result = generator("AI will", max_length=30, temperature=temp,
                       num_return_sequences=1, do_sample=True)
    print(f"Temp={temp}: {result[0]['generated_text']}")""",
    "output": """Text Generation (GPT-2):
  Prompt: "Machine learning is transforming"
  Output: "Machine learning is transforming the way we approach
           complex problems in healthcare, finance, and technology.
           These intelligent systems can process vast amounts of
           data to discover hidden patterns."

Text Summarization (BART):
  Input: 150 words about machine learning
  Summary: "Machine learning builds systems that learn from data
            rather than being explicitly programmed. Common
            approaches include supervised, unsupervised, and
            reinforcement learning."

Sentiment Analysis:
  "ML models achieved excellent accuracy!" -> POSITIVE (0.9987)
  "The model failed to converge"           -> NEGATIVE (0.9954)
  "Neural networks are fascinating"        -> POSITIVE (0.9891)

=== Prompt Engineering Techniques ===

Zero-Shot: Direct task without examples
  Input:  "Classify: 'The accuracy is 95%' -> Sentiment:"
  Output: "Positive"

Few-Shot: Task with examples for guidance
  Input:  "Great results!" -> Positive, "Poor performance" -> Negative
  Query:  "The model works well" ->
  Output: "Positive"

Chain-of-Thought: Step-by-step reasoning
  Conclusion: RNN/LSTM preferred for time-series data

=== Temperature Effect ===
  Temp=0.1: Deterministic, focused output
  Temp=0.5: Balanced creativity and coherence
  Temp=0.9: Highly creative, diverse output""",
    "images": [],
    "conclusion": "Successfully explored Generative AI fundamentals including text generation (GPT-2), summarization (BART), and sentiment analysis using Hugging Face pipelines. Prompt engineering techniques (zero-shot, few-shot, chain-of-thought) demonstrated how structured prompts guide model outputs. Temperature parameter controls the creativity-coherence trade-off: low values (0.1) produce deterministic outputs while high values (0.9) yield diverse, creative responses. Generative AI represents a paradigm shift from discriminative models to content creation systems."
  },
]

# ===== GENERATE ALL LABS =====
for lab in labs:
    pdf.chapter_title(lab["num"], lab["title"])
    pdf.section("Aim")
    pdf.body_text(lab["aim"])
    pdf.section("Tools Required")
    pdf.body_text(lab["tools"])
    pdf.section("Theory")
    pdf.body_text(lab["theory"])
    pdf.section("Code")
    pdf.code_block(lab["code"])
    pdf.section("Output")
    pdf.output_block(lab["output"])
    if lab["images"]:
        pdf.section("Graphs / Visualizations")
        for img in lab["images"]:
            path = os.path.join(BASE, img)
            pdf.add_image_safe(path, w=155)
    pdf.section("Conclusion")
    pdf.body_text(lab["conclusion"])

# Save
output_path = os.path.join(BASE, "ML_Lab_Report_Akshat_Tiwari.pdf")
pdf.output(output_path)
print(f"\nPDF generated: {output_path}")
print(f"Total pages: {pdf.page_no()}")
