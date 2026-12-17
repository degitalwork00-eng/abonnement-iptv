# Abonnement IPTV — site France (fr-FR), mode big

Site statique généré en Python. Skill : iptv-website-master (images : iptv-image-library).

## Règles
- Ne jamais modifier le HTML généré à la main. Modifier `site-config.json`, `content/pages/*.html`, `assets/site.css`, `assets/site.js` ou `tools/build.py`, puis lancer `python3 tools/build.py` et `python3 tools/check.py`.
- Domaine : https://meilleuriptvtv.live (apex principal, connecté à Vercel le 16 déc. 2026). `base_url` dans `site-config.json`. Redirections 301 dans `vercel.json` : www.meilleuriptvtv.live et abonnement-iptv.vercel.app → apex, chemin conservé.
- Mapping validé : `keywords.csv` (un mot-clé = une page). Exclusions : `keywords-exclusions.csv`.
- Focus keyword max 5 fois dans le texte visible (hors header/footer), vérifié par `tools/check.py`.
- Articles de blog : pas de FAQ. Pages normales : 3 FAQ liées au focus.
- Avis : max 3, uniquement les vrais avis de Walid (Jimmy, Ahmad, Angeline).
- Prix, chiffres, paiement, remboursement, adresse légale : modèle universel fixe (voir skill). Ne rien inventer.

## Contenu des pages
Chaque fichier `content/pages/*.html` commence par un bloc `<!--meta {json} -->` (url, title, description, h1, lead, focus, faq…), suivi du corps avec des shortcodes :
`{{pricing_home}}`, `{{pricing_full}}`, `{{best_price}}`, `{{trial_band}}`, `{{reviews}}`, `{{faq}}`, `{{cards:/url/,/url/}}`, `{{guides_list}}`, `{{blog_list}}`, `{{img:slot}}`, `{{walink:info}}`, `{{ui:icon}}`, `{{bi:whatsapp}}`, `{{pay_icons}}`, `{{wa_display}}`, `{channels}`, `{vod}`, `{uptime}`.

## Images
Bibliothèque : iptv-image-library (PC de Walid). Images utilisées ici : IPTV-HERO-D-0001, 0002, 0003, 0005, 0006, 0007, IPTV-INSTALL-0001, 0003, 0004, IPTV-TRUST-0002, IPTV-BLOG-0007, IPTV-DEVICE-0005, 0006, 0014 (voir `site-config.json` → `images`). Ne pas les réutiliser sur un autre site.
