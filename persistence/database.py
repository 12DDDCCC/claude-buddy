"""SQLite 持久化：init_db, save_buddy, load_buddy, delete_buddy"""
import json
import sqlite3
from pathlib import Path
from buddy.types import Buddy, Stats, Appearance
from buddy.species import Rarity

DEFAULT_DB_PATH = Path(__file__).parent.parent / "data" / "buddies.db"


def init_db(path: Path = DEFAULT_DB_PATH):
    """Initialize database, create tables if not exist"""
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    conn.execute("""
        CREATE TABLE IF NOT EXISTS buddies (
            user_id TEXT PRIMARY KEY,
            species TEXT NOT NULL,
            rarity TEXT NOT NULL,
            eye TEXT NOT NULL,
            hat TEXT NOT NULL,
            shiny INTEGER NOT NULL,
            debugging INTEGER NOT NULL,
            patience INTEGER NOT NULL,
            chaos INTEGER NOT NULL,
            wisdom INTEGER NOT NULL,
            snark INTEGER NOT NULL,
            name TEXT NOT NULL DEFAULT '',
            personality TEXT NOT NULL DEFAULT '',
            catchphrase TEXT NOT NULL DEFAULT '',
            level INTEGER NOT NULL,
            xp INTEGER NOT NULL,
            energy REAL NOT NULL,
            hatched_at REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_buddy(user_id: str, buddy: Buddy, path: Path = DEFAULT_DB_PATH):
    """Save buddy to database"""
    conn = sqlite3.connect(str(path))
    conn.execute("""
        INSERT OR REPLACE INTO buddies
        (user_id, species, rarity, eye, hat, shiny,
         debugging, patience, chaos, wisdom, snark,
         name, personality, catchphrase, level, xp, energy, hatched_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        buddy.species,
        buddy.rarity.value,
        buddy.appearance.eye,
        buddy.appearance.hat,
        int(buddy.appearance.shiny),
        buddy.stats.debugging,
        buddy.stats.patience,
        buddy.stats.chaos,
        buddy.stats.wisdom,
        buddy.stats.snark,
        buddy.name,
        buddy.personality,
        buddy.catchphrase,
        buddy.level,
        buddy.xp,
        buddy.energy,
        buddy.hatched_at,
    ))
    conn.commit()
    conn.close()


def load_buddy(user_id: str, path: Path = DEFAULT_DB_PATH) -> Buddy | None:
    """Load buddy from database, returns None if not found"""
    conn = sqlite3.connect(str(path))
    row = conn.execute(
        "SELECT * FROM buddies WHERE user_id = ?", (user_id,)
    ).fetchone()
    conn.close()

    if row is None:
        return None

    return Buddy(
        species=row[1],
        rarity=Rarity(row[2]),
        appearance=Appearance(eye=row[3], hat=row[4], shiny=bool(row[5])),
        stats=Stats(debugging=row[6], patience=row[7], chaos=row[8],
                    wisdom=row[9], snark=row[10]),
        name=row[11],
        personality=row[12],
        catchphrase=row[13],
        level=row[14],
        xp=row[15],
        energy=row[16],
        hatched_at=row[17],
    )


def delete_buddy(user_id: str, path: Path = DEFAULT_DB_PATH):
    """Delete buddy from database"""
    conn = sqlite3.connect(str(path))
    conn.execute("DELETE FROM buddies WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()
