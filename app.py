import streamlit as st
import pandas as pd
from database import connect_mysql, connect_mongodb

# Page configuration
st.set_page_config(
    page_title="SwimStats",
    page_icon="🏊",
    layout="wide"
)

# Application title
st.title("🏊 SwimStats")
st.write("Track swimming performance, race results, and training activity.")

# Connect to databases
connection = connect_mysql()
client, db = connect_mongodb()

# Display swimmers
st.header("Swimmers")

query = """
SELECT swimmer_id, first_name, last_name, date_of_birth, gender
FROM Swimmer
ORDER BY last_name, first_name;
"""

cursor = connection.cursor()
cursor.execute(query)

results = cursor.fetchall()
columns = [description[0] for description in cursor.description]

swimmers = pd.DataFrame(results, columns=columns)

st.dataframe(swimmers, use_container_width=True)

# Search swimmers by first name
st.header("Search for a Swimmer")

first_name = st.text_input("Enter swimmer's first name:")

if first_name:
    search_query = """
    SELECT swimmer_id, first_name, last_name, date_of_birth, gender
    FROM Swimmer
    WHERE first_name LIKE %s;
    """

    cursor = connection.cursor()
    cursor.execute(search_query, ("%" + first_name + "%",))

    search_results = cursor.fetchall()
    search_columns = [description[0] for description in cursor.description]

    search_df = pd.DataFrame(search_results, columns=search_columns)

    st.dataframe(search_df, use_container_width=True)

    cursor.close()

# Filter race results by event and date range
st.header("Filter Race Results")

cursor = connection.cursor()
cursor.execute("SELECT event_name FROM SwimEvent ORDER BY event_name")
event_results = cursor.fetchall()
cursor.close()

event_options = [row[0] for row in event_results]

selected_event = st.selectbox("Select an event:", event_options)

start_date = st.date_input("Start date:")
end_date = st.date_input("End date:")

if start_date <= end_date:
    filter_query = """
    SELECT
        s.first_name,
        s.last_name,
        e.event_name,
        sr.time_seconds,
        sr.placement,
        m.meet_name,
        m.start_date
    FROM SwimResult sr
    JOIN Swimmer s ON sr.swimmer_id = s.swimmer_id
    JOIN SwimEvent e ON sr.event_id = e.event_id
    JOIN Meet m ON sr.meet_id = m.meet_id
    WHERE e.event_name = %s
    AND m.start_date BETWEEN %s AND %s
    ORDER BY m.start_date;
    """

    cursor = connection.cursor()
    cursor.execute(filter_query, (selected_event, start_date, end_date))

    filtered_results = cursor.fetchall()
    filtered_columns = [description[0] for description in cursor.description]

    filtered_df = pd.DataFrame(filtered_results, columns=filtered_columns)

    st.dataframe(filtered_df, use_container_width=True)

    cursor.close()
else:
    st.warning("End date must be after the start date.")

# Swimmer race history
st.header("Swimmer Race History")

cursor = connection.cursor()
cursor.execute("""
    SELECT swimmer_id, first_name, last_name
    FROM Swimmer
    ORDER BY last_name, first_name
""")

swimmer_results = cursor.fetchall()
cursor.close()

swimmer_options = {}

for swimmer in swimmer_results:
    swimmer_name = swimmer[1] + " " + swimmer[2]
    swimmer_options[swimmer_name] = swimmer[0]

selected_swimmer = st.selectbox(
    "Select a swimmer:",
    list(swimmer_options.keys())
)

swimmer_id = swimmer_options[selected_swimmer]

history_query = """
SELECT
    e.event_name,
    sr.time_seconds,
    sr.placement,
    sr.round_type,
    m.meet_name,
    m.start_date
FROM Swimmer s
JOIN SwimResult sr ON s.swimmer_id = sr.swimmer_id
JOIN SwimEvent e ON sr.event_id = e.event_id
JOIN Meet m ON sr.meet_id = m.meet_id
WHERE s.swimmer_id = %s
ORDER BY m.start_date;
"""

cursor = connection.cursor()
cursor.execute(history_query, (swimmer_id,))

history_results = cursor.fetchall()
history_columns = [description[0] for description in cursor.description]

history_df = pd.DataFrame(history_results, columns=history_columns)

st.dataframe(history_df, use_container_width=True)

cursor.close()

# Personal bests
st.header("Personal Bests")

pb_query = """
SELECT
    s.first_name,
    s.last_name,
    e.event_name,
    MIN(sr.time_seconds) AS personal_best
FROM Swimmer s
JOIN SwimResult sr ON s.swimmer_id = sr.swimmer_id
JOIN SwimEvent e ON sr.event_id = e.event_id
GROUP BY s.swimmer_id, s.first_name, s.last_name,
         e.event_id, e.event_name
ORDER BY s.last_name, e.event_name;
"""

cursor = connection.cursor()
cursor.execute(pb_query)

pb_results = cursor.fetchall()
pb_columns = [description[0] for description in cursor.description]

pb_df = pd.DataFrame(pb_results, columns=pb_columns)

st.dataframe(pb_df, use_container_width=True)

