# A new lower bound: z(24,25;3,3) ≥ 245

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25435139.svg)](https://doi.org/10.5281/zenodo.25435139)

This repository contains a 24×25 matrix of 0s and 1s with 245 ones and no 3×3 all-ones submatrix. It shows that z(24,25;3,3) ≥ 245, improving the previous lower bound of 244 (see below). The best known upper bound is 249.

## Definition

z(24,25;3,3) is the largest number of 1s in a 24×25 matrix of 0s and 1s with no 3×3 all-ones submatrix. The 3 rows and 3 columns of the submatrix can be any rows and columns. They don't have to be next to each other.

## The grid

```
0001101100110000100101010
1000110100011000110010101
1100011000001100011001011
0110001100000110101100100
1011000100000011010110010
1101100010000001101011000
0110110011000000010101100
0011011001100000001010111
0000010111000110100011010
1000001001100011110001100
0100000110110001011000110
1010000011011000101100010
0101000001101100110110000
0010100000110110011011000
0001010000011011001101100
0000101010001101000110110
1100011010110010000110000
0110001101011001000011001
1011000110101100000001100
1101100001010110000000111
0110110000101011100000010
0011011010010101110000000
0001101111001010011000000
1000110101100101001100000
```

- Row sums: 10, 11, 11, 10, 10, 10, 10, 11, 10, 10, 10, 10, 10, 10, 10, 10, 10, 11, 10, 11, 10, 10, 10, 10
- Column sums: 10 in each of the first 24 columns, 5 in the last

## How to check it

```
python verify.py
```

It needs only Python 3. It tests every set of three columns and every set of three rows, and prints `24x25 ones=245 K33-free=True`. It then does the same for the grids in `squares/`.

## Prior bounds

- **z(24,25;3,3) ≥ 244** is from B. Borsik, [Z24_25_3_3_244.txt](https://github.com/balazsborsik/Zarankiewicz/blob/main/output/K33/graphs/Z24_25_3_3_244.txt), published in November 2025. (Added on 26 December 2026. An earlier version of this page gave 243 as the best published bound. That was wrong.)
- **243 ≤ z(24,25;3,3) ≤ 249** is from [pinetail-a/zarankiewicz](https://github.com/pinetail-a/zarankiewicz). The 243 is verified in Lean and was built from a cyclic 24×24 square plus a column. The 249 is a computer proof that assumes z(24,24;3,3) = 240.
- **z(24,24;3,3) = 240** is from Jason Davies, [zarankiewicz-numbers](https://github.com/jasondavies/zarankiewicz-numbers).

## How it was found

Simulated annealing with an imposed Z8 symmetry (rows and columns shifted together in blocks of 8) found a 24×24 square with 240 ones. This square is **not equivalent** to Davies's cyclic square, to pinetail-a's 240-one squares, or to the 24×24 grid on [Leaps in Bounds](https://leapsinbounds.org/constants/zarankiewicz-24-3/), even after reordering rows and columns or transposing.

A column with 5 ones can be added to this square without creating a 3×3 all-ones submatrix. That gives 245. The square is the first 24 columns of the grid above.

## Why it does not follow from the public grids we had

These tests used every public grid we had collected that is large enough, in both orientations. The grids of B. Borsik were not among them. They are exhaustive apart from the limits stated.

- **One added line:** Davies's square and pinetail-a's square each accept an extra row or column with at most 4 ones, which gives 244.
- **Deleting lines, then adding at most one:** this never gives more than 244, for grids up to 30×30. This test assumes that at most 9 ones are added after the deletions. For example, deleting a row from pinetail-a's 248-one 25×25 grid gives exactly 244.
- **Two added lines:** we deleted lines in every possible way to reach 24×23, 23×24 or 22×25, added two empty lines, and then computed whether ones can be placed, anywhere in the grid, to reach 245. They never can. This covers all the public grids up to 27×27. For 27×27, only deletion results with at least 222 ones were searched. The test uses Davies's proven value z(23,24;3,3) = 230. It was not completed for the larger public grids (28×28 to 30×30).

This does not rule out longer chains of changes, such as adding three or more lines.

## The best 24×24 square is not unique

The three 240-one squares in `squares/` and Davies's cyclic square are pairwise inequivalent, also up to transposing, so there are at least four 24×24 matrices that reach z(24,24;3,3) = 240. `Z_24_24_240_A.txt` is the one used for 245.

Davies proved uniqueness for 22×22 and 23×23 and makes no claim for 24×24. We found no statement about 24×24 in the sources listed below, but we did not do a full literature search on this point.

## What is not claimed

This is not an exact value: 246, 247, 248 and 249 remain open.

## Sources checked

Checked on 19 December 2026, 17:02–17:04 Pacific time. No 24×25 grid with 245 or more ones was found.

- [pinetail-a/zarankiewicz](https://github.com/pinetail-a/zarankiewicz): README, files, commits, issues, pull requests, releases
- [Leaps in Bounds](https://github.com/daniel-munro/leaps-in-bounds): certificates, notes, issues, pull requests (it tracks square sizes only)
- [jasondavies/zarankiewicz-numbers](https://github.com/jasondavies/zarankiewicz-numbers), [iscottyd/zarankiewicz](https://github.com/iscottyd/zarankiewicz) and [joaoamaro70/zarankiewicz](https://github.com/joaoamaro70/zarankiewicz): files, and open and closed issues and pull requests
- Recent Zenodo records, a GitHub search and a web search

## AI assistance

The search code was written with the help of Claude Code (Anthropic).

## Author

Son Le, Undergraduate, University of California, Santa Cruz

## Citation

Son Le (2026). *A new lower bound for the Zarankiewicz number z(24,25;3,3)* (version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25435139

## Related

Our 22×24 grid with 221 ones: https://doi.org/10.5281/zenodo.25431369

## License

[MIT](LICENSE)
