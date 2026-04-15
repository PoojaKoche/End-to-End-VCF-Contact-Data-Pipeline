def parse_vcf(text):
    contacts = []
    current = {}

    for line in text.splitlines():
        line = line.strip()

        if line == "BEGIN:VCARD":
            current = {}

        elif line.startswith("FN:"):
            current["name"] = line.replace("FN:", "").strip()

        elif line.startswith("TEL"):
            number = line.split(":")[-1].strip()
            current.setdefault("phone", []).append(number)

        elif line == "END:VCARD":
            contacts.append(current)

    return contacts