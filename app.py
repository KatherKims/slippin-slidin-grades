from math import isclose

import streamlit as st

from grade_model import calculate_weighted_grade, get_letter_grade, validate_weight


DEFAULT_CATEGORIES = (
    (0, "Final Exam", 35.0, 80),
    (1, "Midterm", 30.0, 84),
    (2, "Homework", 20.0, 89),
    (3, "Quizzes", 15.0, 96),
)
TICKS = "".join(f"<span>{score}</span>" for score in range(0, 101, 10))
NOTEBOOK_CSS = """
<style>
[data-testid="stAppViewContainer"] {
    background: repeating-linear-gradient(#fffefd 0 27px, #e9eff9 27px 28px);
    color-scheme: light;
}
[data-testid="stSidebar"] {background-color: #edf2fa;}
[data-testid="stAppViewContainer"] :is(
    [data-testid="stHeading"] :is(h2, h3),
    [data-testid="stWidgetLabel"] p,
    [data-testid="stCaptionContainer"] p,
    [data-testid="stMetricLabel"] p,
    [data-testid="stMetricValue"]
) {
    color: #172e50;
}
[data-testid="stAppViewContainer"] :is([data-testid="stNumberInput"], [data-testid="stTextInput"])
    [data-baseweb="base-input"] {
    background-color: #edf2fa;
}
[data-testid="stAppViewContainer"] :is([data-testid="stNumberInput"], [data-testid="stTextInput"])
    :is(input, button) {
    color: #172e50;
    -webkit-text-fill-color: #172e50;
}
[data-testid="stAppViewContainer"] [data-testid="stNumberInput"] button {
    background-color: #edf2fa;
}
[data-testid="stAppViewContainer"] :is([data-testid="stFormSubmitButton"], [data-testid="stButton"]) button {
    background-color: #fffefd;
    border-color: #8a9ebd;
    color: #172e50;
}
[data-testid="stHeader"] {background-color: #fffefd;}
[data-testid="stHeading"] h1 {color: #193f78;}
[data-testid="stMainBlockContainer"] {max-width: 55rem;}
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #fffefd;
    border-radius: .65rem;
}
.grade-ticks {
    display: flex;
    justify-content: space-between;
    margin: -1rem .1rem .25rem;
    color: #415579;
    font-size: .75rem;
    font-variant-numeric: tabular-nums;
}
.grade-ticks span {display: grid; justify-items: center; min-width: 1.4rem;}
.grade-ticks span::before {
    content: "";
    display: block;
    height: .35rem;
    border-left: 1px solid #8a9ebd;
}
</style>
"""


def reset_categories():
    state = st.session_state
    for category in state.get("categories", []):
        for field in ("score", "score_input", "weight"):
            state.pop(f"{field}_{category['id']}", None)
    state.categories = [
        {"id": category_id, "name": name, "weight": weight, "score": score}
        for category_id, name, weight, score in DEFAULT_CATEGORIES
    ]
    state.next_id = len(DEFAULT_CATEGORIES)
    state.new_name = ""
    state.new_weight = 10.0
    state.new_score = 80.0
    state.pop("category_error", None)


def add_category():
    state = st.session_state
    name = state.new_name.strip()
    if not name:
        state.category_error = "Enter a category name."
        return
    if any(category["name"].casefold() == name.casefold() for category in state.categories):
        state.category_error = "That category name is already in use."
        return
    try:
        validate_weight(state.new_weight)
    except ValueError as error:
        state.category_error = str(error)
        return

    state.categories.append({
        "id": state.next_id, "name": name,
        "weight": state.new_weight, "score": state.new_score,
    })
    state.next_id += 1
    state.new_name = ""
    state.pop("category_error", None)


def render_sidebar():
    with st.sidebar:
        st.header("Add a category")
        with st.form("new_category"):
            st.text_input("Name", key="new_name", max_chars=40)
            st.number_input("Weight (%)", min_value=0.0, max_value=100.0,
                            step=0.1, key="new_weight")
            st.number_input("Starting score (%)", min_value=0.0, max_value=100.0,
                            step=0.01, format="%.2f", key="new_score")
            st.form_submit_button("Add category", on_click=add_category)
        if "category_error" in st.session_state:
            st.error(st.session_state.category_error)
        st.button("Reset to defaults", key="reset", on_click=reset_categories)


def sync_score(source_key, destination_key):
    state = st.session_state
    score = state[source_key]
    if score is None:
        state[source_key] = state[destination_key]
    else:
        state[source_key] = state[destination_key] = round(score, 2)


def render_category_controls(categories):
    for category in categories:
        category_id = category["id"]
        slider_key = f"score_{category_id}"
        input_key = f"score_input_{category_id}"
        st.session_state.setdefault(slider_key, float(category["score"]))
        st.session_state.setdefault(input_key, float(category["score"]))
        with st.container(border=True):
            st.subheader(category["name"])
            score_column, input_column, weight_column = st.columns([4, 2, 2])
            with score_column:
                category["score"] = st.slider(
                    f"{category['name']} score slider (%)", 0.0, 100.0,
                    step=0.01, key=slider_key, format="%.2f%%",
                    on_change=sync_score, args=(slider_key, input_key),
                )
                st.html(f'<div class="grade-ticks" aria-hidden="true">{TICKS}</div>')
            with input_column:
                st.number_input(
                    f"{category['name']} score (%)", min_value=0.0, max_value=100.0,
                    step=0.01, key=input_key, format="%.2f",
                    on_change=sync_score, args=(input_key, slider_key),
                )
            with weight_column:
                category["weight"] = st.number_input(
                    f"{category['name']} weight (%)", min_value=0.0, max_value=100.0,
                    value=category["weight"], step=0.1, key=f"weight_{category_id}",
                )
                if category["weight"] == 0:
                    st.error("Enter a weight above 0%.")


def render_summary(categories):
    total_weight, score = calculate_weighted_grade(categories)
    st.caption(f"Total category weight: {total_weight:g}% / 100%")
    valid_total = isclose(total_weight, 100, rel_tol=0, abs_tol=1e-8)
    if not valid_total:
        st.warning(f"Category weights total {total_weight:g}%. Adjust them to 100% for a final grade.")
    if valid_total and all(category["weight"] > 0 for category in categories):
        displayed_score = round(score, 2)
        letter, color = get_letter_grade(displayed_score)
        st.metric(f"Projected final grade ({letter})", f"{displayed_score:.2f}%")
        st.html(
            f'<span style="display:inline-block;background:{color};color:white;'
            f'border-radius:.4rem;padding:.2rem .65rem;font-weight:700;">{letter}</span>'
        )
    else:
        st.metric("Provisional weighted points", f"{score:.2f}%")


def main():
    st.set_page_config(page_title="Slippin’ Slidin’ Grades", layout="centered")
    if "categories" not in st.session_state:
        reset_categories()
    st.html(NOTEBOOK_CSS)
    st.title("Slippin’ Slidin’ Grades")
    summary = st.container(border=True)
    st.header("Grade categories")
    render_sidebar()
    render_category_controls(st.session_state.categories)
    with summary:
        render_summary(st.session_state.categories)


if __name__ == "__main__":
    main()
