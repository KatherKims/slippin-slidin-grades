# GPA test results

All 12 tests passed on December 4, 2026, using Python 3.12.14 and Streamlit 1.52.2. The app tests ran through Streamlit AppTest.

| # | Setup / input | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| 1 | 3 credits at 4.00 and 4 credits at 3.00 | 7 credits and GPA 24/7 | 7 credits and GPA 24/7 | Pass |
| 2 | No classes passed to model | 0 credits and no GPA | 0 credits and no GPA | Pass |
| 3 | 1.5 credits at 4.00 and 0.5 at 2.00 | 2 credits and GPA 3.50 | 2 credits and GPA 3.50 | Pass |
| 4 | Open new app session | Empty GPA and first-class prompt | Both displayed | Pass |
| 5 | Add Calculus (3 credits, 4.00) and Chemistry (4 credits, 3.00) | 3.43 / 4.00 | 3.43 / 4.00 | Pass |
| 6 | Type Chemistry 3.50, then move slider to 3.75 | Controls match, GPA 3.71 then 3.86 | Both controls matched, GPA 3.71 then 3.86 | Pass |
| 7 | Choose scale 5.00 and add a class at 5.00 | Slider max 5.00, ticks at 0 through 5, and GPA 5.00 / 5.00 | All matched | Pass |
| 8 | Lower scale from 4.00 to 3.00 with a class at 4.00 | Box and slider cap at 3.00, GPA 3.00 / 3.00 | All matched | Pass |
| 9 | Add 3-credit class at zero grade points | 0.00 / 4.00 | 0.00 / 4.00 | Pass |
| 10 | Add class with zero credits, then submit 3 credits. Edit credit hours to zero, then back to 3. | Reject invalid addition, suppress GPA at zero, restore 4.00 / 4.00 when corrected | Error and both GPA states matched | Pass |
| 11 | Add Calculus, then add calculus again | Reject duplicate, retain one class | Error, one class, GPA unchanged | Pass |
| 12 | On 5.00 scale add two classes, remove one, reset | 3.00 / 5.00 after removal, empty GPA and 4.00 scale after reset | Both states matched | Pass |
