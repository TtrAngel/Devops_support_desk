from flask import Blueprint, render_template, request, redirect, url_for, flash

from app.extensions import db
from app.models import Ticket

main = Blueprint("main", __name__)


@main.route("/")
def index():
    tickets = Ticket.query.order_by(
        Ticket.created_at.desc()
    ).all()

    total = Ticket.query.count()

    open_tickets = Ticket.query.filter_by(
        status="Aberto"
    ).count()

    progress_tickets = Ticket.query.filter_by(
        status="Em andamento"
    ).count()

    resolved_tickets = Ticket.query.filter_by(
        status="Resolvido"
    ).count()

    return render_template(
        "index.html",
        tickets=tickets,
        total=total,
        open_tickets=open_tickets,
        progress_tickets=progress_tickets,
        resolved_tickets=resolved_tickets
    )


@main.route("/create", methods=["POST"])
def create_ticket():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", "Média")

    if not title or not description:
        flash("Preencha todos os campos obrigatórios.", "error")
        return redirect(url_for("main.index"))

    if priority not in ["Baixa", "Média", "Alta"]:
        flash("Prioridade inválida.", "error")
        return redirect(url_for("main.index"))

    ticket = Ticket(
        title=title,
        description=description,
        priority=priority
    )

    db.session.add(ticket)
    db.session.commit()

    flash("Chamado criado com sucesso!", "success")

    return redirect(url_for("main.index"))


@main.route("/update/<int:ticket_id>", methods=["POST"])
def update_ticket(ticket_id):
    ticket = db.session.get(Ticket, ticket_id)

    if ticket is None:
        flash("Chamado não encontrado.", "error")
        return redirect(url_for("main.index"))

    new_status = request.form.get("status")

    if new_status not in ["Aberto", "Em andamento", "Resolvido"]:
        flash("Status inválido.", "error")
        return redirect(url_for("main.index"))

    ticket.status = new_status
    db.session.commit()

    flash("Status atualizado com sucesso!", "success")

    return redirect(url_for("main.index"))
