# Creating Streamlit application

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="EduPro Learner Analytics",
    page_icon="📊",
    layout="wide"
)

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT_DIR / "data" / "EduPro_Merged_Data_Public.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

edu = load_data()
edu["Age"] = pd.to_numeric(edu["Age"], errors="coerce")

edu["AgeGroup"] = pd.cut(
    edu["Age"],
    bins=[0, 17, 25, 35, 45, float("inf")],
    labels=["Below 18", "18-25", "26-35", "36-45", "45+"]
)
# Initialize filter reset
if "reset_filters" not in st.session_state:
    st.session_state.reset_filters = False

# Reset all filters when requested
if st.session_state.reset_filters:

    for key in [
        "age_filter",
        "gender_filter",
        "category_filter",
        "level_filter"
    ]:
        if key in st.session_state:
            del st.session_state[key]

    st.session_state.reset_filters = False



# Sidebar filters
st.sidebar.title("Dashboard Filters")

# Age Group Filter
age_options = sorted(
    edu["AgeGroup"].dropna().unique().tolist()
)

selected_age = st.sidebar.multiselect(
    "Select Age Group",
    options=age_options,
    default=age_options,
    key="age_filter"
)

# Gender Filter
gender_options = sorted(
    edu["Gender"].dropna().unique().tolist()
)

selected_gender = st.sidebar.multiselect(
    "Select Gender",
    options=gender_options,
    default=gender_options,
    key="gender_filter"
)

# Course Category Filter
category_options = sorted(
    edu["CourseCategory"].dropna().unique().tolist()
)

selected_category = st.sidebar.multiselect(
    "Select Course Category",
    options=category_options,
    default=category_options,
    key="category_filter"
)

# Course Level Filter
level_options = sorted(
    edu["CourseLevel"].dropna().unique().tolist()
)

selected_level = st.sidebar.multiselect(
    "Select Course Level",
    options=level_options,
    default=level_options,
    key="level_filter"
)

# Reset button
if st.sidebar.button(
    "Reset All Filters",
    use_container_width=True
):
    st.session_state.reset_filters = True
    st.rerun()

# Apply filters
filtered_edu = edu[
    (edu["AgeGroup"].isin(selected_age)) &
    (edu["Gender"].isin(selected_gender)) &
    (edu["CourseCategory"].isin(selected_category)) &
    (edu["CourseLevel"].isin(selected_level))
]


# Dashboard heading
st.title("📊 EduPro | Learner Analytics")

st.markdown(
    """
    **Learner Demographics & Course Enrollment Behavior Analysis**

    An interactive analytics dashboard exploring learner participation,
    course preferences, and enrollment behavior.
    """
)

st.divider()

# Calculate KPIs using filtered data
total_enrollments = filtered_edu["TransactionID"].nunique()

total_learners = filtered_edu["UserID"].nunique()

avg_enrollments = (
    total_enrollments / total_learners
    if total_learners > 0 else 0
)

free_percentage = (
    (filtered_edu["CourseType"] == "Free").sum()
    / total_enrollments * 100
    if total_enrollments > 0 else 0
)

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Enrollments", f"{total_enrollments:,}")
col2.metric("Unique Learners", f"{total_learners:,}")
col3.metric("Avg. Enrollments / Learner", f"{avg_enrollments:.2f}")
col4.metric("Free Enrollment Share", f"{free_percentage:.2f}%")


st.caption(
    f"Currently analyzing {len(filtered_edu):,} enrollment records "
    f"from {filtered_edu['UserID'].nunique():,} unique learners."
)

st.divider()

## Gender participation
st.subheader("Gender Participation")

gender_data = (
    filtered_edu.groupby("UserID")["Gender"]
    .first()
    .value_counts()
    .reset_index()
)
gender_data.columns = ["Gender", "Learner_Count"]

gender_data["Percentage"] = (
    gender_data["Learner_Count"]
    / gender_data["Learner_Count"].sum()
) * 100

col1, col2 = st.columns(2)

with col1:
    fig_gender = px.pie(
        gender_data,
        names="Gender",
        values="Learner_Count",
        hole=0.45,
        title="Learner Participation by Gender"
    )
    st.plotly_chart(fig_gender, use_container_width=True)

with col2:
    st.dataframe(
        gender_data.round(2),
        use_container_width=True,
        hide_index=True
    )

## Free vs Paid
st.subheader("Free vs Paid Course Enrollments")

course_type_data = (
    filtered_edu.groupby("CourseType")["TransactionID"]
    .nunique()
    .reset_index()
)
course_type_data.columns = ["CourseType", "Enrollments"]

fig_course_type = px.bar(
    course_type_data,
    x="CourseType",
    y="Enrollments",
    color="CourseType",
    text="Enrollments",
    title="Free vs Paid Enrollment Comparison"
)

st.plotly_chart(fig_course_type, use_container_width=True)

## Age-group enrollment distribution

st.divider()

st.subheader("Learner Demographics Analysis")

# Age group enrollment
age_data = (
    filtered_edu.groupby("AgeGroup", observed=False)["TransactionID"]
    .nunique()
    .reset_index()
)

age_data.columns = ["AgeGroup", "Enrollments"]

fig_age = px.bar(
    age_data,
    x="AgeGroup",
    y="Enrollments",
    text="Enrollments",
    color="AgeGroup",
    title="Enrollment Distribution by Age Group"
)

st.plotly_chart(fig_age, use_container_width=True)

## Course category popularity

st.subheader("Course Category Analysis")

category_data = (
    filtered_edu.groupby("CourseCategory")["TransactionID"]
    .nunique()
    .reset_index()
)

category_data.columns = ["CourseCategory", "Enrollments"]

