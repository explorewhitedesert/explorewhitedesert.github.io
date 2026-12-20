# Plan: the English slugs inside the translated folders

Prepared 20 December 2026. Nothing here is live. Approve it with one word and it runs as written.

## What this changes

Pages like `/de/white-desert-from-luxor/` sit in the German section but carry an English slug, so the section stops looking German in the address bar and in search results. Each gets a slug in its own language, and the old address stays alive as a permanent redirect, so no link and no search result breaks.

## Scope, measured on the built site today

- **142 pages** in 13 languages.
- The teardown called it 91. Mine is 142 because I include the guide and blog pages inside each language (`/de/guides/cairo-travel-guide-white-desert/` and the like). Top-level pages only is 73; the table below is the same either way, minus the rows under `guides/` and `blog/`.
- Untouched: `book`, `tours`, `guides`, `faq`, `booking-policy`, `tour-types`, `destination`, and the words `press`, `reviews`, `gallery`, `contact`, `about`, which read the same in most of these languages and are already indexed that way.

## The order it runs in, so nothing 404s mid-way

1. **Copy first.** Each new slug is created as a real page with the same content, its canonical and its hreflang pointing at the new URL. Old and new both serve while the locale is being changed.
2. **Redirect the old URL** with the stub pattern the site already uses for moved pages: canonical to the new URL, a meta refresh, and a visible link. It stays forever.
3. **Internal links** to the new URLs: nav, footer, hub pages, guides index, in-text links.
4. **hreflang** across all languages in the same commit, so no alternate points at a redirect.
5. **Sitemap** entry swapped old for new in the same commit, so the sitemap never lists a redirect.
6. **Verify before the next locale:** zero broken internal links, zero indexable pages outside the sitemap, every old URL resolves through its stub to the new page, every new page returns 200 with a self-canonical.
7. **One locale per commit**, smallest first, so any problem is one commit wide.

Order by size: ar (1), sv (5), da (6), nl (6), pl (7), ru (10), pt (11), it (15), ja (15), de (16), fr (16), es (17), ko (17).

## Time and risk

- Small locales (ar, sv, da, nl, pl) are about ten minutes each once the pattern is set. The large ones (de, fr, es, ko) are about twenty. Whole job, one sitting, roughly three hours including verification.
- The risk is not the redirect, it is hreflang: a cluster that half-points at old URLs is worse than leaving the slugs alone. That is why hreflang moves in the same commit as the locale, and why the verification step comes before the next locale.
- Search Console will show the old URLs as "Page with redirect" for a few weeks. That is the expected state, not a fault.

## The mapping

### ar, 1 page

| old path | new path | redirect |
| --- | --- | --- |
| `/ar/white-desert-camping-december-6/` | `/ar/al-sahra-al-bayda-takhyeem-6-daysambir/` | 301 `/ar/white-desert-camping-december-6/` to `/ar/al-sahra-al-bayda-takhyeem-6-daysambir/` |

### sv, 5 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/sv/white-desert-from-alexandria/` | `/sv/vita-oknen-fran-alexandria/` | 301 `/sv/white-desert-from-alexandria/` to `/sv/vita-oknen-fran-alexandria/` |
| `/sv/white-desert-from-cairo-hotels/` | `/sv/vita-oknen-hotell-i-kairo/` | 301 `/sv/white-desert-from-cairo-hotels/` to `/sv/vita-oknen-hotell-i-kairo/` |
| `/sv/white-desert-from-hurghada/` | `/sv/vita-oknen-fran-hurghada/` | 301 `/sv/white-desert-from-hurghada/` to `/sv/vita-oknen-fran-hurghada/` |
| `/sv/white-desert-from-luxor/` | `/sv/vita-oknen-fran-luxor/` | 301 `/sv/white-desert-from-luxor/` to `/sv/vita-oknen-fran-luxor/` |
| `/sv/white-desert-from-sharm-el-sheikh/` | `/sv/vita-oknen-fran-sharm-el-sheikh/` | 301 `/sv/white-desert-from-sharm-el-sheikh/` to `/sv/vita-oknen-fran-sharm-el-sheikh/` |

