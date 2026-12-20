Yue Gao group  |  Nature data review  |  20 December 2026
External Li supply reshapes Li deficiency and lifetime limit of batteries
Nature 638, 676–683 (2025)   https://doi.org/10.1038/s41586-024-08465-y

START HERE
Open reports/Gao_Group_Nature_Review_EN.pdf or reports/Gao_Group_Nature_Review_ZH.pdf.
Both reports contain 51 pages. Editable Word copies are included. Page numbers refer to the PDFs.
The English and Chinese page and figure indexes correspond to this edition. Earlier report page
numbers are included only to trace the source of inherited figures. Prior drafts are not included.

ORIGINAL PUBLICATION FILES
inputs/2025 Nature extra Li supply.pdf    Full article including Extended Data
inputs/Nature chen SI.pdf                 Full Supplementary Information
inputs/41586_2024_8465_MOESM2_ESM.xlsx    M2   Source Data, Fig. 2
inputs/41586_2024_8465_MOESM3_ESM.xlsx    M3   Source Data, Fig. 3
inputs/41586_2024_8465_MOESM4_ESM.xlsx    M4   Source Data, Fig. 4
inputs/41586_2024_8465_MOESM5_ESM.xlsx    M5   Source Data, Fig. 5

These six files are unchanged copies. Their SHA-256 prefixes match the report on p. 50.
The other files in inputs/ are derived reference images and a script. No native instrument
database, acquisition files or laboratory notebooks were available. See pp. 48–49.
The complete article and supplement retain the publisher's content, including material
outside the review. The analysis covers only the findings retained in the 51-page reports.

VERIFICATION
Unzip the archive before running the commands below. Keep the original ZIP unchanged.
Reproduction.csv records byte comparisons with fresh outputs for all 20 result tables and
17 publication crops. The comparisons test reproducibility, not the authenticity of measurements.
SHA256.txt lists all other files. requirements.txt records the versions tested with Python 3.12.14.
A new Python environment can be prepared with python -m pip install -r requirements.txt
Run all commands from the extracted folder. Computation scripts use only local inputs.

FINDING A RECORD
Use page_index.csv for the English report or page_index_ZH.csv for both languages. The first three cycling sections cover LFP on pp. 4–17, SPAN on pp. 18–35 and Cr8O21 on pp. 36–44. Page numbers refer to the PDF. The draft SHA-256 is 145bc874d339483da18a596497fcc37c824f8f892876107ccdb3a80665d33993. Added pages contain new material or original publication panels. Numbers in equation labels refer to the revised PDF page and the order on that page.
 
illustrations.csv lists each illustration exactly as embedded in the revised Word file. The files named imN_I.png are figures extracted from page N of the supplied review. These include original publication panels as presented there, and separately labeled analytical figures. Other illustration files are rendered directly from the publication PDFs. The parallel published_panels/ directory holds independent source crops for checking context. Its page references identify related discussion, including where the report uses a panel from the draft. The framing may vary. The draft's image registration and simulation scripts were unavailable. For B7, B8 and C13 use the supplied illustrations and seek the files listed on pp. 48–49. The reported registration results were not independently rerun.
 
ADDITIONAL CHECKS IN THIS EDITION
From the extracted package folder with NumPy and openpyxl, run the following commands.
  python controls.py
  python phase_check.py
The logs controls_log.txt and phase_check_log.txt are outputs from the reviewed inputs. The first script checks pp. 4–5, 12, 16, 36–37 and 39. The second script checks the phase model on p. 23 and grid counts on p. 25. Its chosen step ratios are imposed. The fixed model on pp. 20–22 is a different test in math_checks.py. The phase check searches lower interval endpoints modulo the step because an interval count on a circle can increase only at a starting endpoint. Floating point comparisons allow 1e-13 at the boundary. The bisection estimate concerns the common numerical tolerance in each column's respective units.
 
