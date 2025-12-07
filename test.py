# tsukamoto_staff_gui.py
# Implementasi Tsukamoto (staff scheduling) sebagai aplikasi GUI interaktif menggunakan Tkinter dan Matplotlib

import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import numpy as np

def mu_customer_sedikit(customers):
    # (500 - customers) / 450, clipped 0..1
    return round(max(0.0, min(1.0, (500 - customers) / 450.0)),2)

def mu_customer_banyak(customers):
    # (customers - 50) / 450, clipped 0..1
    return round(max(0.0, min(1.0, (customers - 50) / 450.0)),2)

def mu_workload_rendah(workload):
    # (10 - workload) / 9, clipped 0..1
    return round(max(0.0, min(1.0, (10 - workload) / 9.0)),2)

def mu_workload_tinggi(workload):
    # (workload - 1) / 9, clipped 0..1
    return round(max(0.0, min(1.0, (workload - 1) / 9.0)),2)

# Output inverses for Tsukamoto (range staff 3..20)
def z_from_banyak(alpha):
    return 3 + 17 * alpha

def z_from_sedikit(alpha):
    return 20 - 17 * alpha

def safe(val):
    return f"{val:.4f}" if val is not None else "-"

def tsukamoto_staff(customers, workload, verbose=True):
    # compute input membership values
    mu_c_sedikit = mu_customer_sedikit(customers)
    mu_c_banyak = mu_customer_banyak(customers)
    mu_w_rendah = mu_workload_rendah(workload)
    mu_w_tinggi = mu_workload_tinggi(workload)

    

    # rules (4 rules used)
    alpha1 = round(min(mu_c_banyak, mu_w_tinggi), 2)  # banyak & tinggi -> banyak
    z1 = z_from_banyak(alpha1) if alpha1 > 0 else None

    alpha2 = round(min(mu_c_banyak, mu_w_rendah), 2)  # banyak & rendah -> banyak
    z2 = z_from_banyak(alpha2) if alpha2 > 0 else None

    alpha3 = round(min(mu_c_sedikit, mu_w_tinggi), 2)  # sedikit & tinggi -> banyak
    z3 = z_from_banyak(alpha3) if alpha3 > 0 else None

    alpha4 = round(min(mu_c_sedikit, mu_w_rendah), 2)  # sedikit & rendah -> sedikit
    z4 = z_from_sedikit(alpha4) if alpha4 > 0 else None

    alphas = [alpha1, alpha2, alpha3, alpha4]
    zs = [z1, z2, z3, z4]

    numerator = sum(a * z for a, z in zip(alphas, zs) if a > 0)
    denominator = sum(alphas)
    z_crisp = numerator / denominator if denominator != 0 else None

    output_str = ""
    if verbose:
        output_str += "Inputs: customers = {}, workload = {}\n".format(customers, workload)
        output_str += "\nMemberships:\n"
        output_str += f"  mu_customer_sedikit = {mu_c_sedikit:.4f}\n"
        output_str += f"  mu_customer_banyak  = {mu_c_banyak:.4f}\n"
        output_str += f"  mu_workload_rendah  = {mu_w_rendah:.4f}\n"
        output_str += f"  mu_workload_tinggi  = {mu_w_tinggi:.4f}\n"

        output_str += "\nRule activations and z_i (Tsukamoto inverse):\n"
        output_str += f"  Rule1 (banyak & tinggi) -> alpha1 = {alpha1:.4f}, z1 = {safe(z1)}\n"
        output_str += f"  Rule2 (banyak & rendah) -> alpha2 = {alpha2:.4f}, z2 = {safe(z2)}\n"
        output_str += f"  Rule3 (sedikit & tinggi) -> alpha3 = {alpha3:.4f}, z3 = {safe(z3)}\n"
        output_str += f"  Rule4 (sedikit & rendah) -> alpha4 = {alpha4:.4f}, z4 = {safe(z4)}\n"



        output_str += "\nDefuzzification (weighted average):\n"
        output_str += f"  Numerator = {numerator:.4f}\n"
        output_str += f"  Denominator = {denominator:.4f}\n"
        if z_crisp is not None:
            output_str += f"  z_crisp = {z_crisp:.4f}\n"
            output_str += f"\nRecommended staff (rounded) = {round(z_crisp)} persons\n"
        else:
            output_str += "  No rule fired (denominator = 0).\n"

    return z_crisp, round(z_crisp) if z_crisp is not None else None, output_str

