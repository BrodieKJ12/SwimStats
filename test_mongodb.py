from database import connect_mongodb

client, db = connect_mongodb()

# Test the connection
client.admin.command("ping")

print("Successfully connected to MongoDB!")
print("Database:", db.name)
print("Collections:", db.list_collection_names())

# Test Training_Logs index
training_collection = db["Training_Logs"]


explanation = db.command(
    "explain",
    {
        "find": "Training_Logs",
        "filter": {"swimmer_id": 1},
        "sort": {"workout_date": -1}
    },
    verbosity="executionStats"
)

print("\nTraining Logs Execution Statistics:")
print("Documents examined:",
      explanation["executionStats"]["totalDocsExamined"])
print("Index keys examined:",
      explanation["executionStats"]["totalKeysExamined"])
print("Documents returned:",
      explanation["executionStats"]["nReturned"])



# Test Race_Analyses index
race_collection = db["Race_Analyses"]

explanation = db.command(
    "explain",
    {
        "find": "Race_Analyses",
        "filter": {"swimmer_id": 1, "result_id": 2}
    },
    verbosity="executionStats"
)

print("\nRace Analyses Execution Statistics:")
print("Documents examined:",
      explanation["executionStats"]["totalDocsExamined"])
print("Index keys examined:",
      explanation["executionStats"]["totalKeysExamined"])
print("Documents returned:",
      explanation["executionStats"]["nReturned"])




client.close()
