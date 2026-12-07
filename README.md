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

Κατεβάστε το πακέτο **`battery_cells_greet2025_jsonld.zip`** (238 KB) και κρατήστε το αρχείο σε μορφή ZIP:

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
   - **`Background proxies (ecoinvent 3.12)`:** Περιέχει **3 black-box LCIA proxies** με πρόθεμα **`[ei312-proxy]`** για τα 3 υλικά που λείπουν ή είναι μηδενικά στο GREET 2025 (`carboxymethyl cellulose, powder | GLO`, `iron sulfate | RER`, `water, deionised | RER`).
   - **`Cells`:** Περιέχει τις **16 κυψέλες** (8 χημείες × σχεδιασμοί `HE` High-Energy και `HP` High-Power), οργανωμένες σε διαδοχικές διεργασίες `P1`–`P5`.
2. **`Indicators and parameters → Global parameters`**:
   - **`nmp_rec`** (default `0.0`): ποσοστό ανάκτησης διαλύτη NMP.
   - **`nmp_burn`** (default `0.0`): μερίδιο του NMP που δεν ανακτάται και καίγεται σε CO₂ (`1` = πλήρης οξείδωση, 2,22 kg CO₂/kg NMP· στη NMC811 HE περίπου +3,5 kg CO₂e/kWh).
   - **`ef_elec`** (default `0.354429`): συντελεστής κλιματικής αλλαγής ηλεκτρισμού (`kg CO₂e/kWh`).
   - **`ef_heat`** (default `0.081264`): συντελεστής κλιματικής αλλαγής θερμότητας φυσικού αερίου (`kg CO₂e/MJ`).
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
| `carboxymethyl cellulose, powder [ei312-proxy]` | `0.026937` | `kg` | `[ei312-proxy] carboxymethyl cellulose, powder \| GLO` |
| `synthetic rubber [GREET 2025]` | `0.013268` | `kg` | `[GREET25] synthetic rubber \| US` |
| `water, deionised [ei312-proxy]` | `1.005117` | `kg` | `[ei312-proxy] water, deionised \| RER` |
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
     - `GREET 2025 Multi-Indicator (AR6)`: **`50,38 kg CO₂e/kWh`** | `775,0 MJ CED` | `18,45 kg oil eq` | `0,294 m³` νερό.
     - `ReCiPe 2016 Midpoint (H)`: **`~51,1 kg CO₂e/kWh`** | `17,7 kg oil eq` | `0,294 m³` νερό | `0,074 kg SO₂ eq` | `0,028 kg PM2.5 eq`.
   - **`NMC811 HE` (base):**
     - `GREET 2025 Multi-Indicator (AR6)`: **`62,43 kg CO₂e/kWh`** | `913,3 MJ CED` | `21,74 kg oil eq` | `0,290 m³` νερό *(με `nmp_rec = 0.9` & `ef_elec = 0.1` πέφτει στα **`50,13 kg CO₂e/kWh`**)*.
     - `ReCiPe 2016 Midpoint (H)`: **`~63,2 kg CO₂e/kWh`** | `20,9 kg oil eq` | `0,290 m³` νερό | `0,569 kg SO₂ eq` | `0,173 kg PM2.5 eq`.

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
* **Κενός `Default provider`:**
  Κάθε product input (εκτός αν υπάρχει μόνο 1 παραγωγός για τη συγκεκριμένη ροή) πρέπει να έχει συμπληρωμένο **Provider** στο tab `Inputs/Outputs`, αλλιώς η αλυσίδα διακόπτεται.
