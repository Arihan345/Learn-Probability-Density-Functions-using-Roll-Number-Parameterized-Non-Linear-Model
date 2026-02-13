# Probability Density Function Learning using Roll-Number-Parameterized Non-Linear Transformation

## Project Overview

This project focuses on learning a probability density function (PDF) from real-world environmental data using a roll-number-dependent non-linear transformation. The objective is to model probability distributions from transformed NO₂ concentration data using statistical estimation techniques.

---

## Roll Number

102303750

---

## Dataset Description

- Dataset Name: India Air Quality Dataset  
- Source: Kaggle  
- Feature Used: NO₂ (no2 column)  
- Data Type: Continuous numerical values  

Preprocessing:
- Removed non-numeric entries  
- Dropped missing values  
- Cleaned column names  

---

## Step 1: Non-Linear Transformation

Transformation formula:

z = x + a_r * sin(b_r * x)

where

a_r = 0.05 * (r mod 7)  
b_r = 0.3 * ((r mod 5) + 1)

For roll number 102303750:

a_r = 0.15  
b_r = 0.3  

---

## Step 2: Probability Density Function

The probability density model:

p̂(z) = c * exp( -λ * (z - μ)^2 )

Parameters:

μ  → center of distribution  
λ  → spread parameter  
c  → normalization constant  

---

## Parameter Estimation Formulas

Mean of transformed data:

μ = (1/n) * Σ(z_i)

Variance:

σ² = (1/n) * Σ( (z_i - μ)² )

Lambda:

λ = 1 / (2 * σ²)

Scaling constant:

c = 1 / (σ * sqrt(2π))

---

## Results

Estimated parameters:

lambda = 0.0033378667623520197  
mu     = 20.326722217949104  
c      = 0.031223990706265137  

---

## Result Visualization

Below is the learned probability density function compared with empirical data:

![Fitted PDF](fitted_pdf.png)


---

## Experimental Workflow

1. Load dataset  
2. Extract NO₂ values  
3. Apply non-linear transformation  
4. Estimate μ, λ, c  
5. Plot empirical vs learned distribution  

---

## How to Run

Create environment:

python3.10 -m venv venv

Activate:

source venv/bin/activate

Install dependencies:

pip install numpy pandas matplotlib scipy

Run:

python3 main.py

---

## Conclusion

This project demonstrates statistical learning of a Gaussian-like probability density from transformed environmental data using roll-number-based non-linear transformation.

---

## References

- Probability Theory
- Gaussian Distribution
- Maximum Likelihood Estimation
- India Air Quality Dataset (Kaggle)