### da, 6 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/da/blog/white-desert-rock-formations/` | `/da/blog/klippeformationer/` | 301 `/da/blog/white-desert-rock-formations/` to `/da/blog/klippeformationer/` |
| `/da/white-desert-from-alexandria/` | `/da/hvide-orken-fra-alexandria/` | 301 `/da/white-desert-from-alexandria/` to `/da/hvide-orken-fra-alexandria/` |
| `/da/white-desert-from-cairo-hotels/` | `/da/hvide-orken-hoteller-i-kairo/` | 301 `/da/white-desert-from-cairo-hotels/` to `/da/hvide-orken-hoteller-i-kairo/` |
| `/da/white-desert-from-hurghada/` | `/da/hvide-orken-fra-hurghada/` | 301 `/da/white-desert-from-hurghada/` to `/da/hvide-orken-fra-hurghada/` |
| `/da/white-desert-from-luxor/` | `/da/hvide-orken-fra-luxor/` | 301 `/da/white-desert-from-luxor/` to `/da/hvide-orken-fra-luxor/` |
| `/da/white-desert-from-sharm-el-sheikh/` | `/da/hvide-orken-fra-sharm-el-sheikh/` | 301 `/da/white-desert-from-sharm-el-sheikh/` to `/da/hvide-orken-fra-sharm-el-sheikh/` |

### nl, 6 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/nl/blog/white-desert-rock-formations/` | `/nl/blog/rotsformaties/` | 301 `/nl/blog/white-desert-rock-formations/` to `/nl/blog/rotsformaties/` |
| `/nl/white-desert-from-alexandria/` | `/nl/witte-woestijn-vanaf-alexandrie/` | 301 `/nl/white-desert-from-alexandria/` to `/nl/witte-woestijn-vanaf-alexandrie/` |
| `/nl/white-desert-from-cairo-hotels/` | `/nl/witte-woestijn-hotels-in-cairo/` | 301 `/nl/white-desert-from-cairo-hotels/` to `/nl/witte-woestijn-hotels-in-cairo/` |
| `/nl/white-desert-from-hurghada/` | `/nl/witte-woestijn-vanaf-hurghada/` | 301 `/nl/white-desert-from-hurghada/` to `/nl/witte-woestijn-vanaf-hurghada/` |
| `/nl/white-desert-from-luxor/` | `/nl/witte-woestijn-vanaf-luxor/` | 301 `/nl/white-desert-from-luxor/` to `/nl/witte-woestijn-vanaf-luxor/` |
| `/nl/white-desert-from-sharm-el-sheikh/` | `/nl/witte-woestijn-vanaf-sharm-el-sheikh/` | 301 `/nl/white-desert-from-sharm-el-sheikh/` to `/nl/witte-woestijn-vanaf-sharm-el-sheikh/` |

### pl, 7 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/pl/blog/white-desert-rock-formations/` | `/pl/blog/formacje-skalne/` | 301 `/pl/blog/white-desert-rock-formations/` to `/pl/blog/formacje-skalne/` |
| `/pl/white-desert-camping-december-6/` | `/pl/biala-pustynia-camping-6-grudnia/` | 301 `/pl/white-desert-camping-december-6/` to `/pl/biala-pustynia-camping-6-grudnia/` |
| `/pl/white-desert-from-alexandria/` | `/pl/biala-pustynia-z-aleksandria/` | 301 `/pl/white-desert-from-alexandria/` to `/pl/biala-pustynia-z-aleksandria/` |
| `/pl/white-desert-from-cairo-hotels/` | `/pl/biala-pustynia-hotele-w-kairze/` | 301 `/pl/white-desert-from-cairo-hotels/` to `/pl/biala-pustynia-hotele-w-kairze/` |
| `/pl/white-desert-from-hurghada/` | `/pl/biala-pustynia-z-hurghada/` | 301 `/pl/white-desert-from-hurghada/` to `/pl/biala-pustynia-z-hurghada/` |
| `/pl/white-desert-from-luxor/` | `/pl/biala-pustynia-z-luksor/` | 301 `/pl/white-desert-from-luxor/` to `/pl/biala-pustynia-z-luksor/` |
| `/pl/white-desert-from-sharm-el-sheikh/` | `/pl/biala-pustynia-z-sharm-el-sheikh/` | 301 `/pl/white-desert-from-sharm-el-sheikh/` to `/pl/biala-pustynia-z-sharm-el-sheikh/` |

