from app.database.session import engine


connection = engine.connect()


print(
    "Database Connected Successfully"
)


connection.close()