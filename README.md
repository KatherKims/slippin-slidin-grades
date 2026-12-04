# Slippin’ Slidin’ GPA

Enter each class name, its GPA-bearing credit hours, and its percentage grade from 0 to 100. The sidebar shows the converted grade points on a 4.0 scale before you add the class. Press Enter or leave the grade field to update the preview. After adding a class, type a precise percentage or use the linked slider to explore changes. The slider has whole-percent tick marks, with labels spaced for readability.

## Example

Calculus at **95%** for **3 credits** converts to **4.00** grade points. Chemistry at **85%** for **4 credits** converts to **3.00**. The projected GPA is **3.43 / 4.00** over **7 credits**. Changing Chemistry to **91%** converts it to **4.00** and raises the GPA to **4.00 / 4.00** under the default cutoffs.

## Conversion and limitations

The app uses the [Texas A&M undergraduate grade-point scale](https://student-rules.tamu.edu/rule10/): A = 4, B = 3, C = 2, D = 1, and F = 0. The example percentage cutoffs are 90/80/70/60. Open **Course syllabus cutoffs** before adding a class to enter the instructor’s thresholds. The app projects GPA for A–F courses only. Enter the GPA-bearing hours for those courses and consult Texas A&M’s rules for other grades, repeats, transfer credit, and exclusions. Edits last for the current session.

## Run and test

Use Python 3.12 and install the pinned Streamlit 1.52.2 dependency. The entry file is `project.py`. No data files or secrets are required.

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m streamlit run project.py
py -3.12 -m unittest discover -v
```

For Streamlit Community Cloud, deploy the repository on branch `main` with main file `project.py` and Python 3.12. The existing deployment can keep its current URL and main file, `app.py`, which launches `project.py`.
