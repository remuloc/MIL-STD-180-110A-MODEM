# INTERLEAVER

## 1. Technical Reference

This implementation is based on **MIL-STD-188-110A**, which specifies the interleaving procedures for serial-tone HF data modems.

The interleaver rearranges the order of coded bits before transmission. This process helps distribute burst errors across different portions of the transmitted data, improving the effectiveness of forward error correction.

The implementation follows the interleaver loading and fetching procedures defined in sections 5.3.2.3.4 and 5.3.2.3.5 of the standard.

## 2. FEC–Interleaver Interface

The interleaver receives its input directly from the output of the project's FEC encoder.

The processing chain is:

```text
FEC Input
   |
   v
FEC Encoder
   |
   | Encoded bits
   v
FEC Output
   |
   v
Interleaver Input
   |
   v
Interleaver
   |
   v
Interleaver Output
```

The FEC encoder and interleaver must operate on the same binary sequence without independent input generation or manual modification.

The interleaver must preserve the original coded-bit sequence, changing only the positions of the bits.

## 3. Interleaver Parameters

MIL-STD-188-110A defines different matrix dimensions according to the selected data rate and interleaving duration.

| Data rate | Short matrix | Long matrix |
|---|---:|---:|
| 2400 bps | 40 × 72 | 40 × 576 |
| 1200 bps | 40 × 36 | 40 × 288 |
| 600 bps | 40 × 18 | 40 × 144 |
| 300 bps | 40 × 18 | 40 × 144 |
| 150 bps | 40 × 18 | 40 × 144 |

The matrix dimensions determine the total number of coded bits stored in each interleaving block.

For example, at 600 bps with short interleaving:

- Matrix rows: 40
- Matrix columns: 18
- Matrix capacity: 720 coded bits

## 4. Matrix Loading Procedure

The input bits are loaded into the matrix according to the procedure specified in section 5.3.2.3.4.

The loading process follows these rules:

1. Loading begins at row 0, column 0.
2. The next row is determined by adding 9 modulo 40.
3. All 40 rows of the current column are filled before advancing to the next column.
4. After completing a column, loading restarts at row 0 of the next column.
5. The process continues until the entire matrix is filled.

The row calculation is:

\[
r_{n+1}=(r_n+9)\bmod40
\]

## 5. Matrix Fetching Procedure

After the matrix has been filled, the coded bits are fetched according to section 5.3.2.3.5.

The fetching procedure follows these rules:

1. Fetching begins at row 0, column 0.
2. The row index increases by one for each successive bit.
3. The column index decreases by 17 modulo the total number of matrix columns.
4. When the row reaches its maximum, it resets to row 0.
5. The column position for the