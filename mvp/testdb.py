from sqlalchemy import text
from mvp.db import SessionLocal

def test_session():
    try:
        session = SessionLocal()
        # Wrap SQL in text()
        session.execute(text("SELECT 1"))
        print("✅ Session successfully connected to the database")
    except Exception as e:
        print("❌ Session failed:", e)
    finally:
        session.close()

if __name__ == "__main__":
    test_session()
