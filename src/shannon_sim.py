import random
import time
import math
import csv

# =====================================================================
# Configuration Module (default parameters)
# =====================================================================
class SimConfig:
    """
    Manages simulation parameters such as distance range, step size, 
    and baseline noise characteristics.
    """
    def __init__(self):
        # default distance in meters
        self.min_distance = 50.0
        self.max_distance = 800.0
        self.step_distance = 50.0
        
        # default message from "Blade Runner"
        self.test_message = (
                        "I've seen things you people wouldn't believe. "
                        "Attack ships on fire off the shoulder of Orion. "
                        "I watched C-beams glitter in the dark near the Tannhäuser Gate. "
                        "All those moments will be lost in time, like tears in rain. "
                        "Time to die."
                    )
        # default settings
        self.frequency_hz = 2.4e9       # 2.4 GHz
        self.tx_power_dbm = 12.0         # transmit power in dBm
        self.noise_floor_dbm = -90.0    # background noise floor in dBm
        self.bandwidth_hz = 20e6        # 20MHz channel bandwidth
        
        # n=2.0; free space / n=3.0 to 4.0 obstacles that several accelerate signal attenuation
        self.path_loss_exponent = 3.2

    def configure_sim(self):
        print("\n[CONFIG MODULE] Setting up simulation parameters...")
        
        # Freq input
        print(f"[CONFIG MODULE] Current Freq: {self.frequency_hz / 1e9} GHz")
        
        # Band input
        band = input(f"\n[CONFIG MODULE] Enter WiFi band: ('2.4' or '5', or press Enter to keep the default): ").strip()
                
        if band == "2.4":
            self.frequency_hz = 2.4e9
            bw_range = (20e6, 40e6)
        elif band == 5:
            self.frequency_hz = 5.180e9
            bw_range = (20e6, 160e6)
        else:
            be_range = (20e6, 40e6) if self.frequency_hz == 2.4e9 else (20e6, 160e6)
            
        # tx power
        tx_pwr_in = input(f"Enter transmit power in dBm [0 - 30] (Default {self.tx_power_dbm}): ").strip()
        if tx_pwr_in:
            self.tx_power_dbm = float (tx_pwr_in)
        
        # noise floor level
        # Residual noise without a signal
        noise_in = input(f"Enter noise floor in dBm [-100 to -60] (Default: {self.noise_floor_dbm}): ").strip()
        if noise_in:
            self.noise_floor_dbm = float(noise_in)
        
        # Path Loss Exponent
        # Obstacles, such as concrete, walls, chairs, partitions, etc.
        exp_input = input(f"Enter path loss exponent / obstacles [2.0 to 4.0] (Default {self.path_loss_exponent}): ").strip()
        if exp_input:
            self.path_loss_exponent = float(exp_input)
        
        print("[CONFIG] Simulator configuration updated with valid parameters...")

# =====================================================================
# Sender Module
# =====================================================================
class Sender:
    """
    Accept input based on default or user-provided.
    """
    def __init__(self, message: str):
        self.message = message

    def get_payload(self) -> bytes:
        return self.message.encode('utf-8')


# =====================================================================
# Transmitter Module
# =====================================================================
class Transmitter:
    def transmit(self, payload: bytes, channel) -> bytes:
        return channel.propagate(payload)