### ru, 10 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/ru/christmas/` | `/ru/rozhdestvo/` | 301 `/ru/christmas/` to `/ru/rozhdestvo/` |
| `/ru/guides/cairo-travel-guide-white-desert/` | `/ru/guides/putevoditel-po-kairu-belaya-pustynya/` | 301 `/ru/guides/cairo-travel-guide-white-desert/` to `/ru/guides/putevoditel-po-kairu-belaya-pustynya/` |
| `/ru/guides/egyptian-museum-grand-egyptian-museum-white-desert/` | `/ru/guides/egipetskij-muzej-gem-belaya-pustynya/` | 301 `/ru/guides/egyptian-museum-grand-egyptian-museum-white-desert/` to `/ru/guides/egipetskij-muzej-gem-belaya-pustynya/` |
| `/ru/guides/giza-pyramids-visit-white-desert/` | `/ru/guides/piramidy-gizy-belaya-pustynya/` | 301 `/ru/guides/giza-pyramids-visit-white-desert/` to `/ru/guides/piramidy-gizy-belaya-pustynya/` |
| `/ru/guides/hurghada-travel-guide-white-desert/` | `/ru/guides/putevoditel-hurghada-belaya-pustynya/` | 301 `/ru/guides/hurghada-travel-guide-white-desert/` to `/ru/guides/putevoditel-hurghada-belaya-pustynya/` |
| `/ru/guides/luxor-travel-guide-white-desert/` | `/ru/guides/putevoditel-luksor-belaya-pustynya/` | 301 `/ru/guides/luxor-travel-guide-white-desert/` to `/ru/guides/putevoditel-luksor-belaya-pustynya/` |
| `/ru/guides/pyramids-and-white-desert-egypt-itinerary/` | `/ru/guides/piramidy-i-belaya-pustynya-4-dnya/` | 301 `/ru/guides/pyramids-and-white-desert-egypt-itinerary/` to `/ru/guides/piramidy-i-belaya-pustynya-4-dnya/` |
| `/ru/nye/` | `/ru/novyj-god/` | 301 `/ru/nye/` to `/ru/novyj-god/` |
| `/ru/orthodox-christmas/` | `/ru/pravoslavnoe-rozhdestvo/` | 301 `/ru/orthodox-christmas/` to `/ru/pravoslavnoe-rozhdestvo/` |
| `/ru/valentines/` | `/ru/den-valentina/` | 301 `/ru/valentines/` to `/ru/den-valentina/` |

### pt, 11 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/pt/christmas/` | `/pt/natal/` | 301 `/pt/christmas/` to `/pt/natal/` |
| `/pt/guides/cairo-travel-guide-white-desert/` | `/pt/guides/guia-de-viagem-cairo-deserto-branco/` | 301 `/pt/guides/cairo-travel-guide-white-desert/` to `/pt/guides/guia-de-viagem-cairo-deserto-branco/` |
| `/pt/guides/egyptian-museum-grand-egyptian-museum-white-desert/` | `/pt/guides/museu-egipcio-gem-deserto-branco/` | 301 `/pt/guides/egyptian-museum-grand-egyptian-museum-white-desert/` to `/pt/guides/museu-egipcio-gem-deserto-branco/` |
| `/pt/guides/farafra-vs-bahariya-oasis/` | `/pt/guides/farafra-ou-bahariya/` | 301 `/pt/guides/farafra-vs-bahariya-oasis/` to `/pt/guides/farafra-ou-bahariya/` |
| `/pt/guides/giza-pyramids-visit-white-desert/` | `/pt/guides/piramides-de-gize-deserto-branco/` | 301 `/pt/guides/giza-pyramids-visit-white-desert/` to `/pt/guides/piramides-de-gize-deserto-branco/` |
| `/pt/guides/hurghada-travel-guide-white-desert/` | `/pt/guides/guia-hurghada-deserto-branco/` | 301 `/pt/guides/hurghada-travel-guide-white-desert/` to `/pt/guides/guia-hurghada-deserto-branco/` |
| `/pt/guides/luxor-travel-guide-white-desert/` | `/pt/guides/guia-luxor-deserto-branco/` | 301 `/pt/guides/luxor-travel-guide-white-desert/` to `/pt/guides/guia-luxor-deserto-branco/` |
| `/pt/guides/pyramids-and-white-desert-egypt-itinerary/` | `/pt/guides/piramides-e-deserto-branco-4-dias/` | 301 `/pt/guides/pyramids-and-white-desert-egypt-itinerary/` to `/pt/guides/piramides-e-deserto-branco-4-dias/` |
| `/pt/nye/` | `/pt/ano-novo/` | 301 `/pt/nye/` to `/pt/ano-novo/` |
| `/pt/valentines/` | `/pt/dia-dos-namorados/` | 301 `/pt/valentines/` to `/pt/dia-dos-namorados/` |
| `/pt/white-desert-camping-december-6/` | `/pt/deserto-branco-camping-6-dezembro/` | 301 `/pt/white-desert-camping-december-6/` to `/pt/deserto-branco-camping-6-dezembro/` |

