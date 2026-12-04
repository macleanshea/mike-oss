# Project Lighthouse exercise pack

Fictional deal documents for learning Mike hands-on: a draft NDA, a
negotiation playbook, a letter of intent, a research memo, a revenue schedule
and an eight-contract data room. Every party and person is invented, and
several documents contain deliberate problems to find.

- `site/` is a static page with download links; it is deployed as its own
  Vercel project with `exercise-pack/site` as the root directory.
- `generator/build_pack.py` regenerates `site/files/` from the text in
  `generator/content_*.py`. It needs python-docx, openpyxl, Pillow, LibreOffice
  and pdftoppm.
