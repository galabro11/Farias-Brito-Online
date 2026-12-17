import json

def carregar(arquivo):
    with open(arquivo, encoding="utf-8") as f:
        return json.load(f)

products = carregar("products.json")
testimonials = carregar("testimonials.json")
banners = carregar("banners.json")

print("\n========== BANNERS ==========")

for banner in banners:
    print(
        banner.get("position"),
        banner.get("description")
    )

print("\n========== CURSOS ==========")

for course in products:
    print(f"\nCurso: {course.get('title')}")
    print(f"Slug: {course.get('slug')}")
    print(f"Tipo: {course.get('type')}")

    professors = course.get("professors", [])
    print("Professores:", ", ".join(
        p.get("name", "") for p in professors
    ))

    plans = course.get("plans", [])
    print("Planos:", ", ".join(
        p.get("title", "") for p in plans
    ))

    pictures = course.get("cms", {}).get(
        "pictures_products", []
    )
    print("Imagens:", len(pictures))

print("\n========== DEPOIMENTOS ==========")

print("Total:", len(testimonials))

for item in testimonials[:10]:
    print(
        item.get("name"),
        "-",
        item.get("short_description")
    )
