
import glob
import re

patterns = [
    "/api/app/v1/home/banners",
    "/api/app/v1/products",
    "/api/app/v1/testimonials",
    "/api/settings",
    "super_ita_2027",
    "testimonial-bg"
]

for filename in glob.glob("_nuxt/*.js"):
    with open(filename, encoding="utf-8") as file:
        content = file.read()

    for pattern in patterns:
        positions = [
            match.start()
            for match in re.finditer(re.escape(pattern), content)
        ]

        for position in positions:
            start = max(0, position - 350)
            end = min(len(content), position + 650)

            print("\n" + "=" * 70)
            print("ARQUIVO:", filename)
            print("REFERÊNCIA:", pattern)
            print(content[start:end])
