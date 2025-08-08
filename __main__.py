"""
CLI entry point for migrations.

Usage:
    python -m migrations init
    python -m migrations revision --autogenerate -m "Create users table"
    python -m migrations upgrade head
    python -m migrations downgrade -1
"""

import sys
import os
from pathlib import Path

# Add the migrations directory to Python path
migrations_dir = Path(__file__).parent
sys.path.insert(0, str(migrations_dir))

# Run alembic commands
from alembic.config import main

if __name__ == "__main__":
    # Set the alembic.ini path
    alembic_ini = migrations_dir / "alembic.ini"
    os.environ["ALEMBIC_CONFIG"] = str(alembic_ini)
    
    # Run alembic with the config
    sys.argv.insert(1, "-c")
    sys.argv.insert(2, str(alembic_ini))
    
    main()