# Test results

All 12 automated cases passed on December 4, 2026, with Python 3.12.14 and Streamlit 1.52.2. The widget tests used Streamlit AppTest. They exercised app reruns and session state. The deployed URL and visual layout still need a browser check after publishing.

| # | Category | Setup / input | Expected | Actual | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | Function | 20% weight at 100 and 80% weight at 80 | 100% total weight, 84 weighted points | 100% total weight, 84 weighted points | Pass |
| 2 | Function | Letter grade for 90.0 | A− | A− | Pass |
| 3 | Function | Letter grade for 59.9 | F | F | Pass |
| 4 | Ordinary use | Move Final Exam from 80 to 90 at 35% weight | Increase by 3.50 points on rerun | 85.40% → 88.90% | Pass |
| 5 | Ordinary use | Set Midterm weight to 20%, then add Labs at 10% weight and score 92 | Labs slider appears at 92 and total grade becomes 86.20% | Labs slider value 92, grade 86.20% | Pass |
| 6 | Boundary | Set all scores to 100 | 100.00%, A+ | 100.00%, A+ | Pass |
| 7 | Boundary | Set all scores to 0 | 0.00%, F | 0.00%, F | Pass |
| 8 | Unusual input | Lower Final Exam weight to 15% for a total of 80% | 80% warning and 69.40 provisional points | 80% warning and 69.40 provisional points | Pass |
| 9 | Invalid input | Submit Labs with 0% weight | Show the positive-weight error and keep four sliders | Error shown, four sliders retained | Pass |
| 10 | Function validation | Validate weights of 0, −5, 101, and NaN | Raise ValueError for each | ValueError raised for all four | Pass |
| 11 | Complete workflow | Start app, change Midterm weight to 20%, add Labs, raise Labs score to 100, then reset | 87.00% before reset, then original four categories and 85.40% | 87.00% before reset. Four categories, Final Exam 80, Midterm weight 30%, and 85.40% after reset. | Pass |
| 12 | Precise score entry | Enter 87.50 for Final Exam, then move its slider to 87.60 | Slider moves to 87.50 and grade shows 88.03%. Slider change updates the score box and grade to 87.60 and 88.06%. | Slider, box, and grade matched the expected values in both directions. | Pass |

Run the suite from the project folder with `py -3.12 -m unittest discover -v` after installing the requirements.
