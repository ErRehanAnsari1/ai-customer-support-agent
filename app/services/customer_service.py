from sqlalchemy.orm import Session
from app.repositories.customer_repository import CustomerRepository

class CustomerService:

    @staticmethod
    def register_customer(
        db:Session,
        name:str,
        email:str
    ):
        existing_customer=(
            CustomerRepository.get_customer_by_email(
                db,email
            )
        )

        if existing_customer:
            raise ValueError(
                "Customer already exists"
            )
        

        return CustomerRepository.create_customer(
            db,name,email
        )
    
    @staticmethod
    def validate_customer_exists(
        db:Session,
        customer_id:int
    ):
        customer=(
            CustomerRepository.get_customer_by_id(db,customer_id)
        )
        if not customer:
            raise ValueError(
                f"Customer with id {customer_id} does not exist"
            )
        return customer
    