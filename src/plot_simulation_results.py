import csv
import matplotlib.pyplot as plt

def plot_simulation_results(filename: str = "shannon_sim_results.csv"):
    distances = []
    capacities = []
    snr_values = []
    statuses = []

    print(f"[PLOTTER] Reading data from '{filename}'...")
    
    try:
        with open(filename, mode='r', encoding='utf-8') as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                distances.append(float(row["distance"]))
                capacities.append(float(row["capacity"]))
                snr_values.append(float(row["snr"]))
                statuses.append(row["status"])
    except FileNotFoundError:
        print(f"[ERROR] Could not find '{filename}'. Please run the main simulation script first to generate the CSV file.")
        return

    # Create a figure with two stacked subplots sharing the X-axis (Distance)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

    # -----------------------------------------------------------------
    # Subplot 1: Distance vs. Shannon Capacity (Mbps)
    # -----------------------------------------------------------------
    ax1.plot(distances, capacities, marker='o', color='tab:blue', linewidth=2, label='Shannon Capacity')
    ax1.set_ylabel('Capacity (Mbps)', color='tab:blue', fontsize=11, fontweight='bold')
    ax1.tick_params(axis='y', labelcolor='tab:blue')
    ax1.grid(True, linestyle='--', alpha=0.6)
    ax1.set_title('Shannon Wi-Fi Simulation Telemetry: Impact of Indoor Obstruction', fontsize=13, fontweight='bold')

    # Highlight PASS vs FAIL points on capacity curve
    for d, c, status in zip(distances, capacities, statuses):
        color = 'green' if status == 'PASS' else 'red'
        ax1.scatter(d, c, color=color, s=80, zorder=5)

    # -----------------------------------------------------------------
    # Subplot 2: Distance vs. Signal-to-Noise Ratio (dB)
    # -----------------------------------------------------------------
    ax2.plot(distances, snr_values, marker='s', color='tab:orange', linewidth=2, label='SNR (dB)')
    ax2.axhline(0, color='gray', linestyle=':', label='Noise Floor Threshold (0 dB SNR)')
    ax2.set_xlabel('Distance (meters)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('SNR (dB)', color='tab:orange', fontsize=11, fontweight='bold')
    ax2.tick_params(axis='y', labelcolor='tab:orange')
    ax2.grid(True, linestyle='--', alpha=0.6)
    ax2.legend(loc='upper right')

    plt.tight_layout()
    
    # -----------------------------------------------------------------
    # Shows the plot if in a browser or Jupyter notebook
    # -----------------------------------------------------------------
    # print("[PLOTTER] Rendering matplotlib visualization window...")
    # plt.show()
    
    # -----------------------------------------------------------------
    # export the plot
    # -----------------------------------------------------------------
    plt.savefig("sim_output.png")
    print(f"Plot saved to 'sim_output.png'")
    
    

if __name__ == "__main__":
    plot_simulation_results()