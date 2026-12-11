
# SwimStats MongoDB Setup

## 1. Database

Database name: `SwimStats`

The MongoDB database contains two collections:

- `Training_Logs`
- `Race_Analyses`

## 2. Training_Logs Collection

This collection stores swimmers' workout information, including workout dates, workout types, distances, durations, individual sets, and notes.

Each document contains:
- `swimmer_id`
- `workout_date`
- `workout_type`
- `total_distance`
- `duration_minutes`
- `sets`
- `notes`

Three sample documents were inserted for swimmers 1 and 2.

### Sample Documents

The following documents were inserted into the `Training_Logs` collection.

**Document 1**
```json
{
  "swimmer_id": 1,
  "workout_date": "2026-12-05",
  "workout_type": "Freestyle",
  "total_distance": 5000,
  "duration_minutes": 90,
  "sets": [
    {
      "description": "10 x 100 Free",
      "distance": 1000,
      "interval": "1:15"
    },
    {
      "description": "8 x 200 Free",
      "distance": 1600,
      "interval": "2:45"
    }
  ],
  "notes": "Focused on maintaining consistent pace."
}
```

**Document 2**
```json
{
  "swimmer_id": 2,
  "workout_date": "2026-12-06",
  "workout_type": "IM",
  "total_distance": 4200,
  "duration_minutes": 85,
  "sets": [
    {
      "description": "8 x 100 IM",
      "distance": 800,
      "interval": "1:40"
    },
    {
      "description": "6 x 200 IM",
      "distance": 1200,
      "interval": "3:15"
    }
  ],
  "notes": "Focused on improving transitions between strokes."
}
```

**Document 3**
```json
{
  "swimmer_id": 1,
  "workout_date": "2026-12-08",
  "workout_type": "Freestyle",
  "total_distance": 6000,
  "duration_minutes": 100,
  "sets": [
    {
      "description": "5 x 400 Free",
      "distance": 2000,
      "interval": "5:30"
    },
    {
      "description": "10 x 100 Free",
      "distance": 1000,
      "interval": "1:10"
    }
  ],
  "notes": "Worked on endurance and holding a consistent pace."
}
```

## 3. Race_Analyses Collection

This collection stores additional information about individual race performances.

Each document contains:
- `swimmer_id`
- `result_id`
- `event`
- `split_times`
- `strengths`
- `improvements`
- `personal_notes`

Two sample documents were inserted for swimmers 1 and 2.

### Sample Documents

The following documents were inserted into the `Race_Analyses` collection.

**Document 1**
```json
{
  "swimmer_id": 1,
  "result_id": 2,
  "event": "50 Free",
  "split_times": [10.35, 11.27],
  "strengths": [
    "Strong start",
    "Good acceleration"
  ],
  "improvements": [
    "Maintain speed through the finish"
  ],
  "personal_notes": "Focus on maintaining stroke rate during the final 25 yards."
}
```

**Document 2**
```json
{
  "swimmer_id": 2,
  "result_id": 5,
  "event": "100 Free",
  "split_times": [26.40, 28.40],
  "strengths": [
    "Strong opening 50",
    "Good breathing technique"
  ],
  "improvements": [
    "Improve speed during the second 50"
  ],
  "personal_notes": "Work on maintaining speed and reducing fatigue near the end of the race."
}
```

## 4. Indexes

Two compound indexes were created to improve query performance.

### Training Logs Index

Collection: `Training_Logs`

Index name: `swimmer_date_index`

Index:
`{ swimmer_id: 1, workout_date: -1 }`

This index supports retrieving a swimmer's training logs and sorting them by workout date, newest first.

### Race Analyses Index

Collection: `Race_Analyses`

Index name: `swimmer_result_index`

Index:
`{ swimmer_id: 1, result_id: 1 }`

This index supports retrieving a specific race analysis using a swimmer ID and race result ID.

## 5. Index Performance Testing

MongoDB's `explain` command with `executionStats` was used to verify index usage.

Results:

| Collection | Documents Examined | Index Keys Examined | Documents Returned |
|---|---:|---:|---:|
| Training_Logs | 2 | 2 | 2 |
| Race_Analyses | 1 | 1 | 1 |

Both queries used their respective indexes, confirmed by the `IXSCAN` stage in the query plans.

## 6. Design Choice and Tradeoff

MongoDB was selected for training logs and race analyses because these records contain flexible, nested information.

For example, training logs contain arrays of workout sets, while race analyses contain arrays of split times, strengths, and areas for improvement.

A document-oriented database makes it easier to store and retrieve this information without creating many additional relational tables.

A tradeoff is that MongoDB does not enforce the same relational foreign-key constraints as MySQL. The application therefore uses swimmer IDs and result IDs to associate MongoDB documents with SQL records.
