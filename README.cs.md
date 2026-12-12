<div align="center">

<img src="NIC-Sluchalo.jpg" width="300" alt="Sluchalo"/>

★ N.I.C. ★

# NIC-Sluchalo

[English](README.md) · **Čeština** · [Русский](README.ru.md)

**Co je ve zdi, poznané podle stínu, který skrz ni vrhá Wi-Fi** — ruční hlava s deseti přijímači
Wi-Fi se otáčí na tyčce přitlačené k jedné straně zdi, malá krabička na druhé straně vysílá.
Kabel, trubka nebo ocelový profil mezi nimi pole zeslabí a hlava zmapuje kde. Každé nastavení i
všechna surová data zůstávají otevřená tomu, kdo s ní pracuje.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.5 — concept](https://img.shields.io/badge/version-0.5%20concept-blue.svg)

</div>

> ⚠️ **Koncept 0.5:** nic není postavené ani změřené. U každého čísla je uvedeno, odkud pochází:
> z datasheetu, z publikované práce, z našeho vlastního výpočtu, nebo že není známé. Výpočty jsou
> modely — 2D a 3D FDTD a jednodušší fyzika — ne měření.

## Co to je

Sluchalo je rodina nástrojů na jednom základu — **Bázi** ([`baze/`](baze/README.md)): procesorový
modul Forlinx FET3576-C (Rockchip RK3576), jeden Li-pol článek, 7" displej, kamera, termokamera,
laserový dálkoměr, teplota a vlhkost vzduchu, osm tlačítek pod fólií, modul Bluetooth a Wi-Fi — a
port pro **hlavy**; nástroj je Báze a jeho hlava za přední maskou:

- **Rys** s **Iskrou** za zdí — poslouchá stín, který Wi-Fi vrhá skrz zeď, a vidí, co je uvnitř:
  o něm je zbytek této stránky.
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

### Co dělá

Ukáže, co je ve zdi, dřív než se do ní vrtá, sekají drážky nebo bourá. Ruční hlava se přiloží k
jedné straně zdi a jednou se otočí kolem tyčky, na které stojí. Z druhé strany zeď osvětluje Wi-Fi
— naše malá krabička ve vedlejší místnosti, nebo síť, kterou budova už má. Co je ve zdi, vrhá
stín, a nástroj stíny kreslí jako **obraz zdi na vlastním displeji**, tak jako rentgen ukazuje kus
materiálu nebo termokamera fasádu.

### Obraz, ne verdikt

Nástroj nerozhoduje, co věc je. Ukazuje zeď jako plochu s její vlastní kresbou — spáry, kameny,
šum — a v ní tvary, které do kresby nepatří: pruh, kudy vede chránička, a v něm něco tmavšího, kde
je měď. Tvary čte člověk, jako u termokamery, kde nikdo nepotřebuje teploty: šum nikdy nenakreslí
stejný obdélník nad každým oknem a nikdy nenakreslí rovný pruh od zásuvky ke stropu.

Proto jsou kontrast a prahy v rukou uživatele a k nástroji patří kniha příkladů — obrazy známých
zdí s tím, co v nich bylo —, ze které se čtení naučí.

### Pro koho

Pro elektrikáře a řemeslníka při rekonstrukci bez výkresů, kteří potřebují vědět, kudy vedou
kabely a trubky. Pro malou firmu, která si nekoupí georadar. A pro každého, komu vadí uzavřený
firmware detektorů v prodeji: tady zůstává každé nastavení i všechna surová data otevřená.

### Co hledá

Kabely, kovové trubky, ocelové profily, svazky datových kabelů, výztuž v betonu — a cokoli dalšího,
co pole zeslabí natolik, aby se to ukázalo, třeba silnostěnnou chráničku. Nic se neslibuje o tom,
co se neukáže.

### Co to není

- Není to jednostranný radar: potřebuje druhou stranu zdi. Radar může přijít později.
- Není to všechno v jednom. Detektory v prodeji spojují radar s indukčním čidlem a čidlem sítě a
  termokamery ukážou, který kabel nesl zátěž; Sluchalo je jeden pokus — stín, který Wi-Fi vrhá
  skrz zeď.
- Není to aplikace v telefonu.

### Jak poznáme, že funguje

1. Na zdi, o jejímž obsahu víme, obraz ukáže kabel jako tvar tam, kde kabel je — při každém
   otočení stejně.
2. Kde nic není, obraz ukáže jen kresbu zdi.
3. Platí to na sádrokartonu i na omítnuté cihle.
4. Člověk, který nástroj nestavěl, přečte obraz po knize příkladů.

Než se cokoli postaví, rozhodnou levné zkoušky se dvěma deskami. Pokud rádio neprojde, projekt
končí a výsledky se zveřejní.

## Části

| část | co to je |
|---|---|
| <img src="pictures/iskra.jpg" width="90"/><br/>**Iskra** | vysílač za zdí, hotová deska se dvěma zkříženými anténami, které se střídají, svislou a vodorovnou |
| <img src="pictures/rys.jpg" width="90"/><br/>**Rys** | přístroj přiložený ke zdi — Valenki a Kolchoz |
| <img src="pictures/valenki.jpg" width="90"/><br/>**Valenki** | podvozek — gumová noha přitlačená ke zdi, tyčka a rukojeť; drží hlavu od zdi a kolmo k ní |
| <img src="pictures/kolchoz.jpg" width="90"/><br/>**Kolchoz** | hlava — všechno, co se točí na tyčce |
| <img src="pictures/levsa.jpg" width="90"/><br/>**Levša** | konstrukce, všechno z kovu a plastu, co drží jednotky |
| <img src="pictures/brigada.jpg" width="90"/><br/>**Brigáda** | kruh osmi přijímačů, **Mužíků**, každý se svou anténou, **Kosou** |
| <img src="pictures/predseda.jpg" width="90"/><br/>**Předseda** | dvojice uprostřed v pravém úhlu — práce dvou Mužíků — se **Srpem** a **Molotem** v rukou, jedinými vysílači ve Rysa, pro **Samokritiku** |
| <img src="pictures/kuranty.jpg" width="90"/><br/>**Kuranty** | časová osa — jedna hrana na lince společné všem přijímačům |
| <img src="pictures/razvedcik.jpg" width="90"/><br/>**Razvedčik** | snímač úhlu hlavy na tyčce |
| <img src="pictures/gensek.jpg" width="90"/><br/>**Gensek** | jeden procesor nade vším — hlášení, úhel, obraz, displej, zvuk — FET3576-C Báze (Rockchip RK3576) |
| <img src="pictures/pravda.jpg" width="90"/><br/>**Pravda** | displej a tlačítka |
| <img src="pictures/matjugalnik.jpg" width="90"/><br/>**Matjugalnik** | zvuk — co ukazuje obraz, sluchem, tónem a hlasitostí, jakou si uživatel nastaví |
| <img src="pictures/kadrovak.jpg" width="90"/><br/>**Kádrovák** | úložiště každého obrazu s jeho surovými daty; **Samizdat** je dostane do počítače |
| <img src="pictures/pajok.jpg" width="90"/><br/>**Pajok** | napájení — jeden Li-pol článek Báze, ~30 Wh |
| <img src="pictures/karantena.jpg" width="90"/><br/>**Karanténa** | hlídá všechny jednotky, **Felčar** je kontroluje; při chybě přístroj přestane měřit |

### Hlava

| | |
|---|---|
| velikost | průměr asi 18 cm |
| kruh | **Brigáda**: osm koupených dvoupásmových antén (2,4 a 5 GHz), každá natočená radiálně |
| střed | **Předseda**: dvě stejné antény v pravém úhlu, kolem středu |
| tyčka | mezi středem a kruhem; jedna otáčka pokryje kruh o průměru asi 23 cm |
| značení | tužkou podle zářezů na okraji hlavy, když stojí |
| přijímače | deset hotových modulů ESP32-C5, každý na vlastním krystalu, každý připojený ke své anténě krátkým kabelem |
| Front | čelo ke zdi: kovový kotouč s tenkou izolační vrstvou a na ní antény — kotouč je jejich zemí a stíněním |
| Tyl | Báze za ním: procesor, napájení, displej, zvuk |
| ke zdi | nedotýká se jí: **Valenki** ji drží od zdi; kde by se o zeď mohla otřít, má hlava filc |
| napájení | jeden Li-pol článek Báze, ~30 Wh |

První koncept ([`CONCEPT.md`](CONCEPT.md), anglicky) popisuje dřívější hlavu — devět
vlastních patchů, jedny hodiny pro všechny, na pěně, posouvanou po zdi; kde se liší od stránek
níže, platí ony ([`WHY.md`](WHY.md)). Rozložení hlavy se kreslí znovu pro koupené antény;
[`calc/ring8.py`](calc/ring8.py) ho má pro dřívější patche.

## Jak to funguje

- **Proč stín, a ne radar.** Signál projde zdí jen jednou. Nevzniká ozvěna od blízkého povrchu
  a vysílač neprosakuje do přijímače — dvě věci, které jednostranný radar oslepují.
- **Amplitudy, ne fáze.** Každý přijímač změří kanál téhož rámce na každé podnosné (CSI)
  s pevným ziskem. Každý přijímač jede na vlastním krystalu, takže se porovnávají jen amplitudy:
  na každém rámci přijímače navzájem, čímž zmizí vysílač a místnost; v každém přijímači rámce
  obou zkřížených antén vysílače proti sobě, čímž zmizí vlastní zisk přijímače; a během celé
  otáčky každý přijímač proti své kružnici. Vlna vysílače sama je referencí, která obraz zaostří,
  jako u hologramu.
- **Otáčka jako snímání.** Hlava se jednou otočí na tyčce přitlačené ke zdi, mimo svůj střed,
  takže každá z osmi antén kruhu opíše vlastní kružnici a dohromady vyplní kruh o průměru asi
  23 cm. Zdi se hlava nedotýká.
- **Samokritika.** Před otáčkou vyšle prostřední dvojice krátký rámec v každé polarizaci a každý
  přijímač změří, co k němu dorazilo — proti ťuknutí, vlhkosti a rozladění.

## Kde co najít

Stránky jsou anglicky.

| stránka | co |
|---|---|
| [`STATUS.md`](STATUS.md) | co je uzavřené, co otevřené, co řeknou až pokusy |
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | co musí umět, v rozsazích |
| [`HARDWARE.md`](HARDWARE.md) | netlist Rysa |
| [`FIRMWARE.md`](FIRMWARE.md) | programy Rysa a Iskry |
| [`RECORD.md`](RECORD.md) | profil Sluchala v MUF, formátu NIC-SDK |
| [`PRINCIPLE.md`](PRINCIPLE.md) | těla, jednotky a co mezi nimi jde; fyzika každého bloku, hrubě spočítaná, a co zbývá změřit |
| [`calc/`](calc) | skripty za každým spočítaným číslem, Python 3 s numpy (u dvou scipy), a jejich výstupy; `budget.py`, `array.py`, `acoustics.py` a `cpu.py` běží hned, modely FDTD trvají minuty až hodinu na případ |
| [`PARTS.md`](PARTS.md) | součástky, každá s požadavkem, který plní |
| [`NAMES.md`](NAMES.md) | jména |
| [`WHY.md`](WHY.md) | co se zvažovalo a odložilo, a proč; každá část má vlastní |
| [`CONCEPT.md`](CONCEPT.md) | první koncept: k čemu je, hlava, proč by to mělo fungovat, elektronika, zvuk, teplo, opuštěné cesty a proč, co nevíme, zkoušky |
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

**Pokus, který to rozhodne:** dvě hotové desky s ESP32-C5, jedna vysílá za zdí a druhá poslouchá
před ní, zesílení pevné a CSI zapisuje notebook; kabel a chránička za sádrokartonem a v drážce
v cihelné zdi, obě pásma, obě polarizace; pak přijímací anténa na kovu, jako na hlavě, a otáčená
rukou kolem tyčky, jako se otáčí hlava. Projde, když kabel dá na svém místě opakovatelný pokles
aspoň 2 dB nad vlastní kresbou zdi a při otáčce protne kruh antény ve správných úhlech pokaždé.
Když neprojde, projekt končí. (Zkoušky na konci [`CONCEPT.md`](CONCEPT.md) jsou ty dřívější.)

Návrh je na papíře uzavřený — fyzika každého bloku hrubě spočítaná, součástky všude, kde to jde,
koupené a hotové; zbývá postavit zkoušky a měřit. Naše otázky jsou venku — u Espressifu, u autorů
ESPARGOS a na fórech — a zkoušky postavíme, jakmile to půjde. Stín kabelu přes skutečnou zeď tímto
způsobem zatím nikdo neviděl: otázky a opravy jsou důvod, proč ho zveřejňujeme.

Software pod licencí MIT, viz [LICENSE](LICENSE); návrh hardwaru, stránky a obrázky pod CERN-OHL-P
v2, viz [LICENSE-HW](LICENSE-HW).

## Poděkování

AI asistentovi Claude (Anthropic) za velkou pomoc s tímto projektem.

Vive la résistance ! ✊
