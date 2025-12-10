import json
from models import Author, Quote

with open("authors.json", encoding="utf-8") as f:
    data = json.load(f)
    for i in data:
        author = Author(fullname=i["fullname"],
                        born_date=i["born_date"],
                        born_location=i["born_location"],
                        description=i["description"])
        author.save()
