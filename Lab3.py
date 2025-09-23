from paswd import codGMail, userGMail
import smtplib as smtp

login = userGMail
password = codGMail

server = smtp.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(login, password)

subject = 'How are yot?'
text = 'Hi'

server.sendmail(login, 'fornador1@gmail.com', f'Subject:{subject}\n{text}')


import imaplib
import email
from email.header import decode_header
import os
import re
from datetime import datetime, timedelta


USERNAME = userGMail
APP_PASSWORD = codGMail


ATTACHMENTS_DIR = "/Users/mizerhit/Study/7Sem/RobotTechno"



mail = imaplib.IMAP4_SSL("imap.gmail.com")
mail.login(USERNAME, APP_PASSWORD)
mail.select("inbox")


status, messages = mail.search(None, f'(SEEN SINCE "22-SEP-2025")')

email_ids = messages[0].split()
print(f"Найдено непрочитанных писем за вчера: {len(email_ids)}\n")

if not email_ids:
    print("Нет непрочитанных писем за вчера с вложениями.")
else:
    for email_id in email_ids:
        status, msg_data = mail.fetch(email_id, '(RFC822)')
        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])

                if msg.is_multipart():
                    for part in msg.walk():
                        content_disposition = str(part.get("Content-Disposition"))
                        if "attachment" in content_disposition:
                            filename = part.get_filename()
                            if filename:
                                filename_decoded, encoding = decode_header(filename)[0]
                                if isinstance(filename_decoded, bytes):
                                    filename_decoded = filename_decoded.decode(encoding or 'utf-8', errors='ignore')

                                filename_clean = re.sub(r'[\\/*?:"<>|]', "_", filename_decoded)
                                filepath = os.path.join(ATTACHMENTS_DIR, filename_clean)

                                counter = 1
                                name, ext = os.path.splitext(filename_clean)
                                while os.path.exists(filepath):
                                    filename_clean = f"{name}_{counter}{ext}"
                                    filepath = os.path.join(ATTACHMENTS_DIR, filename_clean)
                                    counter += 1

                                with open(filepath, "wb") as f:
                                    f.write(part.get_payload(decode=True))
                                print(f"Скачано: {filename_clean} → {filepath}")

mail.close()
mail.logout()

print(f"\n🎉 Все вложения за вчера сохранены в: {ATTACHMENTS_DIR}")