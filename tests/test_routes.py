from app.extensions import db
from app.models import Ticket


def test_index_returns_success(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Central de chamados" in response.data


def test_create_ticket_success(client):
    response = client.post(
        "/create",
        data={
            "title": "Teste automatizado",
            "description": "Chamado criado pelo Pytest",
            "priority": "Alta",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Teste automatizado" in response.data
    assert b"Chamado criado com sucesso!" in response.data


def test_create_ticket_without_required_fields(client):
    response = client.post(
        "/create",
        data={
            "title": "",
            "description": "",
            "priority": "Média",
        },
        follow_redirects=True,
    )

    assert b"Preencha todos os campos obrigat" in response.data


def test_create_ticket_with_invalid_priority(client):
    response = client.post(
        "/create",
        data={
            "title": "Teste de prioridade",
            "description": "Prioridade inválida",
            "priority": "Urgente",
        },
        follow_redirects=True,
    )

    assert b"Prioridade inv" in response.data


def test_update_ticket_success(client, app):
    with app.app_context():
        ticket = Ticket(
            title="Chamado para atualizar",
            description="Teste de alteração de status",
            priority="Média",
        )

        db.session.add(ticket)
        db.session.commit()
        ticket_id = ticket.id

    response = client.post(
        f"/update/{ticket_id}",
        data={"status": "Resolvido"},
        follow_redirects=True,
    )

    assert b"Status atualizado com sucesso!" in response.data

    with app.app_context():
        updated_ticket = db.session.get(Ticket, ticket_id)
        assert updated_ticket.status == "Resolvido"


def test_update_ticket_with_invalid_status(client, app):
    with app.app_context():
        ticket = Ticket(
            title="Chamado de teste",
            description="Teste de status inválido",
            priority="Baixa",
        )

        db.session.add(ticket)
        db.session.commit()
        ticket_id = ticket.id

    response = client.post(
        f"/update/{ticket_id}",
        data={"status": "Cancelado"},
        follow_redirects=True,
    )

    assert b"Status inv" in response.data


def test_update_nonexistent_ticket(client):
    response = client.post(
        "/update/9999",
        data={"status": "Resolvido"},
        follow_redirects=True,
    )

    assert b"Chamado n" in response.data
