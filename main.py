import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

r = 102303750

a_r = 0.05 * (r % 7)
b_r = 0.3 * ((r % 5) + 1)

file_path = "/Users/arihan/Desktop/Learning Probability Distribution Functions Using Data Only/data.csv"

df = pd.read_csv(file_path, encoding="latin1", low_memory=False)

x = pd.to_numeric(df["no2"], errors="coerce").dropna().values.astype(float)

z = x + a_r * np.sin(b_r * x)

hist_vals, bin_edges = np.histogram(z, bins=80, density=True)
bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

def pdf_model(z, lam, mu, c):
    return c * np.exp(-lam * (z - mu)**2)

mu0 = np.mean(z)
lam0 = 1.0 / (2*np.var(z))
c0 = np.max(hist_vals)

initial_guess = [lam0, mu0, c0]

params, _ = curve_fit(pdf_model, bin_centers, hist_vals, p0=initial_guess)

lam_est, mu_est, c_est = params

print("lambda =", lam_est)
print("mu =", mu_est)
print("c =", c_est)

plt.figure(figsize=(8,5))
plt.hist(z, bins=80, density=True, alpha=0.5)

z_range = np.linspace(min(z), max(z), 500)
plt.plot(z_range, pdf_model(z_range, lam_est, mu_est, c_est),'r',linewidth=2)

plt.xlabel("z")
plt.ylabel("Density")

plt.savefig("fitted_pdf.png", dpi=300, bbox_inches="tight")
plt.show()

