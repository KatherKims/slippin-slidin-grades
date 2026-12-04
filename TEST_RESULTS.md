# GPA test results

All 15 tests passed on December 4, 2026, using Python 3.12.14 and Streamlit 1.52.2. Interactive checks used Streamlit AppTest.

| # | Setup / input | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| 1 | 3 credits at 95%, 4 at 85% | 7 credits and GPA 24/7 | 7 credits and GPA 24/7 | Pass |
| 2 | No classes passed to model | 0 credits and no GPA | 0 credits and no GPA | Pass |
| 3 | 1.5 credits at 100%, 0.5 at 75% | 2 credits and GPA 3.50 | 2 credits and GPA 3.50 | Pass |
| 4 | Percentages at and around cutoff points | 89.99% maps to 3.00, 90% maps to 4.00, and other boundary values match | All matched | Pass |
| 5 | Convert -0.01%, 100.01%, and NaN | Reject all three | ValueError for each | Pass |
| 6 | Open new app session | Empty GPA and first-class prompt | Both displayed | Pass |
| 7 | Enter 89% in sidebar before adding a class | Preview 3.00 and keep overall GPA empty | Both matched | Pass |
| 8 | Add Calculus (3 credits, 95%) and Chemistry (4 credits, 85%) | 3.43 / 4.00 | 3.43 / 4.00 | Pass |
| 9 | Type Chemistry 89.99%, then move slider to 90% | Controls match, GPA 3.43 then 4.00 | Both controls and GPA matched | Pass |
| 10 | Add a class and inspect its slider | Max 100 and 101 whole-percent ticks | Both matched | Pass |
| 11 | Add or edit a class with zero credits | Reject zero on addition. Suppress GPA until corrected on edit. | Error and GPA states matched | Pass |
| 12 | Add Calculus and add calculus again | Reject duplicate, retain one class | Error and one class | Pass |
| 13 | Add two classes, remove the first, then reset | 3.00 / 4.00 after removal. Empty GPA and zero preview after reset. | Both states matched | Pass |
| 14 | First class at 91% with A cutoff 93, second at 91% with A cutoff 90, both 3 credits | 3.00 preview for first class and combined GPA 3.50 | Both matched | Pass |
| 15 | Set A cutoff below B cutoff and try to add a class | Hide preview and reject invalid cutoffs | Both matched | Pass |