PUBLISHED FIGURES AND TABLES
The source is Nature 638, 676–683 (2025), and the accompanying Supplementary Information. The panel images are 432 dpi renders of the supplied PDFs. They retain the authors’ panel letters, labels, axes and colors. Each PDF crop occupies its own file. The report adds headers and side-by-side arrangements outside those crops. The PNG files in inputs/ are earlier comparison images, including the specific ED crop used to obtain pixel estimates.

The register in published_panels/ gives one-based PDF pages, crop boundaries in points from the top left, source SHA-256 values, crop hashes and report pages. F means figure, ED means Extended Data and ST means Supplementary Table. To regenerate the panels, run
  python extract_panels.py "inputs/2025 Nature extra Li supply.pdf" "inputs/Nature chen SI.pdf" new_renders
This regenerates the source crops together with additional contextual panels. PNG bytes may depend on the renderer and encoder versions. Page 17 documents a possible legend error. The workbook check uses openpyxl.
  python check_label.py
  python check_label.py "inputs/2025 Nature extra Li supply.pdf"
The optional second command also checks the two labels in the article. See label_log.txt and results/cycle_label.csv. Page 17 is independent of the two voltage pairs on page 8.

NEW CALCULATIONS AND CHARTS
Run python math_checks.py from the extracted archive with NumPy and openpyxl installed. A fresh math_check_* folder receives the extra tables. Compare these with results/ and math_log.txt. Analysis graphics appear in illustrations/ with a caption index. The published panels are stored separately.

Pages 36–37 and 39. voltage_pairs.csv preserves every common sample and the unmatched terminal row. voltage_offsets.csv compares the aligned data with fixed shifts. The Fig. 4g comparison on page 37 uses supply_control.csv and the longest exact common substring in worksheet order.
Pages 41 to 44. cr_ledger.csv lists the printed capacities, differences, nearest integers and signed errors in mAh/g. The two early triplets are retained as outside the fitted interval. Multiply epsilon by one million for the page 44 scale. step_controls.csv reports alternative steps with a fixed test window.
Pages 20 to 22. ratio.csv gives both pointwise checks. ratio_windows.csv gives every three-point interval and the comparison using a step multiplied by 1.10. slope_bounds.csv gives the two disjoint slope intervals for the assigned integers. The contradiction is conditional on those assignments and four-decimal rounding.

READ WITHOUT PYTHON
Open results/efficiency.csv and pdf_markers.csv for pages 4–7. curve_pairs.csv lists L, R, O and U and the formula result. midpoints.csv excludes triples with nonnumeric entries or crossing intervals. shift436.csv covers the wider search, including the 125-cycle repeated segment. charge.csv preserves the 834 overlapping rows. See control_comparison.txt for the 50-cycle image comparison and sensitivity checks.
Cr_steps.csv and ratio.csv give observations, fitted parameters or indices and numerical checks. In ratio.csv, in_box allows rounding in both inputs while direct_E holds the displayed capacity fixed. K depends on the observed ratio. capacity_grid.csv reports signed errors. inventory.csv gives two modeled gaps, neither a measurement of metallic Li. supplementation.csv and retention.csv distinguish M5 values from SI Table 5. Per-cycle index i normally corresponds to Excel row i+1. In M4 Fig. 4d the original repeated label is preserved. Check the original article and SI before external use.

REPRODUCE
From the extracted package folder with Python 3.11 or newer, NumPy 2 and openpyxl installed:
  python verify.py inputs
For article vector markers also install pypdf and use:
  python verify.py inputs "inputs/2025 Nature extra Li supply.pdf"
The PDF parser is specific to the original 25,587,250-byte article in this review. A reprinted or optimized PDF may use a different encoding. The original article SHA-256 is listed in verification_log.txt. Each run creates a fresh chen_check_* directory. Compare outputs with results/.
For the existing ED 8d crop, install Pillow and run:
  python inputs/check_cr.py
Read verification_log.txt, and control_comparison.txt for outputs from the reviewed inputs. SHA256.txt lists all other package files. Different versions of a source file should be compared explicitly before interpreting a mismatch. The grade and scope definitions in the accompanying report apply throughout.
