from app.database import get_db


def add_subscriber(email: str) -> None:
    db = get_db()

    with db:
        db.execute('INSERT INTO subscribers (email) VALUES (?)', (email,))


def delete_subscriber(email: str) -> int:
    db = get_db()

    with db:
        cursor = db.execute('DELETE FROM subscribers WHERE email = ?', (email,))

    return cursor.rowcount


def get_subscribers() -> list[str]:
    db = get_db()
    cursor = db.execute('SELECT email FROM subscribers')

    return [row['email'] for row in cursor.fetchall()]