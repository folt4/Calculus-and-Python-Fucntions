# Calculus-to-Code 🧮🐍

A collection of Calculus solutions and Python implementations that connect mathematical concepts with programming and computational problem-solving.

This repository focuses on solving mathematical problems using Calculus concepts and implementing their solutions through Python functions, numerical methods, and visualizations.

## 📚 Topics Covered

- Differentiation and Derivatives
- Critical Points and Optimization
- First Derivative Test
- Second Derivative Test
- Maximum and Minimum Values
- Gradient Descent
- Numerical Optimization
- Mathematical Functions in Python
- Data Visualization using Matplotlib

## 📂 Repository Structure

```text
Calculus-to-Code/
│
├── Question-10/
│   ├── Q10_Solution.pdf
│   ├── Q10_gradient_descent.py
│   └── q10_gd_plot.png
│
└── README.md
```

## 🧮 Featured Problem: Gradient Descent

**Question 10:** Gradient Descent for the loss function:

\[
L(w)=w^4-4w^2+5
\]

The project explores the mathematical properties of the function and implements Gradient Descent to find its minimum values.

### Mathematical Concepts

- First derivative:

\[
L'(w)=4w^3-8w
\]

- Critical points:

\[
w=-\sqrt{2},\quad w=0,\quad w=\sqrt{2}
\]

- Local minimum values:

\[
L(-\sqrt{2})=L(\sqrt{2})=1
\]

### Python Implementation

The implementation uses Python functions to:

- Define the loss function.
- Calculate its derivative.
- Implement the Gradient Descent algorithm.
- Update parameters using a learning rate.
- Track optimization steps.
- Visualize the optimization process.

**Learning Rate:** 0.05

**Iterations:** 50

**Starting Points:** -0.5 and 0.5

### Results

Both starting points converge to their respective minimum values:

| Starting Point | Final Point | Final Loss |
|---|---|---|
| -0.5 | -1.4142 | 1.0000 |
| 0.5 | 1.4142 | 1.0000 |

## 🛠️ Technologies & Libraries

- Python
- NumPy
- Matplotlib
- Math Module

## 🚀 Running the Project

Install the required libraries:

```bash
pip install numpy matplotlib
```

Run the Python program:

```bash
python Q10_gradient_descent.py
```

The program displays the numerical results and generates a visualization of the Gradient Descent process.

## 🎯 Repository Purpose

The goal of this repository is to develop a practical understanding of Calculus by solving mathematical problems and implementing their solutions through Python programming.

It also builds a foundation for understanding mathematical concepts used in:

- Artificial Intelligence (AI)
- Machine Learning (ML)
- Deep Learning (DL)
- Data Science
- Numerical Computing
- Optimization Algorithms

## 📌 Note

This repository contains academic assignments, mathematical solutions, Python implementations, and related computational experiments.

---

**Learning Mathematics. Writing Code. Solving Problems.** 🚀