### it, 15 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/it/christmas/` | `/it/natale/` | 301 `/it/christmas/` to `/it/natale/` |
| `/it/guides/cairo-travel-guide-white-desert/` | `/it/guides/guida-di-viaggio-il-cairo-deserto-bianco/` | 301 `/it/guides/cairo-travel-guide-white-desert/` to `/it/guides/guida-di-viaggio-il-cairo-deserto-bianco/` |
| `/it/guides/egyptian-museum-grand-egyptian-museum-white-desert/` | `/it/guides/museo-egizio-gem-deserto-bianco/` | 301 `/it/guides/egyptian-museum-grand-egyptian-museum-white-desert/` to `/it/guides/museo-egizio-gem-deserto-bianco/` |
| `/it/guides/giza-pyramids-visit-white-desert/` | `/it/guides/piramidi-di-giza-deserto-bianco/` | 301 `/it/guides/giza-pyramids-visit-white-desert/` to `/it/guides/piramidi-di-giza-deserto-bianco/` |
| `/it/guides/hurghada-travel-guide-white-desert/` | `/it/guides/guida-hurghada-deserto-bianco/` | 301 `/it/guides/hurghada-travel-guide-white-desert/` to `/it/guides/guida-hurghada-deserto-bianco/` |
| `/it/guides/luxor-travel-guide-white-desert/` | `/it/guides/guida-luxor-deserto-bianco/` | 301 `/it/guides/luxor-travel-guide-white-desert/` to `/it/guides/guida-luxor-deserto-bianco/` |
| `/it/guides/pyramids-and-white-desert-egypt-itinerary/` | `/it/guides/piramidi-e-deserto-bianco-4-giorni/` | 301 `/it/guides/pyramids-and-white-desert-egypt-itinerary/` to `/it/guides/piramidi-e-deserto-bianco-4-giorni/` |
| `/it/nye/` | `/it/capodanno/` | 301 `/it/nye/` to `/it/capodanno/` |
| `/it/valentines/` | `/it/san-valentino/` | 301 `/it/valentines/` to `/it/san-valentino/` |
| `/it/white-desert-camping-december-6/` | `/it/deserto-bianco-camping-6-dicembre/` | 301 `/it/white-desert-camping-december-6/` to `/it/deserto-bianco-camping-6-dicembre/` |
| `/it/white-desert-from-alexandria/` | `/it/deserto-bianco-da-alessandria/` | 301 `/it/white-desert-from-alexandria/` to `/it/deserto-bianco-da-alessandria/` |
| `/it/white-desert-from-cairo-hotels/` | `/it/deserto-bianco-hotel-al-cairo/` | 301 `/it/white-desert-from-cairo-hotels/` to `/it/deserto-bianco-hotel-al-cairo/` |
| `/it/white-desert-from-hurghada/` | `/it/deserto-bianco-da-hurghada/` | 301 `/it/white-desert-from-hurghada/` to `/it/deserto-bianco-da-hurghada/` |
| `/it/white-desert-from-luxor/` | `/it/deserto-bianco-da-luxor/` | 301 `/it/white-desert-from-luxor/` to `/it/deserto-bianco-da-luxor/` |
| `/it/white-desert-from-sharm-el-sheikh/` | `/it/deserto-bianco-da-sharm-el-sheikh/` | 301 `/it/white-desert-from-sharm-el-sheikh/` to `/it/deserto-bianco-da-sharm-el-sheikh/` |