# =====================================================================
# Channel Module (Simulated Wi-Fi with Distance Scaling)
# =====================================================================
class WiFiChannel:
    def __init__(self, distance_meters: float, config: SimConfig):
        self.distance_meters = distance_meters
        
        # calculation modules
        self.log_dist_calc = LogDistanceCalc(config.frequency_hz, config.path_loss_exponent)
        self.snr_ber_calc = SNRToBERCalculator(config.tx_power_dbm, config.noise_floor_dbm)
        self.shannon_calc = ShannonCapacityCalculator()
        
        # compute metrics
        self.path_loss_db = self.log_dist_calc.calculate_loss_db(self.distance_meters)
        self.rx_power, self.snr_db, self.derived_ber = self.snr_ber_calc.compute_metrics(self.path_loss_db)
        self.channel_capacity = self.shannon_calc.calculate_capacity_mbps(config.bandwidth_hz, self.snr_db)
        
        # Path loss error probability scales dynamically with distance
        self.error_probability = min(0.95, self.distance_meters * 0.01)

    def propagate(self, signal: bytes) -> bytes:
        corrupted_bytes = bytearray()
        for b in signal:
            corrupted_byte = b
            # Use the derived BER as the bit-flip probability
            for bit_idx in range(8):
                if random.random() < self.derived_ber:
                    corrupted_byte ^= (1 << bit_idx)
            corrupted_bytes.append(corrupted_byte)
        return bytes(corrupted_bytes)


# =====================================================================
# Decoder Module
# =====================================================================
class Decoder:
    def decode(self, signal: bytes) -> str:
        try:
            return signal.decode('utf-8', errors='replace')
        except Exception:
            return "[DECODE ERROR]"


# =====================================================================
# Receiver and Table Generator Module
# =====================================================================
class Receiver:
    """
    Reviews messages for accuracy and logs results for table generation.
    """
    def __init__(self):
        self.results_log = []

    def record_run(self, distance: float, snr: float, capacity: float, ber: float, original: str, decoded: str):
        is_success = (original == decoded)
        bit_errors = sum(bin(b1 ^ b2).count('1') for b1, b2 in zip(original.encode(), decoded.encode()))
        
        self.results_log.append({
            "distance": distance,
            "snr": snr,
            "capacity": capacity,
            "ber": ber,
            "errors": bit_errors,
            "status": "PASS" if is_success else "FAIL",
            "decoded": decoded
            
        })

    def print_results_table(self):
        print("\n" + "=" * 105)
        print("                 SIMULATION RESULTS SUMMARY RESULTS")
        print("=" * 105)
        print(f"{'Dist(m)':<8} | {'SNR(dB)':<8} | {'Cap(Mbps)':<10} | {'Derived BER':<12} | {'Bit Err':<8}| {'Status':<8} | {'Payload'}")
        print("-" * 105)
        for r in self.results_log:
            print(f"{r['distance']:<8.1f} | {r['snr']:<8.1f} | {r['capacity']:<10.2f} | {r['ber']:<12.5f} | {r['errors']:<8} | {r['status']:<8} | {r['decoded']}")
        print("=" * 105)

# =====================================================================
# CSV Export Module
# =====================================================================
class CSVExporter:
    """
    Exports the simulation results log to a CSV file for review.
    """
    def __init__(self, filename: str = "shannon_sim_results.csv"):
        self.filename = filename
        
    def export(self, results_log: list):
        fieldnames = ["distance", "snr", "capacity", "ber", "errors", "status", "decoded"]
        print(f"\n[CSV EXPORTER] Writing results to '{self.filename}'...")
        
        try:
            with open(self.filename, mode='w', newline='', encoding='utf-8') as csv_file:
                writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
                writer.writeheader()
                for row in results_log:
                    writer.writerow(row)
            print(f"[CSV EXPORTER] Successfully exporter {len(results_log)} rows to {self.filename}")
        except Exception as e:
            print(f"[CSV EXPORTER ERROR] Could not write to the CSV file: {e}")
            
