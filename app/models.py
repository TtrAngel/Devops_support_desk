from datetime import datetime, timezone

from app.extensions import db

class Ticket(db.Model):
	id = db.Column(db.Integer, primary_key=True)

	title = db.Column(
		db.String(120),
		nullable=False
	)

	description = db.Column(
		db.Text,
		nullable=False
	)

	priority = db.Column(
		db.String(20),
		nullable=False,
		default="Media"

	)

	status = db.Column(
		db.String(30),
		nullable=False,
		default="Aberto"
	)

	created_at = db.Column(
		db.DateTime(timezone=True),
		default=lambda: datetime.now(timezone.utc)
	)
