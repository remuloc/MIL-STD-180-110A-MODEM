
from pathlib import Path


# ============================================================
# PATH CONFIGURATION
# ============================================================

SCRIPT_DIR = Path(__file__).resolve().parent
FEC_DIR = SCRIPT_DIR.parent

INPUT_DIR = FEC_DIR / "input"
PYTHON_OUTPUT_DIR = FEC_DIR / "output_python"
GNURADIO_OUTPUT_DIR = FEC_DIR / "output_gnuradio"

INPUT_FILE = INPUT_DIR / "sequence_600bps.bin"

PYTHON_OUTPUT_FILE = (
    PYTHON_OUTPUT_DIR / "output_sequence_python_600bps.bin"
)

GNURADIO_OUTPUT_FILE = (
    GNURADIO_OUTPUT_DIR / "output_sequence_python_600bps.bin"
)


# ============================================================
# FEC PARAMETERS
# ============================================================

K = 7

# Generator polynomial masks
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

    # Read bytes from MSB to LSB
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

        state = (
            ((state << 1) | bit)
            & ((1 << K) - 1)
        )

        for polynomial in POLYS:

            parity = (
                (state & polynomial).bit_count() % 2
            )

            encoded_bits.append(parity)

    return encoded_bits


# ============================================================
# SAVE PYTHON ENCODED OUTPUT
# ============================================================

def save_python_output(bits, file_path):

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # One encoded bit per byte
    file_path.write_bytes(bytes(bits))


# ============================================================
# READ GNU RADIO OUTPUT
# ============================================================

def read_gnuradio_output(file_path):

    if not file_path.exists():
        raise FileNotFoundError(
            f"GNU Radio output not found: {file_path}"
        )

    data = file_path.read_bytes()

    if any(byte not in (0, 1) for byte in data):
        raise ValueError(
            "GNU Radio output contains values other than 0 and 1."
        )

    return list(data)


# ============================================================
# COMPARE PYTHON AND GNU RADIO OUTPUTS
# ============================================================

def compare_outputs(python_bits, gnuradio_bits):

    print("\n========== FEC VALIDATION ==========")

    print(f"Python output bits:    {len(python_bits)}")
    print(f"GNU Radio output bits: {len(gnuradio_bits)}")

    if len(python_bits) != len(gnuradio_bits):

        print("\nVALIDATION FAILED")
        print("Output lengths are different.")

        return False

    mismatches = []

    for position, (python_bit, gnuradio_bit) in enumerate(
        zip(python_bits, gnuradio_bits)
    ):

        if python_bit != gnuradio_bit:
            mismatches.append(position)

    matching = len(python_bits) - len(mismatches)

    print(f"Compared bits:         {len(python_bits)}")
    print(f"Matching bits:         {matching}")
    print(f"Mismatching bits:      {len(mismatches)}")

    if mismatches:

        print("\nVALIDATION FAILED")

        print("First 20 mismatches:")

        for position in mismatches[:20]:

            print(
                f"Position {position}: "
                f"Python={python_bits[position]}, "
                f"GNU Radio={gnuradio_bits[position]}"
            )

        return False

    print("\nVALIDATION PASSED")
    print("Both encoded sequences are identical.")

    return True


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():

    print("MIL-STD-188-110A FEC GENERATOR AND VALIDATOR")
    print("============================================")

    # 1. Read original input
    print("\n[1] Reading original input...")

    input_bits = read_input_bits(INPUT_FILE)

    print(f"Input file: {INPUT_FILE}")
    print(f"Input bits: {len(input_bits)}")

    # 2. Encode input using Python
    print("\n[2] Performing FEC encoding...")

    python_bits = fec_encode(input_bits)

    print(f"Encoded bits: {len(python_bits)}")

    # 3. Save Python output
    print("\n[3] Saving Python encoded output...")

    save_python_output(
        python_bits,
        PYTHON_OUTPUT_FILE
    )

    print(f"Python output: {PYTHON_OUTPUT_FILE}")

    # 4. Read GNU Radio output
    print("\n[4] Reading GNU Radio output...")

    gnuradio_bits = read_gnuradio_output(
        GNURADIO_OUTPUT_FILE
    )

    print(f"GNU Radio output: {GNURADIO_OUTPUT_FILE}")

    # 5. Compare both encoded sequences
    print("\n[5] Comparing encoded sequences...")

    validation_passed = compare_outputs(
        python_bits,
        gnuradio_bits
    )

    if not validation_passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
