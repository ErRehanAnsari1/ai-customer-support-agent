from sqlalchemy.orm import Session

from app.repositories.ticket_repository import (
    TicketRepository
)

from app.repositories.conversation_repository import (
    ConversationRepository
)

from app.agents.support_agent import (
    SupportAgent
)


class ConversationService:

    @staticmethod
    def add_customer_message(
        db: Session,
        ticket_id: int,
        message: str
    ):

        ticket = (
            TicketRepository.get_ticket_by_id(
                db,
                ticket_id
            )
        )

        if not ticket:

            raise ValueError(
                "Ticket does not exist"
            )

        customer_message = (
            ConversationRepository.create_message(
                db=db,
                ticket_id=ticket_id,
                message=message,
                sender="customer"
            )
        )

        history = (
            ConversationRepository.get_ticket_history(
                db,
                ticket_id
            )
        )

        history_text = ""

        for msg in history:

            history_text += (
                f"{msg.sender}: "
                f"{msg.message}\n"
            )

        ai_response = (
            SupportAgent.generate_response(
                message=message,
                conversation_history=history_text
            )
        )

        ai_message = (
            ConversationRepository.create_message(
                db=db,
                ticket_id=ticket_id,
                message=ai_response,
                sender="ai"
            )
        )

        return {
            "customer_message": customer_message,
            "ai_message": ai_message
        }

    @staticmethod
    def get_ticket_history(
        db: Session,
        ticket_id: int
    ):

        return (
            ConversationRepository.get_ticket_history(
                db,
                ticket_id
            )
        )