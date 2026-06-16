from api import app, db

# This pushes the configuration context so SQLAlchemy knows where to build the file
with app.app_context():
    print("[INFO] Creating database tables...")
    db.create_all()
    print("[SUCCESS] database.db created successfully!")