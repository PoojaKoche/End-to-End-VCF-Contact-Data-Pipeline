from extractContacts import read_vcf
from transformContacts import parse_vcf
from LoadContacts import to_excel

file_path = "data/raw/contacts.vcf"

print(file_path)

text = read_vcf(file_path)
data = parse_vcf(text)

to_excel(data, "data/output/contacts.xlsx")

print("ETL Pipeline Completed, check your excel sheet")