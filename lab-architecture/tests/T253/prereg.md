# T253 pre-registration (5 Oct 2026, 09:10 local)

Own assumption from section 1 = exactly 729 = 27 x 27 runes: the section is a 27 x 27 square with a grid key
k = R[row] + K[col] (as T237) AND the plaintext was written into the square in a different order than it is printed (columnar
transposition). T237's fit is order-free (unigram), but its statistic read the decrypt in printed order only, so a transposed
plaintext would have been fitted and then scored cold. Here the fitted decrypt (T237 soft EM, 30 restarts, vig and beau) is read
in 8 orders: rows, columns, each reversed, and boustrophedon rows/columns, each reversed; statistic = max W1 LLR over the 8 readings,
for 27x27, 9x81 and 81x9. Null: 100 synthetic ciphertexts per grid, same fit and same max over 8 readings.
Controls: 3 plants per grid with plaintext written column-wise. Bar P < 0.01, Bonferroni 3 grids x 2 signs.
