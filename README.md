# Slippin’ Slidin’ Grades

| Project detail | Value |
| --- | --- |
| Course section | 462/562 |
| Team | Kathy’s Bouquet |
| Contributors | Lily Ho, Lillian Thurman, Gardinya Khaleel, Katherine Kim |
| Date | December 3, 2026 |

## Purpose

Slippin’ Slidin’ Grades is a browser-based calculator for students who want to see how changing an exam, homework, quiz, or lab score could affect their final course grade. Our team chose this project because typing a new number for every hypothetical score makes it tedious to find a score that reaches a target grade. Students can enter the category weights from their syllabus, add categories as needed, and move sliders to explore scores from 0% to 100%. The working core recalculates the weighted result whenever a value is committed and shows the projected percentage and color-coded letter grade at the top.

## Program design

```text
app.py
└── main
    ├── reset_categories  (initial session and reset)
    ├── render_sidebar
    │   ├── add_category  (form submission)
    │   └── reset_categories  (button click)
    ├── render_category_controls
    │   └── sync_score  (numeric entry and slider callbacks)
    └── render_summary
        ├── calculate_weighted_grade  (grade_model.py)
        └── get_letter_grade          (grade_model.py)
```

On the first run, the app copies its default categories into Streamlit session state. Each category dictionary stores an ID, name, weight, and score. Stable IDs let the app associate each widget with the same category across reruns. The sidebar form uses an add callback to reject blank or duplicate names and out-of-range weights before appending a category. The reset callback clears category widget values and recreates the default categories and form entries.

During each rerun, the app reserves a summary container near the heading and then renders the category controls. It collects the current values before filling the summary, so the result at the top reflects the latest committed inputs. The calculation module sums each score multiplied by its weight divided by 100. It also returns the total weight. The summary displays weighted points and a warning when the total differs from 100%. If every weight is positive and the total is 100%, the summary rounds the percentage to two decimal places and converts it to a letter using the project's grading scale.

Changes from the initial plan include displaying provisional points while weights are being adjusted and using A+ for 97–100% to match the color-scale description. Each slider has visual marks every ten points, with a linked numeric field for adjusting scores to two decimal places.

## User manual

Open the deployed URL in a browser. Enter the weights from your syllabus beside the matching score sliders. Use **Add a category** in the sidebar for extra categories and **Reset to defaults** to restore the initial setup. Type your current category grade in its **score (%)** box and press Enter. The slider moves to that score. Drag the slider for a larger change or use the score box for a precise adjustment. The score box and projected grade update when the slider change is committed. For example, typing `87.50` for Final Exam with the default weights projects **88.03% (B+)**.

The app uses a fixed example grading scale. Its cutoffs are 97/93/90 for A+/A/A−, 87/83/80 for B+/B/B−, 77/73/70 for C+/C/C−, 67/63/60 for D+/D/D−, and below 60 for F. Courses with different cutoffs, curves, drop rules, or extra credit may give a different result. Edits last for the current browser session. Use Reset to remove added categories and start over. No input files or secrets are required.

### Publish the shareable URL

1. Extract the project ZIP. Create a repository in [GitHub](https://github.com/new) under an account where you have repository admin access. A public source repository is the simplest setup for this project. The submission guide and tests can stay outside the public repository if you only want to publish the app.
2. Upload `app.py`, `grade_model.py`, and `requirements.txt` to the root of the repository. Also upload `.streamlit/config.toml` for the theme. If the GitHub upload picker hides that folder, use **Add file → Create new file**, enter `.streamlit/config.toml` as the filename, and paste in the theme file contents. Commit the files to `main`.
3. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) and connect GitHub. Choose **Create app**, then **Yup, I have an app**. Select your repository and branch `main` and set the main file path to `app.py`. In **Advanced settings**, choose Python **3.12**. Select **Deploy**. [Official deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
4. Copy the generated `.streamlit.app` URL. Open it in a private browser window to verify that it loads for a viewer, then share that URL with your instructor or teammates.

### Run or test locally (optional)

The entry file is `app.py`. From the extracted directory with Python 3.12 available, run:

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m streamlit run app.py
py -3.12 -m unittest discover -v
```

Stop the local server with Ctrl+C before issuing the test command in the same terminal.
