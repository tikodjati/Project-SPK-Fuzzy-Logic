# tsukamoto_staff.py
# Implementasi Tsukamoto (staff scheduling) - copy ke file .py dan jalankan

def mu_customer_sedikit(customers):
    # (500 - customers) / 450, clipped 0..1
    return max(0.0, min(1.0, (500 - customers) / 450.0))

def mu_customer_banyak(customers):
    # (customers - 50) / 450, clipped 0..1
    return max(0.0, min(1.0, (customers - 50) / 450.0))

def mu_workload_rendah(workload):
    # (10 - workload) / 9, clipped 0..1
    return max(0.0, min(1.0, (10 - workload) / 9.0))

def mu_workload_tinggi(workload):
    # (workload - 1) / 9, clipped 0..1
    return max(0.0, min(1.0, (workload - 1) / 9.0))

# Output inverses for Tsukamoto (range staff 3..20)
def z_from_banyak(alpha):
    return 3 + 17 * alpha

def z_from_sedikit(alpha):
    return 20 - 17 * alpha

def tsukamoto_staff(customers, workload, verbose=True):
    # compute input membership values
    mu_c_sedikit = mu_customer_sedikit(customers)
    mu_c_banyak = mu_customer_banyak(customers)
    mu_w_rendah = mu_workload_rendah(workload)
    mu_w_tinggi = mu_workload_tinggi(workload)

    # rules (4 rules used)
    alpha1 = round(min(mu_c_banyak, mu_w_tinggi),2)  # banyak & tinggi -> banyak
    z1 = z_from_banyak(alpha1) if alpha1 > 0 else None

    alpha2 = round(min(mu_c_banyak, mu_w_rendah),2)  # banyak & rendah -> banyak
    z2 = z_from_banyak(alpha2) if alpha2 > 0 else None

    alpha3 = round(min(mu_c_sedikit, mu_w_tinggi),2)  # sedikit & tinggi -> banyak
    z3 = z_from_banyak(alpha3) if alpha3 > 0 else None

    alpha4 = round(min(mu_c_sedikit, mu_w_rendah),2)  # sedikit & rendah -> sedikit
    z4 = z_from_sedikit(alpha4) if alpha4 > 0 else None

    alphas = [alpha1, alpha2, alpha3, alpha4]
    zs = [z1, z2, z3, z4]

    numerator = sum(a * z for a, z in zip(alphas, zs) if a > 0)
    denominator = sum(alphas)
    z_crisp = numerator / denominator if denominator != 0 else None

    if verbose:
        print("Inputs: customers = {}, workload = {}".format(customers, workload))
        print("\nMemberships:")
        print(f"  mu_customer_sedikit = {mu_c_sedikit:.4f}")
        print(f"  mu_customer_banyak  = {mu_c_banyak:.4f}")
        print(f"  mu_workload_rendah  = {mu_w_rendah:.4f}")
        print(f"  mu_workload_tinggi  = {mu_w_tinggi:.4f}")

        print("\nRule activations and z_i (Tsukamoto inverse):")
        print(f"  Rule1 (banyak & tinggi) -> alpha1 = {alpha1:.4f}, z1 = {z1:.4f}")
        print(f"  Rule2 (banyak & rendah) -> alpha2 = {alpha2:.4f}, z2 = {z2:.4f}")
        print(f"  Rule3 (sedikit & tinggi) -> alpha3 = {alpha3:.4f}, z3 = {z3:.4f}")
        print(f"  Rule4 (sedikit & rendah) -> alpha4 = {alpha4:.4f}, z4 = {z4:.4f}")

        print("\nDefuzzification (weighted average):")
        print(f"  Numerator = {numerator:.4f}")
        print(f"  Denominator = {denominator:.4f}")
        if z_crisp is not None:
            print(f"  z_crisp = {z_crisp:.4f}")
            print(f"\nRecommended staff (rounded) = {round(z_crisp)} persons")
        else:
            print("  No rule fired (denominator = 0).")

    return z_crisp, round(z_crisp) if z_crisp is not None else None

if __name__ == '__main__':
    # example case from the chat
    customers = int(input("Masukkan Customers : "))
    workload = int(input("Masukkan Workload : "))
    tsukamoto_staff(customers, workload)
