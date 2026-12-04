# Slippin’ Slidin’ GPA

A browser-based, credit-weighted GPA calculator from Kathy’s Bouquet. Set the maximum grade-point value your school uses, such as 4.00 or 5.00. Add each class with its name, GPA-bearing credit hours, and grade points from your school’s grading scale. Enter a precise value to two decimal places or move the linked slider to explore a different outcome. Each slider marks every whole GPA point on the selected scale.

## Example

On a 4.00 scale, enter Calculus with 3 credits and 4.00 points, then Chemistry with 4 credits and 3.00 points. The app shows **3.43 / 4.00** over **7 credit hours**. Changing Chemistry to **3.50** in the number box moves its slider and gives **3.71 / 4.00**.

The calculation is `sum(grade points × credit hours) / sum(credit hours)`. Use only GPA-bearing classes and one scale for all entries. The app uses grade points supplied by the user. It applies no letter-grade conversion, pass/fail rules, repeat policies, or cross-scale conversion. Lowering the scale caps entries above the new maximum. Reset clears the classes and restores 4.00. Edits last for the current session.

## Run and test

Use Python 3.12 and install Streamlit 1.52.2 from the pinned requirements. The entry file is `app.py`. No data files or secrets are required.

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m streamlit run app.py
py -3.12 -m unittest discover -v
```

For a new Streamlit Community Cloud deployment, select the GitHub repository, branch `main`, main file `app.py`, and Python 3.12. Keep `.streamlit/config.toml` in the repository for the readable notebook theme. Existing deployments use the same entry file and can keep their current shareable URL.