# =====================================================================
# Log-Distance Path Loss (FSPL) Calculation Module    
# =====================================================================
class LogDistanceCalc:
    """
    Calculates the Path Loss using Log-Distance Path Loss Model:
    PL(d) = PL(1m) + 10 *n * log10(d)
    where n is the path losss exponent for walls and obstacles
    """
    def __init__(self, frequency_hz: float, path_loss_exponent: float):
        self.frequency_hz = frequency_hz
        self.n = path_loss_exponent
        self.c = 3.0e8  # speed of light m/s
        
    def calculate_loss_db(self, distance_meters: float) -> float:
        if distance_meters <= 0:
            return 0.0
            
        # equation
        lambda_val = self.c / self.frequency_hz
        
        fspl_1m = 20 * math.log10(1.0) + 20 * math.log10(self.frequency_hz) + 20 * math.log10(4 * math.pi / self.c)
        
        # Apply log-distance path loss with environment exponent (n)
        path_loss_db = fspl_1m + 10 * self.n * math.log10(distance_meters)
        return max(0.0, path_loss_db)

# =====================================================================
# SNR-to-BER Calculation Module    
# =====================================================================
class SNRToBERCalculator:
    """
    Computes the received signal strenght, Signal-to-Noise (SNR), and 
    maps SNR ro a Bit Error Rate (BER) using BPSK/QPSK approximations.
    """
    def __init__(self, tx_power_dbm: float, noise_floor_dbm: float):
        self.tx_power_dbm = tx_power_dbm
        self.noise_floor_dbm = noise_floor_dbm
        
    def compute_metrics(self, path_loss_db: float) -> tuple[float, float, float]:
        # Received power (dBm) = Tx Power - Path Loss
        rx_power_dbm = self.tx_power_dbm - path_loss_db
        
        # SNR (dB) = RX Power - Noise Floor
        snr_db = rx_power_dbm - self.noise_floor_dbm
    
        # Convert SNR from dB to linear scale for BER calculation
        snr_linear = 10.0 ** (snr_db / 10.0)
        
        # BER = 0.5 erfc(sqrt(SNR_LINEAR)
        if snr_linear <= 0:
            ber = 0.5
        else:
            ber = 0.5 * math.erfc(math.sqrt(snr_linear))
            
        return rx_power_dbm, snr_db, min(1.0, max(0.0, ber))

# =====================================================================
# Shannon Capacity Calculation Module    
# =====================================================================
class ShannonCapacityCalculator:
    """
    Computes the maximum theoretical channel capacity using the 
    Shannon-Hartley Theorem: C= B * log2(1 + SNR)
    """
    def calculate_capacity_mbps(self, bandwidth_hz: float, snr_db: float) -> float:
        snr_linear = 10.0 ** (snr_db / 10.0)
        capacity_bps = bandwidth_hz * math.log2(1.0 + snr_linear)
        
        return capacity_bps / 1e6       # converts to Mbps

# =====================================================================
# Sim Runner Module
# =====================================================================
class SimRunner:
    """
    Orchestrates the batch execution across the configured parameter range.
    """
    def __init__(self, config: SimConfig):
        self.config = config

    def run_sim(self):
        receiver = Receiver()
        current_distance = self.config.min_distance
        exporter = CSVExporter("shannon_sim_results.csv")
        
        print(f"\n[RUNNER] Starting simulation sweep from {self.config.min_distance}m to {self.config.max_distance}m...")
        
        while current_distance <= self.config.max_distance:
            channel = WiFiChannel(current_distance, self.config)
            transmitter = Transmitter()
            decoder = Decoder()
            sender = Sender(self.config.test_message)
            
            payload = sender.get_payload()
            signal = transmitter.transmit(payload, channel)
            decoded_msg = decoder.decode(signal)
            
            # Log results
            receiver.record_run(
                current_distance, 
                channel.snr_db,
                channel.channel_capacity,
                channel.derived_ber,
                self.config.test_message,
                decoded_msg
            )
            current_distance += self.config.step_distance
            
        # Output final ASCII table summary
        receiver.print_results_table()
        
        # Output to CSV file
        exporter.export(receiver.results_log)


# =====================================================================
# MAIN
# =====================================================================
if __name__ == "__main__":
    print("=== Shannon Simulation Model ===")
    
    # configure simulation parameters
    config = SimConfig()
    config.configure_sim()
    
    # run simulation
    runner = SimRunner(config)
    runner.run_sim()
