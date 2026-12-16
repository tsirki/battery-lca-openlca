# Battery LCA in openLCA — Οδηγός Προετοιμασίας Φοιτητών (Custom Database "GREET 2025")

Αυτό το αποθετήριο περιέχει τις αναλυτικές οδηγίες προετοιμασίας για το εργαστήριο **Ανάλυσης Κύκλου Ζωής (LCA) Μπαταριών** στο λογισμικό **openLCA 2.x**, με χρήση της βάσης **GREET 2025**.

> 📌 **Στόχος πριν το μάθημα:** Να έχετε εγκαταστήσει το **openLCA 2.x** στον υπολογιστή σας, να έχετε εισαγάγει τη βάση **GREET 2025** (`battery_cells_greet2025_jsonld.zip`) **και** το δωρεάν πακέτο μεθόδων εκτίμησης επιπτώσεων **`openLCA LCIA methods`** (`ReCiPe 2016`, `IPCC 2021`, `EF 3.1`) από το **openLCA Nexus**, ώστε στο μάθημα να ξεκινήσουμε κατευθείαν τη μοντελοποίηση και την ανάλυση.

---

## Περιεχόμενα

1. [Λήψη & Εγκατάσταση του openLCA 2.x](#1-λήψη--εγκατάσταση-του-openlca-2x)
2. [Λήψη του Αρχείου Βάσης (GREET 2025)](#2-λήψη-του-αρχείου-βάσης-greet-2025)
3. [Εισαγωγή της Βάσης στο openLCA (Import JSON-LD)](#3-εισαγωγή-της-βάσης-στο-openlca-import-json-ld)
4. [Έλεγχος ότι Όλα Φορτώθηκαν Σωστά](#4-έλεγχος-ότι-όλα-φορτώθηκαν-σωστά)
5. [Η Δομή της Μοντελοποίησης & Οδηγός Αναπαραγωγής (`LFP HE`)](#5-η-δομή-της-μοντελοποίησης--οδηγός-αναπαραγωγής-lfp-he)
6. [Συχνά Λάθη & Troubleshooting](#6-συχνά-λάθη--troubleshooting)
7. [Οι ασκήσεις των δύο διαλέξεων βήμα βήμα](#7-οι-ασκήσεις-των-δύο-διαλέξεων-βήμα-βήμα)
   - [7.1 Διάλεξη 1 · Χτίζουμε και διαβάζουμε τη NMC811 HE](#71-διάλεξη-1--χτίζουμε-και-διαβάζουμε-τη-nmc811-he)
   - [7.2 Διάλεξη 2 · Από το αποτέλεσμα στην απόφαση](#72-διάλεξη-2--από-το-αποτέλεσμα-στην-απόφαση)

---

## 1. Λήψη & Εγκατάσταση του openLCA 2.x

1. Μεταβείτε στην επίσημη σελίδα λήψης: **[https://www.openlca.org/download/](https://www.openlca.org/download/)**
2. Επιλέξτε το λειτουργικό σας σύστημα (**Windows 64-bit**, **macOS Intel / Apple Silicon** ή **Linux**) και κατεβάστε την έκδοση **openLCA 2.x** (π.χ. 2.1, 2.2 ή νεότερη).
3. **Εγκατάσταση ανά λειτουργικό σύστημα:**
   - **Windows:** Εκτελέστε τον installer (`.exe`) ή αποσυμπιέστε το αρχείο `.zip` σε έναν φάκελο με δικαιώματα εγγραφής (π.χ. `C:\openLCA\`) και ανοίξτε το `openLCA.exe`.
   - **macOS:** Ανοίξτε το `.dmg` και σύρετε το `openLCA.app` στον φάκελο **Applications**.
     *Αν εμφανιστεί ειδοποίηση ασφαλείας για μη επαληθευμένο προγραμματιστή:* κάντε **δεξί κλικ** στο `openLCA.app` → **Open**, ή πηγαίνετε **System Settings → Privacy & Security → Open Anyway**.
   - **Linux:** Αποσυμπιέστε το `.tar.gz` και εκτελέστε `./openLCA`.
4. **Προαιρετική ρύθμιση μνήμης:**
   - Αφού ανοίξει το openLCA, μπορείτε να ελέγξετε από **File → Settings → Configuration** το **Maximum memory usage (MB)** (συνιστάται `2048`–`4096` MB εφόσον ο υπολογιστής σας έχει τουλάχιστον 8 GB RAM).

---

## 2. Λήψη του Αρχείου Βάσης (GREET 2025)

Κατεβάστε το πακέτο **`battery_cells_greet2025_jsonld.zip`** (285 KB) και κρατήστε το αρχείο σε μορφή ZIP:

- 👉 **[Άμεση λήψη από το GitHub (`battery_cells_greet2025_jsonld.zip`)](./battery_cells_greet2025_jsonld.zip?raw=1)**

> ⚠️ **Προσοχή:** Μην αποσυμπιέσετε το `.zip`! Το openLCA εισάγει το αρχείο `.zip` απευθείας όπως είναι.

---

## 3. Εισαγωγή της Βάσης στο openLCA (Import JSON-LD)

Ακολουθήστε τα βήματα με τη σειρά:

### Βήμα 3.1 — Δημιουργία νέας βάσης με Reference Data
1. Ανοίξτε το **openLCA**.
2. Στο αριστερό παράθυρο **Navigation**, κάντε δεξί κλικ → **New database** (ή από το μενού **Database → New database**).
3. Επιλέξτε **From Scratch** και δώστε ένα όνομα στη βάση (π.χ. `battery_greet2025`).
4. Στην επιλογή **Database content**, επιλέξτε **ΟΠΩΣΔΗΠΟΤΕ `Complete reference data`**.
   > ⛔ **Μην επιλέξετε `Empty database`!** Χωρίς το *Complete reference data* λείπουν οι βασικές μονάδες μέτρησης (`kg`, `kWh`, `MJ`) και οι στοιχειώδεις ροές (όπως `Carbon dioxide, fossil`), οπότε η εισαγωγή μπορεί να αποτύχει ή να αφήσει ελλείψεις.
5. Πατήστε **Finish**. Η νέα βάση θα ανοίξει αυτόματα (αν όχι, κάντε διπλό κλικ πάνω της στο *Navigation*).

### Βήμα 3.2 — Εισαγωγή του `.zip`
1. Από το επάνω μενού επιλέξτε **File → Import → Other → JSON package zip** *(ή **Linked data (JSON-LD)** σε παλαιότερες εκδόσεις openLCA 2.x)*.
2. Πατήστε **Next** (ή **From file**), βρείτε το αρχείο **`battery_cells_greet2025_jsonld.zip`** που κατεβάσατε και επιλέξτε το.
3. Πατήστε **Finish** και περιμένετε λίγα δευτερόλεπτα να ολοκληρωθεί η εισαγωγή.

### Βήμα 3.3 — Λήψη & Εισαγωγή Μεθόδων LCIA από το openLCA Nexus (`ReCiPe 2016`, `IPCC 2021`, `EF 3.1`)
Το `.zip` της βάσης περιλαμβάνει μόνο την ενσωματωμένη μέθοδο `GREET 2025 Multi-Indicator (AR6)`. Για να εκτελέσουμε στο μάθημα υπολογισμούς με τις επίσημες μεθόδους (**`ReCiPe 2016 Midpoint (H)`**, **`IPCC 2021`**, **`EF 3.1`**), κατεβάζουμε το **δωρεάν** επίσημο πακέτο μεθόδων από το **openLCA Nexus**:

1. Μεταβείτε στο **[openLCA Nexus — `openLCA LCIA methods`](https://nexus.openlca.org/database/openLCA%20LCIA%20methods)** *(ή μπείτε στο [https://nexus.openlca.org](https://nexus.openlca.org) και αναζητήστε `openLCA LCIA methods`)*.
2. Κάντε **Register / Login** *(απαιτείται δωρεάν λογαριασμός στο openLCA Nexus για τη λήψη)*.
3. Επιλέξτε την πιο πρόσφατη έκδοση συμβατή με **openLCA 2.x** (π.χ. `openLCA LCIA methods v2.x`), προσθέστε την στο καλάθι (**0 € — Free**) / πατήστε **Download** για να κατεβάσετε το αρχείο **`.zip`**.
   > ⚠️ **Προσοχή:** Μην αποσυμπιέσετε ούτε αυτό το `.zip`!
4. Επιστρέψτε στο **openLCA** (βεβαιωθείτε ότι είναι ανοιχτή η βάση **`battery_greet2025`**).
5. Επιλέξτε **File → Import → Other → JSON package zip** *(ή **Linked data (JSON-LD)** / **openLCA LCIA methods** ανάλογα με το format του πακέτου που κατεβάσατε)*, επιλέξτε το `.zip` του `openLCA LCIA methods` και πατήστε **Finish**.
6. Περιμένετε **1–2 λεπτά** μέχρι να ολοκληρωθεί η εισαγωγή *(περιέχει δεκάδες επίσημες μεθόδους LCIA — μην κλείσετε το openLCA κατά τη διάρκεια)*.

> 💡 Επειδή όλες οι στοιχειώδεις ροές της βάσης μας χρησιμοποιούν τα επίσημα UUIDs του openLCA (EcoSpold 2), οι δείκτες του **`ReCiPe 2016 Midpoint (H)`** (`Climate change`, `Fossil resource scarcity`, `Water use`, `Terrestrial acidification`, `Particulate matter formation`, `Photochemical oxidant formation`, `Ozone depletion`) συνδέονται αυτόματα.

---

## 4. Έλεγχος ότι Όλα Φορτώθηκαν Σωστά

Στο αριστερό παράθυρο **Navigation**, ανοίξτε τους παρακάτω φακέλους για να επιβεβαιώσετε ότι η εισαγωγή πέτυχε:

1. **`Processes → Battery cells (GREET 2025)`**:
   - **`Background GREET 2025`:** Περιέχει **27 διεργασίες** με πρόθεμα **`[GREET25]`** και την πραγματική γεωγραφική ετικέτα του GREET (`| US`, `| EU`, `| GLO`, π.χ. `[GREET25] lithium carbonate | GLO`, `[GREET25] anode, graphite, for Li-ion battery | GLO`, `[GREET25] electricity, high voltage | EU`). Κάθε διεργασία περιέχει πραγματικές στοιχειώδεις ροές (εκπομπές αέρα περιλαμβανομένων CF₄/C₂F₆ στο Al, κατανάλωση νερού και ορυκτή ενέργεια από το Argonne R&D GREET 2025 Rev1).
   - **`Background without data (cut-off)`:** Περιέχει **3 διεργασίες** με πρόθεμα **`[no data]`** για τα 3 υλικά που το GREET 2025 δεν καλύπτει ή τα θεωρεί χωρίς επιβάρυνση (`carboxymethyl cellulose, powder | GLO`, `iron sulfate | RER`, `water, deionised | RER`). Δεν έχουν στοιχειώδεις ροές, άρα μετρούν μηδέν (cut-off). Οι είσοδοι φαίνονται κανονικά στις `P1`–`P5`, ώστε να ξέρετε ότι υπάρχουν.
   - **`Cells`:** Περιέχει τις **16 κυψέλες** (8 χημείες × σχεδιασμοί `HE` High-Energy και `HP` High-Power), οργανωμένες σε διαδοχικές διεργασίες `P1`–`P5`. Στους φακέλους **`NMC811 HE`** και **`LFP HE`** υπάρχει και έτοιμο **product system** με τα parameter sets της Διάλεξης 2.
   - **`Teaching → EV battery - SL vs Recycling`:** Το μοντέλο της Διάλεξης 2 για δεύτερη ζωή ή άμεση ανακύκλωση ενός pack 60 kWh (17 διεργασίες και 2 έτοιμα product systems, `Scenario A - Second life (FU)` και `Scenario B - Direct recycling (FU)`).
2. **`Indicators and parameters → Global parameters`**:
   - **`nmp_rec`** (default `0.0`): ποσοστό ανάκτησης διαλύτη NMP.
   - **`nmp_burn`** (default `0.0`): μερίδιο του NMP που δεν ανακτάται και καίγεται σε CO₂ (`1` = πλήρης οξείδωση, 2,22 kg CO₂/kg NMP· στη NMC811 HE περίπου +3,5 kg CO₂e/kWh).
   - **`ef_elec`** (default `0.354429`): συντελεστής κλιματικής αλλαγής ηλεκτρισμού (`kg CO₂e/kWh`).
   - **`ef_heat`** (default `0.081264`): συντελεστής κλιματικής αλλαγής θερμότητας φυσικού αερίου (`kg CO₂e/MJ`).
   - Οι υπόλοιπες **27** (π.χ. **`soh`**, **`eff_sl`**, **`ef_grid`**) ανήκουν στο μοντέλο δεύτερης ζωής. Οι **`n_cyc_sl`**, **`cap_avg_sl`**, **`E_sl`** και **`cap_new_eq`** υπολογίζονται με τύπους από τις άλλες.
3. **`Indicators and parameters → Impact assessment methods`**:
   - **`GREET 2025 Multi-Indicator (AR6)`** (ενσωματωμένη στο `.zip`, **7 κατηγορίες**: *Climate change (GWP100, AR6)*, *Fossil energy demand (CED)*, *Fossil resource scarcity (ReCiPe H)*, *Water consumption*, *Terrestrial acidification (air, ReCiPe H)*, *Particulate matter formation (ReCiPe H)*, *Photochemical oxidant formation (ReCiPe H)*).
   - **`ReCiPe 2016 Midpoint (H)`** (καθώς και `IPCC 2021`, `EF 3.1` κ.ά.) από το πακέτο **`openLCA LCIA methods`** του openLCA Nexus (Βήμα 3.3).

---

## 5. Η Δομή της Μοντελοποίησης & Οδηγός Αναπαραγωγής (`LFP HE`) *(Θα εξηγηθούν στο μάθημα)*

Για να κατανοήσετε πώς είναι χτισμένο το μοντέλο στο openLCA, παρακάτω περιγράφεται βήμα-βήμα η δομή της αλυσίδας παραγωγής για την κυψέλη **`LFP HE` (Lithium Iron Phosphate — High Energy)** ανά λειτουργική μονάδα **`1 kWh` κυψέλης** (`1 kWh_cell`).

### 5.1 Πώς Συνδέονται οι Διεργασίες (Foreground vs Background)
Κάθε κυψέλη ακολουθεί μια αλυσίδα σταδίων (`P1 → P5`). Επειδή το **LFP** ($\text{LiFePO}_4$) συντίθεται απευθείας σε στερεή φάση (solid-state) χωρίς στάδιο συγκαταβύθισης υδροξειδίων, **δεν έχει στάδιο `P1`** — ξεκινά από το **`P2`**:

```text
[Background GREET 2025: Li2CO3, DAP, Fe3O4, Electricity]
        │
        ▼
  (P2) CAM solid-state synthesis ──► LFP cathode active material (1.953125 kg)
        │
        ├──► (P3) Cathode electrode (+ carbon black, PVDF, NMP, Al foil) ──► LFP cathode, HE (2.270005 kg)
        │
        └──► (P4) Anode electrode (graphite, CB, CMC, SBR, water, Cu foil) ──► LFP anode, HE (1.379253 kg)
                │
                ▼
          (P5) Cell assembly, formation & aging (+ separator, electrolyte, casing, dry room)
                │
                ▼
          1.0 kWh battery cell LFP HE [Energy]
```

**Βασικοί κανόνες μοντελοποίησης που έχουμε εφαρμόσει:**
* Όλες οι ποσότητες σε κάθε στάδιο είναι ήδη ανηγμένες ανά **`1.0 kWh` τελικής κυψέλης**.
* Παραπροϊόντα της σύνθεσης (όπως $\text{NH}_3$ στο `P2`) αποκόπτονται (**cut-off**: δεν εισάγονται ως ροές).
* Οι χημείες με ανθρακικό λίθιο (όπως το `LFP`) εκπέμπουν στο `P2` **άμεσο `Carbon dioxide, fossil`** (elementary flow στον αέρα) από τη θερμική διάσπαση του $\text{Li}_2\text{CO}_3$.
* Ο διαλύτης **NMP** στο `P3` και ο ηλεκτρισμός ανάκτησής του ελέγχονται από την παράμετρο **`nmp_rec`**. Η καύση του NMP που χάνεται δεν μετριέται στη βάση (όπως και στους Degen et al.)· ενεργοποιείται με **`nmp_burn = 1`**.

---

### 5.2 Πώς να Αναπαράγετε Χειροκίνητα τα Processes του `LFP HE` στο openLCA
*(Μπορείτε να φτιάξετε έναν νέο φάκελο π.χ. `Processes → Practice → LFP HE` ώστε να μην τροποποιήσετε τα έτοιμα.)*

#### Βήμα Α — Δημιουργία των 4 Ενδιάμεσων Ροών (`Flows`)
1. Δεξί κλικ στο **`Flows` → New flow** (Flow type: **Product**).
2. Δημιουργήστε τις εξής 4 ροές:
   - `Practice LFP cathode active material` · Reference flow property: **`Mass`** (`kg`)
   - `Practice LFP cathode, HE` · Reference flow property: **`Mass`** (`kg`)
   - `Practice LFP anode, HE` · Reference flow property: **`Mass`** (`kg`)
   - `Practice battery cell LFP HE` · Reference flow property: **`Energy`** (θα χρησιμοποιηθεί σε **`kWh`**)

#### Βήμα Β — Δημιουργία των 4 Διεργασιών (`P2`, `P3`, `P4`, `P5`)
Για καθεμία κάνετε **δεξί κλικ στο `Processes` → New process**, επιλέγετε την αντίστοιχη ροή εξόδου ως **Quantitative reference**, ανοίγετε το tab **`Inputs/Outputs`** και συμπληρώνετε:

##### 1) `P2 CAM solid-state synthesis - Practice LFP HE`
* **Output (Quantitative reference ✓):** `Practice LFP cathode active material` = **`1.953125 kg`**
* **Output (χωρίς ✓ — Elementary flow):** `Carbon dioxide, fossil` (`Emission to air/unspecified`) = **`0.272433 kg`**
* **Inputs:**

| Flow (Είσοδος) | Ποσότητα | Μονάδα | Provider (Σύνδεση) |
|---|---:|---|---|
| `lithium carbonate [GREET 2025]` | `0.457395` | `kg` | `[GREET25] lithium carbonate \| GLO` |
| `diammonium phosphate [GREET 2025]` | `1.634944` | `kg` | `[GREET25] diammonium phosphate \| US` |
| `magnetite [GREET 2025]` | `0.95551` | `kg` | `[GREET25] magnetite \| GLO` |
| `electricity, high voltage [GREET 2025]` | `12.404004` | `kWh` | `[GREET25] electricity, high voltage \| EU` |

##### 2) `P3 Cathode electrode - Practice LFP HE`
* **Output (Quantitative reference ✓):** `Practice LFP cathode, HE` = **`2.270005 kg`**
* **Inputs:**

| Flow (Είσοδος) | Ποσότητα / Τύπος (Amount) | Μονάδα | Provider (Σύνδεση) |
|---|---|---|---|
| `Practice LFP cathode active material` | `1.953125` | `kg` | `P2 CAM solid-state synthesis - Practice LFP HE` |
| `carbon black [GREET 2025]` | `0.084005` | `kg` | `[GREET25] carbon black \| US` |
| `polyvinylfluoride [proxy for PVDF] [GREET 2025]` | `0.063004` | `kg` | `[GREET25] polyvinylfluoride [proxy for PVDF] \| US` |
| `N-methyl-2-pyrrolidone [GREET 2025]` | **`2.100134 * (1 - nmp_rec)`** | `kg` | `[GREET25] N-methyl-2-pyrrolidone \| US` |
| `electricity, high voltage [GREET 2025]` | **`2.100134 * nmp_rec * 2.16`** | `kWh` | `[GREET25] electricity, high voltage \| EU` |
| `aluminium collector foil, for Li-ion battery [GREET 2025]` | `0.169871` | `kg` | `[GREET25] aluminium collector foil, for Li-ion battery \| GLO` |

##### 3) `P4 Anode electrode - Practice LFP HE`
* **Output (Quantitative reference ✓):** `Practice LFP anode, HE` = **`1.379253 kg`**
* **Inputs:**

| Flow (Είσοδος) | Ποσότητα | Μονάδα | Provider (Σύνδεση) |
|---|---:|---|---|
| `anode, graphite, for Li-ion battery [GREET 2025]` | `0.954861` | `kg` | `[GREET25] anode, graphite, for Li-ion battery \| GLO` |
| `carbon black [GREET 2025]` | `0.010051` | `kg` | `[GREET25] carbon black \| US` |
| `carboxymethyl cellulose, powder [no data]` | `0.026937` | `kg` | `[no data] carboxymethyl cellulose, powder \| GLO` |
| `synthetic rubber [GREET 2025]` | `0.013268` | `kg` | `[GREET25] synthetic rubber \| US` |
| `water, deionised [no data]` | `1.005117` | `kg` | `[no data] water, deionised \| RER` |
| `copper collector foil, for Li-ion battery [GREET 2025]` | `0.374136` | `kg` | `[GREET25] copper collector foil, for Li-ion battery \| US` |

##### 4) `P5 Cell assembly, formation & aging - Practice LFP HE`
* **Output (Quantitative reference ✓):** `Practice battery cell LFP HE` = **`1.0 kWh`**
* **Inputs:**

| Flow (Είσοδος) | Ποσότητα | Μονάδα | Provider (Σύνδεση) |
|---|---:|---|---|
| `Practice LFP cathode, HE` | `2.270005` | `kg` | `P3 Cathode electrode - Practice LFP HE` |
| `Practice LFP anode, HE` | `1.379253` | `kg` | `P4 Anode electrode - Practice LFP HE` |
| `polyethylene, high density, granulate [GREET 2025]` | `0.188746` | `kg` | `[GREET25] polyethylene, high density, granulate \| US` |
| `extrusion, plastic film [GREET 2025]` | `0.188746` | `kg` | `[GREET25] extrusion, plastic film \| US` |
| `electrolyte, for Li-ion battery [GREET 2025]` | `0.650935` | `kg` | `[GREET25] electrolyte, for Li-ion battery \| US` |
| `sheet rolling, steel [rolling only, no steel] [GREET 2025]` | `0.669998` | `kg` | `[GREET25] sheet rolling, steel [rolling only, no steel] \| US` |
| `electricity, high voltage [GREET 2025]` | `16.165184` | `kWh` | `[GREET25] electricity, high voltage \| EU` |
| `heat, district or industrial, natural gas [GREET 2025]` | **`56.287595`** | **`MJ`** | `[GREET25] heat, district or industrial, natural gas \| US` |

> ⚠️ **Προσοχή:** Η θερμότητα φυσικού αερίου στο `P5` είναι σε **`MJ`** (`56.287595 MJ`), **όχι** σε `kWh`! Πατήστε **Save** (`Ctrl+S` / `Cmd+S`) σε κάθε διεργασία.

#### Βήμα Γ — Δημιουργία του `Product System`
*(Το ίδιο ισχύει και για οποιαδήποτε από τις έτοιμες κυψέλες του φακέλου `Cells/`!)*
1. Ανοίξτε τη διεργασία **`P5 Cell assembly, formation & aging`** (είτε τη δική σας είτε την έτοιμη).
2. Στο tab `General information`, πατήστε **`Create product system`** (πάνω δεξιά).
3. Βεβαιωθείτε ότι είναι επιλεγμένα:
   - **`Auto-link processes`**
   - Provider linking: **`Prefer default providers`**
4. Πατήστε **Finish**.
5. Ελέγξτε στο `General information` του νέου Product System ότι το **Target amount** είναι **`1.0`** και η μονάδα (**Unit**) είναι **`kWh`** (αν γράφει `MJ`, αλλάξτε το σε `kWh`).
6. Ανοίξτε το tab **`Model graph`** για να επιβεβαιώσετε οπτικά ότι συνδέθηκαν όλα τα στάδια (`P2 → P3 → P5` και `P4 → P5`).
7. Πατήστε **Calculate** επιλέγοντας **`ReCiPe 2016 Midpoint (H)`** (ή **`GREET 2025 Multi-Indicator (AR6)`**) και ελέγξτε τις τιμές αναφοράς:
   - **`LFP HE` (base):**
     - `GREET 2025 Multi-Indicator (AR6)`: **`50,27 kg CO₂e/kWh`** | `773,6 MJ CED` | `18,42 kg oil eq` | `0,293 m³` νερό.
     - `ReCiPe 2016 v1.03, midpoint (H)`: **`50,95 kg CO₂e/kWh`** | `17,7 kg oil eq` | `0,293 m³` νερό | `0,074 kg SO₂ eq` | `0,028 kg PM2.5 eq`.
   - **`NMC811 HE` (base):**
     - `GREET 2025 Multi-Indicator (AR6)`: **`62,36 kg CO₂e/kWh`** | `912,3 MJ CED` | `21,72 kg oil eq` | `0,289 m³` νερό *(με `nmp_rec = 0.9` & `ef_elec = 0.1` πέφτει στα **`50,05 kg CO₂e/kWh`**)*.
     - `ReCiPe 2016 v1.03, midpoint (H)`: **`63,14 kg CO₂e/kWh`** | `20,9 kg oil eq` | `0,289 m³` νερό | `0,569 kg SO₂ eq` | `0,173 kg PM2.5 eq`.
   - Στις διαφάνειες οι τιμές είναι περίπου 0,1 kg CO₂e υψηλότερες (π.χ. 63,2 και 51,1 με ReCiPe), γιατί τότε τα 3 υλικά `[no data]` είχαν μια μικρή επιβάρυνση από άλλη βάση. Η διαφορά είναι κάτω από 0,5% σε κάθε κυψέλη.

---

## 6. Συχνά Λάθη & Troubleshooting

* **Λείπουν μονάδες μέτρησης (`kg`, `kWh`, `MJ`) ή αποτυγχάνει το import:**
  Δημιουργήσατε *Empty database* αντί για **`Complete reference data`**. Φτιάξτε νέα βάση επιλέγοντας `Complete reference data` και επαναλάβετε το import.
* **Αποσυμπιέσατε το `.zip` και δεν το βλέπει το Import:**
  Επιλέξτε απευθείας το αρχείο **`.zip`** μέσα από **File → Import → Other → JSON package zip** *(ή **Linked data (JSON-LD)**)*.
* **Το import του `openLCA LCIA methods` (Nexus) φαίνεται να αργεί:**
  Είναι φυσιολογικό — το πακέτο περιέχει πολλές μεθόδους και χιλιάδες characterization factors και μπορεί να χρειαστεί **1–2 λεπτά**. Περιμένετε να ολοκληρωθεί η μπάρα προόδου.
* **Λάθος μονάδα ενέργειας (`MJ` vs `kWh`):**
  Στις διεργασίες με ιδιότητα `Energy`, το openLCA συχνά προεπιλέγει `MJ`. Ελέγξτε τόσο το `P5` (όπου η θερμότητα είναι `MJ` και το ρεύμα/προϊόν κυψέλης είναι `kWh`) όσο και το **Target unit** του `Product System` (`1.0 kWh`).
* **Είχατε εισαγάγει την παλιά έκδοση του πακέτου:**
  Φτιάξτε **νέα** βάση (Βήμα 3.1) και εισαγάγετε το νέο `.zip` εκεί. Αν το εισαγάγετε πάνω στην παλιά βάση, το openLCA κρατά τις παλιές διεργασίες και δεν προσθέτει σωστά τα νέα product systems.
* **Κενός `Default provider`:**
  Κάθε product input (εκτός αν υπάρχει μόνο 1 παραγωγός για τη συγκεκριμένη ροή) πρέπει να έχει συμπληρωμένο **Provider** στο tab `Inputs/Outputs`, αλλιώς η αλυσίδα διακόπτεται.

---

## 7. Οι ασκήσεις των δύο διαλέξεων βήμα βήμα

Εδώ είναι όσα κάναμε στο openLCA στις δύο διαλέξεις, με τη σειρά που τα δείξαμε. Κάθε βήμα κλείνει με μια τιμή ελέγχου, ώστε να ξέρετε αν πήγατε σωστά πριν προχωρήσετε.

- Όλες οι τιμές βγήκαν με openLCA 2.6.1, σε νέα βάση με `Complete reference data` και το `.zip` αυτού του αποθετηρίου.
- Στα πεδία του openLCA γράφετε τους δεκαδικούς με τελεία (`0.9`). Στο κείμενο τους γράφουμε με κόμμα (0,9).
- Στις διαφάνειες οι τιμές είναι έως 0,1 kg CO₂e υψηλότερες και μερικά ποσοστά διαφέρουν κατά 0,1 μονάδα, για τον λόγο που εξηγεί το τέλος της ενότητας 5.2. Ισχύουν οι τιμές αυτού του οδηγού.
- Αν αλλάξετε κάτι σε έτοιμη διεργασία, επαναφέρετέ το μετά την άσκηση. Πιο ασφαλές είναι να δουλεύετε σε δικά σας αντίγραφα (δεξί κλικ → **Copy** και **Paste** στον φάκελο που θέλετε).

### 7.1 Διάλεξη 1 · Χτίζουμε και διαβάζουμε τη NMC811 HE

Σε όλη τη Διάλεξη 1 υπολογίζουμε με τη μέθοδο **`GREET 2025 Multi-Indicator (AR6)`** και διαβάζουμε την κατηγορία **`Climate change (GWP100, AR6)`**. Όπου χρειάζεται, δίνουμε σε παρένθεση και την τιμή με `ReCiPe 2016 v1.03, midpoint (H)`.

#### Βήμα 1 · Τι έχει μέσα ένας έτοιμος provider
1. Ανοίξτε τη διεργασία **`Processes → Battery cells (GREET 2025) → Background GREET 2025 → [GREET25] nickel sulfate | GLO`** και πηγαίνετε στην καρτέλα **`Inputs/Outputs`**.
2. Στην έξοδο είναι 1 kg θειικό νικέλιο, το προϊόν της διεργασίας. Οι υπόλοιπες ροές (CO₂, μεθάνιο, SO₂, σωματίδια, νερό) πηγαίνουν κατευθείαν στο περιβάλλον. Αυτές είναι οι **elementary flows** και δεν έχουν provider, γιατί δεν τις φτιάχνει καμία διεργασία.
3. Σημειώστε πόσο SO₂ έχει. Θα το ξαναβρούμε στην οξίνιση, στη Διάλεξη 2.

#### Βήμα 2 · Τα 5 flows της NMC811 HE
Η βάση έχει ήδη τα flows της NMC811 HE. Για να μη μπερδευτείτε, βάλτε στα δικά σας την κατάληξη `(live)`. Δεξί κλικ στο **`Flows` → New flow**, Flow type **Product**:

| Flow | Reference flow property | Μονάδα |
|---|---|---|
| `NMC811 hydroxide precursor (live)` | `Mass` | `kg` |
| `NMC811 cathode active material (live)` | `Mass` | `kg` |
| `NMC811 cathode, HE (live)` | `Mass` | `kg` |
| `NMC811 anode, HE (live)` | `Mass` | `kg` |
| `battery cell NMC811 HE (live)` | `Energy` | `kWh` |

Είναι τα βελάκια του διαγράμματος P1–P5: το ίζημα, το ενεργό υλικό, η κάθοδος, η άνοδος και η κυψέλη. Την κυψέλη τη μετράμε σε ενέργεια, γιατί η λειτουργική μονάδα είναι 1 kWh κυψέλης. Για την ενέργεια το openLCA έχει βασική μονάδα τα MJ, και αυτό θα το ξαναδούμε στο Βήμα 6.

#### Βήμα 3 · Η P1 από το μηδέν
1. Δεξί κλικ στο **`Processes` → New process**, όνομα `P1 Precursor co-precipitation - NMC811 HE (live)`, Quantitative reference το `NMC811 hydroxide precursor (live)`.
2. Στην καρτέλα **`Inputs/Outputs`** δώστε στην έξοδο **`1.387987 kg`**. Όλη η απογραφή των Degen et al. (2025) είναι γραμμένη ανά 1 kWh κυψέλης, και τόσο ίζημα χρειάζεται μία kWh. Με έξοδο 1 kg θα έπρεπε να διαιρέσετε όλες τις εισόδους με 1,388· το τελικό αποτέλεσμα θα έμενε ίδιο, γιατί το openLCA κλιμακώνει μόνο του.
3. Προσθέστε τις 7 εισόδους και διαλέξτε σε καθεμία provider:

| Είσοδος (flow) | Ποσότητα | Μονάδα | Provider |
|---|---:|---|---|
| `nickel sulfate [GREET 2025]` | `1.860544` | `kg` | `[GREET25] nickel sulfate \| GLO` |
| `manganese sulfate [GREET 2025]` | `0.226924` | `kg` | `[GREET25] manganese sulfate \| GLO` |
| `cobalt sulfate [GREET 2025]` | `0.232928` | `kg` | `[GREET25] cobalt sulfate \| GLO` |
| `sodium hydroxide, without water, in 50% solution state [GREET 2025]` | `1.202198` | `kg` | `[GREET25] sodium hydroxide, without water, in 50% solution state \| US` |
| `ammonia, anhydrous, liquid [GREET 2025]` | `0.175564` | `kg` | `[GREET25] ammonia, anhydrous, liquid \| US` |
| `water, deionised [no data]` | `0.933181` | `kg` | `[no data] water, deionised \| RER` |
| `heat, district or industrial, natural gas [GREET 2025]` | `59.567466` | **`MJ`** | `[GREET25] heat, district or industrial, natural gas \| US` |

   Για το νικέλιο η βάση μας έχει έναν provider. Σε μεγαλύτερες βάσεις θα βρείτε πολλούς, από διαφορετικές χώρες, και η επιλογή αλλάζει το αποτέλεσμα. Αυτή την απόφαση την παίρνετε εσείς.
4. **Τι αφήνουμε έξω.** Από την αντίδραση βγαίνουν και 2,13 kg θειικό νάτριο, περισσότερο από το ίδιο το προϊόν. Δεν το βάζουμε στις εξόδους. Αν το βάζαμε, η διεργασία θα είχε δύο προϊόντα και το openLCA θα ζητούσε κανόνα για να μοιράσει το CO₂ ανάμεσά τους, οπότε η P1 θα έβγαινε πιο ελαφριά. Οι Degen δεν του δίνουν ούτε φορτίο ούτε πίστωση (cut-off). Εσείς τι θα κάνατε;
5. **Save** → **Create product system** (πάνω δεξιά στο `General information`) → **Calculate** με `GREET 2025 Multi-Indicator (AR6)`.
   - ✅ **Τιμή ελέγχου P1: 23,6 kg CO₂e.**
6. **Το λάθος που δεν βγάζει μήνυμα.** Στη θερμότητα κρατήστε τον αριθμό `59.567466` και αλλάξτε μόνο τη μονάδα σε `kWh`. Save και Calculate ξανά.
   - ✅ Βγαίνει **36,2**, πενήντα τοις εκατό πάνω, χωρίς καμία προειδοποίηση. Το πρόγραμμα δεν ξέρει ότι 60 kWh θερμότητας για 1,4 kg ίζημα είναι υπερβολικά πολλές· το καταλαβαίνετε μόνο εσείς, αν ξέρετε περίπου τι αριθμό περιμένετε.
   - Γυρίστε τη μονάδα σε `MJ` πριν συνεχίσετε.

#### Βήμα 4 · Η P2: η P1 γίνεται provider
1. Φτιάξτε ένα ακόμη product flow, `oxygen (live)` (`Mass`, `kg`).
2. New process `P2 CAM calcination - NMC811 HE (live)`, Quantitative reference το `NMC811 cathode active material (live)`:

| | Flow | Ποσότητα | Μονάδα | Provider |
|---|---|---:|---|---|
| Έξοδος | `NMC811 cathode active material (live)` | `1.461988` | `kg` | |
| Είσοδος | `NMC811 hydroxide precursor (live)` | `1.387987` | `kg` | **η δική σας `P1 ... (live)`** |
| Είσοδος | `lithium hydroxide [GREET 2025]` | `0.359892` | `kg` | `[GREET25] lithium hydroxide \| GLO` |
| Είσοδος | `electricity, high voltage [GREET 2025]` | `10.610972` | `kWh` | `[GREET25] electricity, high voltage \| EU` |
| Είσοδος | `oxygen (live)` | `0.120` | `kg` | κανένας |

   Για το ίζημα ο provider είναι η P1 που φτιάξατε στο Βήμα 3. Έτσι δένονται οι διεργασίες μας μεταξύ τους. Το οξυγόνο το αφήνουμε χωρίς provider, όπως οι Degen, που σημαίνει ότι του δίνουμε μηδενικό αποτύπωμα. Είναι λογικό;
3. Save → Create product system → Calculate.
   - ✅ **Τιμή ελέγχου P2: 35,9 kg CO₂e.** Τα 23,6 είναι η P1 που κουβαλά μέσα της, περίπου 8,5 το υδροξείδιο του λιθίου και 3,8 το ρεύμα του φούρνου.

#### Βήμα 5 · P3, P4 και P5: μία ιδέα από καθεμία
Ανοίξτε τις έτοιμες διεργασίες στον φάκελο **`Cells → NMC811 HE`**:

- **`P3 Cathode electrode - NMC811 HE`.** Η είσοδος του διαλύτη NMP είναι τύπος: `1.57203 * (1 - nmp_rec)`. Η `nmp_rec` είναι το μερίδιο του διαλύτη που ανακτούμε, και τώρα είναι μηδέν. Στη Διάλεξη 2 την ανεβάζουμε στο 0,9.
- **`P4 Anode electrode - NMC811 HE`.** Οι Degen έχουν λίγο SiO στην άνοδο. Το SiO λείπει από τη βάση, οπότε βάλαμε το πιο κοντινό υλικό που υπάρχει, μεταλλουργικό πυρίτιο (`silicon, metallurgical grade [proxy for SiO] [GREET 2025]`), και το γράψαμε ως παραδοχή. Αυτό είναι ένα **proxy**.
- **`P5 Cell assembly, formation & aging - NMC811 HE`.** Η έξοδος είναι 1 kWh. Ανοίξτε και τον provider του ατσάλινου περιβλήματος, `[GREET25] sheet rolling, steel [rolling only, no steel] | US`: μετράει μόνο την έλαση και καθόλου τον ίδιο τον χάλυβα. Τέτοιες επιλογές τις βλέπετε μόνο αν ανοίξετε τον provider.

#### Βήμα 6 · Product system και model graph
1. Στην έτοιμη `P5 Cell assembly, formation & aging - NMC811 HE` πατήστε **Create product system**, με **Auto-link processes** και **Prefer default providers**. Το openLCA ψάχνει προς τα πίσω ποιος φτιάχνει την κάθοδο, ποιος την άνοδο και ούτω καθεξής, μέχρι τα υλικά του GREET.
2. Ελέγξτε το **Target amount**: πρέπει να γράφει **`1.0 kWh`**.
   - ✅ Αν μείνει σε MJ, το αποτέλεσμα βγαίνει **17,3**, δηλαδή 62,4 ÷ 3,6.
3. Ανοίξτε το **Model graph**. Είναι το διάγραμμα P1–P5 του μαθήματος, φτιαγμένο από το πρόγραμμα με βάση τα flows και τις διεργασίες.

Η βάση έχει ήδη ένα έτοιμο product system με όνομα `NMC811 HE` στον ίδιο φάκελο. Δίνει τα ίδια αποτελέσματα και το χρησιμοποιούμε στη Διάλεξη 2.

#### Βήμα 7 · Calculate και contribution tree
1. **Calculate** με `GREET 2025 Multi-Indicator (AR6)`.
   - ✅ **Τιμή ελέγχου NMC811 HE: 62,4 kg CO₂e/kWh** (με ReCiPe: 63,1).
2. Καρτέλα **`Contribution tree`**. Κάθε κόμβος δείχνει τη διεργασία μαζί με όλη την ανάντη αλυσίδα της. Η συνεισφορά κάθε σταδίου είναι η τιμή του κόμβου μείον τους κόμβους που τον τροφοδοτούν:

| Κόμβος | Τιμή κόμβου | Στάδιο | Συνεισφορά σταδίου | Μερίδιο |
|---|---:|---|---:|---:|
| `P5 Cell assembly` | 62,4 | P5 συναρμολόγηση | 62,4 − 45,2 − 8,5 = 8,6 | 14% |
| `P3 Cathode electrode` | 45,2 | P3 κάθοδος | 45,2 − 35,9 = 9,3 | 15% |
| `P2 CAM calcination` | 35,9 | P2 πύρωση | 35,9 − 23,6 = 12,3 | 20% |
| `P1 Precursor co-precipitation` | 23,6 | P1 ίζημα | 23,6 | 38% |
| `P4 Anode electrode` | 8,5 | P4 άνοδος | 8,5 | 14% |

3. Ανοίξτε τους κόμβους ένα επίπεδο πιο κάτω. Τέσσερα υλικά εξηγούν περίπου το 60% της κυψέλης: θειικό νικέλιο 23%, υδροξείδιο του λιθίου 14%, διαλύτης NMP 12% και γραφίτης 11%. Το ρεύμα δίνει άλλο 14% και η θερμότητα 12%.
4. Για εικόνα της ροής, ανοίξτε το **Sankey diagram** με cut-off 3%.

Αν ήσασταν ο μηχανικός του εργοστασίου και μπορούσατε να αλλάξετε ένα πράγμα, από πού θα ξεκινούσατε;

#### Βήμα 8 · Πόσο κοντά είμαστε στους Degen
Οι Degen et al. (2025), με τη δική τους βάση και τη ReCiPe (H), βρίσκουν **65,54 kg CO₂e/kWh**. Εμείς βγάζουμε 62,4 με AR6 (4,9% χαμηλότερα) και 63,1 με ReCiPe (3,7% χαμηλότερα). Στο σύνολο συμφωνούμε. Στάδιο προς στάδιο οι διαφορές είναι μεγαλύτερες, γιατί οι providers μας διαφέρουν από τους δικούς τους. Με άλλη βάση λοιπόν μπορεί να αλλάξουν τα hotspots, ακόμα κι αν η απογραφή μείνει ίδια, και αυτό το γράφετε πάντα στη μελέτη σας.

#### Τι δεν βλέπει το μοντέλο
1. **Το λίθιο είναι μέσος όρος.** Λίθιο από αλμυρή λίμνη στη Χιλή έχει μικρό αποτύπωμα. Λίθιο από πέτρωμα στην Αυστραλία, που διυλίζεται με κάρβουνο στην Κίνα, έχει πολλαπλάσιο.
2. **Το ατσάλινο περίβλημα μετράει μόνο την έλαση** (Βήμα 5). Πόσο θα ανέβαινε το αποτέλεσμα με τον χάλυβα;
3. **Το οξυγόνο έχει μηδενικό αποτύπωμα και ο διαλύτης που χάνεται δεν καίγεται.** Και τα δύο είναι παραδοχές που αλλάζουν με μία παράμετρο.
4. **Μετρήσαμε έναν δείκτη, ανά kWh χωρητικότητας.** Τι γίνεται με την οξίνιση από το SO₂ του νικελίου; Και αν μια κυψέλη κρατάει διπλάσιους κύκλους; Από εδώ ξεκινά η Διάλεξη 2.

#### Για το σπίτι · LFP HE
Χτίστε τη LFP HE όπως στην ενότητα 5.2, ή φτιάξτε product system από την έτοιμη `P5 Cell assembly, formation & aging - LFP HE`.

- ✅ **Τιμή ελέγχου LFP HE: 50,3 kg CO₂e/kWh** με AR6 (με ReCiPe: 50,9). Αν βγει κάτι άλλο, ελέγξτε πρώτα τις μονάδες και το Target amount.

---

### 7.2 Διάλεξη 2 · Από το αποτέλεσμα στην απόφαση

Σε όλη τη Διάλεξη 2 υπολογίζουμε με **`ReCiPe 2016 v1.03, midpoint (H)`**. Στη λίστα υπάρχει και η «ReCiPe 2016 v1.03, midpoint (H) no LT»· όλες οι τιμές είναι με την πρώτη. Στο παράθυρο του **Calculate** επιλέξτε:

- **Calculation type:** `Eager/All`
- **Allocation method:** `As defined in processes`
- **Impact assessment method:** `ReCiPe 2016 v1.03, midpoint (H)`
- **Parameter set:** το σενάριο που θέλετε (δείτε το Μέρος Α)

Το σύνολο φαίνεται στην καρτέλα **`Impact analysis`**, γραμμή `Climate change`, σε kg CO₂e.

Στους φακέλους **`Cells → NMC811 HE`** και **`Cells → LFP HE`** υπάρχουν έτοιμα τα product systems `NMC811 HE` και `LFP HE` με όλα τα parameter sets της διάλεξης. Μπορείτε να τα χρησιμοποιήσετε όπως είναι, ή να φτιάξετε δικά σας από την P5 και να προσθέσετε τα sets μόνοι σας, όπως στο μάθημα.

#### Εισαγωγή · Οι οκτώ χημείες ανά στάδιο (Σχ. 1)
Φτιάξτε product system από την P5 κάθε χημείας HE (Βήμα 6 της Διάλεξης 1, Target `1.0 kWh`) και υπολογίστε. Τα στάδια βγαίνουν από το contribution tree, όπως στο Βήμα 7. Στις LFP και LMFP το δέντρο ξεκινά από την P2, γιατί δεν έχουν πρόδρομη ένωση.

| Κυψέλη HE | P1 | P2 | P3 | P4 | P5 | Σύνολο (kg CO₂e/kWh) |
|---|---:|---:|---:|---:|---:|---:|
| NCA | 23,4 | 11,5 | 8,8 | 10,7 | 8,6 | **62,9** |
| NMC532 | 25,0 | 13,1 | 11,7 | 11,0 | 10,0 | **70,8** |
| NMC622 | 26,3 | 12,7 | 11,4 | 11,0 | 9,9 | **71,2** |
| NMC811 | 23,9 | 12,4 | 9,5 | 8,6 | 8,8 | **63,1** |
| NMC900 | 22,5 | 11,2 | 8,6 | 7,2 | 8,2 | **57,6** |
| LFP | — | 12,8 | 13,2 | 12,7 | 12,3 | **50,9** |
| LMFP | — | 12,7 | 12,2 | 11,2 | 11,8 | **47,8** |
| NaNFM442 | 23,6 | 7,7 | 16,4 | 4,0 | 14,4 | **66,1** |

Λόγω στρογγυλοποίησης, το άθροισμα των σταδίων μπορεί να διαφέρει κατά 0,1 από το σύνολο. Όπου υπάρχει P1, είναι το μεγαλύτερο στάδιο (22,5–26,3 kg). Στη NMC811 το θειικό νικέλιο δίνει περίπου το 61% της P1· το βλέπετε αν ανοίξετε τον κόμβο της P1.

#### Μέρος Α1 · Ανάλυση ευαισθησίας: ο διαλύτης NMP (Πίν. 2)
**Πώς είναι χτισμένο.** Στην P3 κάθε χημείας, για τη NMC811 HE:

| Ροή στην P3 | Τύπος |
|---|---|
| `N-methyl-2-pyrrolidone` (είσοδος, kg) | `1.57203 * (1 - nmp_rec)` |
| `electricity, high voltage` για την ανάκτηση (είσοδος, kWh) | `1.57203 * nmp_rec * 2.16` |
| `Carbon dioxide, fossil` (έξοδος, kg) | `1.57203 * (1 - nmp_rec) * nmp_burn * 2.2197` |

Με ανάκτηση αγοράζουμε λιγότερο NMP και ξοδεύουμε ρεύμα για την απόσταξη. Με καύση, ο διαλύτης που χάνεται γίνεται CO₂ (2,2197 kg CO₂ ανά kg NMP).

**Βήματα.** Τα σενάρια αποθηκεύονται μέσα στο product system. Οι global parameters της βάσης μένουν στις αρχικές τιμές τους.
1. Ανοίξτε το product system → καρτέλα **`Parameters`**.
2. **Add parameter set** → «Βάση», χωρίς αλλαγές, και σημειώστε το **Is baseline**.
3. **Add parameter set** → «Ανάκτηση 90%». Με το **+** προσθέστε τη global parameter `nmp_rec` με τιμή `0.9`.
4. **Add parameter set** → «Καύση», με `nmp_burn` = `1`.
5. **Save** → **Calculate** και στο **Parameter set** διαλέξτε το σενάριο.
6. Στην **`Impact analysis`** διαβάστε όλες τις κατηγορίες. Επαναλάβετε για τη LFP HE.

✅ Τιμές ελέγχου, κλιματική αλλαγή (kg CO₂e/kWh κυψέλης):

| Parameter set | NMC811 HE | LFP HE |
|---|---:|---:|
| Βάση | 63,1 | 50,9 |
| Ανάκτηση 90% | 57,6 | 43,6 |
| Καύση | 66,6 | 55,6 |

Μεταβολή από τη βάση (%) σε πέντε κατηγορίες:

| Κατηγορία στο openLCA | Στη διαφάνεια | NMC811 Ανάκτηση | NMC811 Καύση | LFP Ανάκτηση | LFP Καύση |
|---|---|---:|---:|---:|---:|
| `Climate change` | Κλιματική αλλαγή | −8,8 | +5,5 | −14,5 | +9,1 |
| `Energy resources: non-renewable, fossil` | Ορυκτοί ενεργειακοί πόροι | −13,3 | 0 | −21,1 | 0 |
| `Water use` | Κατανάλωση νερού | **+1,2** | 0 | **+1,6** | 0 |
| `Particulate matter formation` | Σωματίδια PM2,5 | −0,5 | 0 | −4,6 | 0 |
| `Acidification: terrestrial` | Οξίνιση εδάφους | −0,4 | 0 | −4,0 | 0 |

- **Μετατόπιση επιβάρυνσης.** Η ανάκτηση μειώνει την κλιματική αλλαγή και τους ορυκτούς πόρους, γιατί αγοράζουμε λιγότερο διαλύτη. Η κατανάλωση νερού ανεβαίνει, γιατί η απόσταξη θέλει ρεύμα, και το ρεύμα είναι η μεγαλύτερη πηγή νερού του μοντέλου (23% στη NMC811, 27% στη LFP).
- **Η καύση** προσθέτει μόνο CO₂, οπότε αλλάζει μόνο η κλιματική αλλαγή.
- **Σωματίδια και οξίνιση στη NMC811.** Το θειικό νικέλιο δίνει το 87% των σωματιδίων και το 90% της οξίνισης. Γι' αυτό οι αλλαγές στο εργοστάσιο τα μετακινούν ελάχιστα.
- **Γιατί πέντε κατηγορίες.** Το υπόβαθρο GREET καταγράφει 12 εκπομπές στον αέρα (CO₂, CH₄, N₂O, NOx, SO₂, PM, CO, NMVOC, νερό, CF₄, C₂F₆) και 3 ορυκτούς πόρους. Η τοξικότητα, ο ευτροφισμός, η χρήση γης και οι μεταλλικοί πόροι βγαίνουν λοιπόν μηδέν, και μια μετατόπιση προς αυτές τις κατηγορίες μένει έξω από το μοντέλο.

#### Μέρος Α2 · Σενάρια ενέργειας στο εργοστάσιο (Πίν. 3)
**Πώς είναι χτισμένο.** Οι `ef_elec` και `ef_heat` κλιμακώνουν όλες τις στοιχειώδεις ροές των δύο διεργασιών ενέργειας του υποβάθρου:
- `[GREET25] electricity, high voltage | EU`: κάθε ροή είναι `ποσότητα * (ef_elec / 0.354429)`
- `[GREET25] heat, district or industrial, natural gas | US`: κάθε ροή είναι `ποσότητα * (ef_heat / 0.081264)`

Με `ef_elec` = 0,1 λοιπόν όλες οι ροές του ρεύματος, και το νερό, πέφτουν στο 28% (0,1/0,354).

**Βήματα.** Στο ίδιο product system προσθέστε τρία parameter sets, όπως στο Α1:

| Parameter set | Τιμές |
|---|---|
| Ρεύμα | `ef_elec` = `0.1` (δίκτυο με πολλές ΑΠΕ) |
| Θερμότητα | `ef_heat` = `0` (οριακή περίπτωση) |
| Συνδυασμός | `nmp_rec` = `0.9` και `ef_elec` = `0.1` |

✅ Τιμές ελέγχου, κλιματική αλλαγή (kg CO₂e/kWh κυψέλης):

| Parameter set | NMC811 HE | LFP HE |
|---|---:|---:|
| Βάση | 63,1 | 50,9 |
| Ρεύμα | 57,0 | 43,6 |
| Θερμότητα | 55,4 | 46,3 |
| Συνδυασμός | 50,6 | 35,1 |

Μεταβολή από τη βάση (%):

| Κατηγορία | NMC811 Ρεύμα | NMC811 Θερμότητα | NMC811 Συνδυασμός | LFP Ρεύμα | LFP Θερμότητα | LFP Συνδυασμός |
|---|---:|---:|---:|---:|---:|---:|
| Κλιματική αλλαγή | −9,8 | −12,2 | −19,8 | −14,4 | −9,1 | −31,0 |
| Ορυκτοί ενεργειακοί πόροι | −7,9 | −13,9 | −22,3 | −11,2 | −9,9 | −33,8 |
| Κατανάλωση νερού | −16,7 | −0,5 | −17,6 | −19,7 | −0,3 | −20,9 |
| Σωματίδια PM2,5 | −1,4 | −0,9 | −2,2 | −10,8 | −3,5 | −16,9 |
| Οξίνιση εδάφους | −1,2 | −0,7 | −1,8 | −11,2 | −3,1 | −16,8 |

Εδώ μειώνονται όλες οι κατηγορίες, και ο λόγος είναι ο τρόπος που χτίσαμε το μοντέλο: η `ef_elec` κλιμακώνει όλες τις ροές του ρεύματος με τον ίδιο συντελεστή. Ένα δίκτυο με φωτοβολταϊκά και ανεμογεννήτριες θέλει περισσότερα μέταλλα και γη, κατηγορίες που το υπόβαθρο δεν καταγράφει. Για να φανεί αυτή η μετατόπιση χρειάζεται ξεχωριστή διεργασία ρεύματος από ΑΠΕ με πλήρη απογραφή.

#### Μέρος Β · Δεύτερη ζωή ή άμεση ανακύκλωση (Σχ. 2–4)
**Το μοντέλο.** Φάκελος **`Teaching → EV battery - SL vs Recycling`**. Η λειτουργική μονάδα είναι ένα NMC pack 60 kWh (400 kg) στο τέλος της 1ης ζωής, μαζί με 75.600 kWh αποθήκευσης σε στατική εφαρμογή (`E_sl`). Το σενάριο Β δεν δίνει αποθήκευση, οπότε προσθέτουμε μια νέα μπαταρία που τη δίνει (B3–B5), ώστε τα δύο σενάρια να παρέχουν την ίδια υπηρεσία (επέκταση ορίων).

| Σενάριο A · 2η ζωή | Τύπος | Σενάριο Β · ανακύκλωση και νέα μπαταρία | Τύπος |
|---|---|---|---|
| A1 Συλλογή | μεταφορά 500 km | B1 Συλλογή | μεταφορά 500 km |
| A2 Έλεγχος, νέο BMS, 10% απόρριψη | `e_test`, `reject * m_batt`, `m_repurp` | B2 Ανακύκλωση τώρα | `m_batt` |
| A3 Λειτουργία 2ης ζωής | `E_sl * (1 / eff_sl - 1)` kWh | B3 Νέα στατική μπαταρία | `cap_new_eq` kWh |
| A4 Ανακύκλωση μετά | `(1 - reject) * m_batt` | B4 Λειτουργία νέας | `E_sl * (1 / eff_new - 1)` kWh |
| | | B5 Τέλος ζωής νέας | `cap_new_eq * m_spec_new` |

**Βήματα.**
1. Ανοίξτε το product system `Scenario A - Second life (FU)` → **Calculate** με ReCiPe (H), parameter set «Βάση». Το ίδιο για το `Scenario B - Direct recycling (FU)`.
2. Στο **`Contribution tree`** διαβάστε τη συνεισφορά κάθε σταδίου.

✅ Τιμές ελέγχου (kg CO₂e ανά pack):

| A1 | A2 | A3 | A4 | **Σύνολο A** | B1 | B2 | B3 | B4 | B5 | **Σύνολο B** |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 166 | 2.940 | −810 | **2.315,5** | 20 | −920 | 1.225 | 2.301 | −264 | **2.362,1** |

Το A βγαίνει 47 kg χαμηλότερα (−2,0%), διαφορά μικρότερη από την αβεβαιότητα των παραδοχών. Οι διεργασίες αυτού του μοντέλου εκπέμπουν μόνο CO₂, οπότε η μέθοδος GREET δίνει τις ίδιες τιμές.

**Ποιες τιμές αλλάζουν την κατάταξη.** Και τα δύο product systems έχουν έτοιμα parameter sets. Υπολογίστε καθένα:

| Parameter set | Σενάριο A | Σενάριο B | Πιο χαμηλά βγαίνει |
|---|---:|---:|---|
| Βάση | 2.315,5 | 2.362,1 | A |
| `eff_sl` = 0,85 | 4.044,9 | 2.362,1 | B |
| `soh` = 0,70 | 740,5 | 614,5 | B |
| `ef_grid` = 0,10 | 3,0 | 460,0 | A |
| `ef_grid` = 0,70 | 5.553,0 | 5.025,0 | B |

Τα σημεία ισορροπίας, όπου τα δύο σενάρια βγαίνουν ίσα, είναι **`soh` = 0,774** (βάση 0,80), **`eff_sl` = 0,899** (βάση 0,90) και **`ef_grid` = 0,378 kg CO₂e/kWh** (βάση 0,35). Η 2η ζωή κερδίζει όταν `soh` > 0,77, `eff_sl` > 0,899 και `ef_grid` < 0,38. Η βασική απόδοση 0,90 είναι σχεδόν πάνω στο σημείο ισορροπίας, γι' αυτό μια μικρή μείωση αντιστρέφει την κατάταξη. Για να βρείτε ένα σημείο ισορροπίας μόνοι σας, φτιάξτε sets με διαδοχικές τιμές της παραμέτρου και δείτε πού αλλάζει πρόσημο η διαφορά A − B.

#### Μέρος Γ1 · Αβεβαιότητα: Monte Carlo στο openLCA
Δίνουμε κατανομή στις δύο παραμέτρους που γνωρίζουμε λιγότερο καλά. Όλα τα άλλα δεδομένα μένουν σταθερά. Το parameter set «Αβεβαιότητα» υπάρχει έτοιμο στα `NMC811 HE` και `LFP HE`:

| Παράμετρος | Τι εκφράζει | Κατανομή | Τιμές |
|---|---|---|---|
| `ef_elec` | ρεύμα του εργοστασίου, ανάλογα με τη χώρα | `Triangle distribution` | Minimum `0.10` · Mode `0.354429` · Maximum `0.60` |
| `nmp_rec` | ανάκτηση του διαλύτη NMP | `Uniform distribution` | Minimum `0` · Maximum `0.9` |

Για να το φτιάξετε μόνοι σας: **Add parameter set** «Αβεβαιότητα» → **+** τις `ef_elec` και `nmp_rec` → στη στήλη **Uncertainty** κάθε γραμμής δώστε την κατανομή του πίνακα. Η στήλη **Value** μένει στη βασική τιμή.

**Βήματα.**
1. **Calculate**: Parameter set «Αβεβαιότητα», Calculation type **`Monte Carlo Simulation`**, **Number of iterations** `200`, ReCiPe (H).
2. Στο αποτέλεσμα διαλέξτε `Climate change`: ιστόγραμμα, μέση τιμή, τυπική απόκλιση και εκατοστημόρια 5% και 95%.
3. Το ίδιο για τη LFP HE. Οι 200 επαναλήψεις θέλουν περίπου δύο λεπτά.

✅ Τιμές ελέγχου (200 επαναλήψεις, kg CO₂e/kWh). Κάθε προσομοίωση είναι τυχαία, οπότε οι δικές σας τιμές θα διαφέρουν λίγο:

| Κυψέλη | Βάση | Μέση τιμή | 5% | 95% |
|---|---:|---:|---:|---:|
| NMC811 HE | 63,1 | περίπου 60,2 | περίπου 55,2 | περίπου 65,3 |
| LFP HE | 50,9 | περίπου 47,3 | περίπου 39,7 | περίπου 53,0 |

Η μέση τιμή βγαίνει κάτω από τη βάση, γιατί η βάση έχει `nmp_rec` = 0, στο κάτω άκρο της κατανομής. Για να συγκρίνετε τις δύο κυψέλες, πατήστε **Export to Excel** και στις δύο και συγκρίνετε κάθε τιμή της μίας με κάθε τιμή της άλλης: η LFP βγαίνει χαμηλότερα σχεδόν σε όλα τα ζεύγη. Το set αλλάζει μόνο τον υπολογισμό· η βάση μένει όπως ήταν.

**Το Monte Carlo των διαφανειών.** Στη διάλεξη δείξαμε και ένα δεύτερο Monte Carlo, με 10.000 επαναλήψεις και κατανομή log-normal σε κάθε είσοδο, από τους βαθμούς ποιότητας δεδομένων (pedigree). Το τρέξαμε με Python πάνω στο ίδιο μοντέλο. Το εύρος 95% ήταν περίπου ±7% γύρω από κάθε τιμή (CV 3,5–3,9%), η LFP βγήκε χαμηλότερα από τη NMC811 σε όλα τα ζεύγη, και η Na-ion (NaNFM442) σε περίπου 14% των ζευγών. Στο openLCA το ίδιο γίνεται αν δώσετε σε κάθε είσοδο κατανομή `Log-normal distribution` από τη στήλη **Uncertainty** της καρτέλας `Inputs/Outputs`. Ξεκινήστε από μία διεργασία, π.χ. την P1 της NMC811, και δείτε πόσο ανοίγει το εύρος.

#### Μέρος Γ2 · Αποτύπωμα ανά kWh ζωής, Ε2 (Σχ. 8)
Ε2 = Ε1 ÷ (κύκλοι × DoD 0,8 × μέσο SOH 0,9). Οι κύκλοι ζωής είναι ενδεικτικοί.

| Κυψέλη | Κύκλοι | kWh ζωής ανά kWh κυψέλης | Target amount (kWh) | Ε1 (kg) | ✅ Ε2 (g CO₂e/kWh) |
|---|---:|---:|---:|---:|---:|
| LFP | 4.000 | 2.880 | `0.000347` | 50,9 | 17,7 |
| LMFP | 3.000 | 2.160 | `0.000463` | 47,8 | 22,1 |
| NaNFM442 | 3.000 | 2.160 | `0.000463` | 66,1 | 30,6 |
| NMC532 | 2.000 | 1.440 | `0.000694` | 70,8 | 49,2 |
| NMC622 | 2.000 | 1.440 | `0.000694` | 71,2 | 49,5 |
| NCA | 1.500 | 1.080 | `0.000926` | 62,9 | 58,3 |
| NMC811 | 1.500 | 1.080 | `0.000926` | 63,1 | 58,5 |
| NMC900 | 1.200 | 864 | `0.001157` | 57,6 | 66,7 |

Δύο τρόποι:
- **Με διαίρεση.** Για τη NMC811: 63,1 ÷ 1.080 = 0,0585 kg = 58,5 g.
- **Μέσα στο openLCA.** Στο product system γράψτε στο **Target amount** την ποσότητα της τέταρτης στήλης και πατήστε Calculate. Το αποτέλεσμα είναι σε kg ανά kWh ζωής. Μετά επαναφέρετε το Target amount σε `1.0`.

Η κατάταξη αλλάζει. Ανά kWh κυψέλης προηγείται η LMFP, ανά kWh ζωής η LFP (17,7 έναντι 58,5 g για τη NMC811).

#### Μέρος Δ · Κόστος κύκλου ζωής (Σχ. 9)
Κόστος ανά kWh κυψέλης = Σ (ποσότητα κάθε εισόδου P1–P5 × τιμή αγοράς) + 25 USD/kWh μετατροπή (εργασία, αποσβέσεις, γενικά έξοδα, απώλειες). Κόστος ανά kWh ζωής = κόστος ανά kWh κυψέλης ÷ kWh ζωής (Μέρος Γ2).

Ενδεικτικές τιμές αγοράς (USD του 2024, ανά kg, εκτός αν γράφει αλλιώς):

| Είσοδος | USD | Είσοδος | USD | Είσοδος | USD |
|---|---:|---|---:|---|---:|
| nickel sulfate | 6,0 | carbon black | 1,5 | polyethylene | 1,3 |
| cobalt sulfate | 9,0 | polyvinylfluoride | 15,0 | extrusion, plastic film | 0,8 |
| manganese sulfate | 1,0 | N-methyl-2-pyrrolidone | 3,0 | electrolyte | 8,0 |
| aluminium sulfate | 0,3 | aluminium collector foil | 6,0 | sheet rolling, steel | 0,4 |
| sodium hydroxide | 0,5 | anode, graphite | 5,0 | silicon | 3,0 |
| ammonia | 0,6 | carboxymethyl cellulose | 3,0 | diammonium phosphate | 0,7 |
| water, deionised | 0,005 | synthetic rubber | 2,5 | magnetite | 0,3 |
| lithium hydroxide | 11,0 | copper collector foil | 11,0 | iron sulfate | 0,2 |
| lithium carbonate | 11,0 | electricity (ανά kWh) | 0,12 | soda ash | 0,35 |
| activated carbon | 8,0 | heat (ανά MJ) | 0,012 | manganese oxide | 2,0 |

✅ Τιμές ελέγχου:

| Κυψέλη | Υλικά και ενέργεια (USD/kWh) | + μετατροπή | Ανά kWh κυψέλης | Ανά kWh ζωής |
|---|---:|---:|---:|---:|
| NMC811 HE | 37,8 | 25 | 62,8 USD | 5,8 σεντς |
| LFP HE | 33,9 | 25 | 58,9 USD | 2,0 σεντς |

Ανά kWh ζωής η LFP κοστίζει περίπου το ένα τρίτο της NMC811. Όπως και στο Ε2, η διάρκεια ζωής βαραίνει περισσότερο από το κόστος παραγωγής.

**Στο openLCA** (σε αντίγραφα των P1–P5, γιατί τα βήματα αλλάζουν τις διεργασίες):
1. Σε κάθε είσοδο, στην καρτέλα **`Inputs/Outputs`**, στη στήλη **Costs/Revenues**, δώστε το κόστος της ποσότητας (ποσότητα × τιμή) σε `United States dollar`.
2. **Save** → product system → **Calculate** με ενεργό το **Include cost calculation**.
3. Το αποτέλεσμα δείχνει τα **Net costs** της κυψέλης και τη συνεισφορά κάθε διεργασίας. Προσθέστε τα 25 USD της μετατροπής. Για το κόστος ανά kWh ζωής χρησιμοποιήστε το Target amount του Μέρους Γ2.

#### Κλείσιμο · Τι λείπει και ερωτήματα για συζήτηση
**Midpoints και endpoints.** Οι δείκτες της βάσης μας (κλιματική αλλαγή, σωματίδια, φωτοχημικό όζον, οξίνιση, νερό, ορυκτοί πόροι) καταλήγουν στις τρεις περιοχές προστασίας της ReCiPe: ανθρώπινη υγεία (DALY), οικοσυστήματα (είδη · έτος) και πόροι (USD). Αν υπολογίσετε με `ReCiPe 2016 v1.03, endpoint (H)` από το ίδιο πακέτο του Nexus, θα δείτε το αποτέλεσμα σε αυτές τις μονάδες. Λείπουν η τοξικότητα, η οικοτοξικότητα, η σπανιότητα μετάλλων (Ni, Co, Li) και η χρήση γης· αυτά τα γράφουμε στα όρια της μελέτης.

**Ποια μπαταρία για ποια χρήση; (άσκηση σε ομάδες)** Για κάθε εφαρμογή επιλέξτε κυψέλη και λειτουργική μονάδα, και στηρίξτε την επιλογή με αποτελέσματα από το openLCA:

| Εφαρμογή | Τι ξέρουμε | Ερώτηση |
|---|---|---|
| Αστικό λεωφορείο | Φόρτιση κάθε μέρα, χιλιάδες κύκλοι. Χώρος και βάρος λιγότερο κρίσιμα. Ανά kWh ζωής η LFP βγαίνει περίπου 3,3 φορές καλύτερη από τη NMC811. | Ποιο κριτήριο βαραίνει περισσότερο; |
| Σπορ EV μεγάλης εμβέλειας | Αυστηρό όριο μάζας και όγκου (Wh/kg), λίγοι πλήρεις κύκλοι, κρίσιμος ο εφοδιασμός Ni και Co. Στη NMC811 το θειικό νικέλιο είναι το μεγαλύτερο hotspot. | Πώς μειώνετε το αποτύπωμα; |
| Στατική αποθήκευση | Μία πλήρης φόρτιση την ημέρα, η μάζα δεν μετράει. Η 2η ζωή κερδίζει μόνο με καλή απόδοση. | Νέα μπαταρία ή 2η ζωή, και ποιο δίκτυο τη φορτίζει; |

**Ερωτήματα για συζήτηση.**
1. Αν το εργοστάσιο ήταν στη Νορβηγία, ποια χημεία θα είχε το μικρότερο αποτύπωμα ανά kWh κυψέλης; (Φτιάξτε σε κάθε χημεία ένα parameter set με πολύ χαμηλό `ef_elec`.)
2. Υπό ποιες συνθήκες η 2η ζωή παύει να είναι προτιμότερη;
3. Ποια λειτουργική μονάδα θα επιλέγατε για την μπαταρία ενός λεωφορείου;
4. Πώς θα παρουσιάζατε την αβεβαιότητα σε μια δήλωση αποτυπώματος;
5. Ποια παράμετρο του εργοστασίου θα αλλάζατε πρώτη και για ποιο λόγο;
