"""Send a CI failure summary via an authenticated STARTTLS relay."""
import os
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path
from xml.etree import ElementTree


def message(env):
    mail = EmailMessage()
    mail["From"] = env["MAIL_FROM"]
    mail["To"] = env["MAIL_TO"]
    mail["Subject"] = f"Automation failed | {env['JOB_LABEL']}"
    lines = [env["RUN_URL"]]
    xml = Path("reports/results.xml")
    if xml.exists():
        cases = ElementTree.parse(xml).findall(".//testcase")
        failed = [case.get("name") for case in cases
                  if case.find("failure") is not None or case.find("error") is not None]
        lines.extend([f"{len(failed)} failures/errors in {len(cases)} cases", *failed[:25]])
    else:
        lines.append("No test report was produced. Check the build log.")
    mail.set_content("\n".join(lines))
    html = Path("reports/index.html")
    if html.exists() and html.stat().st_size <= 8_000_000:
        mail.add_attachment(html.read_bytes(), maintype="text", subtype="html", filename="report.html")
    return mail


if __name__ == "__main__":
    env = os.environ
    mail = message(env)
    with smtplib.SMTP(env["SMTP_HOST"], int(env.get("SMTP_PORT") or 587), timeout=30) as relay:
        relay.starttls(context=ssl.create_default_context())
        relay.login(env["SMTP_USER"], env["SMTP_PASSWORD"])
        relay.send_message(mail)
