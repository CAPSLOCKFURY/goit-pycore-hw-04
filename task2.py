def get_cats_info(path: str) -> list[dict]:
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:  # пропускаємо порожні рядки
                    continue
                try:
                    cat_id, name, age = line.split(",")
                    cats.append({
                        "id": cat_id,
                        "name": name,
                        "age": age
                    })
                except ValueError:
                    # якщо у рядку не 3 елементи, пропускаємо
                    continue
        return cats
    except FileNotFoundError:
        print(f"File {path} not found.")
        return []

cats_info = get_cats_info("cats.txt")
print(cats_info)
