# VICTORION HOLDING

Kompletní statický web, česká a anglická verze (12 HTML stránek).
Připraveno pro GitHub Pages v kořeni repozitáře i pro projektový web v podadresáři.

## Nasazení

1. Rozbalte ZIP.
2. Nahrajte veškerý obsah ZIPu přímo do kořene repozitáře (včetně souboru `.nojekyll`).
3. Na GitHubu otevřete Settings → Pages, jako zdroj vyberte Deploy from a branch, větev main (nebo větev s webem) a složku / (root).
4. Potvrďte nastavení. Po dokončení nasazení otevřete adresu uvedenou v GitHub Pages.

Web nepotřebuje žádnou instalaci závislostí, databázi ani kompilaci.
Pro použití vlastní domény ji nastavte v GitHub Pages a u správce DNS.

## Úpravy

Hotové stránky jsou v souborech index.html v kořeni a jednotlivých podadresářích.
Složka assets obsahuje původní obrázky, loga, písma, licence písem, CSS a JavaScript.
Soubor build.py umožňuje znovu vytvořit všech 12 stránek a robots.txt pomocí Pythonu 3.
Ruční změny HTML lze při dalším spuštění build.py přepsat; pro trvalé textové změny upravte příslušné proměnné a šablony v build.py.

Předloha: publikovaná verze VICTORION HOLDING, commit f050dde207b926945165d401c9b18f8d27c33b15.
Upraveny pouze interní cesty pro samostatné hostování; obsah ani vzhled stránek se nezměnily.
