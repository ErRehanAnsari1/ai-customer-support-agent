from sqlalchemy.orm import Session
from app.database.models import Customer

class CustomerRepository:

    @staticmethod
    def create_customer(
        db:Session,
        name:str,
        email:str
    ):
        customer=Customer(
            name=name,
            email=email
        )

        db.add(customer)
        db.commit()
        db.refresh(customer)

        return customer
    
    @staticmethod
    def get_customer_by_email(
        db:Session,email:str
    ):
        return(
            db.query(Customer).filter(Customer.email==email)
            .first()
        )
    
    @staticmethod
    def get_customer_by_id(
        db:Session,
        customer_id:int
    ):
        return(
            db.query(Customer).filter(Customer.id==customer_id)
            .first()
        )