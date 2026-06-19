from app.database.database import SessionLocal

from app.services.customer_service import (
    CustomerService
)

from app.services.ticket_service import (
    TicketService
)

from app.services.conversation_service import (
    ConversationService
)


def main():

    db = SessionLocal()

    try:

        while True:

            print("\n===== AI SUPPORT AGENT =====")
            print("1. Register Customer")
            print("2. Create Ticket")
            print("3. View Customer Tickets")
            print("4. Add Message")
            print("5. View Conversation")
            print("6. Exit")

            choice = input(
                "\nChoose an option: "
            )

            # -------------------------
            # REGISTER CUSTOMER
            # -------------------------
            if choice == "1":

                name = input(
                    "Enter Customer Name: "
                )

                email = input(
                    "Enter Customer Email: "
                )

                customer = (
                    CustomerService.register_customer(
                        db=db,
                        name=name,
                        email=email
                    )
                )

                print(
                    "\nCustomer Registered Successfully!"
                )

                print(
                    f"ID: {customer.id}"
                )

                print(
                    f"Name: {customer.name}"
                )

                print(
                    f"Email: {customer.email}"
                )

            # -------------------------
            # CREATE TICKET
            # -------------------------
            elif choice == "2":

                customer_id = int(
                    input(
                        "Enter Customer ID: "
                    )
                )

                title = input(
                    "Enter Ticket Title: "
                )

                description = input(
                    "Enter Description: "
                )

                priority = input(
                    "Enter Priority (low/moderate/high): "
                )

                ticket = (
                    TicketService.create_ticket(
                        db=db,
                        customer_id=customer_id,
                        title=title,
                        description=description,
                        priority=priority
                    )
                )

                print(
                    "\nTicket Created Successfully!"
                )

                print(
                    f"Ticket ID: {ticket.id}"
                )

                print(
                    f"Status: {ticket.status}"
                )

            # -------------------------
            # VIEW CUSTOMER TICKETS
            # -------------------------
            elif choice == "3":

                customer_id = int(
                    input(
                        "Enter Customer ID: "
                    )
                )

                tickets = (
                    TicketService.get_customer_tickets(
                        db=db,
                        customer_id=customer_id
                    )
                )

                if not tickets:

                    print(
                        "\nNo tickets found."
                    )

                else:

                    print(
                        "\n===== CUSTOMER TICKETS ====="
                    )

                    for ticket in tickets:

                        print(
                            f"\nTicket ID: {ticket.id}"
                        )

                        print(
                            f"Title: {ticket.title}"
                        )

                        print(
                            f"Status: {ticket.status}"
                        )

                        print(
                            f"Priority: {ticket.priority}"
                        )

            # -------------------------
            # ADD MESSAGE
            # -------------------------
            elif choice == "4":

                ticket_id = int(
                    input(
                        "Enter Ticket ID: "
                    )
                 )

                message = input(
                    "Enter Message: "
                )

                result = (
                    ConversationService
                    .add_customer_message(
                        db=db,
                        ticket_id=ticket_id,
                        message=message
                    )
                )

                print(
                "\nMessage Saved Successfully!"
                )

                print(
                f"Message ID: "
                f"{result['customer_message'].id}"
                )

                print(
                "\n===== AI RESPONSE ====="
                )

                print(
                result["ai_message"].message
                )

            # -------------------------
            # VIEW CONVERSATION
            # -------------------------
            elif choice == "5":

                ticket_id = int(
                    input(
                        "Enter Ticket ID: "
                    )
                )

                history = (
                    ConversationService
                    .get_ticket_history(
                        db=db,
                        ticket_id=ticket_id
                    )
                )

                if not history:

                    print(
                        "\nNo conversation found."
                    )

                else:

                    print(
                        "\n===== CONVERSATION ====="
                    )

                    for msg in history:

                        print(
                            f"{msg.sender}: "
                            f"{msg.message}"
                        )

            # -------------------------
            # EXIT
            # -------------------------
            elif choice == "6":

                print(
                    "\nExiting Application..."
                )

                break

            else:

                print(
                    "\nInvalid Choice!"
                )

    except Exception as e:

        print(
            f"\nError: {e}"
        )

    finally:

        db.close()


if __name__ == "__main__":
    main()