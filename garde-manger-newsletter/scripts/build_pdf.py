"""Exporte un numéro HTML en PDF A4, contrôle la mise en page et fixe le titre.

Usage : python3 build_pdf.py <entree.html> <sortie.pdf> "<titre du PDF>"
"""
import sys
from pathlib import Path

import pikepdf
from playwright.sync_api import sync_playwright

MEASURE_JS = """() => [...document.querySelectorAll('.page')].map((s, i) => {
  const f = s.querySelector('.footer');
  const limit = f ? f.getBoundingClientRect().top : s.getBoundingClientRect().bottom;
  let bottom = 0;
  for (const c of s.querySelectorAll('*')) {
    if (c.closest('.footer')) continue;
    const r = c.getBoundingClientRect();
    if (r.height > 0) bottom = Math.max(bottom, r.bottom);
  }
  return [i + 1, Math.round(limit - bottom)];
})"""


def main(html_path: str, pdf_path: str, title: str) -> None:
    html = Path(html_path).resolve()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(html.as_uri(), wait_until="networkidle")
        page.wait_for_timeout(500)
        gaps = page.evaluate(MEASURE_JS)
        print("Espace libre au-dessus du pied de page (px, par page) :", gaps)
        for num, gap in gaps:
            if gap < 0:
                print(f"  ATTENTION page {num} : le contenu déborde sur le pied de page")
            elif gap > 150:
                print(f"  Page {num} : beaucoup d'espace vide, à remplir utilement")
        page.pdf(path=pdf_path, format="A4", print_background=True,
                 margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
                 prefer_css_page_size=True)
        browser.close()

    pdf = pikepdf.open(pdf_path, allow_overwriting_input=True)
    with pdf.open_metadata() as meta:
        meta["dc:title"] = title
    pdf.docinfo["/Title"] = title
    pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
    pdf.save(pdf_path)
    print(f"{len(pdf.pages)} pages, titre : {title}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