cursor.close()

# Average race times
st.header("Average Race Times")

average_query = """
SELECT
    s.first_name,
    s.last_name,
    e.event_name,
    COUNT(sr.result_id) AS total_races,
    ROUND(AVG(sr.time_seconds), 2) AS average_time
FROM Swimmer s
JOIN SwimResult sr ON s.swimmer_id = sr.swimmer_id
JOIN SwimEvent e ON sr.event_id = e.event_id
GROUP BY s.swimmer_id, s.first_name, s.last_name,
         e.event_id, e.event_name
ORDER BY s.last_name, e.event_name;
"""

cursor = connection.cursor()
cursor.execute(average_query)

average_results = cursor.fetchall()
average_columns = [description[0] for description in cursor.description]

average_df = pd.DataFrame(average_results, columns=average_columns)

st.dataframe(average_df, use_container_width=True)

cursor.close()

# Performance trend chart
st.header("Performance Trend")

trend_swimmer = st.selectbox(
    "Select a swimmer for the performance chart:",
    list(swimmer_options.keys()),
    key="trend_swimmer"
)

trend_swimmer_id = swimmer_options[trend_swimmer]

trend_event_query = """
SELECT DISTINCT e.event_name
FROM SwimResult sr
JOIN SwimEvent e ON sr.event_id = e.event_id
WHERE sr.swimmer_id = %s
ORDER BY e.event_name;
"""

cursor = connection.cursor()
cursor.execute(trend_event_query, (trend_swimmer_id,))
trend_events = cursor.fetchall()
cursor.close()

trend_event_options = [row[0] for row in trend_events]

if trend_event_options:
    trend_event = st.selectbox(
        "Select an event:",
        trend_event_options,
        key="trend_event"
    )

    trend_query = """
    SELECT
        m.meet_name,
        m.start_date,
        sr.time_seconds
    FROM SwimResult sr
    JOIN Meet m ON sr.meet_id = m.meet_id
    JOIN SwimEvent e ON sr.event_id = e.event_id
    WHERE sr.swimmer_id = %s
    AND e.event_name = %s
    ORDER BY m.start_date;
    """

    cursor = connection.cursor()
    cursor.execute(trend_query, (trend_swimmer_id, trend_event))

    trend_results = cursor.fetchall()
    trend_columns = [description[0] for description in cursor.description]

    trend_df = pd.DataFrame(trend_results, columns=trend_columns)

    cursor.close()

    if not trend_df.empty:
        import plotly.express as px

        figure = px.line(
            trend_df,
            x="start_date",
            y="time_seconds",
            markers=True,
            hover_name="meet_name",
            title=trend_swimmer + " - " + trend_event,
            labels={
                "start_date": "Meet Date",
                "time_seconds": "Race Time (seconds)"
            }
        )

        figure.update_yaxes(autorange="reversed")

        st.plotly_chart(figure, use_container_width=True)
    else:
        st.write("No race results found.")
else:
    st.write("This swimmer has no race results yet.")

# Event rankings
st.header("Event Rankings")

ranking_event = st.selectbox(
    "Select an event for rankings:",
    event_options if trend_event_options else [],
    key="ranking_event"
)

ranking_query = """
SELECT
    s.first_name,
    s.last_name,
    e.event_name,
    MIN(sr.time_seconds) AS best_time
FROM Swimmer s
JOIN SwimResult sr ON s.swimmer_id = sr.swimmer_id
JOIN SwimEvent e ON sr.event_id = e.event_id
WHERE e.event_name = %s
GROUP BY s.swimmer_id, s.first_name, s.last_name, e.event_name
ORDER BY best_time;
"""

cursor = connection.cursor()
cursor.execute(ranking_query, (ranking_event,))

ranking_results = cursor.fetchall()
ranking_columns = [description[0] for description in cursor.description]

ranking_df = pd.DataFrame(ranking_results, columns=ranking_columns)

ranking_df.insert(
    0,
    "Rank",
    range(1, len(ranking_df) + 1)
)

st.dataframe(ranking_df, use_container_width=True)

cursor.close()

# Training history from MongoDB
st.header("Training History")

training_swimmer = st.selectbox(
    "Select a swimmer for training history:",
    list(swimmer_options.keys()),
    key="training_swimmer"
)

training_swimmer_id = swimmer_options[training_swimmer]

training_logs = db["Training_Logs"].find(
    {"swimmer_id": training_swimmer_id}
).sort("workout_date", -1)

training_data = []

for log in training_logs:
    training_data.append({
        "Workout Date": log["workout_date"],
        "Workout Type": log["workout_type"],
        "Distance (yards)": log["total_distance"],
        "Duration (minutes)": log["duration_minutes"],
        "Notes": log["notes"]
    })

if training_data:
    training_df = pd.DataFrame(training_data)
    st.dataframe(training_df, use_container_width=True)
else:
    st.write("No training logs found for this swimmer.")


# Training activity chart
st.header("Training Activity")

activity_swimmer = st.selectbox(
    "Select a swimmer for training activity:",
    list(swimmer_options.keys()),
    key="activity_swimmer"
)