def plot_memberships(customers, workload):
    # Plot membership functions for customers and workload
    fig, axs = plt.subplots(2, 1, figsize=(8, 6))
    
    # Customers
    cust_range = np.linspace(0, 1000, 1000)
    mu_sedikit = [mu_customer_sedikit(c) for c in cust_range]
    mu_banyak = [mu_customer_banyak(c) for c in cust_range]
    axs[0].plot(cust_range, mu_sedikit, label='Sedikit')
    axs[0].plot(cust_range, mu_banyak, label='Banyak')
    axs[0].axvline(x=customers, color='red', linestyle='--', label=f'Input: {customers}')
    axs[0].set_title('Membership Functions for Customers')
    axs[0].set_xlabel('Customers')
    axs[0].set_ylabel('Membership Degree')
    axs[0].legend()
    axs[0].grid(True)
    
    # Workload
    work_range = np.linspace(0, 10, 100)
    mu_rendah = [mu_workload_rendah(w) for w in work_range]
    mu_tinggi = [mu_workload_tinggi(w) for w in work_range]
    axs[1].plot(work_range, mu_rendah, label='Rendah')
    axs[1].plot(work_range, mu_tinggi, label='Tinggi')
    axs[1].axvline(x=workload, color='red', linestyle='--', label=f'Input: {workload}')
    axs[1].set_title('Membership Functions for Workload')
    axs[1].set_xlabel('Workload')
    axs[1].set_ylabel('Membership Degree')
    axs[1].legend()
    axs[1].grid(True)
    
    plt.tight_layout()
    plt.show()

class TsukamotoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tsukamoto Staff Scheduling")
        self.root.geometry("600x500")
        
        # Labels and Entries
        tk.Label(root, text="Masukkan Customers (50-500):").pack(pady=5)
        self.customers_entry = tk.Entry(root)
        self.customers_entry.pack(pady=5)
        
        tk.Label(root, text="Masukkan Workload (1-10):").pack(pady=5)
        self.workload_entry = tk.Entry(root)
        self.workload_entry.pack(pady=5)
        
        # Buttons
        tk.Button(root, text="Calculate", command=self.calculate).pack(pady=10)
        tk.Button(root, text="Plot Memberships", command=self.plot).pack(pady=5)
        tk.Button(root, text="Clear", command=self.clear).pack(pady=5)
        
        # Output Text Area
        self.output_text = tk.Text(root, height=15, width=70)
        self.output_text.pack(pady=10)
        
    def calculate(self):
        try:
            customers = int(self.customers_entry.get())
            workload = int(self.workload_entry.get())
            if not (50 <= customers <= 500):
                raise ValueError("Customers must be between 50 and 500")
            if not (1 <= workload <= 10):
                raise ValueError("Workload must be between 1 and 10")
            
            z_crisp, rounded, output_str = tsukamoto_staff(customers, workload, verbose=True)
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(tk.END, output_str)
        except ValueError as e:
            messagebox.showerror("Input Error", str(e))
    
    def plot(self):
        try:
            customers = int(self.customers_entry.get())
            workload = int(self.workload_entry.get())
            if not (50 <= customers <= 500):
                raise ValueError("Customers must be between 50 and 500")
            if not (1 <= workload <= 10):
                raise ValueError("Workload must be between 1 and 10")
            plot_memberships(customers, workload)
        except ValueError as e:
            messagebox.showerror("Input Error", str(e))
    
    def clear(self):
        self.customers_entry.delete(0, tk.END)
        self.workload_entry.delete(0, tk.END)
        self.output_text.delete(1.0, tk.END)

if __name__ == '__main__':
    root = tk.Tk()
    app = TsukamotoApp(root)
    root.mainloop()
