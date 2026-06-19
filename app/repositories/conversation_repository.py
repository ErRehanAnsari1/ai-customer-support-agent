from sqlalchemy.orm import Session

from app.database.models import Conversation


class ConversationRepository:

    @staticmethod
    def create_message(
        db: Session,
        ticket_id: int,
        message: str,
        sender: str
    ):

        conversation = Conversation(
            ticket_id=ticket_id,
            message=message,
            sender=sender
        )

        db.add(conversation)
        db.commit()
        db.refresh(conversation)

        return conversation

    @staticmethod
    def get_ticket_history(
        db: Session,
        ticket_id: int
    ):

        return (
    db.query(Conversation)
    .filter(
        Conversation.ticket_id == ticket_id
    )
    .order_by(
        Conversation.created_at
    )
    .all()
)