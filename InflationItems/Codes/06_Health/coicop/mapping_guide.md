# Mapping guide: health products and services to TÜİK 2026 basket items

This guide defines which basket item a product or service of group 06 belongs to. `rules.py` and `tariff.py` implement it, and the validation sample is labelled against it. Codes and item names are from TÜİK's 2026 CPI basket (CPI methodological notes, Appendix 1); `basket_2026.csv` holds all 428 items, 19 of them in group 06.

## Principle

The same as group 05 (`05_Furnishings/coicop/mapping_guide.md`): a product gets the basket item that matches it, as long as the match is not far-fetched. When the basket has no item for the exact product or service, the closest item in the same subclass (5 digits) or the same family is used. It gets 0 only when nothing in the basket is a sensible stand-in. Products of other groups keep their own group's item: sunglasses are 13 (1329111).

`sub_category_number` is the 7-digit item code, `category_number` its first two digits; 0 in both when there is no item.

## Items

| Code | Item | Subclass weight | Includes |
|---|---|---|---|
| 0611101 | Medicines | 06111: 0.6872 | prescription and over-the-counter medicines with a barcode in the pharmacy price list |
| 0611102 | Medicine copayment | 06111 | the patient's share set by SGK; no scraped source |
| 0613101 | Prescription eyeglass lenses and frames | 06131: 0.2232 | optical frames, prescription lenses, reading glasses, ready prescription glasses |
| 0613102 | Contact lenses | 06131 | contact lenses of every type (daily, monthly, toric, multifocal, coloured with or without power), lens solutions, drops and cases |
| 0613318 | Assistive products for daily life | 06133: 0.0932 | wheelchairs, rollators and walkers, canes, crutches, shower and toilet chairs, raised toilet seats, commodes, grab bars, reachers, patient lifts, hospital beds for home use, orthopaedic supports and braces (knee, back, neck, wrist, arm slings), hearing aids (subclass 06132 has no item) |
| 0622902 | Dental filling fee | 06229: 0.5978 | amalgam, composite, glass ionomer, compomer and Black V fillings, inlays, onlays, pinlays, dentin pins, filling repair, retrograde filling |
| 0622906 | Dental implant fee | 06229 | placing an implant, zygoma implants, uncovering an implant, implant healing caps |
| 0622907 | Dental root canal treatment fee | 06229 | root canal treatment per canal including the extra-canal fee, treatment of teeth with gangrene or periapical lesions, retreatment, open-apex and resorption treatment, MTA, perforation repair |
| 0622908 | Dental crown and prosthesis fee | 06229 | crowns of every kind (temporary, prefabricated, children's, zirconia, veneer, endocrown), laminate veneers, bridges, full and partial dentures (acrylic, metal-based, immediate, temporary, implant-supported), relining, repairs and additions to dentures and crowns, re-cementing, posts and cores (including fibre posts placed in a canal); everything in the prosthetics chapter that is not listed under 0 below |
| 0623101 | Doctor consultation fee | 06231: 0.3988 | examinations and consultations by doctors and dentists, private examination fees per branch, follow-up examinations; in the dental diagnosis chapter also chairside tests (vitality test) and treatment planning; gnathology and TMJ muscle examinations. Not forensic examinations and reports |
| 0623102 | Patient share for doctor consultation | 06231 | the patient's share set by SGK; no scraped source |
| 0623103 | Physical therapy fee | 06231 | physical therapy and rehabilitation sessions (including vestibular rehabilitation, exercise therapy, orthoptic and speech therapy sessions), physiotherapy, kinesitherapy, manual therapy, clinical pilates; the assessments and tests of the physical medicine chapter (7015-7025: range of motion, electrodiagnostic tests) |
| 0631002 | Surgery fee | 06310: 0.7222 | operations (the tariffs' operations chapters, robotic surgery), major oral and jaw surgery (jaw fractures, osteotomies, genioplasty, joint surgery and prostheses), cardiac devices (pacemakers, ICDs), stents placed anywhere, percutaneous closures and other implanting catheter procedures, embolisation, percutaneous fistula treatment, open tumour biopsies listed in the operations chapter (P6) |
| 0631003 | Normal delivery fee | 06310 | vaginal delivery |
| 0631004 | Caesarean delivery fee | 06310 | caesarean section |
| 0641001 | X-ray fee | 06410: 0.0699 | plain films and contrast studies, dental films and panoramic X-rays, CT (including dental CT), angiography and coronary angiography, other named contrast studies (cholangiography, cystography, urography, vesiculography, hysterosalpingography, myelography, mammography), sialography, bone densitometry (DEXA); everything in the CT chapter (R10), CT-guided procedures included |
| 0641002 | Ultrasound fee | 06410 | ultrasound, Doppler, echocardiography; diagnostic ultrasound-guided and endoscopic ultrasound services (EUS, EBUS, ultrasound-guided diagnostic puncture or biopsy) |
| 0641005 | MRI fee | 06410 | MRI of every region, MR angiography |
| 0641008 | Laboratory test fee | 06410 | clinical chemistry, haematology, microbiology, serology, PCR, genetics, pathology, saliva tests |

Weights are per subclass; the basket gives none per item.

## No item (0)

- Nuclear medicine and PET, radiotherapy, gamma knife; reading and reporting fees for images.
- Health reports, forensic services, autopsy; ambulance and patient transport; hospital bed days, intensive care, accompanying person.
- Anaesthesia and sedation fees billed on their own, algology blocks, dialysis, hyperbaric oxygen, psychiatric day treatment, transplants, IVF laboratory work, check-up packages.
- Inside the operations chapter (P6, SP6, SPR): diagnostic endoscopies and arthroscopies, needle, punch, endometrial, cervical, testis and other small biopsies, ureterorenoscopy, ESWL, operating-theatre and care fees.
- Minor procedures numbered in the operations range without the P prefix (TTB 6xxxxx, KSHFT S6xxxxx): punctures, incision and drainage, injections, foreign body removal, diagnostic endoscopy. They count as surgery only when the name says the service is an operation (…ektomi, …plasti, rezeksiyon, eksizyon, onarım).
- Therapeutic ultrasound- or fluoroscopy-guided procedures (therapeutic paracentesis, drainage, sclerotherapy); the guidance is not an imaging fee. Functional tests (ECG, EEG, EMG outside physical medicine, spirometry, audiometry, urodynamics, posturography).
- Dermatology and aesthetic procedures outside the operations chapters (acne treatment, botulinum toxin, peeling), complementary medicine (acupuncture, hypnosis).
- Dental work other than the four dental items and examinations: extraction and impacted teeth, scaling, periodontal treatment, orthodontics, space maintainers, minor oral surgery (tumour and cyst operations of every size, apicoectomy, sinus lift, neurectomy), fissure sealants, fluoride, whitening, pulp capping and extirpation, sensitivity treatment, night guards, splints and other appliances, implant guides, maxillofacial and other non-dental prostheses (face, eye, cleft palate, obturators, nasal septal buttons), removal of fillings, crowns, posts and implants, peri-implantitis treatment, local anaesthesia.
- Medical devices outside 06133: blood pressure monitors, thermometers, nebulisers, glucose meters and strips, incontinence products, bandages and first aid. The basket has no item in 0612.
- Spare parts and batteries for wheelchairs and other aids; glasses accessories (cleaning cloths, anti-fog wipes, cases, cords).

## How the official tariffs are coded

The TTB tariff (Kav_Ttb) and the Health Ministry's KSHFT number services with the same SUT codes; KSHFT adds its own prefixes (BT and MR for R, SP for P, SL for L, SG for G, S before plain numbers), which `tariff.kshft_to_ttb()` removes. The code picks the chapter (L laboratory, R10 CT, R103-R104 MRI, 8015-8023 films, 8033-8038 ultrasound, P6 operations, S401-S407 dental), and the name decides inside chapters that mix services. The İDO dental tariff's sections are the TTB dental chapters (1 diagnosis, 2 treatment and endodontics, 3 paedodontics, 4 prosthetics, 5 oral surgery, 6 periodontics, 7 orthodontics), so both are coded by `tariff.dental_code()`. Text in parentheses that says what a fee leaves out ("Dolgu Hariç") is ignored. "Same family" in the principle means the same kind of service: examinations, imaging, laboratory, dental treatment, operations.

## Decisions

Taken on 2026-10-27 while building this module, following the principle above; to be confirmed by Batu:

| Case | Code | Before |
|---|---|---|
| CT, contrast X-ray, angiography, coronary angiography, bone densitometry | 0641001 | 0 in Kav_Ttb ("until you decide") |
| Pacemakers, ICDs, stents, percutaneous closures, intra-aortic balloon | 0631002 | 0 in Kav_Ttb |
| Dentist examinations in the TTB tariff | 0623101 | 0 in Kav_Ttb, already 0623101 in ido_org |
| Inlays, onlays, laminate veneers, temporary and children's crowns, denture repairs in the İDO tariff | as in the TTB tariff | 0 in ido_org |
| Removal of fillings, crowns, posts, implants in the TTB tariff | 0 | filling, crown or implant |
| Embolisation, stents outside the heart, percutaneous fistula treatment, open tumour biopsies of the P chapter | 0631002 | 0 |
| Diagnostic EUS and ultrasound-guided diagnostic punctures; named contrast studies | 0641002; 0641001 | 0 |
| Orthoptic and speech therapy; vitality tests and treatment planning in the dental diagnosis chapter; gnathology examination; fibre posts; MTA and perforation repair | 0623103; 0623101; 0623101; 0622908; 0622907 | 0 |
| Forensic examinations and reports; decompression sickness treatment | 0 | 0623101; 0631002 |
| Maxillofacial prostheses in the TTB tariff | 0 | 0622908 |
| Lens solutions and lens care | 0613102 | (new) |
| Orthopaedic supports and braces, hearing aids | 0613318 | (new) |
