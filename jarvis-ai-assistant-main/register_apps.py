import os
import sqlite3
from pathlib import Path

# Determine user paths
appdata = Path(os.getenv('APPDATA'))
programdata = Path(os.getenv('PROGRAMDATA'))
home = Path(os.getenv('USERPROFILE'))

shortcut_dirs = [
    appdata / 'Microsoft' / 'Windows' / 'Start Menu' / 'Programs',
    programdata / 'Microsoft' / 'Windows' / 'Start Menu' / 'Programs',
    home / 'Desktop'
]

# Connect to Jarvis database
conn = sqlite3.connect('jarvis.db')
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))")

existing = {row[0].lower(): row[1] for row in cursor.execute('SELECT name, path FROM sys_command').fetchall()}
added = 0

for directory in shortcut_dirs:
    if not directory.exists():
        continue
    for shortcut in directory.rglob('*.lnk'):
        name = shortcut.stem.lower().replace('_', ' ').replace('-', ' ').strip()
        if name in existing:
            continue
        cursor.execute('INSERT INTO sys_command VALUES (null, ?, ?)', (name, str(shortcut)))
        existing[name] = str(shortcut)
        added += 1

conn.commit()
conn.close()
print(f'Added {added} shortcut entries to jarvis.db. Total app entries: {len(existing)}')