category_data = category_data.sort_values(
    by="Enrollments",
    ascending=False
)

fig_category = px.bar(
    category_data,
    x="Enrollments",
    y="CourseCategory",
    orientation="h",
    text="Enrollments",
    title="Course Category Popularity",
    color="Enrollments",
    color_continuous_scale="Blues"
)

fig_category.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig_category, use_container_width=True)

## Course-level preference distribution

st.subheader("Course Level Analysis")

level_data = (
    filtered_edu.groupby("CourseLevel")["TransactionID"]
    .nunique()
    .reset_index()
)

level_data.columns = ["CourseLevel", "Enrollments"]

fig_level = px.pie(
    level_data,
    names="CourseLevel",
    values="Enrollments",
    hole=0.45,
    title="Enrollment Distribution by Course Level"
)

st.plotly_chart(fig_level, use_container_width=True)

## Monthly enrollment trend

st.divider()

st.header("Enrollment Trends & Learner Engagement")

st.subheader("Monthly Enrollment Trend")

# Convert transaction date
filtered_edu["TransactionDate"] = pd.to_datetime(
    filtered_edu["TransactionDate"],
    errors="coerce"
)

# Extract month and year
filtered_edu["Month"] = (
    filtered_edu["TransactionDate"].dt.month
)

filtered_edu["Year"] = (
    filtered_edu["TransactionDate"].dt.year
)

# Monthly enrollment calculation
monthly_data = (
    filtered_edu.groupby(["Year", "Month"])["TransactionID"]
    .nunique()
    .reset_index()
)

monthly_data.columns = [
    "Year", "Month", "Enrollments"
]

monthly_data["MonthName"] = pd.to_datetime(
    monthly_data["Month"],
    format="%m"
).dt.strftime("%b")

monthly_data = monthly_data.sort_values(
    ["Year", "Month"]
)

# Create line chart
fig_monthly = px.line(
    monthly_data,
    x="MonthName",
    y="Enrollments",
    color="Year",
    markers=True,
    title="Monthly Enrollment Trend"
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)

## Learner enrollment concentration

st.subheader("Learner Enrollment Concentration")

# Count enrollments per learner
learner_activity = (
    filtered_edu.groupby("UserID")["TransactionID"]
    .nunique()
    .reset_index()
)

learner_activity.columns = [
    "UserID", "Total_Enrollments"
]

# Create enrollment segments
def enrollment_segment(count):

    if count == 1:
        return "1 Course"

    elif count <= 3:
        return "2-3 Courses"

    elif count <= 5:
        return "4-5 Courses"

    else:
        return "6+ Courses"

learner_activity["Enrollment_Segment"] = (
    learner_activity["Total_Enrollments"]
    .apply(enrollment_segment)
)

# Count learners in each segment
segment_order = [
    "1 Course",
    "2-3 Courses",
    "4-5 Courses",
    "6+ Courses"
]

learner_segments = (
    learner_activity["Enrollment_Segment"]
    .value_counts()
    .reindex(segment_order, fill_value=0)
    .reset_index()
)

learner_segments.columns = [
    "Enrollment_Segment",
    "Learner_Count"
]

# Create chart
fig_segments = px.bar(
    learner_segments,
    x="Enrollment_Segment",
    y="Learner_Count",
    text="Learner_Count",
    title="Learner Enrollment Concentration",
    color="Learner_Count"
)

st.plotly_chart(
    fig_segments,
    use_container_width=True
)

st.dataframe(
    learner_segments,
    use_container_width=True,
    hide_index=True
)


st.divider()

st.header("Business Insights")

if not filtered_edu.empty:

    # Top course category
    top_category = (
        filtered_edu["CourseCategory"]
        .value_counts()
        .idxmax()
    )

    top_category_count = (
        filtered_edu["CourseCategory"]
        .value_counts()
        .max()
    )

    # Top course level
    top_level = (
        filtered_edu["CourseLevel"]
        .value_counts()
        .idxmax()
    )

    # Free course percentage
    free_share = (
        filtered_edu["CourseType"]
        .eq("Free")
        .mean() * 100
    )

    # Most represented age group
    top_age_group = (
        filtered_edu["AgeGroup"]
        .value_counts()
        .idxmax()
    )

    st.markdown(
        f"""
        **1. Popular Course Category**

        {top_category} has the highest enrollment volume
        with {top_category_count:,} recorded enrollments.

        **2. Course Level Preference**

        {top_level} is the most frequently enrolled course level
        in the selected data.

        **3. Free Course Participation**

        Free courses account for {free_share:.2f}% of
        the selected enrollment transactions.

        **4. Learner Age Group**

        {top_age_group} represents the largest age-group
        enrollment segment in the selected data.
        """
    )

else:
    st.warning(
        "No records match the selected filters. "
        "Please change your filter selections."
    )

st.divider()

with st.expander("Dataset Information"):

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", f"{len(edu):,}")

    col2.metric(
        "Unique Learners",
        f"{edu['UserID'].nunique():,}"
    )

    col3.metric(
        "Course Categories",
        f"{edu['CourseCategory'].nunique():,}"
    )

    st.write("Dataset Columns:")
    st.write(list(edu.columns))

## Download filtered data

st.divider()

st.subheader("Download Filtered Dataset")

csv_data = filtered_edu.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Data",
    data=csv_data,
    file_name="EduPro_Filtered_Data.csv",
    mime="text/csv"
)

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">

    **EduPro | Learner Analytics Dashboard**

    Exploratory Data Analysis | Python | Pandas | Streamlit | Plotly

    Developed as a Data Analytics Portfolio Project

    </div>
    """,
    unsafe_allow_html=True
)
