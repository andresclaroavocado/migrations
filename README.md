# Migrations

Alembic configuration for async SQLAlchemy with PostgreSQL - Schema management for async applications.

## Features

- 🔄 **Async-compatible**: Pre-configured for async SQLAlchemy
- 🎯 **Auto-discovery**: Automatically finds and includes models
- 📋 **PostgreSQL-optimized**: Settings tuned for PostgreSQL
- 🛠️ **CLI wrapper**: Simple `python -m migrations` interface
- 🔍 **Type & Server defaults**: Compares types and server defaults

## Installation

```bash
pip install migrations
```

## Quick Start

```bash
# Set your database URL
export DATABASE_URL="postgresql+asyncpg://user:pass@localhost/db"

# Initialize migrations (first time only)
python -m migrations init

# Create a new migration
python -m migrations revision --autogenerate -m "Create users and posts tables"

# Apply migrations
python -m migrations upgrade head

# Rollback migration
python -m migrations downgrade -1
```

## Configuration

### Environment Variables

The migrations system respects these environment variables:

```bash
# Database connection string
DATABASE_URL=postgresql+asyncpg://user:pass@localhost/db

# Alternative: set in alembic.ini
# sqlalchemy.url = postgresql+asyncpg://user:pass@localhost/db
```

### Model Discovery

The migrations system automatically discovers models from the `models` package:

```python
# In alembic/env.py - already configured
from db_core import Base
from models import User, Post  # Auto-imported
target_metadata = Base.metadata
```

## Usage

### Creating Migrations

```bash
# Auto-generate migration from model changes
python -m migrations revision --autogenerate -m "Add user profile fields"

# Create empty migration for custom changes
python -m migrations revision -m "Add custom indexes"

# Create migration in specific branch
python -m migrations revision --branch-label=feature -m "Feature changes"
```

### Applying Migrations

```bash
# Upgrade to latest
python -m migrations upgrade head

# Upgrade to specific revision
python -m migrations upgrade ae1027a6acf

# Upgrade one step
python -m migrations upgrade +1

# Downgrade one step
python -m migrations downgrade -1

# Downgrade to specific revision
python -m migrations downgrade ae1027a6acf

# Show current revision
python -m migrations current

# Show migration history
python -m migrations history
```

### Migration Info

```bash
# Show current database revision
python -m migrations current

# Show pending migrations
python -m migrations show

# Show migration history
python -m migrations history --verbose

# Show SQL for migration (don't execute)
python -m migrations upgrade head --sql
```

## File Structure

```
migrations/
├── __init__.py              # Package initialization
├── __main__.py              # CLI entry point  
├── alembic.ini              # Alembic configuration
├── alembic/
│   ├── env.py              # Migration environment
│   ├── script.py.mako      # Migration template
│   └── versions/           # Migration files
├── pyproject.toml          # Package configuration
└── README.md               # This file
```

## Example Workflow

### 1. Initial Setup

```bash
# Install dependencies
pip install migrations db-core models

# Set database URL
export DATABASE_URL="postgresql+asyncpg://user:pass@localhost/db"

# Initialize (creates alembic/versions/ directory)
python -m migrations init
```

### 2. Create Initial Migration

```bash
# Generate migration from existing models
python -m migrations revision --autogenerate -m "Initial tables"

# Review generated migration file
cat alembic/versions/001_initial_tables.py

# Apply migration
python -m migrations upgrade head
```

### 3. Making Changes

```bash
# Modify your models in the models package
# Then generate new migration
python -m migrations revision --autogenerate -m "Add user bio field"

# Review and apply
python -m migrations upgrade head
```

### 4. Production Deployment

```bash
# Check current status
python -m migrations current

# See what migrations will be applied
python -m migrations show

# Apply pending migrations
python -m migrations upgrade head
```

## Advanced Features

### Custom Migration Logic

```python
# In a migration file
from alembic import op
import sqlalchemy as sa

def upgrade() -> None:
    # Auto-generated schema changes
    op.add_column('users', sa.Column('bio', sa.Text(), nullable=True))
    
    # Custom data migration
    connection = op.get_bind()
    connection.execute(
        sa.text("UPDATE users SET bio = 'New user' WHERE bio IS NULL")
    )

def downgrade() -> None:
    op.drop_column('users', 'bio')
```

### Branching and Merging

```bash
# Create feature branch
python -m migrations revision --branch-label=feature -m "Feature changes"

# Merge branches
python -m migrations merge -m "Merge feature branch" heads
```

## Integration Example

```python
# In your application startup
import asyncio
from db_core import DatabaseManager

async def setup_database():
    db = DatabaseManager(database_url)
    
    # Create tables (alternative to migrations for simple cases)
    await db.create_tables()
    
    # Or use migrations for production:
    # Run: python -m migrations upgrade head
```

## Development

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black .
ruff check .

# Type checking
mypy .
```

## Dependencies

- `alembic>=1.12.0`: Migration framework
- `db-core>=0.1.0`: Core database functionality  
- `models>=0.1.0`: Model definitions
- `sqlalchemy[asyncio]>=2.0.0`: Async SQLAlchemy support

## License

MIT