### ja, 15 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/ja/christmas/` | `/ja/kurisumasu/` | 301 `/ja/christmas/` to `/ja/kurisumasu/` |
| `/ja/guides/bahariya-oasis-guide/` | `/ja/guides/bahariya-oashisu-gaido/` | 301 `/ja/guides/bahariya-oasis-guide/` to `/ja/guides/bahariya-oashisu-gaido/` |
| `/ja/guides/cairo-travel-guide-white-desert/` | `/ja/guides/kairo-ryokou-gaido-hakusabaku/` | 301 `/ja/guides/cairo-travel-guide-white-desert/` to `/ja/guides/kairo-ryokou-gaido-hakusabaku/` |
| `/ja/guides/egyptian-museum-grand-egyptian-museum-white-desert/` | `/ja/guides/ejiputo-hakubutsukan-gem-hakusabaku/` | 301 `/ja/guides/egyptian-museum-grand-egyptian-museum-white-desert/` to `/ja/guides/ejiputo-hakubutsukan-gem-hakusabaku/` |
| `/ja/guides/farafra-vs-bahariya-oasis/` | `/ja/guides/farafura-to-bahariya/` | 301 `/ja/guides/farafra-vs-bahariya-oasis/` to `/ja/guides/farafura-to-bahariya/` |
| `/ja/guides/giza-pyramids-visit-white-desert/` | `/ja/guides/giza-no-piramiddo-hakusabaku/` | 301 `/ja/guides/giza-pyramids-visit-white-desert/` to `/ja/guides/giza-no-piramiddo-hakusabaku/` |
| `/ja/guides/hurghada-travel-guide-white-desert/` | `/ja/guides/hurugada-gaido-hakusabaku/` | 301 `/ja/guides/hurghada-travel-guide-white-desert/` to `/ja/guides/hurugada-gaido-hakusabaku/` |
| `/ja/guides/luxor-travel-guide-white-desert/` | `/ja/guides/rukusoru-gaido-hakusabaku/` | 301 `/ja/guides/luxor-travel-guide-white-desert/` to `/ja/guides/rukusoru-gaido-hakusabaku/` |
| `/ja/guides/pyramids-and-white-desert-egypt-itinerary/` | `/ja/guides/piramiddo-to-hakusabaku-4nichi/` | 301 `/ja/guides/pyramids-and-white-desert-egypt-itinerary/` to `/ja/guides/piramiddo-to-hakusabaku-4nichi/` |
| `/ja/guides/what-to-wear-white-desert-winter/` | `/ja/guides/hakusabaku-fuyu-fukusou/` | 301 `/ja/guides/what-to-wear-white-desert-winter/` to `/ja/guides/hakusabaku-fuyu-fukusou/` |
| `/ja/guides/white-desert-photography-guide/` | `/ja/guides/hakusabaku-satsuei-gaido/` | 301 `/ja/guides/white-desert-photography-guide/` to `/ja/guides/hakusabaku-satsuei-gaido/` |
| `/ja/guides/white-desert-weather-by-month/` | `/ja/guides/hakusabaku-kikou-tsuki/` | 301 `/ja/guides/white-desert-weather-by-month/` to `/ja/guides/hakusabaku-kikou-tsuki/` |
| `/ja/guides/white-desert-wildlife-animals/` | `/ja/guides/hakusabaku-doubutsu/` | 301 `/ja/guides/white-desert-wildlife-animals/` to `/ja/guides/hakusabaku-doubutsu/` |
| `/ja/nye/` | `/ja/nengasu/` | 301 `/ja/nye/` to `/ja/nengasu/` |
| `/ja/valentines/` | `/ja/barentain-de/` | 301 `/ja/valentines/` to `/ja/barentain-de/` |

### de, 16 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/de/blog/white-desert-rock-formations/` | `/de/blog/felsformationen/` | 301 `/de/blog/white-desert-rock-formations/` to `/de/blog/felsformationen/` |
| `/de/christmas/` | `/de/weihnachten/` | 301 `/de/christmas/` to `/de/weihnachten/` |
| `/de/guides/cairo-travel-guide-white-desert/` | `/de/guides/kairo-reisefuehrer-weisse-wueste/` | 301 `/de/guides/cairo-travel-guide-white-desert/` to `/de/guides/kairo-reisefuehrer-weisse-wueste/` |
| `/de/guides/egyptian-museum-grand-egyptian-museum-white-desert/` | `/de/guides/aegyptisches-museum-gem-weisse-wueste/` | 301 `/de/guides/egyptian-museum-grand-egyptian-museum-white-desert/` to `/de/guides/aegyptisches-museum-gem-weisse-wueste/` |
| `/de/guides/giza-pyramids-visit-white-desert/` | `/de/guides/gizeh-pyramiden-weisse-wueste/` | 301 `/de/guides/giza-pyramids-visit-white-desert/` to `/de/guides/gizeh-pyramiden-weisse-wueste/` |
| `/de/guides/hurghada-travel-guide-white-desert/` | `/de/guides/hurghada-reisefuehrer-weisse-wueste/` | 301 `/de/guides/hurghada-travel-guide-white-desert/` to `/de/guides/hurghada-reisefuehrer-weisse-wueste/` |
| `/de/guides/luxor-travel-guide-white-desert/` | `/de/guides/luxor-reisefuehrer-weisse-wueste/` | 301 `/de/guides/luxor-travel-guide-white-desert/` to `/de/guides/luxor-reisefuehrer-weisse-wueste/` |
| `/de/guides/pyramids-and-white-desert-egypt-itinerary/` | `/de/guides/pyramiden-und-weisse-wueste-4-tage/` | 301 `/de/guides/pyramids-and-white-desert-egypt-itinerary/` to `/de/guides/pyramiden-und-weisse-wueste-4-tage/` |
| `/de/nye/` | `/de/silvester/` | 301 `/de/nye/` to `/de/silvester/` |
| `/de/valentines/` | `/de/valentinstag/` | 301 `/de/valentines/` to `/de/valentinstag/` |
| `/de/white-desert-camping-december-6/` | `/de/weisse-wueste-camping-6-dezember/` | 301 `/de/white-desert-camping-december-6/` to `/de/weisse-wueste-camping-6-dezember/` |
| `/de/white-desert-from-alexandria/` | `/de/weisse-wueste-ab-alexandria/` | 301 `/de/white-desert-from-alexandria/` to `/de/weisse-wueste-ab-alexandria/` |
| `/de/white-desert-from-cairo-hotels/` | `/de/weisse-wueste-hotels-in-kairo/` | 301 `/de/white-desert-from-cairo-hotels/` to `/de/weisse-wueste-hotels-in-kairo/` |
| `/de/white-desert-from-hurghada/` | `/de/weisse-wueste-ab-hurghada/` | 301 `/de/white-desert-from-hurghada/` to `/de/weisse-wueste-ab-hurghada/` |
| `/de/white-desert-from-luxor/` | `/de/weisse-wueste-ab-luxor/` | 301 `/de/white-desert-from-luxor/` to `/de/weisse-wueste-ab-luxor/` |
| `/de/white-desert-from-sharm-el-sheikh/` | `/de/weisse-wueste-ab-sharm-el-sheikh/` | 301 `/de/white-desert-from-sharm-el-sheikh/` to `/de/weisse-wueste-ab-sharm-el-sheikh/` |

