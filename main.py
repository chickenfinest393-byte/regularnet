import csv
import re


PHONE_PATTERN = re.compile(
    r"(8|\+7)\s*\(?"
    r"(\d{3})\)?[\s-]*"
    r"(\d{3})[\s-]*"
    r"(\d{2})[\s-]*"
    r"(\d{2})"
    r"(?:\s*\(?доб\.?\s*(\d+)\)?)?"
)


def format_phone(phone):
    if not phone:
        return ""

    match = PHONE_PATTERN.search(phone)

    if not match:
        return phone

    result = (
        f"+7({match.group(2)})"
        f"{match.group(3)}-"
        f"{match.group(4)}-"
        f"{match.group(5)}"
    )

    if match.group(6):
        result += f" доб.{match.group(6)}"

    return result


with open(
    "phonebook_raw.csv",
    encoding="utf-8",
    newline="",
) as csv_file:
    contacts_list = list(csv.reader(csv_file))

header = contacts_list[0]
contacts = {}

for contact in contacts_list[1:]:
    full_name = " ".join(contact[:3]).split()
    contact[:3] = (full_name + ["", "", ""])[:3]
    contact[5] = format_phone(contact[5])

    key = tuple(contact[:2])

    if key not in contacts:
        contacts[key] = contact
        continue

    contacts[key] = [
        old_value or new_value
        for old_value, new_value
        in zip(contacts[key], contact)
    ]

contacts_list = [header, *contacts.values()]

with open(
    "phonebook.csv",
    "w",
    encoding="utf-8",
    newline="",
) as csv_file:
    data_writer = csv.writer(csv_file)
    data_writer.writerows(contacts_list)
