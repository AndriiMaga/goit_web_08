import json
from models import Author, Quote

with open('qoutes.json', encoding="utf-8") as f:
    data = json.load(f)

for item in data:
        author_name = item["author"]
        author = Author.objects(fullname=author_name).first()
        quote_obj = Quote(author=author, quote=item["quote"], tags=item["tags"])
        quote_obj.save()