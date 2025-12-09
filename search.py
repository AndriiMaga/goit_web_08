from models import Author, Quote

while True:
    user_input = input("Enter command:>>>")
    if user_input.startswith("name:"):
        parts = user_input.split(":", 1)
        right_part = parts[1]
        value = right_part.strip()
        author = Author.objects(fullname=value).first()
        quotes = Quote.objects(author=author)
        for q in quotes:
            print(q.quote)

    if user_input.startswith("tag:"):
        tag_parts = user_input.split(":", 1)
        right_tag_part = tag_parts[1]
        tag_value = right_tag_part.strip()
        quotes = Quote.objects(tags=tag_value)
        for q in quotes:
            print(q.quote)

    if user_input.startswith("tags:"):
        tag = user_input.split(":", 1)
        raw_value = tag[1]
        tags_value = raw_value.split(",")
        tag_list = [t.strip() for t in tags_value]
        quotes = Quote.objects(tags__in=tag_list)
        for q in quotes:
            print(q.quote)
    if user_input == "exit":
        break