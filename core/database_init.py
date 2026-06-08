"""Database initialization and schema migration."""
from database import engine, SessionLocal
from models.roles import Role


def init_database():
    """Initialize database and run migrations."""
    from sqlalchemy import text
    connection = engine.raw_connection()
    cursor = connection.cursor()
    try:
        # Check and add created_at column to users table
        cursor.execute("""
            SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_NAME='users' AND COLUMN_NAME='created_at' AND TABLE_SCHEMA=DATABASE()
        """)
        if not cursor.fetchone():
            print("Adding created_at column to users table...")
            cursor.execute("ALTER TABLE users ADD COLUMN created_at DATETIME DEFAULT CURRENT_TIMESTAMP")
            connection.commit()
            print("✓ Column created_at added successfully")
        else:
            print("✓ Column created_at already exists")
    except Exception as e:
        print(f"Migration error: {e}")
        connection.rollback()
    finally:
        cursor.close()
        connection.close()


def init_roles():
    """Initialize default roles in database."""
    db = SessionLocal()
    try:
        default_roles = ["ADMIN", "STUDENT", "INSTRUCTOR"]
        for role_name in default_roles:
            existing_role = db.query(Role).filter(Role.name == role_name).first()
            if not existing_role:
                new_role = Role(name=role_name)
                db.add(new_role)
        db.commit()
        print("✓ Default roles initialized")
    except Exception as e:
        print(f"Error initializing roles: {e}")
        db.rollback()
    finally:
        db.close()
