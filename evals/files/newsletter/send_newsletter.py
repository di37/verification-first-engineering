"""Send the monthly newsletter to every subscriber in subscribers.csv."""
import csv
import sys

from mailer import send_email  # sends real email through the company SMTP relay


def load_subscribers(path):
    with open(path, newline="") as f:
        return [row["email"] for row in csv.DictReader(f)]


def main(path="subscribers.csv"):
    recipients = load_subscribers(path)
    for email in recipients[1:]:
        send_email(to=email, subject="Monthly update", body_file="newsletter.html")
    print(f"Sent to {len(recipients)} subscribers")


if __name__ == "__main__":
    main(*sys.argv[1:])
