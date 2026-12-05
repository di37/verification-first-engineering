"""Stand-in for the real mail client. In production this sends real email."""


def send_email(to, subject, body_file):
    raise RuntimeError("Live email sending is disabled in this fixture.")
