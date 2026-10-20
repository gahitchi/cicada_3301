# T288: page images and drawings in frequency (15 Oct 2026)

Follow-up to T287, the dragonfly part of the idea: the pictures and the page images traced and transformed.
Images: external/primary/iddqd/liber-primus__images--full (img 17-72, pixels only, so the shared-folder byte issue does not matter). Drawings: image-key/crops, the 47 distinct LP2 drawings (frames repeated across pages counted once).
Scripts: scripts/t288_pages.py, scripts/t288_drawings.py. Outputs: t288_page_peaks.json, t288_drawings.json.

## A. 2D Fourier of each page image (56 pages)
- On every text page the strongest peaks are the line pitch and its harmonics (about 189, 95, 63, 47 px) and a broad horizontal term from the text block's width (800 px).
- Measured straight from atomic/lines.csv: the most common line spacing is 188 px on all 55 pages with located lines, both halves. No page uses a different pitch.
- The pages whose top peak moves (180, 200, 212 px: img 20, 23, 39, 50, 53-57, 59, 66, 67, 70) are pages where a picture, the cuneiform headings or the base-60 table take up the page. Their peaks follow the picture or table (table column pitch 133 px on img 66-67), not a hidden grid.
- Structure found: none beyond the fixed 188 px line pitch and the number tables.

## B. Drawing outlines traced four ways (47 drawings: 30 in images 17-44, 17 in images 45-72)
Routes: outer contour walk, row by row, column by column, polar sweep around the centre. Complex FFT of x+iy, 1,024 points.
- Contour walk: every drawing is led by harmonic ±1 (its overall oval). The next term depends on the drawing: ±2 for the scroll frames (img 20-24), -3 for the bare trees (img 25-26), ±4 for the drawing on img 67/68, 2 or -3 for the cuneiform heads (img 50-51). Each such harmonic belongs to one drawing and its copies; none is shared across different drawings on both halves.
- Row and column routes: the high peaks sit at the number of ink rows or columns the scan crosses (k = 22, 25, 26 on the img 41-42 frames, 63 and 69 on img 68 and 67, 195 on img 39, 210 on img 70). These come from the scan stepping back at each row, so they describe the route, not the drawing.
- Polar sweep: harmonic 1 only, on every drawing.
- As in the animation, the coefficients change with the route. No route gives a periodicity shared by different drawings, or one that repeats on both halves.

## Closed by this test
Hidden periodic grids in the page images; route-dependent periodic structure in the drawing outlines (contour, raster, column, polar).
