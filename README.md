# Slippin’ Slidin’ GPA

Enter each class name, its GPA-bearing credit hours, and its percentage grade from 0 to 100. The sidebar shows the converted grade points on a 4.0 scale before you add the class. Press Enter or leave the grade field to update the preview. After adding a class, type a precise percentage or use the linked slider to explore changes. The slider has whole-percent tick marks, with labels spaced for readability.

## Example

Calculus at **95%** for **3 credits** converts to **4.00** grade points. Chemistry at **85%** for **4 credits** converts to **3.00**. The projected GPA is **3.43 / 4.00** over **7 credits**. Changing Chemistry to **91%** converts it to **3.70** and raises the GPA to **3.83 / 4.00**.

## Conversion and limitations

The **4.0 conversion scale** panel lists the example plus/minus cutoffs. For instance, 93–100 maps to 4.00, 90 to below 93 maps to 3.70, and 83 to below 87 maps to 3.00. A percentage below 60 maps to 0.00. Course grades are converted individually before weighting by credit hours. Check your school's grade-point and repeat policies before comparing this projection with an official GPA. Edits last for the current session.

## Run and test

Use Python 3.12 and install the pinned Streamlit 1.52.2 dependency. The entry file is `app.py`. No data files or secrets are required.

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m streamlit run app.py
py -3.12 -m unittest discover -v
```

For Streamlit Community Cloud, deploy the repository on branch `main` with main file `app.py` and Python 3.12. The existing deployment can keep its current URL.
