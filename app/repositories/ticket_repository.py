from sqlalchemy.orm import Session
from app.database.models import Ticket
from app.database.models import Customer

class TicketRepository:
    @staticmethod
    def create_ticket(
        db:Session,
        customer_id:int,
        title:str,
        description:str,
        status:str,
        priority:str,

    ):
        ticket=Ticket(
            customer_id=customer_id,
            title=title,
            description=description,
            status=status,
            priority=priority
        )

        db.add(ticket)
        db.commit()
        db.refresh(ticket)

        return ticket
    
    @staticmethod
    def get_ticket_by_id(
        db:Session,id:int
    ):
        return(
            db.query(Ticket).filter(Ticket.id==id)
            .first()
        )
    
    @staticmethod
    def get_ticket_by_customer(
        db:Session,customer_id:int
    ):
        return(
            db.query(Ticket).filter(Ticket.customer_id==customer_id)
            .all()
        )
    
    @staticmethod
    def update_ticket_status(
        db:Session,
        id:int,
        new_status:str
    ):
        ticket=(
            db.query(Ticket)
            .filter(Ticket.id==id)
            .first()
        )

        if not ticket:
            return None
        
        ticket.status=new_status

        db.commit()
        db.refresh(ticket)
        return ticket