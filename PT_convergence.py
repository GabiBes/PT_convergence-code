import numpy as np
import matplotlib

# Force a stable backend for macOS
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt


def plot_perturbation_precision():
    # Parameters
    E1 = 0.0  # Ground state energy
    E2 = 1.0  # Excited state energy
    delta_E = E2 - E1  # Energy gap
    V = delta_E  # V = delta_E as requested

    # Perturbation strength lambda from 0 to 1.0
    lambdas = np.linspace(0, 1.0, 1000)

    exact_energies = []
    approx_energies = []

    for l in lambdas:
        # Exact solution
        e_exact = (E1 + E2) / 2 - np.sqrt(((E2 - E1) / 2) ** 2 + (l * V) ** 2)
        # Perturbation theory (2nd order)
        e_approx = E1 - (l * V) ** 2 / delta_E

        exact_energies.append(e_exact)
        approx_energies.append(e_approx)

    exact_energies = np.array(exact_energies)
    approx_energies = np.array(approx_energies)

    # Calculate Relative Error: |(Exact - Approx) / Exact|
    relative_errors = np.abs((exact_energies - approx_energies) / (exact_energies + 1e-9))

    # --- Calculate the lambdas where error > 1% and 10% ---
    indices_1 = np.where(relative_errors > 0.01)[0]
    lambda_1 = lambdas[indices_1[0]] if len(indices_1) > 0 else None

    indices_10 = np.where(relative_errors > 0.10)[0]
    lambda_10 = lambdas[indices_10[0]] if len(indices_10) > 0 else None

    # Create a figure with two subplots
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12))

    # --- Top Plot: Energy ---
    ax1.plot(lambdas, exact_energies, label=r'Exact Solution', color='blue', linewidth=3)
    ax1.plot(lambdas, approx_energies, label=r'Perturbation Theory (2nd Order)', color='red', linestyle='--',
             linewidth=2)
    ax1.set_title('Energy Levels: Exact vs. Perturbation Theory', fontsize=14)
    ax1.set_ylabel(r'Energy $E(\lambda)$', fontsize=12)
    ax1.set_xlim(0, 1.0)
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # --- Bottom Plot: Relative Error ---
    ax2.plot(lambdas, relative_errors, label=r'Relative Error', color='red', linewidth=2)

    # 1% Threshold Line
    if lambda_1 is not None:
        ax2.axvline(x=lambda_1, color='blue', linestyle='--',
                    label=fr'1% Error Threshold ($\lambda \approx {lambda_1:.3f}$)')
        ax2.axhline(y=0.01, color='blue', linestyle=':', alpha=0.4)

    # 10% Threshold Line
    if lambda_10 is not None:
        ax2.axvline(x=lambda_10, color='green', linestyle='--',
                    label=fr'10% Error Threshold ($\lambda \approx {lambda_10:.3f}$)')
        ax2.axhline(y=0.1, color='gray', linestyle=':', alpha=0.7)

    # Adding a text box to explain the physics
    explanation_text = (r"Condition for validity: $\lambda V \ll \Delta E$" + "\n" +
                        fr"1% Error at $\lambda \approx {lambda_1:.3f}$" + "\n" +
                        fr"10% Error at $\lambda \approx {lambda_10:.3f}$" if lambda_10 else "")
    props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
    ax2.text(0.05, 0.7, explanation_text, transform=ax2.transAxes, fontsize=12, bbox=props)

    ax2.set_title('Relative Error Analysis (Linear Scale)', fontsize=14)
    ax2.set_xlabel(r'Perturbation Factor $\lambda$ (where $H\' = \lambda V$ and $V = \Delta E$)', fontsize=12)
    ax2.set_ylabel(r'Relative Error $|(E_{exact} - E_{approx}) / E_{exact}|$', fontsize=12)
    ax2.set_xlim(0, 1.0)
    ax2.set_ylim(0, 1.0)
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    if lambda_1 and lambda_10:
        print(f"1% deviation at lambda = {lambda_1:.4f}")
        print(f"10% deviation at lambda = {lambda_10:.4f}")


if __name__ == "__main__":
    plot_perturbation_precision()