# Netzwerk-Hosts der Cloud-Umgebung

Freigegebene Hosts (Allowed domains) der Claude-Code-Cloud-Umgebung `bic-verzeichnis`.
Stand 16.12.2026. Kriterium: Ein Host wird gebraucht, wenn der Code ihn beim Update abruft
(`laender/*.py`, `kern.py`) oder es eine eigene Website ist. Paketregister (PyPI usw.) sind ohne Eintrag erreichbar.

## Benötigt (44)

| Host | Zweck |
|---|---|
| `www.oenb.at` | AT: OeNB-Bankenverzeichnis (laender/at.py) |
| `www.bundesbank.de` | DE: Bankleitzahlendatei (laender/de.py) |
| `api.six-group.com` | CH/LI: Bankstamm (laender/_six.py) |
| `infostat.bancaditalia.it` | IT: GIAVA-Abfrage (laender/it.py) |
| `auth.bancaditalia.it` | IT: Anmelde-Weiterleitung (laender/it.py) |
| `www.cnb.cz` | CZ (laender/cz.py) |
| `nbs.sk` | SK (laender/sk.py) |
| `www.mnb.hu` | HU (laender/hu.py) |
| `www.bsi.si` | SI (laender/si.py) |
| `mapping.gleif.org` | GLEIF BIC-LEI-Mapping (laender/_gleif.py) |
| `api.gleif.org` | GLEIF LEI-API (laender/_gleif.py) |
| `www.nbb.be` | BE (laender/be.py) |
| `www.regafi.fr` | FR (laender/fr.py) |
| `www.bde.es` | ES: Registro (laender/es.py) |
| `ewib.nbp.pl` | PL: EWIB (laender/pl.py) |
| `www.ecb.europa.eu` | EZB-Listen (laender/_ezb.py) |
| `www.bank.lv` | LV (laender/lv.py) |
| `www.lb.lt` | LT (laender/lt.py) |
| `www.hnb.hr` | HR (laender/hr.py) |
| `www.fi.ee` | EE (laender/ee.py) |
| `fi.ee` | EE: Variante ohne www |
| `www.bnr.ro` | RO (laender/ro.py) |
| `bnr.ro` | RO: Variante ohne www |
| `www.bnb.bg` | BG (laender/bg.py) |
| `bnb.bg` | BG: Variante ohne www |
| `www.centralbank.cy` | CY (laender/cy.py) |
| `centralbank.cy` | CY: Variante ohne www |
| `oenb.at` | AT: Variante ohne www (Weiterleitungen) |
| `www.bancaditalia.it` | IT: Listen (laender/it.py) |
| `app.bde.es` | ES: Seite (laender/es.py) |
| `nbp.pl` | PL: Variante ohne Subdomain |
| `bits.no` | NO (laender/no.py) |
| `www.bcsm.sm` | SM (laender/sm.py) |
| `bsi.si` | SI: Variante ohne www |
| `www.andorranbanking.ad` | AD (laender/ad.py) |
| `www.basilicasanpietro.va` | VA (laender/va.py) |
| `api.bits.no` | NO: API (laender/no.py) |
| `www.abbl.lu` | LU: Registerseite (laender/lu.py) |
| `office-membernet.abbl.lu` | LU: XLSX-Download (laender/lu.py) |
| `www.cbcg.me` | ME (laender/me.py) |
| `www.bnm.md` | MD (laender/md.py) |
| `bank.gov.ua` | UA (laender/ua.py) |
| `bic-verzeichnis.wendel.co.at` | Eigene Website (Prüfung nach Veröffentlichung) |
| `iban-pruefung.wendel.co.at` | Eigene Website (IBAN-Prüfung) |

## Neu für Recherche (4)

| Host | Zweck |
|---|---|
| `bank.codes` | Recherche gelöschter BICs (Nachfolger) |
| `www.fma.gv.at` | Recherche: FMA-Meldungen zu Konzessionserlöschungen/Fusionen |
| `www.raiffeisen.at` | Recherche: Fusionsinformationen der Raiffeisenbanken |
| `www.evi.gv.at` | Recherche: Firmenbuch-Veröffentlichungen (EVI) |

## Entfernt (84)

| Host | Grund |
|---|---|
| `alexanderwendel8.github.io` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.nbs.sk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.six-group.com` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `www.gleif.org` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `www.dati.gov.it` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `dati.gov.it` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `www.dnb.nl` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.banque-france.fr` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `acpr.banque-france.fr` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.nbp.pl` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.data.gouv.fr` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `dane.gov.pl` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `data.europa.eu` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.bankinfrastruktur.se` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.finanssiala.fi` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.pangaliit.ee` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `pangaliit.ee` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `data.ecb.europa.eu` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `data-api.ecb.europa.eu` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.nationalbanken.dk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.finanstilsynet.dk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.finansdanmark.dk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `finansdanmark.dk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `virksomhedsregister.finanstilsynet.dk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.centralbankmalta.org` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.norges-bank.no` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.bits.no` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.finanstilsynet.no` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.finansnorge.no` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.sedlabanki.is` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `sedlabanki.is` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.cb.is` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `cb.is` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.sff.is` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `creativecommons.org` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `isap.sejm.gov.pl` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `www.legifrance.gouv.fr` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `www.iban-denmark.com` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `iban-denmark.com` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.e-nettet.dk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `e-nettet.dk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.bankofengland.co.uk` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.afa.ad` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `afa.ad` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.vatican.va` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `www.rb.is` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `rb.is` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.vaticanlibrary.va` | Einmalige Recherche (Beleg in laender/*_banken.csv), wird nicht abgerufen |
| `www.morabanc.ad` | Einmalige Recherche (Beleg in laender/*_banken.csv), wird nicht abgerufen |
| `www.bankofalbania.org` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `bankofalbania.org` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.nbs.rs` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `nbs.rs` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `webappcenter.nbs.rs` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `www.bank.gov.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `www.pinbank.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `creditdnepr.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `a-bank.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `www.mbank.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `industrialbank.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `ukrcapital.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `altbank.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `cib.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `oxibank.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `bank.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `poltavabank.com` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `fbank.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `ideabank.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `crystalbank.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `www.sky.bank` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `www.grant.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `www.asviobank.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `iutebank.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `europrombank.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `tc-bank.com` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `www.bisbank.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `www.creditwest.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `ap-bank.com` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `accordbank.com.ua` | Einmalige Recherche (Belege in laender/ua_bic_korrekturen.csv), wird nicht abgerufen |
| `www.citibank.com` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `studylib.net` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `swift.com` | Nur als Lizenz-/Bedingungs-Link im Code oder README, wird nicht abgerufen |
| `www.consolut.com` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
| `manualzz.com` | Nicht im Code verwendet (frühere Recherche, kein umgesetztes Land) |
