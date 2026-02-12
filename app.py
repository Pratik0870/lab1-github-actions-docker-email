import logging
from notify import send_email

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def business_logic(x: int, y: int) -> float:
    logging.info("Running business logic...")

    try:
        if y == 0:
            logging.error("Division by zero detected!")
            send_email(
                subject="Lab1 Error",
                body="Division by zero occurred in business_logic()"
            )
            raise ValueError("y must not be zero")

        result = x / y
        logging.info(f"Computation successful: {x} / {y} = {result}")
        return result

    except Exception as e:
        logging.exception("Critical error in business_logic")
        send_email(
            subject="Lab1 Critical Failure",
            body=str(e)
        )
        raise


if __name__ == "__main__":
    logging.info("Starting Lab 1 application...")

    a, b = 10, 0

    try:
        output = business_logic(a, b)
        print(f"Result: {output}")
    except Exception as e:
        logging.exception("Application crashed with error:")
        send_email(
            subject="Lab1 Crash",
            body=str(e)
        )

    logging.info("Program finished.")
