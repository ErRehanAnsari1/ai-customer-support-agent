from sqlalchemy.orm import Session

from app.repositories.ticket_repository import (
    TicketRepository
)

from app.services.customer_service import (
    CustomerService
)


class TicketService:

    VALID_STATUSES = [
        "open",
        "resolved",
        "closed",
        "in_progress"
    ]

    VALID_PRIORITIES = [
        "low",
        "moderate",
        "high"
    ]

    @staticmethod
    def is_status_valid(
        status: str
    ):

        cleaned_status = (
            status.strip().lower()
        )

        if cleaned_status in (
            TicketService.VALID_STATUSES
        ):
            return True

        raise ValueError(
            f"Invalid status: '{status}'"
        )

    @staticmethod
    def is_priority_valid(
        priority: str
    ):

        cleaned_priority = (
            priority.strip().lower()
        )

        if cleaned_priority in (
            TicketService.VALID_PRIORITIES
        ):
            return True

        raise ValueError(
            f"Invalid priority: '{priority}'"
        )

    @staticmethod
    def create_ticket(
        db: Session,
        customer_id: int,
        title: str,
        description: str,
        priority: str
    ):

        CustomerService.validate_customer_exists(
            db,
            customer_id
        )

        TicketService.is_priority_valid(
            priority
        )

        status = "open"

        return (
            TicketRepository.create_ticket(
                db=db,
                customer_id=customer_id,
                title=title,
                description=description,
                status=status,
                priority=priority
            )
        )

    @staticmethod
    def get_customer_tickets(
        db: Session,
        customer_id: int
    ):

        CustomerService.validate_customer_exists(
            db,
            customer_id
        )

        return (
            TicketRepository.get_ticket_by_customer(
                db,
                customer_id
            )
        )

    @staticmethod
    def validate_ticket_exists(
        db: Session,
        ticket_id: int
    ):

        ticket = (
            TicketRepository.get_ticket_by_id(
                db,
                ticket_id
            )
        )

        if not ticket:

            raise ValueError(
                f"Ticket with id {ticket_id} does not exist"
            )

        return ticket