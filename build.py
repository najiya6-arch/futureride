from html import escape
import os
from pathlib import Path
import shutil


ROOT = Path(__file__).parent
SOURCE = ROOT / "site"
OUTPUT = ROOT / "dist"
SALES_EMAIL = os.environ.get("FUTURE_RIDE_EMAIL", "sales@futureride.example")

PRODUCTS = [
    {
        "name": "ENOVA",
        "tagline": "The everyday original.",
        "description": "A thoughtful electric ride for the routes you take most.",
        "color": "#d2ed6d",
        "tone": "lime",
        "number": "01",
    },
    {
        "name": "EMAX",
        "tagline": "More room to roam.",
        "description": "Made for longer days, open roads, and taking the scenic way.",
        "color": "#f18b62",
        "tone": "coral",
        "number": "02",
    },
    {
        "name": "ELITE",
        "tagline": "A sharper kind of ride.",
        "description": "Considered details and a composed feel for every new mile.",
        "color": "#85d5c2",
        "tone": "mint",
        "number": "03",
    },
    {
        "name": "EGO",
        "tagline": "Go your own way.",
        "description": "A little more character for wherever the day takes you.",
        "color": "#f3c76e",
        "tone": "gold",
        "number": "04",
    },
]


def product_card(product):
    name = escape(product["name"])
    tone = escape(product["tone"])
    color = escape(product["color"])
    number = escape(product["number"])
    image_path = SOURCE / "assets" / f"{name.lower()}.jpg"
    visual = (
        f'<img class="model-photo" src="assets/{name.lower()}.jpg" alt="Future Ride {name} electric bike">'
        if image_path.is_file()
        else f'''<svg class="bike-art" viewBox="0 0 520 300" role="img" focusable="false">
      <circle cx="128" cy="218" r="68" fill="none" stroke="#1c211d" stroke-width="8" />
      <circle cx="395" cy="218" r="68" fill="none" stroke="#1c211d" stroke-width="8" />
      <circle cx="128" cy="218" r="6" fill="#1c211d" />
      <circle cx="395" cy="218" r="6" fill="#1c211d" />
      <path d="M128 218 205 218 265 133 332 218 128 218 218 218 264 133 335 133 395 218" fill="none" stroke="#1c211d" stroke-linecap="round" stroke-linejoin="round" stroke-width="9" />
      <path d="M252 127h54q15 0 19 14l10 34h-85l-13-25q-8-15 4-23z" fill="{color}" stroke="#1c211d" stroke-width="6" />
      <path d="M242 124h55M326 125l18-16h28" fill="none" stroke="#1c211d" stroke-linecap="round" stroke-width="8" />
      <path d="M188 207q30-18 59 0" fill="none" stroke="#1c211d" stroke-linecap="round" stroke-width="5" />
      <path d="M108 143h42" fill="none" stroke="#1c211d" stroke-linecap="round" stroke-width="8" />
    </svg>'''
        )
    return f'''<article class="model-card model-card--{tone}">
  <div class="model-art" aria-hidden="true">
    <span class="model-number">{number} / 04</span>
    {visual}
    <span class="art-caption">FUTURE, IN MOTION</span>
  </div>
  <div class="model-copy">
    <div><p class="model-kicker">ELECTRIC / {number}</p><h3>{name}</h3><p class="model-tagline">{escape(product['tagline'])}</p></div>
    <button class="text-link enquire-button" type="button" data-model="{name}" aria-label="Enquire about {name}">Meet {name}<span aria-hidden="true">↗</span></button>
    <p class="model-description">{escape(product['description'])}</p>
  </div>
</article>'''


def build():
    OUTPUT.mkdir(exist_ok=True)
    template = (SOURCE / "index.html").read_text(encoding="utf-8")
    marker = "<!-- PRODUCT_CARDS -->"
    if template.count(marker) != 1:
        raise ValueError(f"Expected exactly one {marker} marker in site/index.html")

    page = template.replace(marker, "\n".join(product_card(product) for product in PRODUCTS))
    page = page.replace("{{SALES_EMAIL}}", escape(SALES_EMAIL))
    (OUTPUT / "index.html").write_text(page, encoding="utf-8")
    for filename in ("styles.css", "app.js"):
        shutil.copy2(SOURCE / filename, OUTPUT / filename)
    asset_dir = SOURCE / "assets"
    if asset_dir.is_dir():
        shutil.copytree(asset_dir, OUTPUT / "assets", dirs_exist_ok=True)
    print(f"Built {len(PRODUCTS)} models into {OUTPUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    build()