### fr, 16 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/fr/christmas/` | `/fr/noel/` | 301 `/fr/christmas/` to `/fr/noel/` |
| `/fr/guides/cairo-travel-guide-white-desert/` | `/fr/guides/guide-voyage-le-caire-desert-blanc/` | 301 `/fr/guides/cairo-travel-guide-white-desert/` to `/fr/guides/guide-voyage-le-caire-desert-blanc/` |
| `/fr/guides/egyptian-museum-grand-egyptian-museum-white-desert/` | `/fr/guides/musee-egyptien-gem-desert-blanc/` | 301 `/fr/guides/egyptian-museum-grand-egyptian-museum-white-desert/` to `/fr/guides/musee-egyptien-gem-desert-blanc/` |
| `/fr/guides/farafra-vs-bahariya-oasis/` | `/fr/guides/farafra-ou-bahariya/` | 301 `/fr/guides/farafra-vs-bahariya-oasis/` to `/fr/guides/farafra-ou-bahariya/` |
| `/fr/guides/giza-pyramids-visit-white-desert/` | `/fr/guides/pyramides-de-gize-desert-blanc/` | 301 `/fr/guides/giza-pyramids-visit-white-desert/` to `/fr/guides/pyramides-de-gize-desert-blanc/` |
| `/fr/guides/hurghada-travel-guide-white-desert/` | `/fr/guides/guide-hurghada-desert-blanc/` | 301 `/fr/guides/hurghada-travel-guide-white-desert/` to `/fr/guides/guide-hurghada-desert-blanc/` |
| `/fr/guides/luxor-travel-guide-white-desert/` | `/fr/guides/guide-louxor-desert-blanc/` | 301 `/fr/guides/luxor-travel-guide-white-desert/` to `/fr/guides/guide-louxor-desert-blanc/` |
| `/fr/guides/pyramids-and-white-desert-egypt-itinerary/` | `/fr/guides/pyramides-et-desert-blanc-4-jours/` | 301 `/fr/guides/pyramids-and-white-desert-egypt-itinerary/` to `/fr/guides/pyramides-et-desert-blanc-4-jours/` |
| `/fr/nye/` | `/fr/nouvel-an/` | 301 `/fr/nye/` to `/fr/nouvel-an/` |
| `/fr/valentines/` | `/fr/saint-valentin/` | 301 `/fr/valentines/` to `/fr/saint-valentin/` |
| `/fr/white-desert-camping-december-6/` | `/fr/desert-blanc-camping-6-decembre/` | 301 `/fr/white-desert-camping-december-6/` to `/fr/desert-blanc-camping-6-decembre/` |
| `/fr/white-desert-from-alexandria/` | `/fr/desert-blanc-depuis-alexandrie/` | 301 `/fr/white-desert-from-alexandria/` to `/fr/desert-blanc-depuis-alexandrie/` |
| `/fr/white-desert-from-cairo-hotels/` | `/fr/desert-blanc-hotels-au-caire/` | 301 `/fr/white-desert-from-cairo-hotels/` to `/fr/desert-blanc-hotels-au-caire/` |
| `/fr/white-desert-from-hurghada/` | `/fr/desert-blanc-depuis-hurghada/` | 301 `/fr/white-desert-from-hurghada/` to `/fr/desert-blanc-depuis-hurghada/` |
| `/fr/white-desert-from-luxor/` | `/fr/desert-blanc-depuis-louxor/` | 301 `/fr/white-desert-from-luxor/` to `/fr/desert-blanc-depuis-louxor/` |
| `/fr/white-desert-from-sharm-el-sheikh/` | `/fr/desert-blanc-depuis-charm-el-cheikh/` | 301 `/fr/white-desert-from-sharm-el-sheikh/` to `/fr/desert-blanc-depuis-charm-el-cheikh/` |

