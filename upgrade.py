import subprocess
import sys
import os

# Optional migration message
message = sys.argv[1] if len(sys.argv) > 1 else None

# Absolute path to Alembic folder and ini
ALEMBIC_DIR = os.path.join(os.path.dirname(__file__), "mvp", "alembic")
ALEMBIC_INI = os.path.join(os.path.dirname(__file__), "mvp", "alembic.ini")

if not os.path.exists(ALEMBIC_INI):
    print(f"❌ ERROR: alembic.ini not found at {ALEMBIC_INI}")
    sys.exit(1)

def run_command(command, cwd):
    """Run subprocess and stream output in real-time."""
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        cwd=cwd
    )
    for line in process.stdout:
        print(line, end="")
    process.wait()
    return process.returncode

# Ensure project root is in PYTHONPATH for env.py imports
os.environ["PYTHONPATH"] = os.path.dirname(__file__) + os.pathsep + os.environ.get("PYTHONPATH", "")

# 1️⃣ Create migration if message is provided
if message:
    print(f"📝 Creating migration script: '{message}'")
    code = run_command(
        ["alembic", "-c", ALEMBIC_INI, "revision", "--autogenerate", "-m", message],
        cwd=os.path.dirname(ALEMBIC_INI)
    )
    if code != 0:
        print("❌ Failed to create migration script.")
        sys.exit(code)
else:
    print("ℹ️ No message provided → skipping migration creation")

# 2️⃣ Apply migrations
print("\n🔄 Applying migrations...")
code = run_command(
    ["alembic", "-c", ALEMBIC_INI, "upgrade", "head"],
    cwd=os.path.dirname(ALEMBIC_INI)
)
if code != 0:
    print("❌ Migration failed.")
    sys.exit(code)

print("✅ Migration complete. Database is up-to-date.")
