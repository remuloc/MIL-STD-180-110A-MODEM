
from pathlib import Path


# ============================================================
# PATH CONFIGURATION
# ============================================================

SCRIPT_DIR = Path(__file__).resolve().parent
FEC_DIR = SCRIPT_DIR.parent

INPUT_DIR = FEC_DIR / "input"
OUTPUT_DIR = FEC_DIR / "output_python"

INPUT_FILE = INPUT_DIR / "sequence_600bps.bin"
OUTPUT_FILE = OUTPUT_DIR / "output_sequence_600bps.bin"


# ============================================================
# FEC PARAMETERS
# ============================================================

K = 7

# Generator polynomial masks: T1 followed by T2
POLYS = [91, 121]

INITIAL_STATE = 0


# ============================================================
# READ INPUT MESSAGE
# ============================================================

def read_input_bits(file_path):

    if not file_path.exists():
        raise FileNotFoundError(
            f"Input file not found: {file_path}"
        )

    data = file_path.read_bytes()

    bits = []

    # Read each byte from MSB to LSB
    for byte in data:
        for i in range(7, -1, -1):
            bits.append((byte >> i) & 1)

    return bits


# ============================================================
# CONVOLUTIONAL FEC ENCODER
# ============================================================

def fec_encode(input_bits):

    state = INITIAL_STATE
    encoded_bits = []

    for bit in input_bits:

        # Shift input bit into the register
        state = ((state << 1) | bit) & ((1 << K) - 1)

        # Generate the two encoded output bits
        for polynomial in POLYS:

            parity = (state & polynomial).bit_count() % 2

            encoded_bits.append(parity)

    return encoded_bits


# ============================================================
# SAVE ENCODED OUTPUT
# ============================================================

def save_output(bits, file_path):

    file_path.parent.mkdir(parents=True, exist_ok=True)

    # Store one encoded bit per byte (0 or 1)
    file_path.write_bytes(bytes(bits))


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():

    print("MIL-STD-188-110A FEC ENCODER")
    print("--------------------------------")

    input_bits = read_input_bits(INPUT_FILE)

    print(f"Input file: {INPUT_FILE}")
    print(f"Input bits: {len(input_bits)}")

    encoded_bits = fec_encode(input_bits)

    save_output(encoded_bits, OUTPUT_FILE)

    print(f"Encoded bits: {len(encoded_bits)}")
    print(f"Output file: {OUTPUT_FILE}")
    print(f"Output size: {OUTPUT_FILE.stat().st_size} bytes")

    print("\nFEC encoding completed.")


if __name__ == "__main__":
    main()