### es, 17 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/es/blog/white-desert-rock-formations/` | `/es/blog/formaciones-rocosas/` | 301 `/es/blog/white-desert-rock-formations/` to `/es/blog/formaciones-rocosas/` |
| `/es/christmas/` | `/es/navidad/` | 301 `/es/christmas/` to `/es/navidad/` |
| `/es/guides/cairo-travel-guide-white-desert/` | `/es/guides/guia-de-viaje-el-cairo-desierto-blanco/` | 301 `/es/guides/cairo-travel-guide-white-desert/` to `/es/guides/guia-de-viaje-el-cairo-desierto-blanco/` |
| `/es/guides/egyptian-museum-grand-egyptian-museum-white-desert/` | `/es/guides/museo-egipcio-gem-desierto-blanco/` | 301 `/es/guides/egyptian-museum-grand-egyptian-museum-white-desert/` to `/es/guides/museo-egipcio-gem-desierto-blanco/` |
| `/es/guides/farafra-vs-bahariya-oasis/` | `/es/guides/farafra-o-bahariya/` | 301 `/es/guides/farafra-vs-bahariya-oasis/` to `/es/guides/farafra-o-bahariya/` |
| `/es/guides/giza-pyramids-visit-white-desert/` | `/es/guides/piramides-de-giza-desierto-blanco/` | 301 `/es/guides/giza-pyramids-visit-white-desert/` to `/es/guides/piramides-de-giza-desierto-blanco/` |
| `/es/guides/hurghada-travel-guide-white-desert/` | `/es/guides/guia-hurgada-desierto-blanco/` | 301 `/es/guides/hurghada-travel-guide-white-desert/` to `/es/guides/guia-hurgada-desierto-blanco/` |
| `/es/guides/luxor-travel-guide-white-desert/` | `/es/guides/guia-luxor-desierto-blanco/` | 301 `/es/guides/luxor-travel-guide-white-desert/` to `/es/guides/guia-luxor-desierto-blanco/` |
| `/es/guides/pyramids-and-white-desert-egypt-itinerary/` | `/es/guides/piramides-y-desierto-blanco-4-dias/` | 301 `/es/guides/pyramids-and-white-desert-egypt-itinerary/` to `/es/guides/piramides-y-desierto-blanco-4-dias/` |
| `/es/nye/` | `/es/nochevieja/` | 301 `/es/nye/` to `/es/nochevieja/` |
| `/es/valentines/` | `/es/san-valentin/` | 301 `/es/valentines/` to `/es/san-valentin/` |
| `/es/white-desert-camping-december-6/` | `/es/desierto-blanco-camping-6-diciembre/` | 301 `/es/white-desert-camping-december-6/` to `/es/desierto-blanco-camping-6-diciembre/` |
| `/es/white-desert-from-alexandria/` | `/es/desierto-blanco-desde-alejandria/` | 301 `/es/white-desert-from-alexandria/` to `/es/desierto-blanco-desde-alejandria/` |
| `/es/white-desert-from-cairo-hotels/` | `/es/desierto-blanco-hoteles-en-el-cairo/` | 301 `/es/white-desert-from-cairo-hotels/` to `/es/desierto-blanco-hoteles-en-el-cairo/` |
| `/es/white-desert-from-hurghada/` | `/es/desierto-blanco-desde-hurgada/` | 301 `/es/white-desert-from-hurghada/` to `/es/desierto-blanco-desde-hurgada/` |
| `/es/white-desert-from-luxor/` | `/es/desierto-blanco-desde-luxor/` | 301 `/es/white-desert-from-luxor/` to `/es/desierto-blanco-desde-luxor/` |
| `/es/white-desert-from-sharm-el-sheikh/` | `/es/desierto-blanco-desde-sharm-el-sheij/` | 301 `/es/white-desert-from-sharm-el-sheikh/` to `/es/desierto-blanco-desde-sharm-el-sheij/` |

