import streamlit as st

from grade_model import (
    DEFAULT_CUTOFFS,
    GRADE_POINTS,
    calculate_gpa,
    percentage_to_grade_points,
    valid_cutoffs,
)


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
.gpa-ticks {
    position: relative;
    height: 1.35rem;
    margin: -.8rem .45rem .2rem;
    color: #415579;
    font-size: .75rem;
}
.gpa-tick {
    position: absolute;
    top: 0;
    transform: translateX(-50%);
    text-align: center;
}
.gpa-tick::before {
    content: "";
    display: block;
    width: 1px;
    height: .3rem;
    margin: 0 auto .12rem;
    background: #526b91;
}
</style>
"""


def reset_courses():
    state = st.session_state
    for course in state.get("courses", []):
        clear_course_widgets(course["id"])
    state.courses = []
    state.next_id = 0
    state.new_name = ""
    state.new_credits = 3.0
    state.new_percentage = 0.0
    for letter, cutoff in zip(GRADE_POINTS, DEFAULT_CUTOFFS):
        state[f"cutoff_{letter}"] = float(cutoff)
    state.pop("form_error", None)


def clear_course_widgets(course_id):
    for field in ("slider", "percentage", "credits"):
        st.session_state.pop(f"{field}_{course_id}", None)


def draft_cutoffs():
    return tuple(round(st.session_state[f"cutoff_{letter}"], 2) for letter in ("A", "B", "C", "D"))


def add_course():
    state = st.session_state
    name = state.new_name.strip()
    if not name:
        state.form_error = "Enter a class name."
        return
    if any(course["name"].casefold() == name.casefold() for course in state.courses):
        state.form_error = "Use a distinct name for each class."
        return
    credits = round(state.new_credits, 2)
    if credits <= 0:
        state.form_error = "Enter credit hours greater than zero."
        return
    cutoffs = draft_cutoffs()
    if not valid_cutoffs(cutoffs):
        state.form_error = "Enter strictly decreasing cutoffs from A through D."
        return
    state.courses.append({
        "id": state.next_id,
        "name": name,
        "credits": credits,
        "percentage": round(state.new_percentage, 2),
        "cutoffs": cutoffs,
    })
    state.next_id += 1
    state.new_name = ""
    for letter, cutoff in zip(GRADE_POINTS, DEFAULT_CUTOFFS):
        state[f"cutoff_{letter}"] = float(cutoff)
    state.pop("form_error", None)


def remove_course(course_id):
    state = st.session_state
    state.courses = [course for course in state.courses if course["id"] != course_id]
    clear_course_widgets(course_id)


def sync_percentage(source_key, destination_key):
    state = st.session_state
    percentage = state[source_key]
    if percentage is None:
        state[source_key] = state[destination_key]
    else:
        state[source_key] = state[destination_key] = round(percentage, 2)


def render_setup():
    with st.sidebar:
        st.header("Add a class")
        st.text_input("Class name", max_chars=60, key="new_name")
        st.number_input("Credit hours", min_value=0.0, max_value=100.0,
                        step=0.01, format="%.2f", key="new_credits")
        input_column, preview_column = st.columns([1.25, 1])
        with input_column:
            percentage = st.number_input(
                "Grade (%)", min_value=0.0, max_value=100.0,
                step=0.01, format="%.2f", key="new_percentage",
            )
        with st.expander("Course syllabus cutoffs"):
            st.caption("Defaults are an example. Use your syllabus if the cutoffs differ.")
            for letter, default in zip(GRADE_POINTS, DEFAULT_CUTOFFS):
                key = f"cutoff_{letter}"
                st.session_state.setdefault(key, float(default))
                st.number_input(f"Minimum % for {letter}", min_value=0.01, max_value=100.0,
                                step=0.01, format="%.2f", key=key)
        cutoffs = draft_cutoffs()
        with preview_column:
            preview = f"{percentage_to_grade_points(percentage, cutoffs):.2f}" if valid_cutoffs(cutoffs) else "—"
            st.metric("Grade points (4.0)", preview)
        st.button("Add class", on_click=add_course)
        if "form_error" in st.session_state:
            st.error(st.session_state.form_error)
        with st.expander("Texas A&M undergraduate scale"):
            st.write("A = 4.00, B = 3.00, C = 2.00, D = 1.00, F = 0.00.")
            st.markdown("[Texas A&M Student Rule 10](https://student-rules.tamu.edu/rule10/)")
        st.button("Reset calculator", key="reset", on_click=reset_courses)


def render_course(course, ticks):
    state = st.session_state
    course_id = course["id"]
    slider_key = f"slider_{course_id}"
    percentage_key = f"percentage_{course_id}"
    credits_key = f"credits_{course_id}"
    state.setdefault(slider_key, course["percentage"])
    state.setdefault(percentage_key, course["percentage"])
    state.setdefault(credits_key, course["credits"])
    with st.container(border=True):
        st.subheader(course["name"])
        slider_column, percent_column, points_column, credits_column = st.columns([4, 2, 2, 2])
        with slider_column:
            course["percentage"] = st.slider(
                f"{course['name']} grade slider (%)", 0.0, 100.0,
                step=0.01, format="%.2f%%", key=slider_key,
                on_change=sync_percentage, args=(slider_key, percentage_key),
            )
            st.html(ticks)
        with percent_column:
            st.number_input(
                f"{course['name']} grade (%)", min_value=0.0, max_value=100.0,
                step=0.01, format="%.2f", key=percentage_key,
                on_change=sync_percentage, args=(percentage_key, slider_key),
            )
        with points_column:
            points = percentage_to_grade_points(course["percentage"], course.get("cutoffs", DEFAULT_CUTOFFS))
            st.metric("Grade points (4.0)", f"{points:.2f}")
        with credits_column:
            course["credits"] = round(st.number_input(
                f"{course['name']} credit hours", min_value=0.0, max_value=100.0,
                step=0.01, format="%.2f", key=credits_key,
            ), 2)
            if course["credits"] == 0:
                st.error("Enter credit hours above zero.")
        st.button("Remove class", key=f"remove_{course_id}", on_click=remove_course,
                  args=(course_id,))


def main():
    st.set_page_config(page_title="Slippin’ Slidin’ GPA", layout="centered")
    state = st.session_state
    if "new_percentage" not in state:
        reset_courses()
    st.html(NOTEBOOK_CSS)
    st.title("Slippin’ Slidin’ GPA")
    st.caption("Texas A&M undergraduate projection for A–F courses. Enter only GPA-bearing credit hours.")
    summary = st.container(border=True)
    render_setup()
    st.header("Classes")
    if not state.courses:
        st.info("Add your first class in the sidebar using its percentage grade.")
    marks = "".join(
        f'<span class="gpa-tick" style="left:{point}%">'
        f'{point if point % 20 == 0 else ""}</span>'
        for point in range(101)
    )
    ticks = f'<div class="gpa-ticks" aria-hidden="true">{marks}</div>'
    for course in state.courses:
        render_course(course, ticks)
    with summary:
        credits, gpa = calculate_gpa(state.courses)
        valid = all(course["credits"] > 0 for course in state.courses)
        st.metric("Projected GPA", f"{gpa:.2f} / 4.00" if gpa is not None and valid else "—")
        st.caption(f"Total credit hours: {credits:g}")
        if not valid:
            st.warning("Each class needs positive credit hours to calculate GPA.")


if __name__ == "__main__":
    main()
