### 1. Kreiranje glavnog prozora
Prvo moraš da "oživiš" prozor. Zamisli ga kao prazno platno kojem definišeš naslov (npr. "Moj Kalkulator") i fiksnu veličinu kako se ne bi deformisao.
### 2. Ekran (Entry polje)
Umesto da kucaš u terminalu, potreban ti je **ekran** na vrhu prozora. U Tkinteru se to zove Entry. Tu će se prikazivati brojevi koje klikneš i konačan rezultat. Obično se postavlja da tekst bude poravnat udesno, kao na pravim digitalnim kalkulatorima.
### 3. Mreža dugmića (Grid)
Dugmiće organizuješ pomoću sistema **koordinata (redovi i kolone)**. Na primer:
 * **Red 0:** Ekran (koji se proteže kroz sve kolone).
 * **Red 1:** Dugmići 7, 8, 9 i podeljeno (/).
 * **Red 2:** Dugmići 4, 5, 6 i pomnoženo (*).
 * ...i tako dalje do dna.
### 4. Logika kliktanja
Svako dugme mora imati instrukciju šta da radi kada se pritisne:
 * **Brojevi:** Dodaju taj broj na trenutni tekst na ekranu.
 * **Operacije:** Pamte broj i čekaju sledeći unos.
 * **C (Clear):** Briše sve sa ekrana.
 * **Jednako (=):** Uzima sve što piše na ekranu i izračunava rezultat.
### Primer koda (Grafički interfejs)
Evo kako to izgleda u praksi. Primetićeš da koristimo eval() – to je moćna Python komanda koja automatski izračunava stringove (npr. pretvori "5+5" u 10).
```python

```
### 2. config.py
Ovde čuvamo stilove. Ako želiš da promeniš boju ili font, to radiš samo ovde.
```python


```
### 3. utils.py
Čista matematika. Ova datoteka ne zna ništa o prozorima, samo o brojevima.
```python

```
### 4. ui.py
Ovaj fajl pravi prozor i dugmiće. On uvozi stilove iz config i logiku iz utils.
```python



```
### 5. main.py
Glavni prekidač koji pokreće celu aplikaciju.
```python

```
### Kako da pokreneš?
Kada sačuvaš svih 5 fajlova u isti folder, otvori terminal (ili Command Prompt) u tom folderu i samo ukucaj:
```bash


```
Ova struktura je odlična jer ako sutra želiš da napraviš **naučni kalkulator**, samo dopuniš utils.py i ui.py, a main.py ostaje isti! Da li ti je sve jasno oko toga kako ovi fajlovi međusobno komuniciraju?
