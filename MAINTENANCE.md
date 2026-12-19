# Profile README maintenance

This folder is ready for the public GitHub profile repository `SalvadorAndrade/SalvadorAndrade`.

- `README.md` is the English landing page, displayed on the GitHub profile.
- `README.es.md` is the Spanish alternative.
- `assets/` contains original local SVG graphics, with dark/light and English/Spanish variants.
- `scripts/generate_assets.py` regenerates the assets using only Python 3's standard library.

To update a project card or the hero, edit the relevant language or project data in the generator, then run:

    python3 scripts/generate_assets.py

Commit the generated assets together with any README updates. No external image services, access tokens or automated jobs are required. The native GitHub profile already displays its contribution activity separately. Career figures are the owner's historical experience highlights; review them for accuracy before publishing or updating.
