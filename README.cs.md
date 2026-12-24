<div align="center">

<img src="NIC-Sluchalo.jpg" width="300" alt="Sluchalo"/>

★ N.I.C. ★

# NIC-Sluchalo

[English](README.md) · **Čeština** · [Русский](README.ru.md)

**Co je ve zdi, poznané podle stínu, který skrz ni vrhá Wi-Fi** — ruční hlava s jedenácti přijímači
Wi-Fi se otáčí na tyčce přitlačené k jedné straně zdi, malá krabička na druhé straně vysílá.
Kabel, trubka nebo ocelový profil mezi nimi pole zeslabí a hlava zmapuje kde. Každé nastavení i
všechna surová data zůstávají otevřená tomu, kdo s ní pracuje.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.6 — concept](https://img.shields.io/badge/version-0.6%20concept-blue.svg)

</div>

> ⚠️ **Koncept 0.6:** nic není postavené ani změřené. U každého čísla je uvedeno, odkud pochází:
> z datasheetu, z publikované práce, z našeho vlastního výpočtu, nebo že není známé. Výpočty jsou
> modely — 2D a 3D FDTD a jednodušší fyzika — ne měření.

## Co to je

Sluchalo je rodina nástrojů na jednom základu — **Bázi** ([`baze/`](baze/README.md)): procesorový
modul Forlinx FET3576J-C (Rockchip RK3576J), jeden Li-pol článek, 7" displej, kamera, termokamera,
laserový dálkoměr, teplota a vlhkost vzduchu, osm tlačítek pod fólií, modul Bluetooth a Wi-Fi — a
port pro **hlavy**; nástroj je Báze a jeho hlava za přední maskou:

- **Rys** s **Iskrou** za zdí — poslouchá stín, který Wi-Fi vrhá skrz zeď, a vidí, co je uvnitř.
  V [`rys/`](rys/README.md).
- **Netopýr** — akustická kamera: hlava s 64 mikrofony na vrtuli o průměru 18 cm, **Uchu**,
  jejichž surové bity jdou do Báze; ukáže, kudy uniká plyn pod tlakem, kde se opotřebovává
  ložisko, kde praská výboj; a **Datel**, jeho poklep — které místo povrchu zní dutě. Oba v
  [`netopyr/`](netopyr/README.md).
- **Ariadné** — tři hledačky v jedné hlavě, držené jako hledačka vedení, s koncem **Klubokem** u
  paty tyče: nit, tedy kabel sledovaný podle signálu na něm, ze sítě nebo z jakékoli zapojené
  hledačky vedení; spoj nebo kabel, který jiskří; a teplo **Gradusnikem**, kamerou a termokamerou
  Báze, jejichž obrazy se překrývají. V [`ariadne/`](ariadne/README.md).
- **Jezevec** — kov v zemi, v podlaze a ve zdi, železo rozlišené od mědi, hliníku a ostatních,
  prstencem **Tlapou** vedeným na konci tyče. V [`jezevec/`](jezevec/README.md).

Vedle nich: **Iljič**, napětí a proud, jednotka pro kteroukoli hlavu
([`iljic/`](iljic/README.md)); **Malčik**, ruční Iljič, jediný samostatný nástroj
([`malcik/`](malcik/README.md)); **Popov**, vysílač Iskry do vodiče ([`popov/`](popov/README.md)).

<p align="center"><img src="pictures/rys.jpg" width="300" alt="Rys"/> <a href="netopyr/README.md"><img src="netopyr/netopyr.jpg" width="300" alt="Netopýr"/> <img src="netopyr/datel.jpg" width="300" alt="Datel"/></a> <a href="ariadne/README.md"><img src="ariadne/ariadne.jpg" width="300" alt="Ariadné"/></a></p>

## Části

| část | co to je |
|---|---|
| <img src="baze/baze.jpg" width="90"/><br/>**Báze** | hlavní deska, do které se zapojuje každý nástroj: procesor, napájení, displej, kamery, zvuk a úložiště — [`baze/`](baze/README.md) |
| <img src="pictures/rys.jpg" width="90"/><br/>**Rys** | vidí do zdi podle stínu, který skrz ni vrhá Wi-Fi — [`rys/`](rys/README.md) |
| <img src="pictures/iskra.jpg" width="90"/><br/>**Iskra** | vysílač za zdí: Wi-Fi pro Rysa **Předsedou**, signál do vodiče pro Ariadné **Popovem** — [`rys/`](rys/README.md) |
| <img src="netopyr/netopyr.jpg" width="90"/><br/>**Netopýr** | akustická kamera, 64 mikrofonů na **Uchu**; **Datel**, jeho poklep — [`netopyr/`](netopyr/README.md) |
| <img src="ariadne/ariadne.jpg" width="90"/><br/>**Ariadné** | nit, jiskření a teplo v jedné hlavě, s koncem **Klubokem** — [`ariadne/`](ariadne/README.md) |
| **Jezevec** | kov v zemi, v podlaze a ve zdi, s koncem **Tlapou** — [`jezevec/`](jezevec/README.md) |
| <img src="pictures/iljic.jpg" width="90"/><br/>**Iljič** | napětí a proud, jednotka pro kteroukoli hlavu — [`iljic/`](iljic/README.md) |
| **Malčik** | ruční Iljič, jediný samostatný nástroj — [`malcik/`](malcik/README.md) |
| **Popov** | vysílač Iskry do vodiče — [`popov/`](popov/README.md) |

## Jak to funguje

- **Jeden základ, mnoho hlav.** Báze nese, co mají všechny nástroje společné — procesorový modul,
  článek, displej, kameru a termokameru, dálkoměr, tlačítka, zvuk a úložiště; hlava přináší jen
  to, co snímá, a tvoří přední kryt Báze.
- **Port.** Surová data hlavy jdou po šestnácti linkách a na vlastních hodinách hlavy do FlexBUS1
  v RK3576, v dávkách pod RTS a CTS; příkazy jdou po UARTu. Čtyři malé porty berou hlavy, kterým
  stačí UART, a hlavu Rysa na SPI.
- **Každá hlava na vlastních hodinách.** Hlava, která slyší pole, ho čte převodníkem ADS127L14 na
  vlastním STM32H723 s vlastním oscilátorem; pakety nesou čísla rámců, takže se žádné vzorkovací
  hodiny nesdílejí ([`baze/KURANTY.md`](baze/KURANTY.md)).
- **Hlava hledá, Báze ukazuje.** Hlava hledá, spouští a posílá výsledky a úryvky; Báze je ukládá,
  třídí a ukazuje a ozvučí je na piezo bzučáku nebo v Bluetooth sluchátkách.

## Kde co najít

Stránky jsou anglicky.

| stránka | co |
|---|---|
| [`STATUS.md`](STATUS.md) | co je uzavřené, co otevřené, co řeknou až pokusy |
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | co musí umět každý nástroj a kde jsou jeho rozsahy |
| [`PRINCIPLE.md`](PRINCIPLE.md) | jak jsou nástroje postavené: jeden základ a jeho hlavy |
| [`PARTS.md`](PARTS.md) | hlavní součástky každého nástroje a kde je která vybraná |
| [`RECORD.md`](RECORD.md) | profil Sluchala v MUF, formátu NIC-SDK |
| [`NAMES.md`](NAMES.md) | jména |
| [`WHY.md`](WHY.md) | co se zvažovalo a odložilo, a proč; každá část má vlastní |
| [`rys/`](rys/README.md) | Rys s Iskrou: co dělá, požadavky, princip, součástky, netlist a programy, co se odložilo, první koncept, skripty |
| [`baze/`](baze/README.md) | Báze, hlavní deska, do které se zapojuje každý nástroj: její netlist, port hlav, všechny hodiny (`KURANTY.md`), menu a nastavení (`SETTINGS.md`), co se odložilo, její skripty |
| [`netopyr/`](netopyr/README.md) | Netopýr, hlava akustické kamery, a Datel, jeho poklep: co dělá, netlist, vrtule Ucho, co se odložilo, skripty |
| [`ariadne/`](ariadne/README.md) | Ariadné, nit, jiskření a teplo v jedné hlavě: co dělá, požadavky, jak funguje, součástky, co se odložilo, skript |
| [`jezevec/`](jezevec/README.md) | Jezevec, kov v zemi, v podlaze a ve zdi: co dělá, požadavky, jak funguje, co se odložilo, skript |
| [`iljic/`](iljic/README.md) | Iljič, napětí a proud, jednotka pro kteroukoli hlavu |
| [`malcik/`](malcik/README.md) | Malčik, ruční Iljič, jediný samostatný nástroj |
| [`popov/`](popov/README.md) | Popov, vysílač Iskry do vodiče |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | jak přichází změna |

## Co je otevřené

Co je uzavřené, co otevřené a co řeknou až pokusy, je v [`STATUS.md`](STATUS.md).

**Pokus, který rozhodne o Rysovi:** dvě hotové desky s ESP32-C5, jedna vysílá za zdí a druhá
poslouchá před ní, zesílení pevné a CSI zapisuje notebook; kabel a chránička za sádrokartonem
a v drážce v cihelné zdi, obě pásma, obě polarizace; pak přijímací anténa na kovu, jako na hlavě,
a otáčená rukou kolem tyčky, jako se otáčí hlava. Projde, když kabel aspoň v jednom z obou pásem
změní na svém místě signál aspoň o 2 dB, nahoru nebo dolů, pokaždé stejně a víc, než kolísá holá
zeď vedle, a při otáčce protne kruh antény ve správných úhlech pokaždé. Když neprojde, končí Rys
a s ním hlava Předseda, jeho vysílač za zdí; Báze a ostatní nástroje na něm nestojí. (Zkoušky na
konci [`rys/CONCEPT.md`](rys/CONCEPT.md) jsou ty dřívější.)

Návrh je na papíře uzavřený — fyzika každého bloku hrubě spočítaná, součástky všude, kde to jde,
koupené a hotové; zbývá postavit zkoušky a měřit. Naše otázky jsou venku — u Espressifu, u autorů
ESPARGOS a na fórech — a zkoušky postavíme, jakmile to půjde. Stín kabelu přes skutečnou zeď tímto
způsobem zatím nikdo neviděl: otázky a opravy jsou důvod, proč ho zveřejňujeme.

Software pod licencí MIT, viz [LICENSE](LICENSE); návrh hardwaru, stránky a obrázky pod CERN-OHL-P
v2, viz [LICENSE-HW](LICENSE-HW).

## Poděkování

AI asistentovi Claude (Anthropic) za velkou pomoc s tímto projektem.

Vive la résistance ! ✊
