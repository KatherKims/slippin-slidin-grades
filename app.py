import streamlit as st

from grade_model import calculate_gpa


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
    state.scale = 4.0
    state.new_name = ""
    state.new_credits = 3.0
    state.new_points = 0.0
    state.pop("form_error", None)


def clear_course_widgets(course_id):
    for field in ("slider", "points", "credits"):
        st.session_state.pop(f"{field}_{course_id}", None)


def change_scale():
    state = st.session_state
    scale = round(state.scale, 2)
    state.scale = scale
    for course in state.courses:
        course["points"] = min(course["points"], scale)
        state.pop(f"slider_{course['id']}", None)
        state.pop(f"points_{course['id']}", None)
    state.new_points = min(state.new_points, scale)
    state.pop("form_error", None)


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
    state.courses.append({
        "id": state.next_id,
        "name": name,
        "credits": credits,
        "points": round(state.new_points, 2),
    })
    state.next_id += 1
    state.new_name = ""
    state.pop("form_error", None)


def remove_course(course_id):
    state = st.session_state
    state.courses = [course for course in state.courses if course["id"] != course_id]
    clear_course_widgets(course_id)


def sync_points(source_key, destination_key):
    state = st.session_state
    points = state[source_key]
    if points is None:
        state[source_key] = state[destination_key]
    else:
        state[source_key] = state[destination_key] = round(points, 2)


def render_setup(scale):
    with st.sidebar:
        st.header("GPA setup")
        st.number_input(
            "What GPA scale is your school on?", min_value=0.01, max_value=100.0,
            step=0.01, format="%.2f", key="scale", on_change=change_scale,
            help="Enter the maximum grade point value, such as 4.00 or 5.00. "
                 "Changing scales keeps the entered values and caps values above the new maximum."
        )
        with st.form("add_class"):
            st.subheader("Add a class")
            st.text_input("Class name", max_chars=60, key="new_name")
            st.number_input("Credit hours", min_value=0.0, max_value=100.0,
                            step=0.01, format="%.2f", key="new_credits")
            st.number_input("Grade points", min_value=0.0, max_value=scale,
                            step=0.01, format="%.2f", key="new_points")
            st.form_submit_button("Add class", on_click=add_course)
        if "form_error" in st.session_state:
            st.error(st.session_state.form_error)
        st.button("Reset calculator", key="reset", on_click=reset_courses)


def render_course(course, scale, ticks):
    state = st.session_state
    course_id = course["id"]
    slider_key = f"slider_{course_id}"
    points_key = f"points_{course_id}"
    credits_key = f"credits_{course_id}"
    state.setdefault(slider_key, course["points"])
    state.setdefault(points_key, course["points"])
    state.setdefault(credits_key, course["credits"])
    with st.container(border=True):
        st.subheader(course["name"])
        slider_column, points_column, credits_column = st.columns([4, 2, 2])
        with slider_column:
            course["points"] = st.slider(
                f"{course['name']} grade point slider", 0.0, scale,
                step=0.01, format="%.2f", key=slider_key,
                on_change=sync_points, args=(slider_key, points_key),
            )
            st.html(ticks)
        with points_column:
            st.number_input(
                f"{course['name']} grade points", min_value=0.0, max_value=scale,
                step=0.01, format="%.2f", key=points_key,
                on_change=sync_points, args=(points_key, slider_key),
            )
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
    if "courses" not in state:
        reset_courses()
    scale = state.scale
    st.html(NOTEBOOK_CSS)
    st.title("Slippin’ Slidin’ GPA")
    summary = st.container(border=True)
    render_setup(scale)
    st.header("Classes")
    if not state.courses:
        st.info("Choose your GPA scale and add your first class in the sidebar.")
    label_interval = max(1, (int(scale) + 5) // 6)
    marks = "".join(
        f'<span class="gpa-tick" style="left:{100 * point / scale:g}%">'
        f'{point if point % label_interval == 0 else ""}</span>'
        for point in range(int(scale) + 1)
    )
    ticks = f'<div class="gpa-ticks" aria-hidden="true">{marks}</div>'
    for course in state.courses:
        render_course(course, scale, ticks)
    with summary:
        credits, gpa = calculate_gpa(state.courses)
        valid = all(course["credits"] > 0 for course in state.courses)
        st.metric("Projected GPA", f"{gpa:.2f} / {scale:.2f}" if gpa is not None and valid else "—")
        st.caption(f"Total credit hours: {credits:g}")
        if not valid:
            st.warning("Each class needs positive credit hours to calculate GPA.")


if __name__ == "__main__":
    main()
