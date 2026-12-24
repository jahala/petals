# Brand families: an umbrella and its products

A brand is one flat `.brand/`, or a family: an umbrella brand whose products each add a layer.

- **The umbrella** holds what every product shares: palette, type, layout, surface, voice and the organisation's identity. It lives in `.brand/*.md`.
- **A product layer** holds only the product's differences: its accent, mark, tagline and terminology. It lives in `.brand/products/<product>/`; the forms are in `templates/products/`. Never copy an umbrella value down. A missing file means the product changes nothing there.

**Which layer applies.** `petals check` takes the product from `--product <name>`, then from `product:` in `.petalsrc`, then the only layer there is. `-` in either place means the umbrella alone. When a brand has several layers and nothing names one, `petals check` stops and asks. The gate and the git hooks judge by the umbrella then, and say so. The report's first lines name the product and where it came from.

**Product accents.** The umbrella's Product Accents table in `colors.md` gives each product its colour. Using another product's accent is a warning that names its owner. Two products may share one accent, and then either may use it.

**The mark** of a product is `products/<product>/assets/<product>-mark.svg`. `petals marks` holds every mark to the drawing rules in `DESIGN.md` and derives the night files.