### ko, 17 pages

| old path | new path | redirect |
| --- | --- | --- |
| `/ko/blog/white-desert-rock-formations/` | `/ko/blog/amseok-hyeongseong/` | 301 `/ko/blog/white-desert-rock-formations/` to `/ko/blog/amseok-hyeongseong/` |
| `/ko/christmas/` | `/ko/keuriseumaseu/` | 301 `/ko/christmas/` to `/ko/keuriseumaseu/` |
| `/ko/guides/bahariya-oasis-guide/` | `/ko/guides/bahariya-oaseu-gaideu/` | 301 `/ko/guides/bahariya-oasis-guide/` to `/ko/guides/bahariya-oaseu-gaideu/` |
| `/ko/guides/cairo-travel-guide-white-desert/` | `/ko/guides/kairo-yeohaeng-gaideu-hayan-sagmak/` | 301 `/ko/guides/cairo-travel-guide-white-desert/` to `/ko/guides/kairo-yeohaeng-gaideu-hayan-sagmak/` |
| `/ko/guides/egyptian-museum-grand-egyptian-museum-white-desert/` | `/ko/guides/ijipteu-bangmulgwan-gem-hayan-sagmak/` | 301 `/ko/guides/egyptian-museum-grand-egyptian-museum-white-desert/` to `/ko/guides/ijipteu-bangmulgwan-gem-hayan-sagmak/` |
| `/ko/guides/farafra-vs-bahariya-oasis/` | `/ko/guides/parapeura-wa-bahariya/` | 301 `/ko/guides/farafra-vs-bahariya-oasis/` to `/ko/guides/parapeura-wa-bahariya/` |
| `/ko/guides/giza-pyramids-visit-white-desert/` | `/ko/guides/gija-piramideu-hayan-sagmak/` | 301 `/ko/guides/giza-pyramids-visit-white-desert/` to `/ko/guides/gija-piramideu-hayan-sagmak/` |
| `/ko/guides/hurghada-travel-guide-white-desert/` | `/ko/guides/hureugada-gaideu-hayan-sagmak/` | 301 `/ko/guides/hurghada-travel-guide-white-desert/` to `/ko/guides/hureugada-gaideu-hayan-sagmak/` |
| `/ko/guides/luxor-travel-guide-white-desert/` | `/ko/guides/ruksoreu-gaideu-hayan-sagmak/` | 301 `/ko/guides/luxor-travel-guide-white-desert/` to `/ko/guides/ruksoreu-gaideu-hayan-sagmak/` |
| `/ko/guides/pyramids-and-white-desert-egypt-itinerary/` | `/ko/guides/piramideu-wa-hayan-sagmak-4il/` | 301 `/ko/guides/pyramids-and-white-desert-egypt-itinerary/` to `/ko/guides/piramideu-wa-hayan-sagmak-4il/` |
| `/ko/guides/what-to-wear-white-desert-winter/` | `/ko/guides/hayan-sagmak-gyeoul-ot/` | 301 `/ko/guides/what-to-wear-white-desert-winter/` to `/ko/guides/hayan-sagmak-gyeoul-ot/` |
| `/ko/guides/white-desert-photography-guide/` | `/ko/guides/hayan-sagmak-sajin-gaideu/` | 301 `/ko/guides/white-desert-photography-guide/` to `/ko/guides/hayan-sagmak-sajin-gaideu/` |
| `/ko/guides/white-desert-weather-by-month/` | `/ko/guides/hayan-sagmak-nalssi-wol/` | 301 `/ko/guides/white-desert-weather-by-month/` to `/ko/guides/hayan-sagmak-nalssi-wol/` |
| `/ko/guides/white-desert-wildlife-animals/` | `/ko/guides/hayan-sagmak-dongmul/` | 301 `/ko/guides/white-desert-wildlife-animals/` to `/ko/guides/hayan-sagmak-dongmul/` |
| `/ko/nye/` | `/ko/saehae-majimagnal/` | 301 `/ko/nye/` to `/ko/saehae-majimagnal/` |
| `/ko/valentines/` | `/ko/ballentain-dei/` | 301 `/ko/valentines/` to `/ko/ballentain-dei/` |
| `/ko/white-desert-camping-december-6/` | `/ko/hayan-sagmak-kaemping-12wol-6il/` | 301 `/ko/white-desert-camping-december-6/` to `/ko/hayan-sagmak-kaemping-12wol-6il/` |

