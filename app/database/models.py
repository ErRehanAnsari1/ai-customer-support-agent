from sqlalchemy import Column,Integer,String,DateTime
from datetime import datetime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base

class Customer(Base):
    __tablename__="customers"

    id = Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    created_at=Column(DateTime,default=datetime.utcnow)

    tickets=relationship(
        "Ticket",
        back_populates="customer"
    )


class Ticket(Base):
    
    __tablename__= "tickets"

    id=Column(Integer,primary_key=True,index=True)

    customer_id=Column(
        Integer,
        ForeignKey("customers.id")
    )

    title=Column(String,nullable=False)

    description=Column(String,nullable=False)

    status=Column(String,default="open")

    priority=Column(String,default="open")

    created_at=Column(DateTime,default=datetime.utcnow)

    customer=relationship(
        "Customer",
        back_populates="tickets"
    )

    conversations=relationship(
        "Conversation",
        back_populates="ticket"
    )

class Conversation(Base):
    __tablename__="conversations"
    
    id=Column(Integer,primary_key=True
              ,index=True)
    
    ticket_id=Column(Integer,ForeignKey("tickets.id"))

    message=Column(String,nullable=False)

    sender=Column(String,nullable=False)

    created_at=Column(DateTime,default=datetime.utcnow)

    ticket=relationship(
        "Ticket",
        back_populates="conversations"
    )
    