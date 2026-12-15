
from pathlib import Path
import random


# ============================================================
# PATH CONFIGURATION
# ============================================================

SCRIPT_DIR = Path(__file__).resolve().parent
FEC_DIR = SCRIPT_DIR.parent

INPUT_DIR = FEC_DIR / "input"
OUTPUT_FILE = INPUT_DIR / "sequence_600bps.bin"


# ============================================================
# TEST CONFIGURATION
# ============================================================

DATA_RATE = 600                 # Information bits per second
BLOCK_DURATION = 0.6            # Short-interleaver test interval

INPUT_BITS = int(DATA_RATE * BLOCK_DURATION)

RANDOM_SEED = 188110


# ============================================================
# GENERATE INFORMATION BITS
# ============================================================

def generate_bits(number_of_bits):

    rng = random.Random(RANDOM_SEED)

    return [
        rng.getrandbits(1)
        for _ in range(number_of_bits)
    ]


# ============================================================
# PACK BITS INTO BYTES (MSB FIRST)
# ============================================================

def pack_bits(bits):

    if len(bits) % 8 != 0:
        raise ValueError("Input length must be divisible by 8.")

    output = bytearray()

    for i in range(0, len(bits), 8):

        byte = 0

        for j in range(8):
            byte |= bits[i + j] << (7 - j)

        output.append(byte)

    return bytes(output)


# ============================================================
# MAIN
# ============================================================

def main():

    INPUT_DIR.mkdir(parents=True, exist_ok=True)

    bits = generate_bits(INPUT_BITS)
    binary_data = pack_bits(bits)

    OUTPUT_FILE.write_bytes(binary_data)

    print("=" * 45)
    print("600 bps FEC INPUT GENERATOR")
    print("=" * 45)

    print(f"Information rate: {DATA_RATE} bps")
    print(f"Test interval:    {BLOCK_DURATION} seconds")
    print(f"Input bits:       {len(bits)}")
    print(f"Input bytes:      {len(binary_data)}")

    print(f"Output file:      {OUTPUT_FILE}")

    assert len(bits) == 360
    assert len(binary_data) == 45

    print("-" * 45)
    print("INPUT VALIDATION PASSED")


if __name__ == "__main__":
    main()