activity_swimmer_id = swimmer_options[activity_swimmer]

activity_logs = db["Training_Logs"].find(
    {"swimmer_id": activity_swimmer_id}
).sort("workout_date", 1)

activity_data = []

for log in activity_logs:
    activity_data.append({
        "Workout Date": log["workout_date"],
        "Distance (yards)": log["total_distance"]
    })

if activity_data:
    activity_df = pd.DataFrame(activity_data)

    import plotly.express as px

    activity_figure = px.bar(
        activity_df,
        x="Workout Date",
        y="Distance (yards)",
        title=activity_swimmer + " - Training Distance",
        labels={
            "Workout Date": "Workout Date",
            "Distance (yards)": "Distance (yards)"
        }
    )

    st.plotly_chart(activity_figure, use_container_width=True)
else:
    st.write("No training activity found for this swimmer.")

# Race analysis from MongoDB
st.header("Race Analysis")

analysis_swimmer = st.selectbox(
    "Select a swimmer for race analysis:",
    list(swimmer_options.keys()),
    key="analysis_swimmer"
)

analysis_swimmer_id = swimmer_options[analysis_swimmer]

analyses = db["Race_Analyses"].find(
    {"swimmer_id": analysis_swimmer_id}
)

analysis_found = False

for analysis in analyses:
    analysis_found = True

    st.subheader(analysis["event"])

    st.write("**Result ID:**", analysis["result_id"])
    st.write("**Split Times:**", analysis["split_times"])
    st.write("**Strengths:**")

    for strength in analysis["strengths"]:
        st.write("- " + strength)

    st.write("**Areas for Improvement:**")

    for improvement in analysis["improvements"]:
        st.write("- " + improvement)

    st.write("**Personal Notes:**", analysis["personal_notes"])

if not analysis_found:
    st.write("No race analysis found for this swimmer.")


# Add a new race result
st.header("Add a Race Result")

# Get available meets
cursor = connection.cursor()
cursor.execute("SELECT meet_id, meet_name FROM Meet ORDER BY start_date")
meets = cursor.fetchall()
cursor.close()

# Get available events
cursor = connection.cursor()
cursor.execute("SELECT event_id, event_name FROM SwimEvent ORDER BY event_name")
events = cursor.fetchall()
cursor.close()

with st.form("add_result_form"):
    swimmer_name = st.selectbox(
        "Swimmer:",
        list(swimmer_options.keys())
    )

    meet_names = {}
    for meet in meets:
        meet_names[meet[1]] = meet[0]

    selected_meet = st.selectbox(
        "Meet:",
        list(meet_names.keys())
    )

    event_names = {}
    for event in events:
        event_names[event[1]] = event[0]

    selected_event = st.selectbox(
        "Event:",
        list(event_names.keys())
    )

    race_time = st.number_input(
        "Race time (seconds):",
        min_value=0.01,
        value=50.00
    )

    placement = st.number_input(
        "Placement:",
        min_value=1,
        value=1
    )

    round_type = st.selectbox(
        "Round:",
        ["Prelims", "Finals", "Timed Finals"]
    )

    submitted = st.form_submit_button("Add Race Result")

    if submitted:
        insert_query = """
        INSERT INTO SwimResult
        (swimmer_id, meet_id, event_id, time_seconds, placement, round_type)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor = connection.cursor()

        cursor.execute(
            insert_query,
            (
                swimmer_options[swimmer_name],
                meet_names[selected_meet],
                event_names[selected_event],
                race_time,
                placement,
                round_type
            )
        )

        connection.commit()
        cursor.close()

        st.success("Race result added successfully!")


# Update an existing race time
st.header("Update Race Time")

update_query = """
SELECT
    sr.result_id,
    s.first_name,
    s.last_name,
    e.event_name,
    m.meet_name,
    sr.time_seconds
FROM SwimResult sr
JOIN Swimmer s ON sr.swimmer_id = s.swimmer_id
JOIN SwimEvent e ON sr.event_id = e.event_id
JOIN Meet m ON sr.meet_id = m.meet_id
ORDER BY sr.result_id;
"""

cursor = connection.cursor()
cursor.execute(update_query)
existing_results = cursor.fetchall()
cursor.close()

result_options = {}

for result in existing_results:
    result_label = (
        str(result[0]) + " - " +
        result[1] + " " + result[2] + " - " +
        result[3] + " - " + result[4] +
        " (" + str(result[5]) + " seconds)"
    )
    result_options[result_label] = result[0]

with st.form("update_result_form"):
    selected_result = st.selectbox(
        "Select a race result:",
        list(result_options.keys())
    )

    new_time = st.number_input(
        "Enter corrected race time (seconds):",
        min_value=0.01,
        value=50.00
    )

    update_submitted = st.form_submit_button("Update Race Time")

    if update_submitted:
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE SwimResult
            SET time_seconds = %s
            WHERE result_id = %s
            """,
            (new_time, result_options[selected_result])
        )

        connection.commit()
        cursor.close()

        st.success("Race time updated successfully!")




# Close database connections
cursor.close()
connection.close()
client.close()


