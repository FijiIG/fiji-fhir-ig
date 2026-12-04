# Fiji MSupply Medication CodeSystem - Draft Fiji Core Implementation Guide v0.9.4

## CodeSystem: Fiji MSupply Medication CodeSystem 

This Code system is referenced in the definition of the following value sets:

* [Medication Value Set](ValueSet-fiji-med-vs.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "fiji-msupply",
  "url" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-msupply",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.16.15"
  }],
  "version" : "0.9.4",
  "name" : "FijiMedCS",
  "title" : "Fiji MSupply Medication CodeSystem",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-04T03:43:58+00:00",
  "publisher" : "MHMS Fiji",
  "contact" : [{
    "name" : "MHMS Fiji",
    "telecom" : [{
      "system" : "url",
      "value" : "https://fhir.health.gov.fj"
    }]
  },
  {
    "name" : "Support",
    "telecom" : [{
      "system" : "url",
      "value" : "https://www.fhir.health.gov.fj"
    }]
  }],
  "description" : "A code system representing MSupply medication codes used in Fiji, for use in healthcare information exchange with legacy medication dispense information\nand until a standardised codesystem for medications is agreed.\n\nCodes and display names below are derived from authoritative Fiji administrative dataset in 'Reference Data For FHIR IG.xlsx' workbook (see Docs).\n\nERRORS in source data (rows not written to the .fsh file)\n\nRow 332: duplicate code '169' (first seen at row 17)  [code='169', description='Jelly KY Ointment 42g']\nRow 379: duplicate code '1881' (first seen at row 88)  [code='1881', description='Chloral Hydrate Syrup 100mg/mL (100mL)']\nRow 865: duplicate code '296' (first seen at row 43)  [code='296', description='Valproate Sodium Elixir 200mg/5mL 300mL']\nRow 872: duplicate code '297' (first seen at row 45)  [code='297', description='Valproate Sodium Tablets IR 200mg']\nRow 889: duplicate code '30' (first seen at row 6)  [code='30', description='Benzatropine Injection 2mg/2mL']\nRow 3940: duplicate code '6328' (first seen at row 112)  [code='6328', description='Oxycodone Tablets 5mg']\nRow 3984: duplicate code '6450' (first seen at row 113)  [code='6450', description='Mycophenolic acid (Mycophenolate) Mofetil Tablets 500mg']\nRow 4096: duplicate code '6614' (first seen at row 116)  [code='6614', description='Ethambutol Tablets 100mg']\nRow 5235: duplicate code '7091' (first seen at row 123)  [code='7091', description='Diclofenac Suppositories']\nRow 5699: duplicate code '7885' (first seen at row 128)  [code='7885', description='Dolutegravir Tablets 50mg']\n\nWARNINGS in source data (rows were written to the .fsh file)\nRow 7109: code 'VERF 10' contains spaces - written as quoted code #\"VERF 10\"\nRow 7110: code 'VERF 11' contains spaces - written as quoted code #\"VERF 11\"\nRow 7111: code 'VERF 12' contains spaces - written as quoted code #\"VERF 12\"\nRow 7112: code 'VERF 13' contains spaces - written as quoted code #\"VERF 13\"\nRow 7113: code 'VERF 14' contains spaces - written as quoted code #\"VERF 14\"\nRow 7114: code 'VERF 15' contains spaces - written as quoted code #\"VERF 15\"\nRow 7115: code 'VERF 16' contains spaces - written as quoted code #\"VERF 16\"\nRow 7116: code 'VERF 17' contains spaces - written as quoted code #\"VERF 17\"\nRow 7117: code 'VERF 18' contains spaces - written as quoted code #\"VERF 18\"\nRow 7118: code 'VERF 19' contains spaces - written as quoted code #\"VERF 19\"\nRow 7119: code 'VERF 20' contains spaces - written as quoted code #\"VERF 20\"\nRow 7120: code 'VERF 21' contains spaces - written as quoted code #\"VERF 21\"\nRow 7121: code 'VERF 22' contains spaces - written as quoted code #\"VERF 22\"\nRow 7122: code 'VERF 23' contains spaces - written as quoted code #\"VERF 23\"\nRow 7123: code 'VERF 24' contains spaces - written as quoted code #\"VERF 24\"\nRow 7124: code 'VERF 25' contains spaces - written as quoted code #\"VERF 25\"\nRow 7125: code 'VERF 26' contains spaces - written as quoted code #\"VERF 26\"\nRow 7126: code 'VERF 27' contains spaces - written as quoted code #\"VERF 27\"\nRow 7127: code 'VERF 28' contains spaces - written as quoted code #\"VERF 28\"\nRow 7128: code 'VERF 29' contains spaces - written as quoted code #\"VERF 29\"\nRow 7129: code 'VERF 30' contains spaces - written as quoted code #\"VERF 30\"\nRow 7130: code 'VERF 31' contains spaces - written as quoted code #\"VERF 31\"\nRow 7131: code 'VERF 32' contains spaces - written as quoted code #\"VERF 32\"\nRow 7132: code 'VERF 33' contains spaces - written as quoted code #\"VERF 33\"\nRow 7133: code 'VERF 37' contains spaces - written as quoted code #\"VERF 37\"\nRow 7134: code 'VERF 38' contains spaces - written as quoted code #\"VERF 38\"\nRow 7135: code 'VERF 39' contains spaces - written as quoted code #\"VERF 39\"\nRow 7136: code 'VERF 40' contains spaces - written as quoted code #\"VERF 40\"\nRow 7137: code 'VERF 41' contains spaces - written as quoted code #\"VERF 41\"\nRow 7138: code 'VERF 43' contains spaces - written as quoted code #\"VERF 43\"\nRow 7139: code 'VERF 44' contains spaces - written as quoted code #\"VERF 44\"\nRow 7140: code 'VERF 45' contains spaces - written as quoted code #\"VERF 45\"\nRow 7141: code 'VERF 46' contains spaces - written as quoted code #\"VERF 46\"\nRow 7142: code 'VERF 47' contains spaces - written as quoted code #\"VERF 47\"\nRow 7143: code 'VERF 48' contains spaces - written as quoted code #\"VERF 48\"\nRow 7144: code 'VERF 5' contains spaces - written as quoted code #\"VERF 5\"\nRow 7145: code 'VERF 7' contains spaces - written as quoted code #\"VERF 7\"\nRow 7146: code 'VERF 8' contains spaces - written as quoted code #\"VERF 8\"\nRow 7147: code 'VERF 9' contains spaces - written as quoted code #\"VERF 9\"",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FJ",
      "display" : "Fiji"
    }]
  }],
  "copyright" : "Distributed under the Creative Commons CC0-1.0 License (https://creativecommons.org/publicdomain/zero/1.0/)",
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 7136,
  "concept" : [{
    "code" : "00010A",
    "display" : "Allopurinol Tablets 300mg"
  },
  {
    "code" : "00019A",
    "display" : "Ampicillin Injection 1g"
  },
  {
    "code" : "00023A",
    "display" : "Atropine Injection 1mg/1ml"
  },
  {
    "code" : "00023B",
    "display" : "Atropine Sulfate Injection 0.4mg/ml"
  },
  {
    "code" : "30",
    "display" : "Benztropine Injection 2mg/2mL"
  },
  {
    "code" : "00054A",
    "display" : "Chlorhexidine Gluconate Solution 5%"
  },
  {
    "code" : "00074A",
    "display" : "Cisplatin Inj 150mg/15ml"
  },
  {
    "code" : "00074B",
    "display" : "Cisplatin Injection 100mg/100mL"
  },
  {
    "code" : "00099A1",
    "display" : "Dobutamine Injection 250mg/5ml"
  },
  {
    "code" : "00102A",
    "display" : "Doxycycline Hyclate Tablets 50mg"
  },
  {
    "code" : "00112A1",
    "display" : "Erythromycin Tablets 500mg"
  },
  {
    "code" : "00115B",
    "display" : "Ethambutol Tablets 800mg"
  },
  {
    "code" : "00132A",
    "display" : "Furosemide (Frusemide) Injection 10mg"
  },
  {
    "code" : "00137A",
    "display" : "Gentian Violet Solution 1% (100ml)"
  },
  {
    "code" : "00148A",
    "display" : "Heparin Vial 5000 units/mL"
  },
  {
    "code" : "169",
    "display" : "Jelly Lubricant 42g"
  },
  {
    "code" : "00190A",
    "display" : "Methadone Tablets 10mg"
  },
  {
    "code" : "00193A",
    "display" : "Methotrexate Tablets 7.5mg"
  },
  {
    "code" : "00193B",
    "display" : "Methotrexate Tablets 10mg"
  },
  {
    "code" : "00197A",
    "display" : "Metoclopramide Injection BP 5mg/ml"
  },
  {
    "code" : "00198A",
    "display" : "Metronidazole Tablets 500mg"
  },
  {
    "code" : "00204A",
    "display" : "Morphine Sulphate Oral Solution 2mg/mL (200mL)"
  },
  {
    "code" : "00209A",
    "display" : "triamcinolone acetonide, neomycin, gramicidin & nystatin [Otocomb otic] - ont 5g"
  },
  {
    "code" : "00215A",
    "display" : "Glyceryl Trinitrate (GTN) Tablets 500mcg"
  },
  {
    "code" : "00216A",
    "display" : "Bag Plastic for Dispensing 100*150mm"
  },
  {
    "code" : "00223A1",
    "display" : "Dispersible Paracetamol Tablets 100mg"
  },
  {
    "code" : "224",
    "display" : "Paracetamol Mixture 120mg/5ml (100ml bottle)"
  },
  {
    "code" : "00232A",
    "display" : "Penicillin V (Phenoxymethylpenicillin) Syrup 250mg/5mL"
  },
  {
    "code" : "00239A",
    "display" : "Phenytoin Suspension 125mg/5ml"
  },
  {
    "code" : "00241A",
    "display" : "Phenytoin Sodium Tablets 100mg"
  },
  {
    "code" : "00253A",
    "display" : "Povidone Iodine 10% - Alcoholic Skin Prep Solution (100ml)"
  },
  {
    "code" : "00255A",
    "display" : "Povidone Iodine Aqueous 10% - Antiseptic Solution (100ml)"
  },
  {
    "code" : "00255B",
    "display" : "Povidone Iodine Aqueous 10% - Antiseptic Solution (500ml)"
  },
  {
    "code" : "00256B",
    "display" : "Povidone Iodine Surgical Scrub 10%"
  },
  {
    "code" : "00268A",
    "display" : "Promethazine Tablet 25mg"
  },
  {
    "code" : "00268B",
    "display" : "Promethazine Injection 25mg/mL"
  },
  {
    "code" : "00272A",
    "display" : "Propranolol Tablet 20mg"
  },
  {
    "code" : "00277A",
    "display" : "Pyridoxine (Vitamin B6) Tablets 50mg"
  },
  {
    "code" : "00278A",
    "display" : "Pyrazinamide Tablets 150mg"
  },
  {
    "code" : "00278B",
    "display" : "Pyrazinamide Tablets 400mg"
  },
  {
    "code" : "00288A",
    "display" : "Salbutamol Inhaler (Albuterol) 90mcg/Dose"
  },
  {
    "code" : "296",
    "display" : "Valporate Sodium Elixir 200mg/5mL 300mL"
  },
  {
    "code" : "00296A",
    "display" : "Valproate Sodium 200mg/5ml Elixir"
  },
  {
    "code" : "297",
    "display" : "Valporate Sodium Tablets IR 200mg"
  },
  {
    "code" : "00298A",
    "display" : "Spironolactone Tablets 50mg"
  },
  {
    "code" : "00304A",
    "display" : "Tamoxifen Tablets 10mg"
  },
  {
    "code" : "00315A",
    "display" : "Thyroxine (Levothyroxine) Tablets 125mcg"
  },
  {
    "code" : "00315B",
    "display" : "Thyroxine (Levothyroxine) Tablet 200mcg"
  },
  {
    "code" : "00316A",
    "display" : "Thyroxine (Levothyroxine) Tablets 75mcg"
  },
  {
    "code" : "00316B",
    "display" : "Thyroxine (Levothyroxine) Tablets 25mcg"
  },
  {
    "code" : "00319A",
    "display" : "Trifluoperazine Hydrochloride Tablets 2mg"
  },
  {
    "code" : "00329A",
    "display" : "Vitamin K1 (Phytomenadione) Injection 2mg/2mL"
  },
  {
    "code" : "00330A",
    "display" : "Warfarin 5mg (COUMADIN BRAND)"
  },
  {
    "code" : "00331A",
    "display" : "Warfarin 1mg (COUMADIN BRAND)"
  },
  {
    "code" : "00334A",
    "display" : "Water for Injection 10mL"
  },
  {
    "code" : "00337A",
    "display" : "Ciprofloxacin Injection 200mg/100mL (mg/mL)"
  },
  {
    "code" : "00345A",
    "display" : "Chloramphenicol Ear Drops 0.5%"
  },
  {
    "code" : "00350B",
    "display" : "Doxorubicin (Adriamycin) Injection 200mg/100mL"
  },
  {
    "code" : "00354B",
    "display" : "Fluorouracil Injection 1000mg/20mL"
  },
  {
    "code" : "00354C",
    "display" : "Fluorouracil Injection 5000mg/100mL"
  },
  {
    "code" : "00354D",
    "display" : "Fluorouracil Injection 2500mg/50mL"
  },
  {
    "code" : "00379A",
    "display" : "Calcium Carbonate Tablets 600mg"
  },
  {
    "code" : "00380A",
    "display" : "Haloperidol Injection 100mg/ml"
  },
  {
    "code" : "00384A1",
    "display" : "Ibuprofen Tablets 200mg"
  },
  {
    "code" : "00389A",
    "display" : "Bag Plastic for Dispensing 90 x 100mm"
  },
  {
    "code" : "00401A",
    "display" : "Bottle Plastic for Dispensing 200mL"
  },
  {
    "code" : "00402A",
    "display" : "Bottle Plastic for Dispensing 240mL"
  },
  {
    "code" : "00410A",
    "display" : "Olanzapine Tablets 20mg"
  },
  {
    "code" : "00410B",
    "display" : "Olanzapine Suspension 10mg/ml"
  },
  {
    "code" : "00412A",
    "display" : "Paracetamol Suppository 250mg"
  },
  {
    "code" : "00415A",
    "display" : "Medroxyprogesterone Tablets 5mg"
  },
  {
    "code" : "00417A",
    "display" : "Ipratropium Bromide Nebulizing Solution 500mcg (1mL) [copy]"
  },
  {
    "code" : "00419B",
    "display" : "Sodium Chloride 23.4% Injection 10mL Vial"
  },
  {
    "code" : "00421A",
    "display" : "Hydroxychloroquine Tablet 400mg"
  },
  {
    "code" : "00421B",
    "display" : "Hydroxychloroquine Tablet 100mg"
  },
  {
    "code" : "00425A",
    "display" : "Glipizide Tablet 10mg"
  },
  {
    "code" : "00436A",
    "display" : "POP GYPSONA 5CMX2.75M"
  },
  {
    "code" : "00437A",
    "display" : "POP GYPSONA 7.5CMX3.5M"
  },
  {
    "code" : "00514B",
    "display" : "Peritoneal Dialysis (PD) Solution 1.5% Injection 1 Litre Bag"
  },
  {
    "code" : "00730A21",
    "display" : "Bulb - 04700U"
  },
  {
    "code" : "00730A22",
    "display" : "Bulb - 00300U"
  },
  {
    "code" : "00730A23",
    "display" : "Bulb - HPX060"
  },
  {
    "code" : "01132A11",
    "display" : "Stethoscope (Neonatal)"
  },
  {
    "code" : "01134A11",
    "display" : "Stethoscope (Paeds)"
  },
  {
    "code" : "01168A",
    "display" : "Propylene Glycol BP 2.5 Litre"
  },
  {
    "code" : "01292B",
    "display" : "Hepatitis B Vaccine (HBV) Immunoglobulin Injection 1500 IU"
  },
  {
    "code" : "1881",
    "display" : "Chloral Hydrate Syrup 100mg/mL"
  },
  {
    "code" : "01881A",
    "display" : "Chloral Hydrate Syrup 100mg/ML (200mL)"
  },
  {
    "code" : "02242A",
    "display" : "Fluconazole Capsules 200mg"
  },
  {
    "code" : "02254A",
    "display" : "Ondansetron Hydrochloride Injection 4mg/2ml"
  },
  {
    "code" : "02254B",
    "display" : "Ondansetron HCI 2ml"
  },
  {
    "code" : "02507A",
    "display" : "Fluoxetine Tablets 40mg"
  },
  {
    "code" : "02512A",
    "display" : "Isoflurane Liquid for Inhalation 200mg/30mL"
  },
  {
    "code" : "02512B",
    "display" : "Isoflurane Liquid for Inhalation 100mL"
  },
  {
    "code" : "02517A",
    "display" : "Ondansetron Tablets 4mg"
  },
  {
    "code" : "02596A1",
    "display" : "Octreotide Injection 50 microgram"
  },
  {
    "code" : "02934A",
    "display" : "Total Parenteral Nutrition (TPN) Kabiven 1026mL"
  },
  {
    "code" : "02934B",
    "display" : "Total Parenteral Nutrition (TPN) Smofkabiven"
  },
  {
    "code" : "03071A",
    "display" : "RPR Control"
  },
  {
    "code" : "03463A",
    "display" : "Salmonella O Antiserum Factor 4 (1 x 3mL)"
  },
  {
    "code" : "03579A",
    "display" : "Container Sterile Urine 120mL Screw to pp Labelled Yellow Cap"
  },
  {
    "code" : "03820A",
    "display" : "Apical X-Ray Films PA - Paediatric"
  },
  {
    "code" : "03990A",
    "display" : "Heat Cure Liquid Methymethacylate 1000mls"
  },
  {
    "code" : "04480A",
    "display" : "Forcep 150S"
  },
  {
    "code" : "05145A",
    "display" : "Etchant Phosphoric Acid (Red) 6ml Syringes"
  },
  {
    "code" : "05424A",
    "display" : "Cold Cure Powder- Denture Based material-CLEAR"
  },
  {
    "code" : "05926A",
    "display" : "Risperidone Tablets 4mg"
  },
  {
    "code" : "05926B",
    "display" : "Risperidone Tablets 3mg"
  },
  {
    "code" : "06119A",
    "display" : "Creatine S - BS800M1 Reagent"
  },
  {
    "code" : "06247A",
    "display" : "Cefotaxime Injection 1g"
  },
  {
    "code" : "6328",
    "display" : "Oxycodone immediate-release tablet 5mg"
  },
  {
    "code" : "6450",
    "display" : "Mycophenolic acid (Mycophenolate): Tablet 500mg"
  },
  {
    "code" : "06550A",
    "display" : "Aspirin (acetylsalicylic acid) Tablets 100mg - Enteric Coated"
  },
  {
    "code" : "06550B",
    "display" : "Aspirin (acetylsalicylic acid) Tablets 75mg"
  },
  {
    "code" : "6614",
    "display" : "Ethambutol Hydrochloride Dispersible Tablets BP 100mg"
  },
  {
    "code" : "06684A",
    "display" : "Carboplatin Injection 1mg/mL (45mL)"
  },
  {
    "code" : "06710A",
    "display" : "Pneumococcal Polyvalent Vaccine (Pneumovax 10)"
  },
  {
    "code" : "06715A",
    "display" : "Amikacin Injection 250mg/2mL"
  },
  {
    "code" : "06889B",
    "display" : "Paclitaxel Injection 30mg/5mL"
  },
  {
    "code" : "06889C",
    "display" : "Paclitaxel Injection 300mg/50mL"
  },
  {
    "code" : "07088A",
    "display" : "Metronidazole Suspension 125mg/5mL"
  },
  {
    "code" : "7091",
    "display" : "Diclofenac Suppositories 50mg"
  },
  {
    "code" : "07091A",
    "display" : "Diclofenac Sodium Suppositories 100mg"
  },
  {
    "code" : "07095A",
    "display" : "Amoxicillin Suspension 200mg/5mL"
  },
  {
    "code" : "07109A",
    "display" : "Atorvastatin Tablet 40mg"
  },
  {
    "code" : "7480",
    "display" : "Intravenous Immunogloblin (IVIG) 5g"
  },
  {
    "code" : "7885",
    "display" : "Dolutegravir 50mg Tablets"
  },
  {
    "code" : "07907A",
    "display" : "Salbutamol Respirator 5mg/2.5ml"
  },
  {
    "code" : "08265A",
    "display" : "Rocuronium Injection 50mg/5mL"
  },
  {
    "code" : "08627A",
    "display" : "Airvo Nasal Cannula Optiflow OPT 946, X-Large"
  },
  {
    "code" : "1",
    "display" : "Acetazolamide Tablets 250mg"
  },
  {
    "code" : "10",
    "display" : "Allopurinol Tablets 100mg"
  },
  {
    "code" : "100",
    "display" : "Diphenoxylate/Atropine Tablets 2.5mg/25mcg"
  },
  {
    "code" : "10001",
    "display" : "Albendazole Tablets 400mg (Chewable)"
  },
  {
    "code" : "10002",
    "display" : "Muac Tape"
  },
  {
    "code" : "1002",
    "display" : "Pessary Ring, Medium 70mm"
  },
  {
    "code" : "1003",
    "display" : "Pessary Ring, Large 90mm"
  },
  {
    "code" : "101",
    "display" : "Dopamine Injection 200mg/5mL"
  },
  {
    "code" : "102",
    "display" : "Doxycycline Tablets/Capsules 100mg"
  },
  {
    "code" : "1024",
    "display" : "IV Hep Lock (Medication Plug)"
  },
  {
    "code" : "1026",
    "display" : "Gloves Post Mortem Size 8 (Pair)"
  },
  {
    "code" : "1027",
    "display" : "Suture, Polyglycolic Acid Coated 4/0 67cm, 19mm Rev Cut Three Eight"
  },
  {
    "code" : "1028",
    "display" : "Gloves Post Mortem Size 7.5 (Pair)"
  },
  {
    "code" : "1029",
    "display" : "Gloves Post Mortem Size 7 (Pair)"
  },
  {
    "code" : "103",
    "display" : "Doxepin Capsules 25mg"
  },
  {
    "code" : "1034",
    "display" : "Mesh Prolene 30 x 30cm"
  },
  {
    "code" : "1039",
    "display" : "Gloves Surgical Sterile Latex Size 6 1/2 (Pair)"
  },
  {
    "code" : "104",
    "display" : "ECG Gel 250mL"
  },
  {
    "code" : "1040",
    "display" : "Gloves Surgical Sterile Latex Size 6 (Pair)"
  },
  {
    "code" : "1044",
    "display" : "Tray Instrument Stainless Steel 10 x 6 x 2 (with Lid)"
  },
  {
    "code" : "1048",
    "display" : "Blood Glucose Monitoring Meter"
  },
  {
    "code" : "105",
    "display" : "Econazole Cream 1%"
  },
  {
    "code" : "1055",
    "display" : "Suture, Polyglycolic Acid Coated 4/0 75cm, 26mm Taper pt Half Circle"
  },
  {
    "code" : "106",
    "display" : "Econazole Pessary 150mg"
  },
  {
    "code" : "1065",
    "display" : "Spatula Ayres Plastic Cervical Scrapers"
  },
  {
    "code" : "107",
    "display" : "Edrophonium Chloride Injection 10mg/mL"
  },
  {
    "code" : "1074",
    "display" : "Theatre Caps Bouffant"
  },
  {
    "code" : "1077",
    "display" : "Suture, Polypropylene Monofilament 5/0 (Prolene Suture) 90cm, 16mm"
  },
  {
    "code" : "1081",
    "display" : "Suture, Nylon Monofilament 9/0 30cm 6.2mm Lancet pt Modified"
  },
  {
    "code" : "1082",
    "display" : "Suture, Silk 2/0 1m, 64mm Rev Cut Straight Needle"
  },
  {
    "code" : "1083",
    "display" : "Suture, Silk Blue Twisted Virgin 9/0 45cm 5.55mm Rev Cut 3/8 Circle"
  },
  {
    "code" : "1085",
    "display" : "Diagnostic Sets Complete (Eye/Ear/Nose/Throat)"
  },
  {
    "code" : "1087",
    "display" : "Speculum Vaginal Duckbill Stainless Steel, Medium"
  },
  {
    "code" : "1088",
    "display" : "Catheter Foley Silicone Treated 8FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "1089",
    "display" : "Suture, Steele 54 x 45cm 48mm Modified Spatula Half Circle Needle"
  },
  {
    "code" : "109",
    "display" : "Ephedrine Injection 30mg/1mL"
  },
  {
    "code" : "1091",
    "display" : "Catheter Foley Silicone Treated 10FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "1092",
    "display" : "Catheter Foley Silicone Treated 12FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "1096",
    "display" : "Stopcock Three Way (3 Way Tap)"
  },
  {
    "code" : "1098",
    "display" : "Suture, Polyglycolic Acid Coated 5/0 67cm,17mm Taper pt Half Cut"
  },
  {
    "code" : "11",
    "display" : "Aminophylline Injection 250mg/10mL"
  },
  {
    "code" : "110",
    "display" : "Ephedrine Nasal Drops 0.5% (5mL)"
  },
  {
    "code" : "1102",
    "display" : "Tubing Extension Luer Lock 55cm"
  },
  {
    "code" : "1106",
    "display" : "Nebulizer Kit - Adult"
  },
  {
    "code" : "1107",
    "display" : "Nebulizer Kit with mask - Peads"
  },
  {
    "code" : "111",
    "display" : "Ergometrine/Oxytocin Injection 500mcg/5 IU"
  },
  {
    "code" : "1110",
    "display" : "Identification Bracelet, Infant"
  },
  {
    "code" : "1111",
    "display" : "IV Giving Set, Non-vented Gemini 2210 with ONE Injection Site - ALARIS"
  },
  {
    "code" : "1112",
    "display" : "Kidney Dish Stainless Steel 10"
  },
  {
    "code" : "1117",
    "display" : "Twine Post Mortem"
  },
  {
    "code" : "1118",
    "display" : "Sheeting Mattress Protection (Mackintosh) Roll"
  },
  {
    "code" : "1119",
    "display" : "IV Chamber, Paediatric 60 drops/mL Luer Lock 150mL Chamber"
  },
  {
    "code" : "112",
    "display" : "Erythromycin Tablets 250mg"
  },
  {
    "code" : "1122",
    "display" : "Cardiograph Paper Fanfold for Motara ELI 50 50mm x 20m"
  },
  {
    "code" : "1123",
    "display" : "Sharps Container, 20-23L"
  },
  {
    "code" : "1129",
    "display" : "Speculum Vaginal Duckbill Stainless Steel, Large"
  },
  {
    "code" : "113",
    "display" : "Erythromycin Suspension 125mg/5mL (100mL)"
  },
  {
    "code" : "1132",
    "display" : "Stethoscope, Adult, Dual Head"
  },
  {
    "code" : "1134",
    "display" : "Stethoscope, Infant"
  },
  {
    "code" : "1136",
    "display" : "Bowl, Stainless Steel 7\""
  },
  {
    "code" : "1138",
    "display" : "Galipots Stainless Steel 5\""
  },
  {
    "code" : "1139",
    "display" : "Ether Solvent BP 500mL"
  },
  {
    "code" : "114",
    "display" : "Erythromycin Lactobionate Injection 1g"
  },
  {
    "code" : "1140",
    "display" : "Forcep Sponge 9.5\""
  },
  {
    "code" : "1142",
    "display" : "Needle Holder Mayo 7\""
  },
  {
    "code" : "1143",
    "display" : "Formaldehyde 40% Solution 500mL"
  },
  {
    "code" : "1145",
    "display" : "Forcep Dissecting Toothed 7\""
  },
  {
    "code" : "1146",
    "display" : "Glycerine (Glycerol) 2 Litres"
  },
  {
    "code" : "1148",
    "display" : "Forcep Dissecting Plain 7\""
  },
  {
    "code" : "115",
    "display" : "Ethambutol Tablets 400mg"
  },
  {
    "code" : "1150",
    "display" : "Scissors Mayo Straight 7\" (190mm)"
  },
  {
    "code" : "1151",
    "display" : "Towel Clips 5\""
  },
  {
    "code" : "1152",
    "display" : "Methylhydroxybenzoate Pulv 100g"
  },
  {
    "code" : "1155",
    "display" : "Forcep Artery Plain 7\""
  },
  {
    "code" : "1157",
    "display" : "Paraffin White Soft BP 1kg"
  },
  {
    "code" : "1158",
    "display" : "Urinal Male with Extended Neck, Stainless Steel"
  },
  {
    "code" : "116",
    "display" : "Monoethanolamine oleate (Ethanolamine Oleate) Injection 100mg/2mL"
  },
  {
    "code" : "1161",
    "display" : "Forcep Haemostatic Toothed 7\" (Kockers Forceps)"
  },
  {
    "code" : "1162",
    "display" : "Dental Plaster of Paris BP 20kg"
  },
  {
    "code" : "1166",
    "display" : "Scissors Dressing Sharp/Sharp 5.5\""
  },
  {
    "code" : "1168",
    "display" : "Propylene Glycol BP 500ml"
  },
  {
    "code" : "1169",
    "display" : "Battery for Advantage Meter Lithium"
  },
  {
    "code" : "1171",
    "display" : "Propyl Hydroxybenzoate Pulv 100g"
  },
  {
    "code" : "1172",
    "display" : "Soda Lime Granules 4.5kg Bottle"
  },
  {
    "code" : "1174",
    "display" : "Sodium Citrate Crystals 1kg"
  },
  {
    "code" : "1175",
    "display" : "IV Giving Set, Vented Gemini 2280-0000 (for ICU & Paediatrics ONLY)"
  },
  {
    "code" : "1178",
    "display" : "Sodium Chloride BP Crystals 1kg"
  },
  {
    "code" : "1179",
    "display" : "Needle, Spinal Pencil Point 22G"
  },
  {
    "code" : "118",
    "display" : "Ethosuximide Capsules 250mg"
  },
  {
    "code" : "1180",
    "display" : "Dental Stone BP 20kg"
  },
  {
    "code" : "1182",
    "display" : "Needle, Spinal Pencil Point 25G"
  },
  {
    "code" : "1183",
    "display" : "Talc Pulv 1kg French Chalk"
  },
  {
    "code" : "1184",
    "display" : "Mask, Surgical (Surgine II 13200)"
  },
  {
    "code" : "1185",
    "display" : "Compound Tragacanth Pulv BP 100g"
  },
  {
    "code" : "1186",
    "display" : "Film Autoclave 2\" Individual Packs"
  },
  {
    "code" : "1189",
    "display" : "Film Autoclave 4\" Individual Packs"
  },
  {
    "code" : "119",
    "display" : "Ethyl Chloride Spray 100mL"
  },
  {
    "code" : "1190",
    "display" : "Film Autoclave 6\" Individual Packs"
  },
  {
    "code" : "1191",
    "display" : "Film Autoclave 8\" Individual Packs"
  },
  {
    "code" : "1192",
    "display" : "Sodium Hypochlorite Disinfectant Solution 1% (1L)"
  },
  {
    "code" : "1194",
    "display" : "Suture, Chromic Gut 2/0 75cm 45mm r/b 1/2 Circle Needle"
  },
  {
    "code" : "1196",
    "display" : "Alcohol (SVR) 96% 1L"
  },
  {
    "code" : "1198",
    "display" : "Pipelles Endosampler Medgyn"
  },
  {
    "code" : "12",
    "display" : "Amiodarone Tablets 100mg"
  },
  {
    "code" : "1200",
    "display" : "Suture, Chromic Gut 1 75cm 40mm Rev Cut 1/2 Circular Needle"
  },
  {
    "code" : "1202",
    "display" : "Mouth Pieces Disposable for PEFR Meters, 25mL"
  },
  {
    "code" : "1203",
    "display" : "Urine Collectors Paediatric Sterile 100mL"
  },
  {
    "code" : "121",
    "display" : "Fentanyl Injection 100mcg/2mL"
  },
  {
    "code" : "122",
    "display" : "Ferrous Sulphate Tablets 200mg"
  },
  {
    "code" : "123",
    "display" : "Ferrous Gluconate Elixir 200mg/5mL"
  },
  {
    "code" : "124",
    "display" : "Flucloxacillin Suspension 125mg/5mL (100mL)"
  },
  {
    "code" : "125",
    "display" : "Flucloxacillin Capsules 250mg"
  },
  {
    "code" : "126",
    "display" : "Flucloxacillin Capsules 500mg"
  },
  {
    "code" : "127",
    "display" : "Fluorescein Eye Drops 2%"
  },
  {
    "code" : "1272",
    "display" : "Glucose BP 275g"
  },
  {
    "code" : "128",
    "display" : "Fludrocortisone Tablets 100mcg"
  },
  {
    "code" : "1284",
    "display" : "PPD Human Tuberculin (Mantoux) Injection 100 units/1mL"
  },
  {
    "code" : "1285",
    "display" : "Anti-D-nRHD Immunoglobulin Injection 250mcg/mL"
  },
  {
    "code" : "1286",
    "display" : "BCG Injection (20 Doses/Vial)"
  },
  {
    "code" : "1289",
    "display" : "Hepatitis B Vaccine (HBV) Infant 10mcg"
  },
  {
    "code" : "129",
    "display" : "Fluphenazine Decanoate Injection 25mg/mL"
  },
  {
    "code" : "1290",
    "display" : "Hepatitis B Vaccine (HBV) Adult 20mcg"
  },
  {
    "code" : "1291",
    "display" : "PPD Human Tuberculin (Heaf) Injection 10,000 units/1mL"
  },
  {
    "code" : "1292",
    "display" : "Hepatitis B Vaccine (HBV) Immunoglobulin Injection 200 - 250 IU"
  },
  {
    "code" : "1294",
    "display" : "Oral Poliomyelitis Vaccine (OPV) (10 Doses/Vial)"
  },
  {
    "code" : "1298",
    "display" : "Tetanus Toxoid (T/d) Injection (10 Doses/5mL Vial)"
  },
  {
    "code" : "1299",
    "display" : "Tetanus Immunoglobulin Injection 250 IU"
  },
  {
    "code" : "13",
    "display" : "Amitriptyline Tablets 25mg"
  },
  {
    "code" : "130",
    "display" : "Folic Acid Tablets 5mg"
  },
  {
    "code" : "1302",
    "display" : "Varicella Zoster Immunoglobulin Injection 125 IU"
  },
  {
    "code" : "131",
    "display" : "Folinic Acid (Calcium Folinate) Injection 15mg/2mL"
  },
  {
    "code" : "132",
    "display" : "Furosemide (Frusemide) Injection 20mg/2mL"
  },
  {
    "code" : "1324",
    "display" : "Suture, Polypropylene 3.0 on 19mm Round Body Needle (Premilene)"
  },
  {
    "code" : "1326",
    "display" : "Letters Left Large"
  },
  {
    "code" : "1327",
    "display" : "Letters Right Large"
  },
  {
    "code" : "133",
    "display" : "Furosemide (Frusemide) Tablets 40mg"
  },
  {
    "code" : "1335",
    "display" : "Envelopes X-ray Brown Kraft 125gsm 14.5 x 17.5"
  },
  {
    "code" : "134",
    "display" : "Furosemide (Frusemide) Tablets 500mg"
  },
  {
    "code" : "1342",
    "display" : "Ultrasound Transmission Gel 1 Litre (X-ray)"
  },
  {
    "code" : "1349",
    "display" : "Barium Sulphate (Double Contrast) Powder for Suspension 300g"
  },
  {
    "code" : "1353",
    "display" : "Dark Room Safe Lights"
  },
  {
    "code" : "1354",
    "display" : "Dark Room Safe Lights Filter 8 x10\""
  },
  {
    "code" : "1356",
    "display" : "Green X-Ray Film 18 x 24cm"
  },
  {
    "code" : "1358",
    "display" : "Green X-Ray Film 24 x 30cm"
  },
  {
    "code" : "136",
    "display" : "Fullers Earth Kit"
  },
  {
    "code" : "1360",
    "display" : "Green X-Ray Film 30 x 40cm"
  },
  {
    "code" : "1364",
    "display" : "Depo-Provera"
  },
  {
    "code" : "1365",
    "display" : "Microgynon"
  },
  {
    "code" : "1366",
    "display" : "Microlut"
  },
  {
    "code" : "137",
    "display" : "Gentian Violet Solution 1% (20mL)"
  },
  {
    "code" : "1372",
    "display" : "Emergency Pill"
  },
  {
    "code" : "1373",
    "display" : "Green X-Ray Film 35 x 35cm"
  },
  {
    "code" : "1376",
    "display" : "Jadelle"
  },
  {
    "code" : "1378",
    "display" : "Green X-Ray Film 35 x 43cm"
  },
  {
    "code" : "138",
    "display" : "Gentamicin Injection 80mg/2mL"
  },
  {
    "code" : "1381",
    "display" : "Trinordiol Tablets (Cycles)"
  },
  {
    "code" : "1385",
    "display" : "X-ray Cassettes with Screens (Curix) 18 x 24cm"
  },
  {
    "code" : "1387",
    "display" : "X-ray Cassettes with Screens (Curix) 10 x 12cm"
  },
  {
    "code" : "1388",
    "display" : "X-ray Cassettes with Screens (Curix) 30 x 40cm"
  },
  {
    "code" : "1389",
    "display" : "X-ray Cassettes with Screens (Curix) 35 x 35cm"
  },
  {
    "code" : "139",
    "display" : "Glibenclamide Tablets 5mg"
  },
  {
    "code" : "1390",
    "display" : "IUCD -Copper T"
  },
  {
    "code" : "1391",
    "display" : "Noristerat"
  },
  {
    "code" : "1392",
    "display" : "X-ray Cassettes with Screens (Curix) 12 x 15cm"
  },
  {
    "code" : "1393",
    "display" : "X-ray Cassettes with Screens (Curix) 35 x 43cm"
  },
  {
    "code" : "1398",
    "display" : "Chemical X-ray Developer G138 20L"
  },
  {
    "code" : "14",
    "display" : "Amoxicillin Capsules 250mg"
  },
  {
    "code" : "140",
    "display" : "Glutaraldehyde (Stabilized) Solution 2% (5L)"
  },
  {
    "code" : "1402",
    "display" : "Chemical X-ray Fixer G334 20 Litre"
  },
  {
    "code" : "143",
    "display" : "Halothane Liquid 250mL"
  },
  {
    "code" : "144",
    "display" : "Haloperidol Tablets 1.5mg"
  },
  {
    "code" : "1445",
    "display" : "Barium Sulphate Suspension 2.2% w/w 450mL (Liquibar CT)"
  },
  {
    "code" : "145",
    "display" : "Haloperidol Tablets 5mg"
  },
  {
    "code" : "146",
    "display" : "Haloperidol Injection 5mg/mL"
  },
  {
    "code" : "147",
    "display" : "Haemorrhoid Ointment 30g (Hamamelis/Witch Hazel or Equivalent)"
  },
  {
    "code" : "148",
    "display" : "Heparin Sodium Injection 25,000 units/5mL"
  },
  {
    "code" : "149",
    "display" : "Homatropine Eye Drops 2%"
  },
  {
    "code" : "15",
    "display" : "Amoxicillin Capsules 500mg"
  },
  {
    "code" : "150",
    "display" : "Hyaluronidase Injection 1500 IU"
  },
  {
    "code" : "151",
    "display" : "Hydralazine Injection 20mg/mL"
  },
  {
    "code" : "152",
    "display" : "Hydralazine Tablets 25mg"
  },
  {
    "code" : "153",
    "display" : "Hydrochlorothiazide Tablets 25mg"
  },
  {
    "code" : "155",
    "display" : "Hydrocortisone Sodium Succinate Injection 100mg"
  },
  {
    "code" : "156",
    "display" : "Hydrocortisone Cream 1%"
  },
  {
    "code" : "157",
    "display" : "Hydroxycobalamin (Vitamin B12) Injection 1mg/1mL"
  },
  {
    "code" : "158",
    "display" : "Imipramine Tablets 25mg"
  },
  {
    "code" : "159",
    "display" : "Insulin Isophane (Intermediate-Acting) Injection 1000 units/10mL"
  },
  {
    "code" : "16",
    "display" : "Amoxicillin Suspension 125mg/5mL"
  },
  {
    "code" : "160",
    "display" : "Insulin Isophane/Neutral Mixed (Biphasic) 30/70 Injection 1000 units/10mL"
  },
  {
    "code" : "161",
    "display" : "Insulin Neutral Injection (Short-Acting) 1000 units/10mL"
  },
  {
    "code" : "162",
    "display" : "Indomethacin Capsules 25mg"
  },
  {
    "code" : "1624",
    "display" : "Dyed Tetron/Cotton Green"
  },
  {
    "code" : "1636",
    "display" : "Tetron/Cotton Dyed 36 x 35 Yards Sky Blue/Green Assorted"
  },
  {
    "code" : "164",
    "display" : "Iron Dextran Injection 100mg/2mL"
  },
  {
    "code" : "1643",
    "display" : "Drill White"
  },
  {
    "code" : "166",
    "display" : "Isoniazid Tablets 100mg"
  },
  {
    "code" : "1661",
    "display" : "Screening Green (Calico)"
  },
  {
    "code" : "1666",
    "display" : "Rafflet Tape"
  },
  {
    "code" : "167",
    "display" : "Isoprenaline Injection 0.2mg/mL"
  },
  {
    "code" : "168",
    "display" : "Isosorbide Dinitrate Tablets 10mg"
  },
  {
    "code" : "1690",
    "display" : "Mackintosh Rubber"
  },
  {
    "code" : "17",
    "display" : "Amoxicillin/Clavulanic Acid Tablets 500mg/125mg"
  },
  {
    "code" : "170",
    "display" : "Ketamine Injection 500mg/10mL"
  },
  {
    "code" : "171",
    "display" : "Keto-Diastix Strips"
  },
  {
    "code" : "172",
    "display" : "Lactulose Syrup 3.35g/5mL (500mL)"
  },
  {
    "code" : "173",
    "display" : "Levodopa/Benserazide Capsules 200mg/50mg"
  },
  {
    "code" : "174",
    "display" : "Levodopa/Benserazide Capsules 100mg/25mg"
  },
  {
    "code" : "175",
    "display" : "Lidocaine (Lignocaine) Plain Injection 1% (for IV USE ONLY)"
  },
  {
    "code" : "177",
    "display" : "Lidocaine (Lignocaine) Plain Injection 2%"
  },
  {
    "code" : "178",
    "display" : "Lidocaine (Lignocaine)/Adrenaline Injection 2%/1:200,000"
  },
  {
    "code" : "179",
    "display" : "Lignocaine/Adrenaline Injection 2%/1:80,000 (Dental) (2.2 mL)"
  },
  {
    "code" : "18",
    "display" : "Amphotericin B Injection 50mg"
  },
  {
    "code" : "180",
    "display" : "Lidocaine (Lignocaine) Topical Solution 4%"
  },
  {
    "code" : "1800",
    "display" : "Blade Surgical Scalpel No. 12 Sterile Individually Wrapped"
  },
  {
    "code" : "1808",
    "display" : "Cannula IV 24G x 25mm, Sterile, Individually Wrapped (4251300) Yellow"
  },
  {
    "code" : "181",
    "display" : "Lidocaine (Lignocaine) Topical Spray 10%"
  },
  {
    "code" : "1810",
    "display" : "Gloves Nitrile Small"
  },
  {
    "code" : "1811",
    "display" : "Gloves Nitrile Medium"
  },
  {
    "code" : "1812",
    "display" : "Gloves Nitrile Large"
  },
  {
    "code" : "1816",
    "display" : "Phenobarbital (Phenobarbitone) Tablets 30mg"
  },
  {
    "code" : "1818",
    "display" : "Sodium Chloride 0.3% with Dextrose 3% Injection 1000mL Bag"
  },
  {
    "code" : "1819",
    "display" : "Sodium Chloride 0.9% Injection 1000mL Bag"
  },
  {
    "code" : "182",
    "display" : "Lidocaine (Lignocaine) Oral Gel 2%"
  },
  {
    "code" : "1820",
    "display" : "Suture, Polyglycolate Monofilament 1 90cm, 40mm Rev Cut Half Circle Needle"
  },
  {
    "code" : "1823",
    "display" : "Valley Lab Reusable Polythesive E7507 (Diathermy Pads)"
  },
  {
    "code" : "1824",
    "display" : "Yellow Fever Vaccine 0.5mL (Single Dose)"
  },
  {
    "code" : "1825",
    "display" : "Label, Drug, Computer Labels"
  },
  {
    "code" : "183",
    "display" : "Lithium Carbonate Tablets 250mg"
  },
  {
    "code" : "1835",
    "display" : "Gown, Surgeon Size XL"
  },
  {
    "code" : "1839",
    "display" : "Curtain Material, Baby Prints"
  },
  {
    "code" : "184",
    "display" : "Magnesium Sulphate Injection 2.47g/5mL (50%)"
  },
  {
    "code" : "1840",
    "display" : "Brush Test Tube 16mm x 18cm"
  },
  {
    "code" : "1845",
    "display" : "Contrast medium, injectable (nonionic) - Iopamidol inj 612mg/mL (20mL)"
  },
  {
    "code" : "186",
    "display" : "Magnesium Sulphate Paste 50g"
  },
  {
    "code" : "1864",
    "display" : "Barium Enema Kit"
  },
  {
    "code" : "187",
    "display" : "Mebendazole Chewable Tablets 100mg"
  },
  {
    "code" : "1870",
    "display" : "Amprolene Sterilizing Gas Amp (Biolene)"
  },
  {
    "code" : "1871",
    "display" : "Condom - Male"
  },
  {
    "code" : "1872",
    "display" : "Zidovudine Oral Solution 10mg/mL"
  },
  {
    "code" : "1873",
    "display" : "Syrup BP"
  },
  {
    "code" : "1874",
    "display" : "Thyroid Lead Collar"
  },
  {
    "code" : "1875",
    "display" : "Barium Sulphate Suspension 2.2% w/w 250mL"
  },
  {
    "code" : "1876",
    "display" : "X-ray Name Tag Flasher (Special Item)"
  },
  {
    "code" : "1877",
    "display" : "Contrast medium, oral - sodium diatrizoate with meglumine diatrizoate oral liq"
  },
  {
    "code" : "1879",
    "display" : "Lamivudine/Zidovudine Tablets 150mg/300mg"
  },
  {
    "code" : "188",
    "display" : "Melphalan Tablets 2mg"
  },
  {
    "code" : "1882",
    "display" : "Endotracheal Tube Size 6, Cuffed Hi Vol/Low Press X-ray Detectable, Normal"
  },
  {
    "code" : "1883",
    "display" : "Endotracheal Tube Size 6, Cuffed Hi Vol/Low Press X-ray Detectable, Oral Rae"
  },
  {
    "code" : "1884",
    "display" : "Endotracheal Tube Size 6, Cuffed Hi Vol/Low Press X-ray Detectable, Nasal Rae"
  },
  {
    "code" : "1885",
    "display" : "Endotracheal Tube Size 6, Cuffed Hi Vol/Low Press X-ray Detectable, Reinforced"
  },
  {
    "code" : "1886",
    "display" : "Endotracheal Tube Size 6.5, Cuffed Hi Vol/Low Press X-ray Detectable, Oral Rae"
  },
  {
    "code" : "1887",
    "display" : "Endotracheal Tube Size 6.5, Cuffed Hi Vol/Low Press X-ray Detectable, Nasal Rae"
  },
  {
    "code" : "1888",
    "display" : "Endotracheal Tube Size 6.5, Cuffed Hi Vol/Low Press X-ray Detectable, Reinforced"
  },
  {
    "code" : "1889",
    "display" : "Endotracheal Tube Size 7, Cuffed Hi Vol/Low Press X-ray Detectable, Oral Rae"
  },
  {
    "code" : "189",
    "display" : "Mercaptopurine Tablets 50mg"
  },
  {
    "code" : "1890",
    "display" : "Endotracheal Tube Size 7, Cuffed Hi Vol/Low Press X-ray Detectable, Nasal Rae"
  },
  {
    "code" : "1891",
    "display" : "Endotracheal Tube Size 7, Cuffed Hi Vol/Low Press X-ray Detectable, Reinforced"
  },
  {
    "code" : "1892",
    "display" : "Endotracheal Tube Size 7.5, Cuffed Hi Vol/Low Press X-ray Detectable, Oral Rae"
  },
  {
    "code" : "1893",
    "display" : "Endotracheal Tube Size 7.5, Cuffed Hi Vol/Low Press X-ray Detectable, Nasal Rae"
  },
  {
    "code" : "1894",
    "display" : "Endotracheal Tube Size 7.5, Cuffed Hi Vol/Low Press X-ray Detectable, Reinforced"
  },
  {
    "code" : "1895",
    "display" : "Endotracheal Tube Size 8, Cuffed Hi Vol/Low Press X-ray Detectable, Oral Rae"
  },
  {
    "code" : "1896",
    "display" : "Endotracheal Tube Size 8, Cuffed Hi Vol/Low Press X-ray Detectable, Reinforced"
  },
  {
    "code" : "1897",
    "display" : "Endotracheal Tube, Neonatal Size 2.5, Uncuffed X-ray Detectable, Oral Rae"
  },
  {
    "code" : "19",
    "display" : "Ampicillin Injection 500mg"
  },
  {
    "code" : "190",
    "display" : "Methadone Tablets 5mg"
  },
  {
    "code" : "1900",
    "display" : "Endotracheal Tube, Neonatal Size 3, Uncuffed X-ray Detectable, Oral Rae"
  },
  {
    "code" : "1905",
    "display" : "Endotracheal Tube, Neonatal Size 3.5, Uncuffed X-ray Detectable, Oral Rae"
  },
  {
    "code" : "1908",
    "display" : "Straight Plate, 2.0mm, 4 Holes"
  },
  {
    "code" : "1909",
    "display" : "DCP 3.5mm, 5 Hole"
  },
  {
    "code" : "191",
    "display" : "Metformin Tablets 500mg"
  },
  {
    "code" : "1911",
    "display" : "Tubular Plate 1/3, 3.5mm, 5 Hole"
  },
  {
    "code" : "1912",
    "display" : "Tubular Plate 1/3, 3.5mm, 6 Hole"
  },
  {
    "code" : "1913",
    "display" : "DHS Plate 135 deg, 4 Hole, Sterile"
  },
  {
    "code" : "1915",
    "display" : "Cortex Screw 4.5mm, 44mm"
  },
  {
    "code" : "1916",
    "display" : "Cortex Screw 4.5mm, 48mm"
  },
  {
    "code" : "1917",
    "display" : "Cortex Screw 4.5mm, 52mm"
  },
  {
    "code" : "1918",
    "display" : "Cortex Screw 4.5mm, 56mm"
  },
  {
    "code" : "1919",
    "display" : "Cortex Screw 3.5mm, 16mm"
  },
  {
    "code" : "192",
    "display" : "Methotrexate Injection 50mg/2mL"
  },
  {
    "code" : "1920",
    "display" : "Cortex Screw 3.5mm, 18mm"
  },
  {
    "code" : "1921",
    "display" : "Cortex Screw 3.5mm, 20mm"
  },
  {
    "code" : "1922",
    "display" : "T Plate 5 Hole"
  },
  {
    "code" : "1923",
    "display" : "T Plate 7 Hole"
  },
  {
    "code" : "1924",
    "display" : "Malleolar Screw 4.5mm, 65mm"
  },
  {
    "code" : "1925",
    "display" : "Malleolar Screw 4.5mm, 70mm"
  },
  {
    "code" : "1926",
    "display" : "T Buttress Plate 5 Hole"
  },
  {
    "code" : "1927",
    "display" : "T Buttress Plate 6 Hole"
  },
  {
    "code" : "1928",
    "display" : "Dispenser with Oil"
  },
  {
    "code" : "1929",
    "display" : "Cannulated Drill Bit 4.5mm, L230/210mm"
  },
  {
    "code" : "193",
    "display" : "Methotrexate Tablets 2.5mg"
  },
  {
    "code" : "1930",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 10mm"
  },
  {
    "code" : "1931",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 12mm"
  },
  {
    "code" : "1932",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 14mm"
  },
  {
    "code" : "1933",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 16mm"
  },
  {
    "code" : "1934",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 18mm"
  },
  {
    "code" : "1935",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 20mm"
  },
  {
    "code" : "1936",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 22mm"
  },
  {
    "code" : "1937",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 24mm"
  },
  {
    "code" : "1938",
    "display" : "Cortex Screw 3.5mm, Self-Tapping 26mm"
  },
  {
    "code" : "1939",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 10mm"
  },
  {
    "code" : "194",
    "display" : "Methylated Spirit Solution 70% (500mL)"
  },
  {
    "code" : "1940",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 12mm"
  },
  {
    "code" : "1941",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 14mm"
  },
  {
    "code" : "1942",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 16mm"
  },
  {
    "code" : "1943",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 18mm"
  },
  {
    "code" : "1944",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 20mm"
  },
  {
    "code" : "1945",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 22mm"
  },
  {
    "code" : "1946",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 24mm"
  },
  {
    "code" : "1947",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 26mm"
  },
  {
    "code" : "1948",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 28mm"
  },
  {
    "code" : "1949",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 30mm"
  },
  {
    "code" : "195",
    "display" : "Methyldopa Tablets 250mg"
  },
  {
    "code" : "1950",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 32mm"
  },
  {
    "code" : "1951",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 35mm"
  },
  {
    "code" : "1952",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 40mm"
  },
  {
    "code" : "1953",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 45mm"
  },
  {
    "code" : "1954",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 50mm"
  },
  {
    "code" : "1955",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 55mm"
  },
  {
    "code" : "1956",
    "display" : "Cancellous Screw 4.0mm, Full Thread, 60mm"
  },
  {
    "code" : "1957",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 10mm"
  },
  {
    "code" : "1958",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 12mm"
  },
  {
    "code" : "1959",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 14mm"
  },
  {
    "code" : "196",
    "display" : "Methylprednisolone Injection 1g"
  },
  {
    "code" : "1960",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 16mm"
  },
  {
    "code" : "1961",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 18mm"
  },
  {
    "code" : "1962",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 20mm"
  },
  {
    "code" : "1963",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 22mm"
  },
  {
    "code" : "1964",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 24mm"
  },
  {
    "code" : "1965",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 26mm"
  },
  {
    "code" : "1966",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 28mm"
  },
  {
    "code" : "1967",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 30mm"
  },
  {
    "code" : "1968",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 35mm"
  },
  {
    "code" : "1969",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 40mm"
  },
  {
    "code" : "197",
    "display" : "Metoclopramide Injection 10mg/2mL"
  },
  {
    "code" : "1970",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 45mm"
  },
  {
    "code" : "1971",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 50mm"
  },
  {
    "code" : "1972",
    "display" : "Cancellous Screw 4.0mm, Short Thread, 55mm"
  },
  {
    "code" : "1973",
    "display" : "DHS/DCS Lag Screw 70mm"
  },
  {
    "code" : "1974",
    "display" : "DHS/DCS Lag Screw 75mm"
  },
  {
    "code" : "1975",
    "display" : "DHS/DCS Lag Screw 80mm"
  },
  {
    "code" : "1976",
    "display" : "DHS/DCS Lag Screw 85mm"
  },
  {
    "code" : "1977",
    "display" : "DHS/DCS Lag Screw 90mm"
  },
  {
    "code" : "1978",
    "display" : "DHS/DCS Lag Screw 95mm"
  },
  {
    "code" : "1979",
    "display" : "DHS/DCS Lag Screw 100mm"
  },
  {
    "code" : "198",
    "display" : "Metronidazole Tablets 200mg"
  },
  {
    "code" : "1980",
    "display" : "DHS/DCS Lag Screw 110mm"
  },
  {
    "code" : "1981",
    "display" : "DHS/DCS Compression Screw 36mm"
  },
  {
    "code" : "1982",
    "display" : "Drill Bit 2.5mm, L110/85mm"
  },
  {
    "code" : "1983",
    "display" : "Drill Bit 3.5mm, L100/85mm"
  },
  {
    "code" : "1984",
    "display" : "Drill Bit 3.2mm, L145/120mm"
  },
  {
    "code" : "1985",
    "display" : "Drill Bit 4.5mm, L145/120mm"
  },
  {
    "code" : "1986",
    "display" : "Straight Reconstruction Plate 3.5mm, 5 Hole"
  },
  {
    "code" : "1987",
    "display" : "Straight Reconstruction Plate 3.5mm, 10 Hole"
  },
  {
    "code" : "1988",
    "display" : "L Buttress Plate, 4 Hole, Right"
  },
  {
    "code" : "1989",
    "display" : "L Buttress Plate, 4 Hole, Left"
  },
  {
    "code" : "199",
    "display" : "Metronidazole Suppository 500mg"
  },
  {
    "code" : "1990",
    "display" : "T Buttress Plate, 5 Hole"
  },
  {
    "code" : "1991",
    "display" : "K-Wire 1.6mm, L 150mm"
  },
  {
    "code" : "1992",
    "display" : "K-Wire 1.8mm, L 150mm"
  },
  {
    "code" : "1993",
    "display" : "K-Wire 2.0mm, L 150mm"
  },
  {
    "code" : "1994",
    "display" : "K-Wire 2.5mm, L 150mm"
  },
  {
    "code" : "1995",
    "display" : "DHS Plate 135 deg, 5 Hole, Sterile"
  },
  {
    "code" : "1996",
    "display" : "DHS Plate 135 deg, 8 Hole, Sterile"
  },
  {
    "code" : "1997",
    "display" : "DHS Plate 140 deg, 5 Hole, Sterile"
  },
  {
    "code" : "1998",
    "display" : "DCP 3.5mm, 6 Hole"
  },
  {
    "code" : "1999",
    "display" : "DCP 3.5mm, 8 Hole"
  },
  {
    "code" : "2",
    "display" : "Acetazolamide Injection 500mg"
  },
  {
    "code" : "20",
    "display" : "Aspirin (acetylsalicylic acid) Tablets 300mg"
  },
  {
    "code" : "200",
    "display" : "Metronidazole Injection 500mg/100mL"
  },
  {
    "code" : "2000",
    "display" : "Tubular Plate 3.5mm 1/3, 4 Hole"
  },
  {
    "code" : "2001",
    "display" : "Tubular Plate 3.5mm 1/3, 6 Hole"
  },
  {
    "code" : "2002",
    "display" : "Tubular Plate 3.5mm 1/3, 8 Hole"
  },
  {
    "code" : "2003",
    "display" : "Double Drill Sleeve 3.5/2.5mm"
  },
  {
    "code" : "2004",
    "display" : "Insert Drill Sleeve 3.5/2.5mm"
  },
  {
    "code" : "2005",
    "display" : "T Plate 4.5mm, 4 Hole"
  },
  {
    "code" : "2006",
    "display" : "T Plate 4.5mm, 6 Hole"
  },
  {
    "code" : "2007",
    "display" : "T Plate 4.5mm, 8 Hole"
  },
  {
    "code" : "2008",
    "display" : "L Buttress Plate, 6 Hole, Right"
  },
  {
    "code" : "2009",
    "display" : "L Buttress Plate, 6 Hole, Left"
  },
  {
    "code" : "201",
    "display" : "Miconazole Cream 2%"
  },
  {
    "code" : "2010",
    "display" : "Reconstruction Plate 3.5mm, 20 Hole"
  },
  {
    "code" : "2011",
    "display" : "Reconstruction Plate 4.5mm, 16 Hole"
  },
  {
    "code" : "2012",
    "display" : "Cerclage Wire 1.0mm, Coil"
  },
  {
    "code" : "2013",
    "display" : "Silicone Tubing Patient Set Connectors"
  },
  {
    "code" : "2014",
    "display" : "Adaptor, 3 Piece Anti-Slip Titanium Adaptor"
  },
  {
    "code" : "2015",
    "display" : "Bag Plastic for Dispensing 75 x 100mm"
  },
  {
    "code" : "202",
    "display" : "Midazolam Injection 10mg/2mL"
  },
  {
    "code" : "2026",
    "display" : "Speculum Sim Stainless Steel, Large"
  },
  {
    "code" : "2027",
    "display" : "Speculum Sim Stainless Steel, Medium"
  },
  {
    "code" : "2028",
    "display" : "Speculum Sim Stainless Steel, Small"
  },
  {
    "code" : "2029",
    "display" : "Forcep Stainless Steel Sponge"
  },
  {
    "code" : "203",
    "display" : "Morphine Sulphate Injection 10mg/mL"
  },
  {
    "code" : "2030",
    "display" : "Gloves Post Mortem Size 6.5 (Pair)"
  },
  {
    "code" : "2032",
    "display" : "Multiple Dip Sticks"
  },
  {
    "code" : "204",
    "display" : "Morphine Sulphate Oral Solution 1mg/mL (200mL)"
  },
  {
    "code" : "2049",
    "display" : "Finger Splints, Aluminium 1.5cm"
  },
  {
    "code" : "2050",
    "display" : "Finger Splints, Aluminium 2cm"
  },
  {
    "code" : "2051",
    "display" : "Finger Splints, Aluminium 2.5cm"
  },
  {
    "code" : "2052",
    "display" : "Cervical Collar, Small, Philadelaphia Rigid Immobilization"
  },
  {
    "code" : "2053",
    "display" : "Cervical Collar, Medium, Philadelaphia Rigid Immobilization"
  },
  {
    "code" : "2054",
    "display" : "Cervical Collar, Large, Philadelaphia Rigid Immobilization"
  },
  {
    "code" : "2061",
    "display" : "Rabinon Sialography Set 7.0 for Submandibular Ducts (0.89mm)"
  },
  {
    "code" : "2062",
    "display" : "Rabinon Sialography Set 5.0 D-2 for Submandibular Ducts (0.97mm)"
  },
  {
    "code" : "2064",
    "display" : "Introducer, Sheath Set RCFW-7.5-35"
  },
  {
    "code" : "2065",
    "display" : "Plastic One Way Stop Cock (POWS-FLL-MLL)"
  },
  {
    "code" : "2066",
    "display" : "Plastic Adapter (PFLLA-VTA)"
  },
  {
    "code" : "2067",
    "display" : "Ultrasound Probe Cover TUPS-100-RMH"
  },
  {
    "code" : "207",
    "display" : "Mydricaine No. 2 Eye Drops"
  },
  {
    "code" : "2070",
    "display" : "Dressing Trays with Lid, Stainless Steel 440 x 320 x h64mm"
  },
  {
    "code" : "2071",
    "display" : "Velcro Type MVH Size 1 Wide: Self Adhesive Tape & Hook (Male)"
  },
  {
    "code" : "2075",
    "display" : "Rubber Tips for Crutches Large 24mm Diameter"
  },
  {
    "code" : "2076",
    "display" : "Incentive Spirometers"
  },
  {
    "code" : "2077",
    "display" : "Theraband (Stretchable Latex) Rubber in Five Colours Coded Thickness (Yellow)"
  },
  {
    "code" : "2078",
    "display" : "Theraband (Stretchable Latex) Rubber in Five Colours Coded Thickness (Green)"
  },
  {
    "code" : "2079",
    "display" : "Theraband (Stretchable Latex) Rubber in Five Colours Coded Thickness (Red)"
  },
  {
    "code" : "208",
    "display" : "Naloxone Injection 400mcg/mL"
  },
  {
    "code" : "2080",
    "display" : "Theraband (Stretchable Latex) Rubber in Five Colours Coded Thickness (Blue)"
  },
  {
    "code" : "2081",
    "display" : "Theraband (Stretchable Latex) Rubber in Five Colours Coded Thickness (Black)"
  },
  {
    "code" : "2082",
    "display" : "Hot Packs (Moist Steam Packs) Size 25cm x 50cm"
  },
  {
    "code" : "2083",
    "display" : "Exercise Putty 0.45kg Containers (Yellow - Soft)"
  },
  {
    "code" : "2084",
    "display" : "Exercise Putty 0.45kg Containers (Red - Medium)"
  },
  {
    "code" : "2085",
    "display" : "Exercise Putty 0.45kg Containers (Green - Firm)"
  },
  {
    "code" : "2086",
    "display" : "Cold Packs (Cat No. 3000 Standard 11\" x 14\")"
  },
  {
    "code" : "2087",
    "display" : "Cold Packs (Cat No. 3001 Half 7\" x 11\")"
  },
  {
    "code" : "2088",
    "display" : "Cold Packs (Cat No. 3003 Oversize 13\" x 9\")"
  },
  {
    "code" : "2089",
    "display" : "Cold Packs (Cat No. 3004 Cervical 22\" Long)"
  },
  {
    "code" : "209",
    "display" : "Neomycin Ointment 0.5%"
  },
  {
    "code" : "2090",
    "display" : "Hot Packs (Moist Steam Packs) Size 25cm x 45cm"
  },
  {
    "code" : "2091",
    "display" : "Hot Packs (Moist Steam Packs) Size 25cm x 60cm"
  },
  {
    "code" : "2092",
    "display" : "Orthoplast Peforated Size 24\" x 36\""
  },
  {
    "code" : "2093",
    "display" : "Speedy Rivets, Small"
  },
  {
    "code" : "2095",
    "display" : "Stockinette 1\" Wide"
  },
  {
    "code" : "2097",
    "display" : "Bleomycin Injection 15,000 IU"
  },
  {
    "code" : "2099",
    "display" : "Dacarbazine Injection 200mg"
  },
  {
    "code" : "21",
    "display" : "Atenolol Tablets 50mg"
  },
  {
    "code" : "211",
    "display" : "Pyridostigmine Tablets 60mg"
  },
  {
    "code" : "2110",
    "display" : "VinBLAStine Injection 1mg/mL (10mL)"
  },
  {
    "code" : "2111",
    "display" : "Contrast medium, injectable - Iohexol inj 64.7g/mL (100mL)"
  },
  {
    "code" : "2112",
    "display" : "DHS/DCS Impactor Insert"
  },
  {
    "code" : "2113",
    "display" : "DHS/DCS Impactor"
  },
  {
    "code" : "2114",
    "display" : "Wrench for DHS/DCS Screws"
  },
  {
    "code" : "2115",
    "display" : "Coupling Screws"
  },
  {
    "code" : "2116",
    "display" : "Wire Cutter, Large"
  },
  {
    "code" : "2117",
    "display" : "Cancellous Screw 6.5mm, 16mm Thread, 75mm"
  },
  {
    "code" : "2118",
    "display" : "Cancellous Screw 6.5mm, 16mm Thread, 80mm"
  },
  {
    "code" : "2119",
    "display" : "Cancellous Screw 6.5mm, 16mm Thread, 85mm"
  },
  {
    "code" : "212",
    "display" : "Neostigmine Injection 2.5mg/mL"
  },
  {
    "code" : "2120",
    "display" : "Cancellous Screw 6.5mm, 16mm Thread, 90mm"
  },
  {
    "code" : "2121",
    "display" : "Cancellous Screw 6.5mm, 16mm Thread, 95mm"
  },
  {
    "code" : "2124",
    "display" : "Cerclage Wire without Eye 0.4mm, Length 150mm"
  },
  {
    "code" : "2125",
    "display" : "Cerclage Wire without Eye 0.6mm, Length 175mm"
  },
  {
    "code" : "2126",
    "display" : "Quick Coupling K-Wire Driver"
  },
  {
    "code" : "2127",
    "display" : "Dispenser with Oil, 50mL"
  },
  {
    "code" : "2128",
    "display" : "Spoon Plate, 5 Hole"
  },
  {
    "code" : "2129",
    "display" : "Spoon Plate, 6 Hole"
  },
  {
    "code" : "213",
    "display" : "Nifedipine Capsules 10mg"
  },
  {
    "code" : "2130",
    "display" : "Washer for Large Screws, 13.0mm"
  },
  {
    "code" : "2131",
    "display" : "Nut 11mm, Cortex Screw 4.5mm"
  },
  {
    "code" : "2132",
    "display" : "Cannulated Screwdriver for 7.0mm Cannulated Screws"
  },
  {
    "code" : "2133",
    "display" : "Threaded Guide Wire, 2.0 x 230mm"
  },
  {
    "code" : "2134",
    "display" : "Direct Measuring Device for 7.0mm Cannulated Screws"
  },
  {
    "code" : "2135",
    "display" : "Tap for 7.0mm Cannulated Screws"
  },
  {
    "code" : "2136",
    "display" : "Cannulated Screw 7.0mm, 16mm Thread, 90mm"
  },
  {
    "code" : "2137",
    "display" : "Cannulated Screw 7.0mm, 16mm Thread, 95mm"
  },
  {
    "code" : "2138",
    "display" : "Cannulated Screw 7.0mm, 16mm Thread, 100mm"
  },
  {
    "code" : "2139",
    "display" : "Cannulated Screw 7.0mm, 16mm Thread, 105mm"
  },
  {
    "code" : "214",
    "display" : "Nitrofurantoin Tablets 100mg"
  },
  {
    "code" : "2140",
    "display" : "Cerclage Wire 0.8mm, 10m Coil"
  },
  {
    "code" : "2141",
    "display" : "Universal Femoral Nail 10 x 340mm"
  },
  {
    "code" : "2142",
    "display" : "Universal Femoral Nail 10 x 360mm"
  },
  {
    "code" : "2143",
    "display" : "Universal Femoral Nail 11 x 340mm"
  },
  {
    "code" : "2144",
    "display" : "Universal Femoral Nail 11 x 360mm"
  },
  {
    "code" : "2145",
    "display" : "Universal Femoral Nail 12 x 340mm"
  },
  {
    "code" : "2146",
    "display" : "Universal Femoral Nail 12 x 360mm"
  },
  {
    "code" : "2147",
    "display" : "Universal Femoral Nail 13 x 360mm"
  },
  {
    "code" : "2148",
    "display" : "Universal Femoral Nail 13 x 380mm"
  },
  {
    "code" : "2149",
    "display" : "Locking Bolt, 4.9mm, 48mm"
  },
  {
    "code" : "215",
    "display" : "Glyceryl Trinitrate (GTN) Tablets 600mcg"
  },
  {
    "code" : "2150",
    "display" : "Locking Bolt, 4.9mm, 50mm"
  },
  {
    "code" : "2151",
    "display" : "Locking Bolt, 4.9mm, 52mm"
  },
  {
    "code" : "2152",
    "display" : "Drill Bit 4.0/4.5mm, L225/200mm"
  },
  {
    "code" : "2153",
    "display" : "DCP 4.5mm, Narrow, 6 Hole"
  },
  {
    "code" : "2154",
    "display" : "DCP 4.5mm, Narrow, 8 Hole"
  },
  {
    "code" : "2155",
    "display" : "DCP 4.5mm, Broad, 6 Hole"
  },
  {
    "code" : "2156",
    "display" : "DCP 4.5mm, Broad, 8 Hole"
  },
  {
    "code" : "2157",
    "display" : "Cortex Screw 4.5mm, Self-Tapping, 30mm"
  },
  {
    "code" : "2158",
    "display" : "Cortex Screw 4.5mm, Self-Tapping, 32mm"
  },
  {
    "code" : "2159",
    "display" : "Cortex Screw 4.5mm, Self-Tapping, 34mm"
  },
  {
    "code" : "216",
    "display" : "Bag Plastic for Dispensing 100 x 180mm"
  },
  {
    "code" : "2160",
    "display" : "Cortex Screw 4.5mm, Self-Tapping, 36mm"
  },
  {
    "code" : "2161",
    "display" : "Cortex Screw 4.5mm, Self-Tapping, 38mm"
  },
  {
    "code" : "2162",
    "display" : "Cortex Screw 4.5mm, Self-Tapping, 40mm"
  },
  {
    "code" : "2163",
    "display" : "Cortex Screw 4.5mm, Self-Tapping, 42mm"
  },
  {
    "code" : "2164",
    "display" : "Malleolar Screw 4.5mm, 30mm"
  },
  {
    "code" : "2165",
    "display" : "Malleolar Screw 4.5mm, 35mm"
  },
  {
    "code" : "2166",
    "display" : "Malleolar Screw 4.5mm, 50mm"
  },
  {
    "code" : "2167",
    "display" : "Malleolar Screw 4.5mm, 55mm"
  },
  {
    "code" : "2168",
    "display" : "Cancellous Screw 6.5mm, 32mm Thread, 65mm"
  },
  {
    "code" : "2169",
    "display" : "Cancellous Screw 6.5mm, 32mm Thread, 70mm"
  },
  {
    "code" : "217",
    "display" : "Norethisterone Tablets 5mg"
  },
  {
    "code" : "2170",
    "display" : "Cancellous Screw 6.5mm, 32mm Thread, 75mm"
  },
  {
    "code" : "2171",
    "display" : "Cancellous Screw 6.5mm, 32mm Thread, 80mm"
  },
  {
    "code" : "2172",
    "display" : "Cancellous Screw 6.5mm, 32mm Thread, 90mm"
  },
  {
    "code" : "2173",
    "display" : "Cancellous Screw 6.5mm, 32mm Thread, 100mm"
  },
  {
    "code" : "2174",
    "display" : "Cancellous Screw 6.5mm, Full Thread, 50mm"
  },
  {
    "code" : "2175",
    "display" : "Cancellous Screw 6.5mm, Full Thread, 60mm"
  },
  {
    "code" : "2176",
    "display" : "Cancellous Screw 6.5mm, Full Thread, 70mm"
  },
  {
    "code" : "2177",
    "display" : "Cancellous Screw 6.5mm, Full Thread, 80mm"
  },
  {
    "code" : "2178",
    "display" : "Cancellous Screw 6.5mm, Full Thread, 90mm"
  },
  {
    "code" : "2179",
    "display" : "Cancellous Screw 6.5mm, Full Thread, 100mm"
  },
  {
    "code" : "218",
    "display" : "Nystatin Suspension 100,000 units/mL"
  },
  {
    "code" : "2181",
    "display" : "Plastic Medullary Tube"
  },
  {
    "code" : "2182",
    "display" : "Medullary Reamer 11.0mm"
  },
  {
    "code" : "2183",
    "display" : "Laundry Bags, Red"
  },
  {
    "code" : "2184",
    "display" : "Clear Plastic"
  },
  {
    "code" : "2185",
    "display" : "K-Wire 1.0mm, L 150mm"
  },
  {
    "code" : "2186",
    "display" : "K-Wire 0.8mm, L 70mm"
  },
  {
    "code" : "2187",
    "display" : "Alprostadil (Prostaglandin E1) Injection 500mcg/mL"
  },
  {
    "code" : "219",
    "display" : "Oxybuprocaine Eye Drops 0.4%"
  },
  {
    "code" : "22",
    "display" : "Atracurium Injection 25mg/2.5mL"
  },
  {
    "code" : "221",
    "display" : "Oxytocin Injection 10 IU/mL"
  },
  {
    "code" : "222",
    "display" : "Pancuronium Bromide Injection 4mg/2mL"
  },
  {
    "code" : "223",
    "display" : "Paracetamol Tablets 500mg"
  },
  {
    "code" : "2236",
    "display" : "Aciclovir Tablets 200mg"
  },
  {
    "code" : "2239",
    "display" : "Beclometasone Nasal Spray 50mcg/Dose (200 Doses)"
  },
  {
    "code" : "2240",
    "display" : "Clotrimazole/Lignocaine Ear Drops 1%/2% (Candid)"
  },
  {
    "code" : "2242",
    "display" : "Fluconazole Capsules 150mg"
  },
  {
    "code" : "2243",
    "display" : "Fluconazole Injection 100mg/50mL"
  },
  {
    "code" : "2246",
    "display" : "Gentamicin Ear Drops 0.3% (10mL)"
  },
  {
    "code" : "225",
    "display" : "Paraffin Oral Liquid 500mL"
  },
  {
    "code" : "2253",
    "display" : "Naphazoline Hydrochloride Eye Drops 1% (15mL)"
  },
  {
    "code" : "2254",
    "display" : "Ondansetron Injection 8mg/4mL"
  },
  {
    "code" : "2257",
    "display" : "Rifampicin Oral Solution 100mg/5mL (60mL)"
  },
  {
    "code" : "2258",
    "display" : "Simvastatin Tablets 10mg"
  },
  {
    "code" : "2259",
    "display" : "Simvastatin Tablets 20mg"
  },
  {
    "code" : "2260",
    "display" : "Permethrin Cream 5% 30g"
  },
  {
    "code" : "228",
    "display" : "Benzylpenicillin (Penicillin G) Injection 1 megaunit"
  },
  {
    "code" : "229",
    "display" : "Benzathine benzylpenicillin (Penicillin Benzathine) Injection 2.4 mega units"
  },
  {
    "code" : "2292",
    "display" : "Measuring Cylinder (Glass), 1000mL"
  },
  {
    "code" : "2293",
    "display" : "Measuring Cylinder (Glass), 500mL"
  },
  {
    "code" : "2294",
    "display" : "Measuring Cylinder (Glass), 100mL"
  },
  {
    "code" : "2295",
    "display" : "Measuring Cylinder (Glass), 50mL"
  },
  {
    "code" : "2296",
    "display" : "Measuring Cylinder (Glass), 10mL"
  },
  {
    "code" : "2297",
    "display" : "Measuring Cylinder (Glass), 5mL"
  },
  {
    "code" : "2298",
    "display" : "Mortar and Pestle, Medium"
  },
  {
    "code" : "2299",
    "display" : "Mortar and Pestle, Large"
  },
  {
    "code" : "23",
    "display" : "Atropine Sulphate Injection 600mcg/mL"
  },
  {
    "code" : "230",
    "display" : "Penicillin Procaine Injection 4 megaunits (3.6g) (Fortified)"
  },
  {
    "code" : "2300",
    "display" : "Calibrated Stainless Steel Jug (2L)"
  },
  {
    "code" : "2301",
    "display" : "Calibrated Plastic Jug (1L)"
  },
  {
    "code" : "2302",
    "display" : "Stirring Rods Plastic for 1000mL"
  },
  {
    "code" : "2303",
    "display" : "Stirring Rods Glass for 1000mL"
  },
  {
    "code" : "2304",
    "display" : "Weighing Dish (Glass), Small"
  },
  {
    "code" : "2305",
    "display" : "Weighing Dish (Glass), Large"
  },
  {
    "code" : "2306",
    "display" : "Beaker, Glass 250mL"
  },
  {
    "code" : "2307",
    "display" : "Beaker, Glass 100mL"
  },
  {
    "code" : "2308",
    "display" : "Beaker, Glass 50mL"
  },
  {
    "code" : "2309",
    "display" : "Stainless Steel Bucket (Calibrated) (3L)"
  },
  {
    "code" : "231",
    "display" : "Penicillin V (Phenoxymethylpenicillin) Tablets 250mg"
  },
  {
    "code" : "2310",
    "display" : "Tablet Counter (NOT TRIANGLE)"
  },
  {
    "code" : "2311",
    "display" : "Spatula for Cream/Counting Tablets, Small"
  },
  {
    "code" : "2312",
    "display" : "Spatula for Cream/Counting Tablets, Large"
  },
  {
    "code" : "232",
    "display" : "Penicillin V (Phenoxymethylpenicillin) Syrup 125mg/5mL"
  },
  {
    "code" : "233",
    "display" : "Pethidine Injection 50mg/1mL"
  },
  {
    "code" : "2335",
    "display" : "Meropenem 500mg Injection"
  },
  {
    "code" : "234",
    "display" : "Pethidine Injection 100mg/2mL"
  },
  {
    "code" : "2359",
    "display" : "Film Autoclave 10\" Individual Packs"
  },
  {
    "code" : "236",
    "display" : "Phenobarbital (Phenobarbitone) Sodium Injection 200mg/mL"
  },
  {
    "code" : "237",
    "display" : "Phenobarbital (Phenobarbitone) Tablets 15mg"
  },
  {
    "code" : "2372",
    "display" : "Flex Rb x Hu Chloromogranin A"
  },
  {
    "code" : "2377",
    "display" : "Condom - Female"
  },
  {
    "code" : "238",
    "display" : "Phenobarbital (Phenobarbitone) Tablets 60mg"
  },
  {
    "code" : "239",
    "display" : "Phenytoin Suspension 30mg/5mL"
  },
  {
    "code" : "2394",
    "display" : "Styrofoam 24 x 24 x 1 inch"
  },
  {
    "code" : "24",
    "display" : "Atropine Sulphate Eye Drops 1%"
  },
  {
    "code" : "240",
    "display" : "Bag Plastic for Dispensing 50 x 90mm"
  },
  {
    "code" : "241",
    "display" : "Phenytoin Sodium Chewable Tablets 50mg"
  },
  {
    "code" : "2411",
    "display" : "Alcohol Based Hand Gel 500mL Bottle"
  },
  {
    "code" : "2412",
    "display" : "Sodium Chloride 0.9% Injection 500mL Bag"
  },
  {
    "code" : "243",
    "display" : "Phenytoin Sodium Injection 250mg/5mL"
  },
  {
    "code" : "2434",
    "display" : "Chemosafety Gloves Medium"
  },
  {
    "code" : "2435",
    "display" : "Chemosafety Gloves Small"
  },
  {
    "code" : "2437",
    "display" : "Sodium Chloride 0.9% Injection 10mL Ampoule (for NICU and PICU)"
  },
  {
    "code" : "2438",
    "display" : "Sodium Chloride 0.9% Injection 100mL (for NICU and PICU)"
  },
  {
    "code" : "2439",
    "display" : "Dextrose 5% 100mL Bag (for IV use PICU and NICU)"
  },
  {
    "code" : "244",
    "display" : "Piperacillin/Tazobactam Injection 4g/500mg (4.5g)"
  },
  {
    "code" : "2446",
    "display" : "Etoposide Injection 100mg/5mL"
  },
  {
    "code" : "245",
    "display" : "Pilocarpine Eye Drops 1% (15mL)"
  },
  {
    "code" : "246",
    "display" : "Pilocarpine Eye Drops 4%"
  },
  {
    "code" : "2460",
    "display" : "Blood Glucose Monitoring Strips (Advantage)"
  },
  {
    "code" : "247",
    "display" : "Liquid Bandage, Spray Dressing"
  },
  {
    "code" : "2479",
    "display" : "Blood Glucose Monitoring Meter (Advantage)"
  },
  {
    "code" : "248",
    "display" : "Neomycin/Polymyxin B/Gramicidin Eye Ointment"
  },
  {
    "code" : "2496",
    "display" : "Octreotide Injection 500 microgram/mL"
  },
  {
    "code" : "25",
    "display" : "Azathioprine Tablets 50mg"
  },
  {
    "code" : "250",
    "display" : "Potassium Chloride SR Tablets 600mg"
  },
  {
    "code" : "2506",
    "display" : "Desmopressin Injection 4 microgram/mL (1mL)"
  },
  {
    "code" : "2507",
    "display" : "Fluoxetine Tablets/Capsule 20mg"
  },
  {
    "code" : "2509",
    "display" : "Flupentixol (Flupenthixol) Injection 100mg/mL (1mL)"
  },
  {
    "code" : "251",
    "display" : "Potassium Chloride Injection 7.46% (1 mmol/mL)"
  },
  {
    "code" : "2510",
    "display" : "Gentamicin Ear Drops 0.3% (5mL)"
  },
  {
    "code" : "2512",
    "display" : "Isoflurane Liquid for Inhalation 250mL"
  },
  {
    "code" : "2517",
    "display" : "Ondansetron Tablets 8mg"
  },
  {
    "code" : "252",
    "display" : "Potassium Citrate Oral Liquid 1.5g/5mL (20%)"
  },
  {
    "code" : "2524",
    "display" : "Morphine Hydrochloride Oral Solution 10mg/mL (200mL)"
  },
  {
    "code" : "253",
    "display" : "Povidone Iodine Alcoholic Solution 10% (1000ml)"
  },
  {
    "code" : "2540",
    "display" : "Austin Moore Fundoprosthesis, HD 42mm, SL 130mm"
  },
  {
    "code" : "2541",
    "display" : "Austin Moore Fundoprosthesis, HD 44mm, SL 130mm"
  },
  {
    "code" : "2542",
    "display" : "Austin Moore Fundoprosthesis, HD 46mm, SL 140mm"
  },
  {
    "code" : "2544",
    "display" : "Speculum Vaginal Duckbill Stainless Steel, Small, Bivalve"
  },
  {
    "code" : "2545",
    "display" : "Austin Moore Fundoprosthesis, HD 48mm"
  },
  {
    "code" : "255",
    "display" : "Povidone Iodine Aqueous Solution 10% (1000ml)"
  },
  {
    "code" : "2550",
    "display" : "Austin Moore Fundoprosthesis, HD 50mm, SL 150mm"
  },
  {
    "code" : "2552",
    "display" : "Austin Moore Fundoprosthesis, HD 52mm, SL 150mm"
  },
  {
    "code" : "2554",
    "display" : "Fenestrated Regular Curved Stems, 38mm"
  },
  {
    "code" : "2559",
    "display" : "DHS Plate 135 deg, 6 Hole, Sterile"
  },
  {
    "code" : "256",
    "display" : "Povidone Iodine Scrub Solution 7.5%"
  },
  {
    "code" : "2560",
    "display" : "DHS Plate 140 deg, 6 Hole, Sterile"
  },
  {
    "code" : "2563",
    "display" : "Fenestrated Regular Curved Stems, 40mm"
  },
  {
    "code" : "2565",
    "display" : "Fenestrated Regular Curved Stems, 41mm"
  },
  {
    "code" : "257",
    "display" : "Pralidoxime Injection 500mg/20mL"
  },
  {
    "code" : "2578",
    "display" : "Isoflurane Vapour Fill Fitting"
  },
  {
    "code" : "2579",
    "display" : "Fenestrated Regular Curved Stems, 43mm"
  },
  {
    "code" : "258",
    "display" : "Prednisolone Acetate/Phenylepherine Hydrochloride Eye Drops 10mg/1.2mg/mL"
  },
  {
    "code" : "2580",
    "display" : "Fenestrated Regular Curved Stems, 45mm"
  },
  {
    "code" : "2581",
    "display" : "Fenestrated Regular Curved Stems, 47mm"
  },
  {
    "code" : "2583",
    "display" : "Fenestrated Regular Curved Stems, 49mm"
  },
  {
    "code" : "2585",
    "display" : "Fenestrated Regular Curved Stems, 51mm"
  },
  {
    "code" : "2596",
    "display" : "Octreotide Injection 100 microgram"
  },
  {
    "code" : "26",
    "display" : "Beclometasone Inhaler 100mcg/Dose (200 Doses)"
  },
  {
    "code" : "260",
    "display" : "Prednisolone Tablets 1mg"
  },
  {
    "code" : "261",
    "display" : "Prednisolone Tablets 5mg"
  },
  {
    "code" : "2611",
    "display" : "Basin Stainless Steel, Large (Bathing) Capacity 6 Litres, H - 120mm, Dia - 310mm"
  },
  {
    "code" : "2613",
    "display" : "Basin Stainless Steel, Medium"
  },
  {
    "code" : "2615",
    "display" : "Basin Stainless Steel, Small"
  },
  {
    "code" : "2616",
    "display" : "Sputum Mug Stainless Steel"
  },
  {
    "code" : "2617",
    "display" : "Bed Pan Oval Stainless Steel, Adult - 13.75L x 11.5W x 4H"
  },
  {
    "code" : "2618",
    "display" : "Bed Pan Oval Stainless Steel, Paediatric Size 12 - 1/8L x 9 3/4W x 3H"
  },
  {
    "code" : "2619",
    "display" : "Enema Can Stainless Steel"
  },
  {
    "code" : "262",
    "display" : "Prilocaine Injection 4% Cartridge Vial (2.2mL)"
  },
  {
    "code" : "2620",
    "display" : "Measuring Jug Stainless Steel, Large"
  },
  {
    "code" : "2621",
    "display" : "Measuring Jug Stainless Steel, Medium"
  },
  {
    "code" : "2622",
    "display" : "Measuring Jug Stainless Steel, Small"
  },
  {
    "code" : "2623",
    "display" : "Galipots Stainless Steel 3\""
  },
  {
    "code" : "263",
    "display" : "Primidone Tablets 250mg"
  },
  {
    "code" : "264",
    "display" : "Probenecid Tablets 500mg"
  },
  {
    "code" : "265",
    "display" : "Procarbazine Hydrochloride Capsules 50mg"
  },
  {
    "code" : "266",
    "display" : "Prochlorperazine Tablets 5mg"
  },
  {
    "code" : "267",
    "display" : "Prochlorperazine Injection 12.5mg/mL"
  },
  {
    "code" : "268",
    "display" : "Promethazine Injection 50mg/2mL"
  },
  {
    "code" : "269",
    "display" : "Promethazine Tablets 10mg"
  },
  {
    "code" : "2692",
    "display" : "Dexamethasone Tablets 4mg"
  },
  {
    "code" : "27",
    "display" : "Benzhexol Tablets 2mg"
  },
  {
    "code" : "270",
    "display" : "Promethazine Elixir 1mg/mL (100mL)"
  },
  {
    "code" : "2704",
    "display" : "Oseltamivir (Tamiflu) Tablets 75mg"
  },
  {
    "code" : "2708",
    "display" : "Hospital General Ward Beds"
  },
  {
    "code" : "271",
    "display" : "Propranolol Injection 1mg/mL"
  },
  {
    "code" : "272",
    "display" : "Propranolol Tablets 40mg"
  },
  {
    "code" : "2725",
    "display" : "Laryngeal Mask Airway Size 4.0 Reusable"
  },
  {
    "code" : "2728",
    "display" : "Laryngeal Mask Airway Size 2.5 Reusable"
  },
  {
    "code" : "273",
    "display" : "Propranolol Tablets 10mg"
  },
  {
    "code" : "2731",
    "display" : "Infant Delivery SYS-SMCP (Buble CPAP)"
  },
  {
    "code" : "2737",
    "display" : "Suture, Vicryl Rapid 36mm 1/2 Circle Undyed Braid/Coat 36 x 90cm 2/0"
  },
  {
    "code" : "2739",
    "display" : "Cardiograph Paper for Motara ELI 230"
  },
  {
    "code" : "274",
    "display" : "Protamine Sulphate Injection 10mg/mL (1%)"
  },
  {
    "code" : "2740",
    "display" : "Cardiograph Paper for Motara ELI 50"
  },
  {
    "code" : "2742",
    "display" : "Sony Colour Printing Pack for V10 Ultrasound Machine UP-C21L, GS-128"
  },
  {
    "code" : "2746",
    "display" : "Emergency Health Kit"
  },
  {
    "code" : "2748",
    "display" : "Water Purification Tablets"
  },
  {
    "code" : "275",
    "display" : "Psoriasis Ointment 50g"
  },
  {
    "code" : "2752",
    "display" : "Lamivudine/Zidovudine/Nevirapine Tablets 150mg/300mg/200mg"
  },
  {
    "code" : "2753",
    "display" : "Zinc Sulphate Monohydrate Tablets 20mg"
  },
  {
    "code" : "2754",
    "display" : "Foetal Doppler"
  },
  {
    "code" : "276",
    "display" : "Pyrantel Chewable Tablets 250mg"
  },
  {
    "code" : "277",
    "display" : "Pyridoxine (Vitamin B6) Tablets 25mg"
  },
  {
    "code" : "278",
    "display" : "Pyrazinamide Tablets 500mg"
  },
  {
    "code" : "279",
    "display" : "Quinine Dihydrochloride Injection 600mg/10mL"
  },
  {
    "code" : "281",
    "display" : "Ranitidine Tablets 300mg"
  },
  {
    "code" : "282",
    "display" : "Ranitidine Injection 50mg/2mL"
  },
  {
    "code" : "283",
    "display" : "Rifampicin Capsules 150mg"
  },
  {
    "code" : "284",
    "display" : "Rifampicin Capsules 300mg"
  },
  {
    "code" : "285",
    "display" : "Rifampicin/Isoniazid Capsules 300mg/150mg"
  },
  {
    "code" : "2858",
    "display" : "Lime Green Tetron Material"
  },
  {
    "code" : "2859",
    "display" : "Dark Green Cotton Material (100% Cotton)"
  },
  {
    "code" : "286",
    "display" : "Salbutamol Injection 500mcg/mL"
  },
  {
    "code" : "2860",
    "display" : "Kidney Dish 12\""
  },
  {
    "code" : "287",
    "display" : "Salbutamol Tablets 4mg"
  },
  {
    "code" : "288",
    "display" : "Salbutamol Inhaler 100mcg/Dose (200 Doses)"
  },
  {
    "code" : "2896",
    "display" : "Nasal Tubing 50mm BC1805 for Paediatric Ventilator"
  },
  {
    "code" : "2897",
    "display" : "Nasal Tubing 70mm x 5, BC18105 for Paediatric Ventilator"
  },
  {
    "code" : "2898",
    "display" : "Nasal Tubing 100mm x 5, BC18205 for Paediatric Ventilator"
  },
  {
    "code" : "2899",
    "display" : "Nasal Tubing Universal 50mm for Paediatric Ventilator"
  },
  {
    "code" : "29",
    "display" : "Benzoin Compound Tincture 50mL"
  },
  {
    "code" : "290",
    "display" : "Salbutamol Elixir 2mg/5mL"
  },
  {
    "code" : "2901",
    "display" : "Nasal Tubing Universal 70mm BC19105 for Paediatric Ventilator"
  },
  {
    "code" : "2902",
    "display" : "Nasal Tubing Universal 100mm x 5 BC1925 for Paediatric Ventilator"
  },
  {
    "code" : "2907",
    "display" : "Bonnet Midline 29-36cm BC309-05"
  },
  {
    "code" : "2908",
    "display" : "Bonnet Midline 25-29cm for Paediatric Ventilator"
  },
  {
    "code" : "291",
    "display" : "Silver Nitrate Sticks"
  },
  {
    "code" : "2911",
    "display" : "Headgear Midline 35 x 40cm for Paediatric Ventilator"
  },
  {
    "code" : "2912",
    "display" : "Headgear Midline 40 x 45cm Paediatric Ventilator"
  },
  {
    "code" : "2916",
    "display" : "Lamivudine Oral Solution 10mg/mL"
  },
  {
    "code" : "2917",
    "display" : "Tenofovir Tablets 300mg"
  },
  {
    "code" : "292",
    "display" : "Silver Sulphadiazine Cream 1%"
  },
  {
    "code" : "2920",
    "display" : "Gloves Obstetric 21 Size 7.5 (Pair)"
  },
  {
    "code" : "2927",
    "display" : "Lamivudine/Zidovudine Tablets 150mg/300mg with Efavirenz Tablets 600mg"
  },
  {
    "code" : "293",
    "display" : "Sodium Bicarbonate Injection 84mg/mL (8.4%) (10mL)"
  },
  {
    "code" : "2934",
    "display" : "Total Parenteral Nutrition (TPN)"
  },
  {
    "code" : "2937",
    "display" : "Albendazole Tablets 400mg"
  },
  {
    "code" : "2939",
    "display" : "Chiba Needle 20G x 20cm"
  },
  {
    "code" : "294",
    "display" : "Sodium Chloride 0.9% Injection 20mL Ampoule"
  },
  {
    "code" : "2941",
    "display" : "Percutaneous Nephrostomy Set Disposable"
  },
  {
    "code" : "2942",
    "display" : "Posterior Chamber Intraocular Lens + 23"
  },
  {
    "code" : "2943",
    "display" : "Posterior Chamber Intraocular Lens + 22.5"
  },
  {
    "code" : "2944",
    "display" : "Posterior Chamber Intraocular Lens + 22"
  },
  {
    "code" : "2945",
    "display" : "Posterior Chamber Intraocular Lens + 21.5"
  },
  {
    "code" : "2946",
    "display" : "Posterior Chamber Intraocular Lens + 21"
  },
  {
    "code" : "2947",
    "display" : "Posterior Chamber Intraocular Lens + 20"
  },
  {
    "code" : "2948",
    "display" : "Anterior Chamber Intraocular Lens + 20"
  },
  {
    "code" : "2949",
    "display" : "Anterior Chamber Intraocular Lens + 19"
  },
  {
    "code" : "295",
    "display" : "Sodium Polystyrene Sulphonate Resin (Resonium A) Powder 15g/Scoop (454g)"
  },
  {
    "code" : "2950",
    "display" : "Anterior Chamber Intraocular Lens + 18"
  },
  {
    "code" : "2951",
    "display" : "Austin Moore Prothesis Curved 40mm"
  },
  {
    "code" : "2952",
    "display" : "Austin Moore Prothesis Curved 41mm"
  },
  {
    "code" : "2953",
    "display" : "Austin Moore Prothesis Curved 42mm"
  },
  {
    "code" : "2954",
    "display" : "Austin Moore Prothesis Curved 43mm"
  },
  {
    "code" : "2955",
    "display" : "Austin Moore Prothesis Curved 44mm"
  },
  {
    "code" : "2956",
    "display" : "Austin Moore Prothesis Curved 46mm"
  },
  {
    "code" : "2957",
    "display" : "CTG Paper Bistos BT300"
  },
  {
    "code" : "2958",
    "display" : "BC4030-10 Nasal Prong"
  },
  {
    "code" : "2959",
    "display" : "BC4540-10 Nasal Prong"
  },
  {
    "code" : "2961",
    "display" : "BC5040-10 Nasal Prong"
  },
  {
    "code" : "2962",
    "display" : "BC5050-10 Nasal Prong"
  },
  {
    "code" : "2963",
    "display" : "BC5550-10 Nasal Prong"
  },
  {
    "code" : "2964",
    "display" : "BC5560-10 Nasal Prong"
  },
  {
    "code" : "2965",
    "display" : "Nasal Prong, Adult"
  },
  {
    "code" : "2966",
    "display" : "BC6070-10 Nasal Prong"
  },
  {
    "code" : "2971",
    "display" : "Mesh Prolene 5 x 5cm"
  },
  {
    "code" : "2972",
    "display" : "Mesh Prolene 15 x 15cm"
  },
  {
    "code" : "2978",
    "display" : "Plaster of Paris (POP) Universal Brand 10 x 2.7cm"
  },
  {
    "code" : "2979",
    "display" : "Plaster of Paris (POP) Universal Brand 7.5 x 2.7cm"
  },
  {
    "code" : "298",
    "display" : "Spironolactone Tablets 25mg"
  },
  {
    "code" : "2980",
    "display" : "Plaster of Paris (POP) Universal Brand 15cm x 2.7cm"
  },
  {
    "code" : "2982",
    "display" : "Cardiograph Paper for Cardapia 200"
  },
  {
    "code" : "2987",
    "display" : "Filter, Anaesthetic Machines"
  },
  {
    "code" : "2989",
    "display" : "T Adaptors, Tubings, Masks (Various Sizes) A,R Harris Model 6026"
  },
  {
    "code" : "299",
    "display" : "Spacer for Aerosols (Volumetric), Adult"
  },
  {
    "code" : "2990",
    "display" : "Anaesthetic Machines Devices Corrugated Tubings 30mm, OBM 135/355"
  },
  {
    "code" : "2992",
    "display" : "Adaptor for Face Mask DF22 Resuscitation Mask Adult 552076"
  },
  {
    "code" : "2995",
    "display" : "Anaesthetic Circuit, Adult, Filter and Airbag"
  },
  {
    "code" : "2996",
    "display" : "Anaesthetic Circuit, Paediatric, Filter and Airbag"
  },
  {
    "code" : "2999",
    "display" : "Humidifier Anaesthetic Machines"
  },
  {
    "code" : "3",
    "display" : "Acetic Acid Solution 6% 500mL"
  },
  {
    "code" : "301",
    "display" : "Sulfasalazine (Sulphasalazine) Tablets 500mg"
  },
  {
    "code" : "3011",
    "display" : "Suture, Vicryl Rapid 24mm 3/8 Circle Undyed Braid/Coat 27 x70cm 3/0"
  },
  {
    "code" : "3016",
    "display" : "Mouth Gags"
  },
  {
    "code" : "3017",
    "display" : "Spacer for Aerosols (Volumetric), Paediatric"
  },
  {
    "code" : "3019",
    "display" : "Peak Flow Meter"
  },
  {
    "code" : "3020",
    "display" : "Limb Electrodes, Adult, Mortara ELI ECG Machines"
  },
  {
    "code" : "3023",
    "display" : "Infant Chest Electrodes Mortara ELI ECG Machines"
  },
  {
    "code" : "3028",
    "display" : "Liston Amputation Saw Boc Joint Stainless Steel 159mm"
  },
  {
    "code" : "3029",
    "display" : "Amputation with Hinged Back 229mm 9 inches Blade"
  },
  {
    "code" : "303",
    "display" : "Suxamethonium Chloride Injection 100mg/2mL"
  },
  {
    "code" : "3030",
    "display" : "Ring Cutter with Circular Blade"
  },
  {
    "code" : "3031",
    "display" : "Needle Holder Mayo 159mm"
  },
  {
    "code" : "3032",
    "display" : "Graves and Blower Varicose Vein Stripper 101cm w Detachable Heads Nickel Plated"
  },
  {
    "code" : "3033",
    "display" : "Steriliser Drums Domed Top and Bottom with Sliding Removal Band Stainless Steel"
  },
  {
    "code" : "3037",
    "display" : "Chefs Jacket, White Long Sleeve XXL"
  },
  {
    "code" : "304",
    "display" : "Tamoxifen Tablets 20mg"
  },
  {
    "code" : "3041",
    "display" : "Apron, Full BIP"
  },
  {
    "code" : "3042",
    "display" : "Skull Cap"
  },
  {
    "code" : "305",
    "display" : "Tetracycline Eye Ointment 1% (3.5g or 5g)"
  },
  {
    "code" : "3058",
    "display" : "E2300AMAA - Hepatitis A Virus Antibody (HAV 1gM) 48 Wells"
  },
  {
    "code" : "306",
    "display" : "Tetracycline Capsules 250mg"
  },
  {
    "code" : "3060",
    "display" : "Hepatitis B Surface Antigen (96 Wells)"
  },
  {
    "code" : "3061",
    "display" : "Hepatitis C Virus Antibody (HCV Ab) 96 Wells"
  },
  {
    "code" : "3062",
    "display" : "Helicobacter Pylori Kit Test"
  },
  {
    "code" : "3063",
    "display" : "2339000 Anti-nuclear Autoantibody (ANA Screen - 96T) 96 Wells"
  },
  {
    "code" : "3064",
    "display" : "2327670 Double Stranded Deoxycribosnuclear Autoantibody (Ds DNA 96T)"
  },
  {
    "code" : "3068",
    "display" : "Rapid HCV (Hepatitis C Virus) Kit"
  },
  {
    "code" : "307",
    "display" : "Theophylline Elixir 80mg/15mL (500mL)"
  },
  {
    "code" : "3071",
    "display" : "RPR Card Test Kit (300 Tests/Kit)"
  },
  {
    "code" : "3073",
    "display" : "MP9B8004030 - Leptospira IgM Dip S-25T"
  },
  {
    "code" : "3074",
    "display" : "MPBR70700 - Dengue NSI Antigen Strip"
  },
  {
    "code" : "308",
    "display" : "Thiopental (Thiopentone) Injection 0.5g"
  },
  {
    "code" : "3093",
    "display" : "Dimertest Latex Kit"
  },
  {
    "code" : "3094",
    "display" : "Actin FSL APTT (10mL Bottle)"
  },
  {
    "code" : "3095",
    "display" : "Thromborel S (10mL Bottle)"
  },
  {
    "code" : "3096",
    "display" : "Calcium Chloride Solution (15mL Bottle)"
  },
  {
    "code" : "3097",
    "display" : "Citrol Level 1 (1mL Bottle)"
  },
  {
    "code" : "3098",
    "display" : "BD Sodium Citrate Tubes 2.7mL"
  },
  {
    "code" : "3099",
    "display" : "BD Sodium Citrate Tubes 1.8mL"
  },
  {
    "code" : "31",
    "display" : "Benztropine Tablets 2mg"
  },
  {
    "code" : "310",
    "display" : "Thiamine Hydrochloride (Vitamin B1) Tablets 100mg"
  },
  {
    "code" : "3101",
    "display" : "Sediplast ESR Tube with Sodium Citrate Labels"
  },
  {
    "code" : "3102",
    "display" : "Harris Haematoxylin Stain (500mL)"
  },
  {
    "code" : "3103",
    "display" : "Orange G Stain (500mL Bottle)"
  },
  {
    "code" : "3104",
    "display" : "Eosin A 50 Stain (500mL Bottle)"
  },
  {
    "code" : "3105",
    "display" : "Scotts Blueing (1000mL Bottle)"
  },
  {
    "code" : "3106",
    "display" : "Shandon Coated Cytoslides"
  },
  {
    "code" : "3107",
    "display" : "Pipette Tips - Accustasis Rack Pipette Tips"
  },
  {
    "code" : "3108",
    "display" : "Ammonium Oxalate Analar 500g"
  },
  {
    "code" : "3109",
    "display" : "Buffer Tablets pH 6.8"
  },
  {
    "code" : "311",
    "display" : "Thiamine Hydrochloride (Vitamin B1) Injection 100mg/2mL"
  },
  {
    "code" : "3110",
    "display" : "Haemolysate Reagent without Ken (250mL Bottle)"
  },
  {
    "code" : "3111",
    "display" : "Iron Stain Kit"
  },
  {
    "code" : "3113",
    "display" : "Sudan Black B High Purity Biological Stain"
  },
  {
    "code" : "3114",
    "display" : "Surgicutt Bleeding Device Adult"
  },
  {
    "code" : "3115",
    "display" : "Surgicutt Bleeding Device Junior"
  },
  {
    "code" : "3117",
    "display" : "BDH New Rapid Mounting Medium DePex (500mL Bottle)"
  },
  {
    "code" : "3118",
    "display" : "Shandon Single Cytoslides Coated for Cytospin"
  },
  {
    "code" : "3119",
    "display" : "Shandon Single Funnel Disposable Chambers with White Filter Cards"
  },
  {
    "code" : "3120",
    "display" : "Shandon Coated Mega Cytoslides"
  },
  {
    "code" : "3121",
    "display" : "Shandon Mega Caytofunnel Disposable Chambers with White Filter Cards"
  },
  {
    "code" : "3122",
    "display" : "Diff Quik Stain Kit 500mL Bottle"
  },
  {
    "code" : "3123",
    "display" : "Anti-A Monoclonal Reagent Vial 10mL"
  },
  {
    "code" : "3126",
    "display" : "Anti-B Monoclonal Reagent Vial 10mL"
  },
  {
    "code" : "3128",
    "display" : "Anti-D Duoclone IgM IgG Blend Vial 10mL"
  },
  {
    "code" : "3134",
    "display" : "Preservacell Red Cell Preserving Solution 500mL Bottle"
  },
  {
    "code" : "3135",
    "display" : "Polyspecific Anti-human Globulin Elite Vial 10mL"
  },
  {
    "code" : "3136",
    "display" : "Phosphate Buffered Saline Tablets"
  },
  {
    "code" : "3137",
    "display" : "Anti-P1 Monoclonal Reagent Vial 2mL"
  },
  {
    "code" : "3138",
    "display" : "Anti-k Cellano Human Antisera Vial 2mL"
  },
  {
    "code" : "3139",
    "display" : "Anti-K Monoclonal Antisera Vial 2mL"
  },
  {
    "code" : "3140",
    "display" : "Anti-Fya Human Antisera Vial 2mL"
  },
  {
    "code" : "3141",
    "display" : "Anti-Fyb Human Antisera Vial 2mL"
  },
  {
    "code" : "3142",
    "display" : "Anti-Jka Human Antisera Vial 2mL"
  },
  {
    "code" : "3143",
    "display" : "Anti-Jkb Human Antisera Vial 2mL"
  },
  {
    "code" : "3144",
    "display" : "Anti-Lea Monoclonal Reagent Vial 2mL"
  },
  {
    "code" : "3145",
    "display" : "Anti-Leb Monoclonal Reagent Vial 2mL"
  },
  {
    "code" : "3146",
    "display" : "Anti-S Human Antisera Vial 2mL"
  },
  {
    "code" : "3147",
    "display" : "Anti-s Human Antisera Vial 2mL"
  },
  {
    "code" : "3148",
    "display" : "Anti-N Vicia Graminea Lectin Vial 2mL"
  },
  {
    "code" : "3149",
    "display" : "Anti-M Human Antisera Vial 2mL"
  },
  {
    "code" : "315",
    "display" : "Thyroxine (Levothyroxine) Tablets 100mcg"
  },
  {
    "code" : "3150",
    "display" : "Anti-E Mouse Monoclonal IgM Reagent Vial 5mL"
  },
  {
    "code" : "3151",
    "display" : "Anti-e Mouse Monoclonal IgM Reagent Vial 5mL"
  },
  {
    "code" : "3152",
    "display" : "Anti-C Mouse Monoclonal IgM Reagent Vial 5mL"
  },
  {
    "code" : "3153",
    "display" : "Anti-c Mouse Monoclonal IgM Reagent Vial 5mL"
  },
  {
    "code" : "3154",
    "display" : "Anti-Human C3d Mouse Monoclonal Reagent Vial 2mL"
  },
  {
    "code" : "3155",
    "display" : "Anti-Human IgG Rabbit Anti-human Globulin Serum Clear Coombs Vial 10mL"
  },
  {
    "code" : "3156",
    "display" : "Liss Ready for Use 2500mL Bottle"
  },
  {
    "code" : "3157",
    "display" : "Low Ionic Strength Saline Ready to Use in 250mL Squeezy Bottle LOR740250"
  },
  {
    "code" : "3158",
    "display" : "DiaCell I + II + III Vial 10mL"
  },
  {
    "code" : "3159",
    "display" : "DiaCell A1 Cells"
  },
  {
    "code" : "316",
    "display" : "Thyroxine (Levothyroxine) Tablets 50mcg"
  },
  {
    "code" : "3160",
    "display" : "DiaCell A2 Cells"
  },
  {
    "code" : "3161",
    "display" : "DiaPanel 4mL Vials"
  },
  {
    "code" : "3163",
    "display" : "DiaLISS (10mL Bottle)"
  },
  {
    "code" : "3164",
    "display" : "Copper II Sulphate Solution sp gr 1.053 (2.5 Litre)"
  },
  {
    "code" : "3165",
    "display" : "Open-side Clamp for Blood Bags"
  },
  {
    "code" : "3166",
    "display" : "Tube 5mL Plastic for Crossmatch"
  },
  {
    "code" : "3167",
    "display" : "Transfer Pipette, Sterile 5.8mL Graduated 1mL"
  },
  {
    "code" : "3168",
    "display" : "Donor Identification Number"
  },
  {
    "code" : "3169",
    "display" : "Coverslip No. 1 22 x 60mm"
  },
  {
    "code" : "317",
    "display" : "Timolol Eye Drops 0.25%"
  },
  {
    "code" : "3170",
    "display" : "Slide Filing Cabinet"
  },
  {
    "code" : "3171",
    "display" : "Block Filing Cabinet"
  },
  {
    "code" : "318",
    "display" : "Timolol Eye Drops 0.5%"
  },
  {
    "code" : "319",
    "display" : "Trifluoperazine Hydrochloride Tablets 1mg"
  },
  {
    "code" : "3191",
    "display" : "11815601216 Cedia Carbamazepine II SC"
  },
  {
    "code" : "3192",
    "display" : "11815245216 Cedia TDM Multi Cal. Antibiotic"
  },
  {
    "code" : "3193",
    "display" : "Cedia TDM Core MultiCal"
  },
  {
    "code" : "3196",
    "display" : "03121305122 C.f.a.s PUC"
  },
  {
    "code" : "32",
    "display" : "Betamethasone Valerate Cream 0.1%"
  },
  {
    "code" : "320",
    "display" : "Trifluoperazine Hydrochloride Tablets 5mg"
  },
  {
    "code" : "3202",
    "display" : "11815342216 Cedia Gentamycin SC"
  },
  {
    "code" : "321",
    "display" : "Tropicamide Eye Drops 1% (5mL)"
  },
  {
    "code" : "3216",
    "display" : "03800458190 Hitachi Phenytoin (911/12/917/P)"
  },
  {
    "code" : "322",
    "display" : "Uristix Strips"
  },
  {
    "code" : "3220",
    "display" : "03121313122 Precinorm PUC"
  },
  {
    "code" : "3223",
    "display" : "03121291122 Precipath PUC"
  },
  {
    "code" : "3226",
    "display" : "Hitachi I Preciset TDM 1"
  },
  {
    "code" : "3227",
    "display" : "Printer Ribbon Cartridge"
  },
  {
    "code" : "323",
    "display" : "Vancomycin Injection 500mg"
  },
  {
    "code" : "3233",
    "display" : "03800474190 Hitachi Theophylline (911/912/917/P)"
  },
  {
    "code" : "3239",
    "display" : "11877801190 U/CSF Unisys"
  },
  {
    "code" : "324",
    "display" : "Vecuronium bromide Injection 10mg/mL"
  },
  {
    "code" : "3240",
    "display" : "04642473190 Hitachi Valproic Acid (911/912/917/P)"
  },
  {
    "code" : "3241",
    "display" : "04403100001 Activated Carbon Filter (BPAC10)"
  },
  {
    "code" : "32479",
    "display" : "Thermal Paper BlackRapid 105 x 20"
  },
  {
    "code" : "3248",
    "display" : "04397991001 Caps Plain"
  },
  {
    "code" : "32480",
    "display" : "Autodisable Syringe with 21/22G Needle SoloShot IX (BD) for DEPO-PROVERA (2mL)"
  },
  {
    "code" : "32481",
    "display" : "Trocars 10 gauge for JADELLE"
  },
  {
    "code" : "32483",
    "display" : "Bandage, Elastic Cotton Crepe - 15cm x 5m"
  },
  {
    "code" : "32484",
    "display" : "Gauze Pad, Abdominal Pack - X-ray Detectable - 30cm x 50cm"
  },
  {
    "code" : "32485",
    "display" : "Tape, Hypoallergenic Microporous Adhesive Tape -2.5cm x 9m"
  },
  {
    "code" : "32487",
    "display" : "Cannula Umbilical 5fg x Arterial, Double Lumen, Sterile, Individually Wrapped"
  },
  {
    "code" : "32488",
    "display" : "Catheter Foley Silicone Treated 6FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "32489",
    "display" : "Cannula Umbilical 8fg, Arterial, Double Lumen, Sterile, Individually Wrapped"
  },
  {
    "code" : "3249",
    "display" : "04398009001 Caps Red"
  },
  {
    "code" : "32490",
    "display" : "Catheter Foley Silicone Treated 24FG, 2-way, Sterile, Individually Wrapped"
  },
  {
    "code" : "32491",
    "display" : "Neonatal Chest Electrode"
  },
  {
    "code" : "32493",
    "display" : "Endotracheal Tube, Neonatal Size 4, Uncuffed X-ray Detectable"
  },
  {
    "code" : "32494",
    "display" : "Endotracheal Tube, Neonatal Size 4.5, Uncuffed X-ray Det, Vocal Guide"
  },
  {
    "code" : "32495",
    "display" : "Endotracheal Tube, Neonatal Size 5, Uncuffed X-ray Detectable"
  },
  {
    "code" : "32496",
    "display" : "Endotracheal Tube, Neonatal Size 5.5, Uncuffed X-ray Detectable"
  },
  {
    "code" : "32497",
    "display" : "Endotracheal Tube, Neonatal Size 6.5, Uncuffed X-ray Detectable"
  },
  {
    "code" : "32498",
    "display" : "Endotracheal Tube, Introducer (Bougies), Paediatric, Re-autoclavable"
  },
  {
    "code" : "32499",
    "display" : "Endotracheal Tube Size 8.5, Cuffed Hi Vol/Low Press X-ray Detectable, Normal"
  },
  {
    "code" : "325",
    "display" : "Verapamil Injection 2.5mg/mL"
  },
  {
    "code" : "3250",
    "display" : "04402979001 Hitachi Cups"
  },
  {
    "code" : "32501",
    "display" : "Endotracheal Tube Size 9.5, Cuffed Hi Vol/Low Press X-ray Detectable, Normal"
  },
  {
    "code" : "32503",
    "display" : "Endotracheal Tube, Adult, Introducer, Re-autoclavable"
  },
  {
    "code" : "32505",
    "display" : "Needle, Spinal Disposable 27G x 8cm, Pencil Point with Introducer"
  },
  {
    "code" : "32506",
    "display" : "Sharps Container, 10L, Yellow, Puncture-Resistant"
  },
  {
    "code" : "32507",
    "display" : "Sharps Container, 5L, Yellow, Puncture-Resistant"
  },
  {
    "code" : "32508",
    "display" : "Sharps Container, for Cytotoxic Waste, Purple, 23L, Puncture Resistant"
  },
  {
    "code" : "32509",
    "display" : "Chest Drain Tubes, Size 10"
  },
  {
    "code" : "32510",
    "display" : "Chest Drain Tubes, Size 12"
  },
  {
    "code" : "32511",
    "display" : "Chest Drain Tubes, Size 14"
  },
  {
    "code" : "32512",
    "display" : "Chest Drain Tubes, Size 16"
  },
  {
    "code" : "32513",
    "display" : "Chest Drain Tubes, Size 18"
  },
  {
    "code" : "32514",
    "display" : "Chest Drain Tubes, Size 20"
  },
  {
    "code" : "32515",
    "display" : "Chest Drain Tubes, Size 22"
  },
  {
    "code" : "32516",
    "display" : "Chest Drain Tubes, Size 24"
  },
  {
    "code" : "32517",
    "display" : "Chest Drain Tubes, Size 32"
  },
  {
    "code" : "32518",
    "display" : "Chest Drain Tubes, Paediatric"
  },
  {
    "code" : "32521",
    "display" : "Tracheostomy Tube, Sterile, Size 9.0, Cuffed"
  },
  {
    "code" : "32522",
    "display" : "Tracheostomy Tube, Sterile, Size 8.5, Cuffed"
  },
  {
    "code" : "32524",
    "display" : "Tracheostomy Tube, Sterile, Size 7.5, Cuffed"
  },
  {
    "code" : "32526",
    "display" : "Tracheostomy Tube, Sterile, Size 6.5, Cuffed"
  },
  {
    "code" : "32536",
    "display" : "Tracheostomy Gas Mask"
  },
  {
    "code" : "32537",
    "display" : "Central Venous Catheter Line, Triple Lumen, Gauge 16/18/18, 7F, Sterile"
  },
  {
    "code" : "3254",
    "display" : "Lamp Hitachi Halogen"
  },
  {
    "code" : "32540",
    "display" : "Central Venous Catheter Line, Single Lumen, Gauge 22, Sterile (Paediatric)"
  },
  {
    "code" : "32541",
    "display" : "Underwater Seal Drainage, 3 Chamber System Disposal Full Sets (Adult)"
  },
  {
    "code" : "32542",
    "display" : "Underwater Seal Drainage, Disposal Full Sets (Paediatric)"
  },
  {
    "code" : "32543",
    "display" : "Laryngeal Mask Size 1.5 Individually Wrapped"
  },
  {
    "code" : "32544",
    "display" : "Manometers CVP - Burrette"
  },
  {
    "code" : "32545",
    "display" : "Ventilator Tubing Circuit Kit, Adult - RT206"
  },
  {
    "code" : "32546",
    "display" : "Ventilator Tubing Circuit Kit, Paediatric - RT225 (Fisher & Paykel)"
  },
  {
    "code" : "32549",
    "display" : "Identification Bracelet, Adult, Snap Lock (White)"
  },
  {
    "code" : "32550",
    "display" : "Suture, Polypropylene 0 (3/5) 75cm, Half Circle 26mm RBT"
  },
  {
    "code" : "32551",
    "display" : "Suture, Polypropylene 0 (3/5) 75cm, Half Circle 37mm RBT"
  },
  {
    "code" : "32552",
    "display" : "Suture, Polypropylene 1 (4) 75cm, Half Circle 37mm RBT"
  },
  {
    "code" : "32554",
    "display" : "Suture, Polyglycolate Monofilament 2/0 90cm, Half Circle, 26mm Round Body"
  },
  {
    "code" : "32555",
    "display" : "Suture, Polyamide Monofilament 1 100cm, Inside Cutting 90mm Taper Pt"
  },
  {
    "code" : "32556",
    "display" : "Suture, Polyglycolate Monofilament 3/0 70cm, Half Circle, 22mm Round Body"
  },
  {
    "code" : "32557",
    "display" : "Suture, Polyglycolate Monofilament 4/0 70cm, Half Circle 19mm Round Body"
  },
  {
    "code" : "32558",
    "display" : "Suture, Polyglycolate Monofilament 5/0 70cm, Half Circle 17mm Round Body"
  },
  {
    "code" : "32559",
    "display" : "Suture, Polyglycolic Acid 2/0 140cm, Non-needled"
  },
  {
    "code" : "3256",
    "display" : "Octagon DI Cylinder"
  },
  {
    "code" : "32560",
    "display" : "Suture, Catgut Chromic 2/0 75cm Half Circle 26mm Taper Point"
  },
  {
    "code" : "32561",
    "display" : "Nylon Monofilament Suture 5/0 45cm 3/8 Reverse 13mm Cutting"
  },
  {
    "code" : "32562",
    "display" : "Forcep Cheatle, Lifting 11/12"
  },
  {
    "code" : "32564",
    "display" : "Scissors Mayo Curved 7\" (190mm)"
  },
  {
    "code" : "32565",
    "display" : "Episotomy Scissors, Steel Angled 7"
  },
  {
    "code" : "32566",
    "display" : "Spatula for Counting Tablets"
  },
  {
    "code" : "32567",
    "display" : "Kidney Dish Stainless Steel 7"
  },
  {
    "code" : "32568",
    "display" : "Cannula IV 14G x 50mm, Sterile, Individually Wrapped"
  },
  {
    "code" : "32569",
    "display" : "Syringe -Noristerat (1ml)"
  },
  {
    "code" : "32572",
    "display" : "Cot Mattress with Vinyl Cover"
  },
  {
    "code" : "32573",
    "display" : "Syringe, Autodestruct 0.5mL w Integrated 23G Cannula (for Hep B/ MR/ T/d)"
  },
  {
    "code" : "32574",
    "display" : "Syringe, Autodestruct 0.1mL w Integrated 27G Cannula (for BCG only)"
  },
  {
    "code" : "32576",
    "display" : "Chiba Needle 23G x 20cm"
  },
  {
    "code" : "32581",
    "display" : "CT Syringe 200mL"
  },
  {
    "code" : "32582",
    "display" : "Morphine Sulphate SR Tablets 30mg"
  },
  {
    "code" : "32588",
    "display" : "Bed, Cardiac, 4 Section Manually Operated CCU/ITU Bed with Folding Safety Rails"
  },
  {
    "code" : "32589",
    "display" : "Bed, 2 Section Variable Height Standard Hospital Bed with Folding Safety Rails"
  },
  {
    "code" : "32591",
    "display" : "Flutamide Tablets 250mg"
  },
  {
    "code" : "326",
    "display" : "Verapamil Tablets 40mg"
  },
  {
    "code" : "32602",
    "display" : "Nevirapine Tablets 200mg"
  },
  {
    "code" : "32603",
    "display" : "Stavudine Capsules 30mg"
  },
  {
    "code" : "32609",
    "display" : "Abacavir (ABC) Tablets 300mg"
  },
  {
    "code" : "32610",
    "display" : "Lopinavir/Ritonavir Tablets 200mg/50mg"
  },
  {
    "code" : "32614",
    "display" : "Efavirenz Tablets 600mg"
  },
  {
    "code" : "32614A",
    "display" : "Efavirenz Tablets 200mg"
  },
  {
    "code" : "32615",
    "display" : "Nevirapine Elixir 10mg/mL (60mL)"
  },
  {
    "code" : "32617",
    "display" : "Folinic Acid (Calcium Folinate) Injection 100mg/10mL"
  },
  {
    "code" : "32627",
    "display" : "Pentavalent Vaccine (DTP-Hib-Hep B) (1 Dose)"
  },
  {
    "code" : "32628",
    "display" : "Vitamin A (Retinol) Capsules 100,000 IU"
  },
  {
    "code" : "32629",
    "display" : "Vitamin A (Retinol) Capsules 200,000 IU"
  },
  {
    "code" : "32630",
    "display" : "UNICEF - Safety Box for AD Syringes (Cardboard Box - Yellow)"
  },
  {
    "code" : "32631",
    "display" : "Ferrous Fumarate Elixir 140mg/5mL (250mL)"
  },
  {
    "code" : "32632",
    "display" : "UNICEF - Thermometers - Long/Round"
  },
  {
    "code" : "32633",
    "display" : "UNICEF - Vaccine Carriers 0.85 Litres"
  },
  {
    "code" : "32634",
    "display" : "UNICEF - Vaccine Carriers 1.6 Litres"
  },
  {
    "code" : "32635",
    "display" : "UNICEF - Vaccine Carriers 30 Litres"
  },
  {
    "code" : "32636",
    "display" : "Peppermint Oil 100mL"
  },
  {
    "code" : "32637",
    "display" : "UNICEF - Norm-Jet 5mL with 21G Needle for Mixing of Measles/Rubella Vaccine"
  },
  {
    "code" : "32643",
    "display" : "Mammography Films - KONICA 24 x 30cm"
  },
  {
    "code" : "32644",
    "display" : "Mammography Films - KONICA 24 x 18cm"
  },
  {
    "code" : "32645",
    "display" : "Warfarin Tablets 3mg (MAREVAN BRAND)"
  },
  {
    "code" : "32645A",
    "display" : "Warfarin 3mg (COUMADIN BRAND)"
  },
  {
    "code" : "32649",
    "display" : "Bottle Plastic for Dispensing 100mL"
  },
  {
    "code" : "3265",
    "display" : "05463815001 Resin 150L Single Use per kg"
  },
  {
    "code" : "32660",
    "display" : "Adhesive Felt Size: 22.5cm x 45cm"
  },
  {
    "code" : "32661",
    "display" : "Aquaplast T Perforated (1.6mm) Size: 18 x 24"
  },
  {
    "code" : "32662",
    "display" : "Sponge, Viscose, Size: 65mm Diam x 20mm"
  },
  {
    "code" : "32663",
    "display" : "Mouth Pieces Disposable for PEFR Meters, 30mL"
  },
  {
    "code" : "32666",
    "display" : "Catheter Tip Syringe"
  },
  {
    "code" : "3267",
    "display" : "04487761190 AFP G2 CS Elecsys V2.1"
  },
  {
    "code" : "32670",
    "display" : "Chemosafety Gloves Large"
  },
  {
    "code" : "32672",
    "display" : "Cytotoxic Waste Bag, Hazardous Waste Disposable Bag"
  },
  {
    "code" : "32673",
    "display" : "Apron, Disposable 80 x 125cm - LDPE Disposable Apron"
  },
  {
    "code" : "3268",
    "display" : "04481798190 AFP Elecsys Cobas E 100 V1.1"
  },
  {
    "code" : "32683",
    "display" : "Chiba Needle 22G x 20cm"
  },
  {
    "code" : "32686",
    "display" : "Connector Tubing w Plastic Fittings Braided Polyethylene (SHPCT8.8-100-P-FM-R)"
  },
  {
    "code" : "32687",
    "display" : "Catheter French Multipurpose Drainage Sets UMCL 8.5 D-0.038 L-25mm"
  },
  {
    "code" : "32688",
    "display" : "Catheter French Multipurpose Drainage Sets UMCL 10.2 D-0.038 L-25mm"
  },
  {
    "code" : "32689",
    "display" : "Cook Drainage Pouch MBPS 100 Pouch Capacity - 300cc CT - Single"
  },
  {
    "code" : "32690",
    "display" : "Lubricating Jelly for Ultrasound  (5 Litres)"
  },
  {
    "code" : "32691",
    "display" : "Biliary Drainage Catheter - Cook - CTL BCL 8.5"
  },
  {
    "code" : "32692",
    "display" : "Biliary Drainage Catheter - Cook - CTL BCL 10.2"
  },
  {
    "code" : "32694",
    "display" : "Quick - Core Bone Marrow Biopsy Needle, Adult Set"
  },
  {
    "code" : "32695",
    "display" : "Quick - Core Bone Marrow Biopsy Needle, Paediatric Set"
  },
  {
    "code" : "32696",
    "display" : "Quick - Core Biopsy Set - Coxial 10mm L - QCS 20-15.0-10T"
  },
  {
    "code" : "32697",
    "display" : "Quick - Core Biopsy Set - Coxial 20mm L - QCS 18-9.0-20T"
  },
  {
    "code" : "32698",
    "display" : "Quick - Core Biopsy Set - Coxial 20mm L - QCS 20-9.0-20T"
  },
  {
    "code" : "32699",
    "display" : "Quick - Core Biopsy Set - Coxial 20mm L - QCS 20-15.0-20T"
  },
  {
    "code" : "327",
    "display" : "VinCRIStine Injection 1mg/mL"
  },
  {
    "code" : "3270",
    "display" : "11706802001 Assay Cup Elecsys 2010/Cobas E411"
  },
  {
    "code" : "32700",
    "display" : "Urisure Domes 25mm x 1 (B)"
  },
  {
    "code" : "32701",
    "display" : "Urisure Domes 30mm x 1 (B)"
  },
  {
    "code" : "32702",
    "display" : "Urisure Domes 35mm x 1 (B)"
  },
  {
    "code" : "32703",
    "display" : "Urocare Bag 32oz/1000mL"
  },
  {
    "code" : "32704",
    "display" : "Bottle Connector"
  },
  {
    "code" : "32705",
    "display" : "Click Tap 6005 C"
  },
  {
    "code" : "32707",
    "display" : "Catheter Silastic 16"
  },
  {
    "code" : "32708",
    "display" : "Catheter Silastic 18"
  },
  {
    "code" : "32709",
    "display" : "Nelaton Catheter Male FG 12C"
  },
  {
    "code" : "3271",
    "display" : "11706799001 Assay Tips 2010"
  },
  {
    "code" : "32710",
    "display" : "K Lube Tube"
  },
  {
    "code" : "32711",
    "display" : "Trident 750mL Long Ster"
  },
  {
    "code" : "32712",
    "display" : "Indoplas Pedi Leg Bag"
  },
  {
    "code" : "32713",
    "display" : "Tape, Hypoallergenic Microporous Adhesive Tape -1.25cm x 9m"
  },
  {
    "code" : "32714",
    "display" : "Vitamin A (Retinol) Capsules 50,000 IU"
  },
  {
    "code" : "3272",
    "display" : "03303071190 HCG STAT CS Elecsys V2"
  },
  {
    "code" : "3273",
    "display" : "03300811190 HCG STAT Elecsys Cobas E 100 V2"
  },
  {
    "code" : "3274",
    "display" : "11776223190 CA 125 G2 Elecsys Cobas E100"
  },
  {
    "code" : "3275",
    "display" : "07030207190 CA 125 CS G2 Elecsys"
  },
  {
    "code" : "3276",
    "display" : "11731629322 CEA Elesys Cobas E100"
  },
  {
    "code" : "3277",
    "display" : "11731645322 CEA CS Elecsys V2"
  },
  {
    "code" : "3278",
    "display" : "11662970122 CleanCeill Elecsys, Cobas E"
  },
  {
    "code" : "328",
    "display" : "Vitamin K1 (Phytomenadione) Injection 10mg/1mL"
  },
  {
    "code" : "3280",
    "display" : "11875116122 Cortisol Elecsys Cobas E100"
  },
  {
    "code" : "3281",
    "display" : "11875124122 Cortisol CS Elecsys"
  },
  {
    "code" : "3282",
    "display" : "11820796190 Digoxin Elecsys Cobas E 100 V2"
  },
  {
    "code" : "3283",
    "display" : "11820907322 Digoxin CS Elecsys"
  },
  {
    "code" : "3287",
    "display" : "11776576322 CalSet Vials Elecsys, Cobas E"
  },
  {
    "code" : "3289",
    "display" : "Hematoxylin Powder 25g Bottle"
  },
  {
    "code" : "329",
    "display" : "Vitamin K1 (Phytomenadione) Injection 1mg/1mL"
  },
  {
    "code" : "3290",
    "display" : "Natriumhydrogen Sulfate Monohydrate 500g"
  },
  {
    "code" : "3291",
    "display" : "Aluminium Potassium Sulphate 500g"
  },
  {
    "code" : "3292",
    "display" : "Magnesium Sulphate 500g"
  },
  {
    "code" : "3293",
    "display" : "Eosin Yellowish Water & Alcohol Soluble 25g"
  },
  {
    "code" : "3294",
    "display" : "Sodium Hydroxide Pellets 500g"
  },
  {
    "code" : "3295",
    "display" : "Aluminium Sulphate 500g"
  },
  {
    "code" : "3296",
    "display" : "Sodium Bicarbonate 500g"
  },
  {
    "code" : "3297",
    "display" : "Ammonium Solution 2.5 Litre"
  },
  {
    "code" : "3298",
    "display" : "Sulphanilic Acid 500g"
  },
  {
    "code" : "3299",
    "display" : "Sodium Iodide 100g"
  },
  {
    "code" : "330",
    "display" : "Warfarin Tablets 5mg (MAREVAN BRAND)"
  },
  {
    "code" : "3301",
    "display" : "Potassium Chlorate 500g"
  },
  {
    "code" : "3302",
    "display" : "Chloral Hydrate 500g"
  },
  {
    "code" : "3303",
    "display" : "Formic Acid (90 - 100%) 2.5 Litre"
  },
  {
    "code" : "3304",
    "display" : "Glycerine (Glycerol) 500mL"
  },
  {
    "code" : "3306",
    "display" : "Potassium Ferric Cyanide 500g"
  },
  {
    "code" : "3307",
    "display" : "Fuchsin Basic 100g"
  },
  {
    "code" : "3308",
    "display" : "Acid Fuchsin 25g"
  },
  {
    "code" : "3309",
    "display" : "Bismark Brown 500g"
  },
  {
    "code" : "331",
    "display" : "Warfarin Tablets 1mg (MAREVAN BRAND)"
  },
  {
    "code" : "3310",
    "display" : "Picric Acid 500g"
  },
  {
    "code" : "3311",
    "display" : "Oxalic Acid"
  },
  {
    "code" : "3312",
    "display" : "Sodium Hydroxide Carbonate 500g"
  },
  {
    "code" : "3313",
    "display" : "Phenol 500g"
  },
  {
    "code" : "3314",
    "display" : "Grocotts Staining Kit"
  },
  {
    "code" : "3315",
    "display" : "Potassium Hydroxide 500g"
  },
  {
    "code" : "3316",
    "display" : "Thymol 500g"
  },
  {
    "code" : "3317",
    "display" : "Alcian Blue 8G x 25g"
  },
  {
    "code" : "3319",
    "display" : "Methyl Red Sodium Salt 100g"
  },
  {
    "code" : "332",
    "display" : "Whitfields (Benzoic acid and salicylic acid) Ointment 50g"
  },
  {
    "code" : "3320",
    "display" : "Methylene Blue 100g"
  },
  {
    "code" : "3321",
    "display" : "Congo Red 25g"
  },
  {
    "code" : "3322",
    "display" : "Neutral Red 25g"
  },
  {
    "code" : "3323",
    "display" : "Celestine Blue"
  },
  {
    "code" : "3324",
    "display" : "Nuclear Fast Red 10g"
  },
  {
    "code" : "3325",
    "display" : "Silver Nitrate 100g"
  },
  {
    "code" : "3326",
    "display" : "Methyl Violet 25g"
  },
  {
    "code" : "3327",
    "display" : "Massons Trichome Stain Kit"
  },
  {
    "code" : "3328",
    "display" : "Giemsa Stain 10g"
  },
  {
    "code" : "333",
    "display" : "Whitfields (Benzoic acid and salicylic acid) Lotion Strong 100mL"
  },
  {
    "code" : "3330",
    "display" : "Periodic Acid 100g"
  },
  {
    "code" : "3331",
    "display" : "Ethylene Glycol 500mL"
  },
  {
    "code" : "3332",
    "display" : "Sodium Thiosulphate 2kg"
  },
  {
    "code" : "3333",
    "display" : "Tungstophosphoric Acid Hydrate 500g"
  },
  {
    "code" : "3334",
    "display" : "Oxalic Acid 500g"
  },
  {
    "code" : "3335",
    "display" : "Eosin Yellowish 100g"
  },
  {
    "code" : "3336",
    "display" : "Mercuric Chloride 250g"
  },
  {
    "code" : "3337",
    "display" : "Orcein (Synthetic) 5g"
  },
  {
    "code" : "334",
    "display" : "Water For Injection 5mL Polyvial Bottle"
  },
  {
    "code" : "3341",
    "display" : "Potassium Permanganate"
  },
  {
    "code" : "3342",
    "display" : "Oil Red O"
  },
  {
    "code" : "3343",
    "display" : "Giemsa Stain 100g"
  },
  {
    "code" : "3344",
    "display" : "Haematoxylin 25g"
  },
  {
    "code" : "3345",
    "display" : "Di-ammonium Oxalate Monohydrate 500g"
  },
  {
    "code" : "3346",
    "display" : "Nuclear Fast Red 25g"
  },
  {
    "code" : "3349",
    "display" : "Aminopropyltriethoxysilane 99% 500mL"
  },
  {
    "code" : "335",
    "display" : "Water for Injection 100mL (for NICU ONLY - Incubator Use)"
  },
  {
    "code" : "3350",
    "display" : "1-Naphthol 250g"
  },
  {
    "code" : "3355",
    "display" : "Aluminium Hydroxide 500g"
  },
  {
    "code" : "3356",
    "display" : "Magnesium Citrate 500g"
  },
  {
    "code" : "3357",
    "display" : "Sodium Sulphate 500g"
  },
  {
    "code" : "3358",
    "display" : "Quinol 500g"
  },
  {
    "code" : "3359",
    "display" : "Sodium Chloride 500g"
  },
  {
    "code" : "3360",
    "display" : "Acetic Acid Solution 6% 2.5 Litres"
  },
  {
    "code" : "3361",
    "display" : "Sulphuric Acid 2.5L"
  },
  {
    "code" : "3363",
    "display" : "Azure B 25g"
  },
  {
    "code" : "3364",
    "display" : "Fast Blue BB Base 25g"
  },
  {
    "code" : "3365",
    "display" : "Bismark Brown 25g"
  },
  {
    "code" : "3367",
    "display" : "Aluminium Chloride Anhydrous 1kg"
  },
  {
    "code" : "3368",
    "display" : "Borax 500g"
  },
  {
    "code" : "3369",
    "display" : "Gum Mastic 100g"
  },
  {
    "code" : "337",
    "display" : "Ciprofloxacin Injection 100mg/50mL (2mg/mL)"
  },
  {
    "code" : "3370",
    "display" : "Ammonium Ferrous Sulphate 500g"
  },
  {
    "code" : "3371",
    "display" : "Aluminium Ammonium Sulphate 500g"
  },
  {
    "code" : "3372",
    "display" : "Sodium Chloro Aurate 1g"
  },
  {
    "code" : "3373",
    "display" : "Sodium Fluoride 500g"
  },
  {
    "code" : "3374",
    "display" : "Dodecatungstophosphoric Acid 500g"
  },
  {
    "code" : "3375",
    "display" : "Sodium Nitrate 500g"
  },
  {
    "code" : "3376",
    "display" : "Ammonium Iron (III) Sulphate 12-hydrate 500g"
  },
  {
    "code" : "3377",
    "display" : "Potassium Hexacyanoferrate (II) 3-hydrate 500g"
  },
  {
    "code" : "3378",
    "display" : "Di-ammonium Iron II Sulphate 6-hydrate 500g"
  },
  {
    "code" : "3379",
    "display" : "Iron (II) Chloride Tetrahydrate 500g"
  },
  {
    "code" : "338",
    "display" : "Ciprofloxacin Tablets 500mg"
  },
  {
    "code" : "3380",
    "display" : "Lithium Carbonate 500g"
  },
  {
    "code" : "3381",
    "display" : "1410308348 Buffer Pack"
  },
  {
    "code" : "3383",
    "display" : "2563698 Reference Electrode Fill Solution"
  },
  {
    "code" : "3384",
    "display" : "1150195348 Printer Paper"
  },
  {
    "code" : "3385",
    "display" : "6462640 PO2 Electrode"
  },
  {
    "code" : "3386",
    "display" : "2671199 PCO 2 Electrode"
  },
  {
    "code" : "3387",
    "display" : "7173251 pH Electrode"
  },
  {
    "code" : "3388",
    "display" : "9463893 Sodium Electrode"
  },
  {
    "code" : "3389",
    "display" : "8001888 Potassium Electrode 348"
  },
  {
    "code" : "339",
    "display" : "Tetracosactrin Injection 250mcg/1mL"
  },
  {
    "code" : "3390",
    "display" : "348 Ionised Calcium Clectrode"
  },
  {
    "code" : "3391",
    "display" : "6553743 HCT Electrode"
  },
  {
    "code" : "3392",
    "display" : "4273425 Reference Electrode Cassette"
  },
  {
    "code" : "3393",
    "display" : "9388182 Reference Electrode Inner"
  },
  {
    "code" : "3394",
    "display" : "476273 Reference Sensor (Both)"
  },
  {
    "code" : "3395",
    "display" : "107275348 Probe and Tubing Kit"
  },
  {
    "code" : "3396",
    "display" : "Probe and Housing Kit"
  },
  {
    "code" : "3397",
    "display" : "4673373348 Probe Protectors"
  },
  {
    "code" : "3398",
    "display" : "Bottle Tubing Kit"
  },
  {
    "code" : "3399",
    "display" : "1045671348 Preheater Tube Kit"
  },
  {
    "code" : "340",
    "display" : "Phenylepherine Eye Drops 10%"
  },
  {
    "code" : "3400",
    "display" : "2017464 Rapid QC Complete Level 1"
  },
  {
    "code" : "3401",
    "display" : "719905 Rapid QC Complete Level 2"
  },
  {
    "code" : "3402",
    "display" : "7182730 Rapid QC Complete Level 3"
  },
  {
    "code" : "3403",
    "display" : "348 Sample and Reagent Pump Tubing Kit"
  },
  {
    "code" : "3404",
    "display" : "384192 Gas Cartridge Pack"
  },
  {
    "code" : "3405",
    "display" : "4909133 3mL Arterial Blood Sampler with Heparin Syringe"
  },
  {
    "code" : "3406",
    "display" : "Syringe 1mL Arterial Blood Sampler with Heparin Syringe"
  },
  {
    "code" : "3407",
    "display" : "MB1082A - Microbact Reagent Set D"
  },
  {
    "code" : "3408",
    "display" : "MB02266A - Oxidase Strips"
  },
  {
    "code" : "3409",
    "display" : "Indole - Microbact Reagent (Kovacs) (10mL Vial)"
  },
  {
    "code" : "3410",
    "display" : "API Strept (1 x 25 Test Kit)"
  },
  {
    "code" : "3411",
    "display" : "Microbact 12 A Identification Test"
  },
  {
    "code" : "3412",
    "display" : "Microbact 12 B Identification Test"
  },
  {
    "code" : "3413",
    "display" : "Hydrogen Peroxide Solution 30% (500mL)"
  },
  {
    "code" : "3414",
    "display" : "Aerobic Blood Culture Bottles BacT/Alert - FA (Green Bottle)"
  },
  {
    "code" : "3415",
    "display" : "Anaerobic Blood Culture Bottles BacT/Alert - SN (Orange Bottle)"
  },
  {
    "code" : "3416",
    "display" : "Blood Culture Bottles, Paediatric, BacT/Alert - PF Bottle (Yellow Bottle)"
  },
  {
    "code" : "3417",
    "display" : "Ammonium Oxalate Monohydrate, Crystal 500g"
  },
  {
    "code" : "3418",
    "display" : "Crystal Violet (Gurr Certistain) 100g"
  },
  {
    "code" : "3419",
    "display" : "Fuchsin Basic (Gurr Certistain) 100g"
  },
  {
    "code" : "3420",
    "display" : "Iodine 500g"
  },
  {
    "code" : "3421",
    "display" : "Ampicillin 10ug (10 x 50/pkt)"
  },
  {
    "code" : "3422",
    "display" : "Amikacin 10ug (10 x 50/pkt)"
  },
  {
    "code" : "3423",
    "display" : "Augmentin (Amoxycillin/Clavulanic Acid) 20.10ug (10 x 50/pkt)"
  },
  {
    "code" : "3424",
    "display" : "Bacitracin 0.04IU (10 x 50/pkt)"
  },
  {
    "code" : "3425",
    "display" : "Chloroamphenicol 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3426",
    "display" : "Cefaclor 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3427",
    "display" : "Cephalothin 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3428",
    "display" : "Ciprofloxacin 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3429",
    "display" : "Ceftriaxone 30ug (10 x 50/pkt)"
  },
  {
    "code" : "343",
    "display" : "Quinine Sulphate Tablets 200mg"
  },
  {
    "code" : "3430",
    "display" : "Ceftazidime 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3431",
    "display" : "Ceftazidime/Clavulanic Acid 30/10ug (10 x 50/pkt)"
  },
  {
    "code" : "3432",
    "display" : "Cefotaxime 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3433",
    "display" : "Cefotaxime/Clavulanic Acid 30/10ug (10 x 50/pkt)"
  },
  {
    "code" : "3434",
    "display" : "Cefoxitin 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3436",
    "display" : "Doxycycline 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3437",
    "display" : "Erythromycin 15ug (10 x 50/pkt)"
  },
  {
    "code" : "3438",
    "display" : "Ethyl Hydrocupreine Hydrochloride (Optochin) 5ug (10 x 50/pkt)"
  },
  {
    "code" : "3439",
    "display" : "Fusidic Acid 10ug (10 x 50/pkt)"
  },
  {
    "code" : "344",
    "display" : "Oral Rehydration Salts Sachet (ORS)"
  },
  {
    "code" : "3440",
    "display" : "Gentamicin 10ug (10 x 50/pkt)"
  },
  {
    "code" : "3441",
    "display" : "Nalidixic Acid 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3442",
    "display" : "Nitrofurantoin 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3443",
    "display" : "Oxacillin 1ug (10 x 50/pkt)"
  },
  {
    "code" : "3444",
    "display" : "Penicillin 10IU (10 x 50/pkt)"
  },
  {
    "code" : "3445",
    "display" : "Piperacillin 100ug (10 x 50/pkt)"
  },
  {
    "code" : "3446",
    "display" : "SXT (Sulfamethoxazole with Trimethoprim - 23.75/1.25ug) (10 x 50/pkt)"
  },
  {
    "code" : "3447",
    "display" : "Meropenem 10ug (10 x 50/pkt)"
  },
  {
    "code" : "3448",
    "display" : "Trimethoprim 5ug (10 x 50/pkt)"
  },
  {
    "code" : "3449",
    "display" : "Rifampin 5ug (10 x 50/pkt)"
  },
  {
    "code" : "345",
    "display" : "Chloramphenicol Ear Drops 5%"
  },
  {
    "code" : "3450",
    "display" : "Vancomycin 30ug (10 x 50/pkt)"
  },
  {
    "code" : "3451",
    "display" : "Novobiocin 5ug (10 x 50/pkt)"
  },
  {
    "code" : "3452",
    "display" : "X-Factor (10 x 50/pkt)"
  },
  {
    "code" : "3453",
    "display" : "V-Factor (10 x 50/pkt)"
  },
  {
    "code" : "3454",
    "display" : "VX-Factor (10 x 50/pkt)"
  },
  {
    "code" : "3455",
    "display" : "Dextrose (1 x 30 Disc)"
  },
  {
    "code" : "3456",
    "display" : "Lactose (1 x 30 Vials)"
  },
  {
    "code" : "3457",
    "display" : "Maltose (1 x 30 Disc)"
  },
  {
    "code" : "3458",
    "display" : "Sucrose (1 x 30 Disc)"
  },
  {
    "code" : "3459",
    "display" : "Salmonella O Antisera Poly A-I & Vi (1 x 3mL)"
  },
  {
    "code" : "3460",
    "display" : "Salmonella H Antiserum Poly A-Z (1 x 3mL)"
  },
  {
    "code" : "3461",
    "display" : "Salmonella Vi Antiserum (1 x 3mL)"
  },
  {
    "code" : "3462",
    "display" : "Salmonella O Antiserum Factor 2 (1 x 3mL)"
  },
  {
    "code" : "3463",
    "display" : "Salmonella O Antiserum Factor 4, 5 (1 x 3mL)"
  },
  {
    "code" : "3464",
    "display" : "Salmonella O Antiserum Factor 7 (1 x 3mL)"
  },
  {
    "code" : "3465",
    "display" : "Salmonella O Antiserum Factor 8 (1 x 3mL)"
  },
  {
    "code" : "3466",
    "display" : "Salmonella O Antiserum Factor 9 (1 x 3mL)"
  },
  {
    "code" : "3467",
    "display" : "Salmonella O Antiserum Factor 10 (1 x 3mL)"
  },
  {
    "code" : "3468",
    "display" : "Salmonella O Antiserum Factor 12 (1 x 3mL)"
  },
  {
    "code" : "3469",
    "display" : "Salmonella H Antiserum Poly D (1 x 3mL)"
  },
  {
    "code" : "347",
    "display" : "Cefaclor SR Tablets 375mg"
  },
  {
    "code" : "3470",
    "display" : "Shigella Antiserum Poly Group A (1 x 3mL)"
  },
  {
    "code" : "3471",
    "display" : "Shigella Antiserum Poly Group B (1 x 3mL)"
  },
  {
    "code" : "3472",
    "display" : "Shigella Antiserum Poly Group C (1 x 3mL)"
  },
  {
    "code" : "3473",
    "display" : "Shigella Antiserum Poly Group D (1 x 3mL)"
  },
  {
    "code" : "3474",
    "display" : "Shigella Flexneri Mono Type I (1 x 2mL)"
  },
  {
    "code" : "3475",
    "display" : "Shigella Flexneri Mono Type II (1 x 2mL)"
  },
  {
    "code" : "3476",
    "display" : "Shigella Flexneri Mono Type III (1 x 2mL)"
  },
  {
    "code" : "3477",
    "display" : "Shigella Flexneri Mono Type IV (1 x 2mL)"
  },
  {
    "code" : "3478",
    "display" : "Shigella Flexneri Mono Type V (1 x 2mL)"
  },
  {
    "code" : "3479",
    "display" : "Shigella Flexneri Mono Type VI (1 x 2mL)"
  },
  {
    "code" : "348",
    "display" : "Griseofulvin Tablets 125mg"
  },
  {
    "code" : "3481",
    "display" : "Staphyloslide Latex Test"
  },
  {
    "code" : "3482",
    "display" : "Mast Occutest Reagent Test"
  },
  {
    "code" : "3483",
    "display" : "Coagulase Plasma, Rabbit with EDTA 3mL"
  },
  {
    "code" : "3484",
    "display" : "Isovitalex Enrichment 10mL"
  },
  {
    "code" : "3485",
    "display" : "VCNT Inhibitor 10mL"
  },
  {
    "code" : "3486",
    "display" : "Prolex Latex Agglutination System (BHS Typing Kit) Test"
  },
  {
    "code" : "3487",
    "display" : "Wellcogen Bacterial Antigen Kit Test"
  },
  {
    "code" : "3488",
    "display" : "Dermatophyte Test Medium Bottle"
  },
  {
    "code" : "3489",
    "display" : "Anaerobic Indicator Strips, Dry"
  },
  {
    "code" : "349",
    "display" : "Actinomycin D (Dactinomycin) Injection 500mcg"
  },
  {
    "code" : "3490",
    "display" : "Anaerobic Catalyst (1 x 5/pkt)"
  },
  {
    "code" : "3491",
    "display" : "Lactophenol Cotton Blue Ampoules"
  },
  {
    "code" : "3492",
    "display" : "Campy Container System Gas Pak E2 (1 x 20/pkt)"
  },
  {
    "code" : "3493",
    "display" : "Anaerobic Container System Gas Pak E2 500mL"
  },
  {
    "code" : "3494",
    "display" : "Brain Heart Infusion Broth 500g"
  },
  {
    "code" : "3496",
    "display" : "Bismuth Sulfite Agar 500g"
  },
  {
    "code" : "3497",
    "display" : "CLED Agar (Cystine-Lactose Electrolyte Deficient Agar) 500g"
  },
  {
    "code" : "3498",
    "display" : "Chromagar Candida 500g"
  },
  {
    "code" : "3499",
    "display" : "Cooked Meat Medium 500g"
  },
  {
    "code" : "35",
    "display" : "Bisacodyl Suppository 10mg"
  },
  {
    "code" : "350",
    "display" : "Doxorubicin (Adriamycin) Injection 50mg/25mL"
  },
  {
    "code" : "3500",
    "display" : "Chloramphenicol Powder 500g"
  },
  {
    "code" : "3501",
    "display" : "Campylobacter Agar Base 500g"
  },
  {
    "code" : "3502",
    "display" : "Columbia Agar Base 500g"
  },
  {
    "code" : "3503",
    "display" : "DNase Test Agar 500g"
  },
  {
    "code" : "3504",
    "display" : "Haemoglobin Powder 500g"
  },
  {
    "code" : "3505",
    "display" : "GC Medium Base 500g"
  },
  {
    "code" : "3506",
    "display" : "MacConkey Agar 500g"
  },
  {
    "code" : "3509",
    "display" : "Muller Hinton Agar"
  },
  {
    "code" : "351",
    "display" : "Colaspase (L-Asparaginase) Injection 10,000 IU"
  },
  {
    "code" : "3510",
    "display" : "MIL Medium 500g"
  },
  {
    "code" : "3511",
    "display" : "Mannitol Salt Agar 500g"
  },
  {
    "code" : "3512",
    "display" : "Nutrient Agar 500g"
  },
  {
    "code" : "3513",
    "display" : "Nutrient Broth 500g"
  },
  {
    "code" : "3514",
    "display" : "Phenylethyl Alcohol Agar 500g"
  },
  {
    "code" : "3515",
    "display" : "Buffered Peptone Water 500g"
  },
  {
    "code" : "3516",
    "display" : "Sabouraud Dextrose Agar 500g"
  },
  {
    "code" : "3517",
    "display" : "Selenite Cystine Broth 500g"
  },
  {
    "code" : "3518",
    "display" : "TCBS Agar 500g"
  },
  {
    "code" : "3519",
    "display" : "Triple Sugar Iron Agar 500g"
  },
  {
    "code" : "352",
    "display" : "Cytarabine (Arabinocide-C) Injection 100mg"
  },
  {
    "code" : "3520",
    "display" : "XLD Agar 500g"
  },
  {
    "code" : "3521",
    "display" : "Potassium Iodide Granular (J.T. Baker) 500g"
  },
  {
    "code" : "3522",
    "display" : "Potassium Iodide Granular (Univar) 500g"
  },
  {
    "code" : "3523",
    "display" : "Safranin O (Lab Chem) 25g"
  },
  {
    "code" : "3524",
    "display" : "Safranin O (Sigma) 100g"
  },
  {
    "code" : "3525",
    "display" : "Malachite Green Oxalate www Prolab 100g"
  },
  {
    "code" : "3526",
    "display" : "Methylene Blue (Gurr Certistain) 100g"
  },
  {
    "code" : "3527",
    "display" : "Potassium Oxalate (AnalaR) 500g"
  },
  {
    "code" : "3529",
    "display" : "BD Vacuette Z Serum Clot Activator 9mL Sterile Tubes 16 x 100mm (Red Tube)"
  },
  {
    "code" : "353",
    "display" : "Daunorubicin Injection 20mg/10mL"
  },
  {
    "code" : "3530",
    "display" : "Greiner Vacuette K2E EDTA K2 Anticoagulant Tubes 13 x 75mm(Purple top)"
  },
  {
    "code" : "3531",
    "display" : "LBS60001 - Dish Petri 90 x 15mm PS Manual Vented"
  },
  {
    "code" : "3532",
    "display" : "LBS6003 - Dish Petri 90 x 15mm PS Manual Half Plate Vented"
  },
  {
    "code" : "3533",
    "display" : "Transfer Swabs Amies w/o Charcoal"
  },
  {
    "code" : "3535",
    "display" : "Transfer Swabs Amies with Charcoal"
  },
  {
    "code" : "3537",
    "display" : "Plain Swab Sterile Plastic Applicator Rayon Tipped, Sensitivity Testing"
  },
  {
    "code" : "3538",
    "display" : "Labsystems Lab Tip Yellow"
  },
  {
    "code" : "3539",
    "display" : "Labsystems Lab Tip Blue"
  },
  {
    "code" : "354",
    "display" : "Fluorouracil Injection 500mg/10mL"
  },
  {
    "code" : "3540",
    "display" : "Greiner Vacuette Fluoride Oxalate/k3 EDTA Tubes (Grey Top)"
  },
  {
    "code" : "3542",
    "display" : "Printing Paper for Ultrasound Machine (Sony) 110mm x 18mm UPP110HG"
  },
  {
    "code" : "3543",
    "display" : "Bag Autoclave Biohazard Yellow, Large"
  },
  {
    "code" : "3544",
    "display" : "Forgaty 2F 60cm"
  },
  {
    "code" : "3545",
    "display" : "Forgaty 3F 60cm - Ebolectomy Catheters"
  },
  {
    "code" : "3546",
    "display" : "Forgaty 4F 60cm"
  },
  {
    "code" : "3547",
    "display" : "Forgaty 5F 60cm"
  },
  {
    "code" : "3548",
    "display" : "Forgaty 6F 60cm"
  },
  {
    "code" : "3549",
    "display" : "Forgaty 7F 60cm"
  },
  {
    "code" : "355",
    "display" : "Zinc Oxide Ointment"
  },
  {
    "code" : "3554",
    "display" : "Sharps Container, 5Qrts (0.87L)"
  },
  {
    "code" : "3555",
    "display" : "Sharps Container, 8Qrts (7.6L)"
  },
  {
    "code" : "3556",
    "display" : "Bag Autoclave Biohazard White, Small"
  },
  {
    "code" : "3557",
    "display" : "Bag Autoclave Biohazard White, Medium"
  },
  {
    "code" : "3558",
    "display" : "Bag Autoclave Biohazard White, Large"
  },
  {
    "code" : "3559",
    "display" : "Syringe Terumo with 21G Needle"
  },
  {
    "code" : "3560",
    "display" : "Alcohol Wipes/Swabs"
  },
  {
    "code" : "3562",
    "display" : "Disposable Glass Tubes 10 x 75mm"
  },
  {
    "code" : "3563",
    "display" : "Safety Spray Fixative for Pap Smears"
  },
  {
    "code" : "3564",
    "display" : "Acetone Pronalys AR 20 Litre Drum"
  },
  {
    "code" : "3565",
    "display" : "Formaldehyde 40% Solution 20L"
  },
  {
    "code" : "3567",
    "display" : "Xylene 10L Drum"
  },
  {
    "code" : "3568",
    "display" : "Ethanol Absolute R Grade 96% Plastic Container 20 Litres"
  },
  {
    "code" : "3569",
    "display" : "Transfer Pipette, Sterile, Individually Wrapped"
  },
  {
    "code" : "357",
    "display" : "Primaquine Tablets 7.5mg"
  },
  {
    "code" : "3570",
    "display" : "Lens Tissue for Cleaning Microscopes"
  },
  {
    "code" : "3573",
    "display" : "Immersion Oil 500mL Bottle"
  },
  {
    "code" : "3574",
    "display" : "Tube 10mL CSF Label 1 2 Box/200 Sachet of Gamma 2 Sterile (3x500 Plastic Tubes)"
  },
  {
    "code" : "3575",
    "display" : "Innoculation Loop Disposable 1ul (20 x 25 Loops/pkt)"
  },
  {
    "code" : "3576",
    "display" : "Innoculation Loop Disposable 10ul"
  },
  {
    "code" : "3577",
    "display" : "Hydrochloric Acid (HCl) 2.5 Litre Bottles"
  },
  {
    "code" : "3578",
    "display" : "Micro Hematocrit Capillary Tubes"
  },
  {
    "code" : "3579",
    "display" : "Container Sterile Urine 70mL Screw to pp Labelled Yellow Cap"
  },
  {
    "code" : "358",
    "display" : "Label, Drug (Shake the Bottle)"
  },
  {
    "code" : "3580",
    "display" : "Haemocue Hb Cuvettes"
  },
  {
    "code" : "3582",
    "display" : "Apron, Disposable White (800mm x 1320mm)"
  },
  {
    "code" : "3583",
    "display" : "Apron, Disposable White (800mm x 1600mm)"
  },
  {
    "code" : "3584",
    "display" : "Apron, Disposable White (800mm x 1450mm)"
  },
  {
    "code" : "3585",
    "display" : "Alcohol Based Hand Gel 1L Bottle"
  },
  {
    "code" : "3586",
    "display" : "Amalgam Capsules 1 Spill Dispersalloy"
  },
  {
    "code" : "3587",
    "display" : "Amalgam Capsules 2 Spill Dispersalloy"
  },
  {
    "code" : "359",
    "display" : "Label, Drug, Discard Contents After"
  },
  {
    "code" : "3591",
    "display" : "Calcium Hydroxide paste (regular)"
  },
  {
    "code" : "3599",
    "display" : "Composite Shade B2"
  },
  {
    "code" : "36",
    "display" : "Bisacodyl Tablets 5mg"
  },
  {
    "code" : "360",
    "display" : "Label, Drug, Take immediately after food"
  },
  {
    "code" : "3603",
    "display" : "Alganol Liquid 30mL"
  },
  {
    "code" : "3604",
    "display" : "Alganol Powder 90g"
  },
  {
    "code" : "3606",
    "display" : "GIC Light Cure Shade A2 Capsules"
  },
  {
    "code" : "3607",
    "display" : "GIC Light Cure A3 Capsules"
  },
  {
    "code" : "361",
    "display" : "Label, Drug, Typewriter Plain (Ministry of Health)"
  },
  {
    "code" : "3613",
    "display" : "Fuji Glass Ionomer Restorative Powder Shade A3 15g"
  },
  {
    "code" : "362",
    "display" : "Label, Drug, To be taken until all finished"
  },
  {
    "code" : "363",
    "display" : "Label, Drug, To be taken on an empty stomach)"
  },
  {
    "code" : "3631",
    "display" : "GIC Self Cure - Powder / Liquid Shade A3"
  },
  {
    "code" : "3632",
    "display" : "GIC Self Cure - Powder / Liquid Shade A2"
  },
  {
    "code" : "364",
    "display" : "Label, Drug, Refrigerate do not freeze"
  },
  {
    "code" : "3645",
    "display" : "Varnish GIC Fuji 10.4mL Bottle"
  },
  {
    "code" : "365",
    "display" : "Label, Drug, This preparation is an antibiotic"
  },
  {
    "code" : "3650",
    "display" : "Zinc Oxide Eugenol Lining Material P/60g Bottle"
  },
  {
    "code" : "3651",
    "display" : "Zinc Oxide Eugenol Lining Material L (30mL Bottle)"
  },
  {
    "code" : "3655",
    "display" : "Applicator Micro Disposable"
  },
  {
    "code" : "3656",
    "display" : "Articulating Paper Straight"
  },
  {
    "code" : "3657",
    "display" : "Articulating Paper Horse Shoe"
  },
  {
    "code" : "3658",
    "display" : "Cellulose Strips 10cm x 1cm"
  },
  {
    "code" : "3659",
    "display" : "Arch Bars - Adult S/Steel"
  },
  {
    "code" : "366",
    "display" : "Label, Drug, Do not take milk, antacids, iron of calcium supplements"
  },
  {
    "code" : "3661",
    "display" : "Cotton Rolls"
  },
  {
    "code" : "3663",
    "display" : "Crown Forms, Adult"
  },
  {
    "code" : "3664",
    "display" : "Crown Forms, Paediatric"
  },
  {
    "code" : "3667",
    "display" : "Dentine Conditioner 5mLs"
  },
  {
    "code" : "367",
    "display" : "Label, Drug, This medicine may cause drowsiness"
  },
  {
    "code" : "3670",
    "display" : "Finishing & Polishing Disc, Medium"
  },
  {
    "code" : "3671",
    "display" : "Finishing & Polishing Disc, Coarse"
  },
  {
    "code" : "3672",
    "display" : "Duraphat Paste Duraflor Tube"
  },
  {
    "code" : "3673",
    "display" : "Etching (Acid Etch) Gel 5mL Bottle"
  },
  {
    "code" : "3674",
    "display" : "Finishing Strips Medium, Coarse"
  },
  {
    "code" : "3676",
    "display" : "Finishing Strips Half Length Fine Superfine"
  },
  {
    "code" : "3677",
    "display" : "Finishing Strips Full Length Fine Superfine"
  },
  {
    "code" : "3678",
    "display" : "Finishing Strips Full Length Fine"
  },
  {
    "code" : "3679",
    "display" : "Finishing Strips Full Length Medium"
  },
  {
    "code" : "368",
    "display" : "Gentamicin Eye/Ear Drops 0.3%"
  },
  {
    "code" : "3684",
    "display" : "Matrix Band Strips, Wide"
  },
  {
    "code" : "3685",
    "display" : "Matrix Band Strips, Narrow"
  },
  {
    "code" : "3687",
    "display" : "Anti-Inflammatory Cortisone Derivative (Ledermix Paste) 5g Tube"
  },
  {
    "code" : "3688",
    "display" : "Pin Stabilock Small Set (Dentine Pins)"
  },
  {
    "code" : "3689",
    "display" : "Pin Stabilock Small Pack Medium (Dentine Pins)"
  },
  {
    "code" : "3690",
    "display" : "Pin Stabilock Jumbo Pack Medium (Dentine Pins)"
  },
  {
    "code" : "3691",
    "display" : "Pin Stabilock Jumbo Pack (Dentine Pins)"
  },
  {
    "code" : "3694",
    "display" : "Wedge Plastic 10s"
  },
  {
    "code" : "3697",
    "display" : "Gutta Percha Point No.10"
  },
  {
    "code" : "3698",
    "display" : "Gutta Percha Point No.15"
  },
  {
    "code" : "3699",
    "display" : "Gutta Percha Point No.20"
  },
  {
    "code" : "37",
    "display" : "Bone Wax Ointment 2.5g"
  },
  {
    "code" : "370",
    "display" : "Streptokinase Injection 1.5 million units"
  },
  {
    "code" : "3700",
    "display" : "Gutta Percha Point No.25"
  },
  {
    "code" : "3701",
    "display" : "Gutta Percha Point No.30"
  },
  {
    "code" : "3702",
    "display" : "Gutta Percha Point No.35"
  },
  {
    "code" : "3703",
    "display" : "Gutta Percha Point No.40"
  },
  {
    "code" : "3704",
    "display" : "Gutta Percha Point No.45"
  },
  {
    "code" : "3705",
    "display" : "Gutta Percha Point No.50"
  },
  {
    "code" : "3706",
    "display" : "Gutta Percha Point No.55"
  },
  {
    "code" : "371",
    "display" : "Methylthioninium chloride (Methylene Blue) Injection 50mg/5mL (1%)"
  },
  {
    "code" : "3712",
    "display" : "Gutta Percha Point No.110"
  },
  {
    "code" : "3713",
    "display" : "Gutta Percha Point No.120"
  },
  {
    "code" : "3715",
    "display" : "Lentulo Spiral Filler Anteriors"
  },
  {
    "code" : "372",
    "display" : "Labetalol Injection 100mg/20mL"
  },
  {
    "code" : "3721",
    "display" : "Paper Points Size 50"
  },
  {
    "code" : "3723",
    "display" : "Canal Medicament Paste"
  },
  {
    "code" : "3724",
    "display" : "Reamers Endo 25mm No.10"
  },
  {
    "code" : "3725",
    "display" : "Reamers Endo 25mm No.15"
  },
  {
    "code" : "3726",
    "display" : "Reamers Endo 25mm No.20"
  },
  {
    "code" : "3727",
    "display" : "Reamers Endo 25mm No.25"
  },
  {
    "code" : "3728",
    "display" : "Reamers Endo 25mm No.30"
  },
  {
    "code" : "3729",
    "display" : "Reamers Endo 25mm No.35"
  },
  {
    "code" : "373",
    "display" : "Hydroxypropylmethylcellulose (Ocucoat) Injection 20mg/mL"
  },
  {
    "code" : "3730",
    "display" : "Reamers Endo 25mm No.40"
  },
  {
    "code" : "3731",
    "display" : "Reamers Endo 25mm No.45"
  },
  {
    "code" : "3732",
    "display" : "Reamers Endo 25mm No.50"
  },
  {
    "code" : "3733",
    "display" : "Reamers Endo 25mm No.55"
  },
  {
    "code" : "374",
    "display" : "Blood Glucose Monitoring Strips"
  },
  {
    "code" : "3741",
    "display" : "Reamers Endo 28mm No.40"
  },
  {
    "code" : "3746",
    "display" : "Root Canal Sealant (Procosol or Equivalent)"
  },
  {
    "code" : "3747",
    "display" : "Endo Files size 10 Length 25mm"
  },
  {
    "code" : "3748",
    "display" : "Endo Files size 15 Length 25mm"
  },
  {
    "code" : "3749",
    "display" : "Endo File size 20 Length 25mm"
  },
  {
    "code" : "3750",
    "display" : "Endo File size 25 Length 25mm"
  },
  {
    "code" : "3751",
    "display" : "Endo Files size 30 Length 25mm"
  },
  {
    "code" : "3752",
    "display" : "Endo Files  size 35 Length 25mm"
  },
  {
    "code" : "3753",
    "display" : "Endodontic Files 40, Length 25mm"
  },
  {
    "code" : "3754",
    "display" : "Endodontic Files size 45, Length 25mm"
  },
  {
    "code" : "3755",
    "display" : "Endodontic Files sizes 50, Length 25mm"
  },
  {
    "code" : "3756",
    "display" : "Endodontic Files size 55, Length 25mm"
  },
  {
    "code" : "3764",
    "display" : "Rubber Dam Clamp, Anteriors"
  },
  {
    "code" : "3765",
    "display" : "Rubber Dam Clamp, Molars"
  },
  {
    "code" : "3767",
    "display" : "Dry Socket Paste (Alvogyl)"
  },
  {
    "code" : "3768",
    "display" : "Haemostatic Sponge - Gelatamp Bottle"
  },
  {
    "code" : "377",
    "display" : "Clove Oil 50mL"
  },
  {
    "code" : "3774",
    "display" : "Retraction Cord Fine No.1 (Absorbent)"
  },
  {
    "code" : "3775",
    "display" : "Wire, Hard 0.4mm 60m, Coil"
  },
  {
    "code" : "3778",
    "display" : "Gates Drill Size 3"
  },
  {
    "code" : "3779",
    "display" : "Gates Drill Size 4"
  },
  {
    "code" : "378",
    "display" : "Hydrogen Peroxide Solution 6% (500mL)"
  },
  {
    "code" : "3780",
    "display" : "Gates Drill Size 5"
  },
  {
    "code" : "3781",
    "display" : "Wire, Hard 0.5mm 1oz"
  },
  {
    "code" : "3783",
    "display" : "Wire, Hard 0.6mm 1oz"
  },
  {
    "code" : "3787",
    "display" : "Wire, Hard 0.7mm 30m, Coil 0.28 inch"
  },
  {
    "code" : "3788",
    "display" : "Wire, Soft 0.4mm 8oz"
  },
  {
    "code" : "3789",
    "display" : "Wire, Soft 0.5mm 8oz"
  },
  {
    "code" : "379",
    "display" : "Calcium Carbonate Tablets 500mg"
  },
  {
    "code" : "3792",
    "display" : "Wire, Soft 0.6mm 40m"
  },
  {
    "code" : "3798",
    "display" : "Fissure Sealant (GIC Base) Light Cure Kit (3x1g syringe & etchant) Opaque"
  },
  {
    "code" : "3799",
    "display" : "Fissure Sealant (GIC Base) Light Cure"
  },
  {
    "code" : "38",
    "display" : "Bromocriptine Tablets 2.5mg"
  },
  {
    "code" : "380",
    "display" : "Haloperidol Decanoate Injection 50mg/mL"
  },
  {
    "code" : "3803",
    "display" : "Prophylaxis Paste"
  },
  {
    "code" : "3804",
    "display" : "Rubber Cups Latch Type"
  },
  {
    "code" : "3805",
    "display" : "Rubber Cups Screw On"
  },
  {
    "code" : "3809",
    "display" : "Hand Piece Spray 500mL"
  },
  {
    "code" : "381",
    "display" : "Fluphenazine Tablets 5mg"
  },
  {
    "code" : "3810",
    "display" : "Hand Piece Airmotor Cleaner & Lubricant"
  },
  {
    "code" : "3812",
    "display" : "Needle, Short"
  },
  {
    "code" : "3813",
    "display" : "Needle, Long"
  },
  {
    "code" : "3816",
    "display" : "Spirit Lamps"
  },
  {
    "code" : "3819",
    "display" : "X-ray Film Occusal"
  },
  {
    "code" : "382",
    "display" : "Morphine Sulphate SR Tablets 10mg"
  },
  {
    "code" : "3820",
    "display" : "Apical X-ray Films PA - Adult"
  },
  {
    "code" : "3821",
    "display" : "Arkansas Stone"
  },
  {
    "code" : "3822",
    "display" : "Articulator Denture Model"
  },
  {
    "code" : "3827",
    "display" : "Base Plate Lower"
  },
  {
    "code" : "3828",
    "display" : "Base Plate Upper"
  },
  {
    "code" : "3830",
    "display" : "Bowl, Silicone Resin Mix 15cm"
  },
  {
    "code" : "3833",
    "display" : "Bowl, Plaster Rubber Black 13cm"
  },
  {
    "code" : "3834",
    "display" : "Bowl, Plaster Rubber Green 13cm"
  },
  {
    "code" : "3835",
    "display" : "Bowl, Plaster Rubber Green 8.5cm"
  },
  {
    "code" : "3836",
    "display" : "Bowl, Plaster Rubber Green 15cm"
  },
  {
    "code" : "3837",
    "display" : "Brush Camel Hair No.1"
  },
  {
    "code" : "384",
    "display" : "Ibuprofen Tablets 400mg"
  },
  {
    "code" : "3841",
    "display" : "Carver Lecron"
  },
  {
    "code" : "3844",
    "display" : "Clasp Wire Hard S/Steel 0.8mm"
  },
  {
    "code" : "3845",
    "display" : "Compound Greenstick"
  },
  {
    "code" : "3848",
    "display" : "Denture Flask 102mm x 89 x 59"
  },
  {
    "code" : "3849",
    "display" : "Denture Flask  44g Atlas Giant"
  },
  {
    "code" : "385",
    "display" : "Medium Chain Triglyceride (MCT) Oil 500mL"
  },
  {
    "code" : "386",
    "display" : "Rifampicin/Isoniazid Tablets 150mg/100mg"
  },
  {
    "code" : "3861",
    "display" : "Flask Clamp No.1"
  },
  {
    "code" : "3862",
    "display" : "Flask Clamp No.2"
  },
  {
    "code" : "387",
    "display" : "Misoprostol Tablets 200mcg"
  },
  {
    "code" : "38764008",
    "display" : "Paracetamal 100mg"
  },
  {
    "code" : "38764009",
    "display" : "Paracetamal 100mg"
  },
  {
    "code" : "38764010",
    "display" : "Paracetamal 100mg"
  },
  {
    "code" : "38764Test",
    "display" : "Paracetamal 100mg"
  },
  {
    "code" : "388",
    "display" : "Theophylline Slow Release Tablets 300mg"
  },
  {
    "code" : "389",
    "display" : "Bag Plastic for Dispensing 90 x 150mm"
  },
  {
    "code" : "39",
    "display" : "Busulfan Tablets 2mg"
  },
  {
    "code" : "390",
    "display" : "Lamivudine Tablets 150mg"
  },
  {
    "code" : "392",
    "display" : "Zidovudine Tablets 300mg"
  },
  {
    "code" : "3930",
    "display" : "Lather Cotton Mop, Hard"
  },
  {
    "code" : "3931",
    "display" : "Lather Cotton Mop, Soft"
  },
  {
    "code" : "3932",
    "display" : "Lingual Bar 6cm"
  },
  {
    "code" : "3933",
    "display" : "Lingual Bar 7cm"
  },
  {
    "code" : "3934",
    "display" : "Lingual Bar 8cm"
  },
  {
    "code" : "3937",
    "display" : "Metal Strip Soft GSM7/1"
  },
  {
    "code" : "394",
    "display" : "Baclofen Tablets 10mg"
  },
  {
    "code" : "3941",
    "display" : "Plaster Knife"
  },
  {
    "code" : "3942",
    "display" : "Plaster Knippers"
  },
  {
    "code" : "3947",
    "display" : "Scrapper Kingsley"
  },
  {
    "code" : "395",
    "display" : "Oxybutynin Hydrochloride Tablets 5mg"
  },
  {
    "code" : "3951",
    "display" : "Spatula Stainless Steel Alginate"
  },
  {
    "code" : "3958",
    "display" : "Wax Carver"
  },
  {
    "code" : "3959",
    "display" : "Wax Carver Roach"
  },
  {
    "code" : "396",
    "display" : "Bismuth in Iodoform Paste (BIPP) Ointment 30g"
  },
  {
    "code" : "3960",
    "display" : "Wax Knife No.2, 17cm (Large)"
  },
  {
    "code" : "3962",
    "display" : "Wheel Lathe 63mm"
  },
  {
    "code" : "3965",
    "display" : "Dental Alginate, Colour Change Powder (~450g Bag)"
  },
  {
    "code" : "397",
    "display" : "Trimethoprim Tablets 300mg"
  },
  {
    "code" : "3970",
    "display" : "Cold Cure Liquid (Self Cure) Methymethacrylate Vertex"
  },
  {
    "code" : "398",
    "display" : "Chlorhexidine/Cetrimide Aqueous Cream 50g"
  },
  {
    "code" : "3986",
    "display" : "Dental Pumice Powder 25kg"
  },
  {
    "code" : "3987",
    "display" : "Dentishine"
  },
  {
    "code" : "3988",
    "display" : "Formatray Liquid / Tray Plast - Light Cure"
  },
  {
    "code" : "3989",
    "display" : "Formatray Powder / Tray Plast - Cold Curing Acrylic Resin"
  },
  {
    "code" : "399",
    "display" : "Trimethoprim Suspension 50mg/5mL"
  },
  {
    "code" : "3990",
    "display" : "Heatcure Liquid 500mL"
  },
  {
    "code" : "3992",
    "display" : "Impression Compound"
  },
  {
    "code" : "3996",
    "display" : "Periphery Wax (Utility Wax)"
  },
  {
    "code" : "4",
    "display" : "Acetylcholine Chloride Injection 20mg"
  },
  {
    "code" : "40",
    "display" : "Bupivacaine Injection 0.5% (5mg/mL) (Plain)"
  },
  {
    "code" : "400",
    "display" : "Bottle Plastic for Dispensing 60mL"
  },
  {
    "code" : "40001",
    "display" : "Condom Dispenser"
  },
  {
    "code" : "40002",
    "display" : "Consumable Kit for Contraceptive Implants Insertion/Removal"
  },
  {
    "code" : "40003",
    "display" : "Dignity Kit, Standard"
  },
  {
    "code" : "40004",
    "display" : "Dignity Kit, Women with Disability (WWD)"
  },
  {
    "code" : "40005",
    "display" : "Levonorgestrel Tablet 1.5mg"
  },
  {
    "code" : "40006",
    "display" : "Lubricant Water-Based"
  },
  {
    "code" : "40008",
    "display" : "Medroxyprogesterone Acetate Injection 104mg/0.65mL (SAYANA PRESS)"
  },
  {
    "code" : "40009",
    "display" : "Pregnancy Test Strip"
  },
  {
    "code" : "4001",
    "display" : "Sticky Wax"
  },
  {
    "code" : "40010",
    "display" : "Ethinyloestradiol Tablets 50mcg"
  },
  {
    "code" : "40011",
    "display" : "Etonorgestrel Implant 68mg (IMPLANON)"
  },
  {
    "code" : "40012",
    "display" : "Dosimeter, Personnel Monitoring Badge"
  },
  {
    "code" : "40015",
    "display" : "Syringe, luer slip - 20 mL"
  },
  {
    "code" : "40016",
    "display" : "Syringe, luer slip - 50 mL"
  },
  {
    "code" : "40017",
    "display" : "Catheter, urinary, Foley - Peadiatric"
  },
  {
    "code" : "40018",
    "display" : "Disinfectant solution, non-alcoholic for ultrasound probe"
  },
  {
    "code" : "40019",
    "display" : "Syringe, with nozzle - 50mL"
  },
  {
    "code" : "40020",
    "display" : "Positioning aid, paediatric immobilization sponge"
  },
  {
    "code" : "40021",
    "display" : "Barium Enema Tips, Infant"
  },
  {
    "code" : "40022",
    "display" : "Syringe, catheter tip -60 mL"
  },
  {
    "code" : "40023",
    "display" : "Contrast medium (iodinated), injectable - Iohexol inj 64.7g/mL"
  },
  {
    "code" : "40024",
    "display" : "Medical imaging label, adhesive, CT - Orange 33cm x 5cm"
  },
  {
    "code" : "40025",
    "display" : "Omanipaque 20ml"
  },
  {
    "code" : "40026",
    "display" : "Hyperdemic Syringes 50CC"
  },
  {
    "code" : "40027",
    "display" : "Hyperdemic Syringes 20CC"
  },
  {
    "code" : "40028",
    "display" : "Hyperdemic Syringes 10CC"
  },
  {
    "code" : "40029",
    "display" : "Catheter Tip Syringe 60ml"
  },
  {
    "code" : "40030",
    "display" : "Paediatric Immobilisation Sponges"
  },
  {
    "code" : "40031",
    "display" : "Catheter Silastic Paediatric size"
  },
  {
    "code" : "40032",
    "display" : "Film Developer/Replenisher"
  },
  {
    "code" : "40033",
    "display" : "Blue X-Ray Film 18 x 24cm"
  },
  {
    "code" : "40034",
    "display" : "Blue X-Ray Film 24 x 30cm"
  },
  {
    "code" : "40035",
    "display" : "Omnipaque (Non-ionic Monomer) 300mg/mL 100mL"
  },
  {
    "code" : "40036",
    "display" : "Chiba Needle 18G x 20cm"
  },
  {
    "code" : "40037",
    "display" : "X-ray Needle (Chiba Needle, Percutaneous Transhepatic Cholangiogram) 21G x 20cm"
  },
  {
    "code" : "40038",
    "display" : "X-ray Needle, Tru-Cut Biopsy 14G x 15cm"
  },
  {
    "code" : "40039",
    "display" : "X-ray Needle, Biopsy 18G x 11cm"
  },
  {
    "code" : "40040",
    "display" : "X-ray Needle, Biopsy 18G x 15cm"
  },
  {
    "code" : "40041",
    "display" : "X-ray Needle, Biopsy 20G x 15cm"
  },
  {
    "code" : "40042",
    "display" : "Dilator 7 x 20cm"
  },
  {
    "code" : "40043",
    "display" : "Urethral Dilator 14 x 37cm"
  },
  {
    "code" : "40044",
    "display" : "Arterial Venous Fistula Set 16G x 25mm"
  },
  {
    "code" : "40045",
    "display" : "Wire Guide TSCF 35 (with Amplatz Heparin Coating) 145cm"
  },
  {
    "code" : "40046",
    "display" : "Soft High Pressure Connecting Tube 100cm"
  },
  {
    "code" : "40047",
    "display" : "Rabinov Sialography Set 22 x 24G"
  },
  {
    "code" : "40048",
    "display" : "Tubing Adaptor, Plastic Multipurpose"
  },
  {
    "code" : "40049",
    "display" : "Feeding Tube, Adult (Dark Green) CH/FR 6"
  },
  {
    "code" : "4005",
    "display" : "Modelling Wax Sheets"
  },
  {
    "code" : "40050",
    "display" : "Feeding Tube, Adult (Light Blue) CH/FR 8"
  },
  {
    "code" : "40051",
    "display" : "Blue Air Bulb Insufflator"
  },
  {
    "code" : "40052",
    "display" : "Enema Tip (with retention cuff)"
  },
  {
    "code" : "4006",
    "display" : "Zinc Oxide Impression Paste"
  },
  {
    "code" : "401",
    "display" : "Bottle Plastic for Dispensing 180mL"
  },
  {
    "code" : "402",
    "display" : "Bottle Plastic for Dispensing 250mL"
  },
  {
    "code" : "4020",
    "display" : "Finishing Disc Diamond No. 87"
  },
  {
    "code" : "4029",
    "display" : "Diamond Burs Cone 807/016"
  },
  {
    "code" : "403",
    "display" : "Adenosine Injection 6mg/2mL"
  },
  {
    "code" : "4032",
    "display" : "Diamond Burs Fissure 831/016"
  },
  {
    "code" : "4033",
    "display" : "Diamond Burs Cone Cylindrical 858/014"
  },
  {
    "code" : "4034",
    "display" : "Diamond Burs Round 801/014"
  },
  {
    "code" : "4036",
    "display" : "Diamond Burs Round 802/014"
  },
  {
    "code" : "4038",
    "display" : "Diamond Burs Round 801/018"
  },
  {
    "code" : "4039",
    "display" : "Diamond Burs Round 802/018"
  },
  {
    "code" : "405",
    "display" : "Amiodarone Injection 150mg/3mL"
  },
  {
    "code" : "406",
    "display" : "Prednisolone Tablets 20mg"
  },
  {
    "code" : "4083",
    "display" : "Straight Handpiece Surgery Burs Inverted Cone 21/009"
  },
  {
    "code" : "4085",
    "display" : "Burs Surgery Straight H/P 2/016"
  },
  {
    "code" : "409",
    "display" : "Nifedipine Tablets MR 20mg"
  },
  {
    "code" : "4096",
    "display" : "Straight Handpiece Surgery Burs Inverted Cone 21/016"
  },
  {
    "code" : "4097",
    "display" : "Straight Handpiece Surgery Burs 31/018 Fissure"
  },
  {
    "code" : "41",
    "display" : "Bupivacaine Injection 0.5% (5mg/mL) with Dextrose 8% (80mg/mL) (Heavy)"
  },
  {
    "code" : "410",
    "display" : "Olanzapine Tablets 10mg"
  },
  {
    "code" : "4103",
    "display" : "Straight Handpiece Surgery Burs Round 104/014"
  },
  {
    "code" : "4104",
    "display" : "Straight Handpiece Surgery Burs Round 1/016"
  },
  {
    "code" : "4106",
    "display" : "Straight Handpiece Surgery Burs Round 1/021"
  },
  {
    "code" : "4108",
    "display" : "Straight Handpiece Surgery Burs Round 1/014"
  },
  {
    "code" : "411",
    "display" : "Betamethasone Scalp Lotion 0.1%"
  },
  {
    "code" : "4112",
    "display" : "Finishing Airotor Burs Round 4"
  },
  {
    "code" : "4113",
    "display" : "Finishing Airotor Burs Round 6"
  },
  {
    "code" : "4114",
    "display" : "Finishing Airotor Burs BC 3"
  },
  {
    "code" : "4115",
    "display" : "Finishing Airotor Burs Needle 2"
  },
  {
    "code" : "4117",
    "display" : "Finishing Airotor Burs Fissure 4"
  },
  {
    "code" : "412",
    "display" : "Paracetamol Suppository 125mg"
  },
  {
    "code" : "4124",
    "display" : "Round Slow Speed Burs H1/008"
  },
  {
    "code" : "4127",
    "display" : "Fissure Slow Speed Burs - H23/009"
  },
  {
    "code" : "413",
    "display" : "Paracetamol Suppository 500mg"
  },
  {
    "code" : "4133",
    "display" : "Round Slow Speed Burs H21/016"
  },
  {
    "code" : "4134",
    "display" : "Round Slow Speed Burs HP 1/012"
  },
  {
    "code" : "4137",
    "display" : "Slow Speed Flame H246/010"
  },
  {
    "code" : "4138",
    "display" : "Slow Speed Flame H246/012"
  },
  {
    "code" : "414",
    "display" : "Ketoconazole Tablets 200mg"
  },
  {
    "code" : "4145",
    "display" : "TC Round 1"
  },
  {
    "code" : "415",
    "display" : "Medroxyprogesterone Tablets 10mg"
  },
  {
    "code" : "4162",
    "display" : "Flat Fissure Plain Cut FG 256"
  },
  {
    "code" : "4165",
    "display" : "Straight Fissure Slow Speed No. 012"
  },
  {
    "code" : "4166",
    "display" : "Flat Fissure Slow Speed H21/009"
  },
  {
    "code" : "4167",
    "display" : "Flat Fissure Slow Speed H21/010"
  },
  {
    "code" : "417",
    "display" : "Ipratropium Bromide Nebulizing Solution 0.025% (1mL)"
  },
  {
    "code" : "4171",
    "display" : "Flat Fissure Slow Speed 21/014"
  },
  {
    "code" : "4172",
    "display" : "Flat Fissure Slow Speed 36/010"
  },
  {
    "code" : "4175",
    "display" : "Slow Speed Burs Round H1/012"
  },
  {
    "code" : "4176",
    "display" : "Slow Speed Burs Round H1/014"
  },
  {
    "code" : "4177",
    "display" : "Slow Speed Burs Round H1/016"
  },
  {
    "code" : "4183",
    "display" : "Inverted Cone Slow Speed Burs 2/014"
  },
  {
    "code" : "419",
    "display" : "Sodium Chloride 20% Injection 10mL Ampoule"
  },
  {
    "code" : "4194",
    "display" : "Burs Surgery Round H141/027"
  },
  {
    "code" : "4195",
    "display" : "Flat Fissure Surgery Burs 016"
  },
  {
    "code" : "4196",
    "display" : "Amalgam Carriers 62001 Straight (Plastic)"
  },
  {
    "code" : "4197",
    "display" : "Amalgam Carriers 62006 R/A (Plastic)"
  },
  {
    "code" : "420",
    "display" : "Lidocaine (Lignocaine)/Prilocaine Patch 2.5%+2.5%"
  },
  {
    "code" : "4201",
    "display" : "GIC Capsule Applicator S/Steel"
  },
  {
    "code" : "4207",
    "display" : "Carver Ward 1"
  },
  {
    "code" : "4208",
    "display" : "Carver Cloid Discoid 608/1"
  },
  {
    "code" : "4209",
    "display" : "Carver Cloid Discoid 89/92"
  },
  {
    "code" : "421",
    "display" : "Hydroxychloroquine Tablets 200mg"
  },
  {
    "code" : "4210",
    "display" : "Carver Cleoid Discoid No.2"
  },
  {
    "code" : "4211",
    "display" : "Carver Cleoid Discoid No.3"
  },
  {
    "code" : "4213",
    "display" : "Carver Hollenback No.3 18cm"
  },
  {
    "code" : "4215",
    "display" : "Carver No.3"
  },
  {
    "code" : "422",
    "display" : "Carbamide Peroxide Ear Drops 6.5%"
  },
  {
    "code" : "423",
    "display" : "Hydrocortisone Tablets 20mg"
  },
  {
    "code" : "4234",
    "display" : "Crown Remover"
  },
  {
    "code" : "4238",
    "display" : "Currette Bone"
  },
  {
    "code" : "425",
    "display" : "Glipizide Tablets 5mg"
  },
  {
    "code" : "4257",
    "display" : "Mandrel Squarehead Contrangle"
  },
  {
    "code" : "4266",
    "display" : "Mandrel 327"
  },
  {
    "code" : "4267",
    "display" : "Packer Plastic No.2"
  },
  {
    "code" : "427",
    "display" : "Methylphenidate Tablets 10mg"
  },
  {
    "code" : "4274",
    "display" : "Packer No.63"
  },
  {
    "code" : "4277",
    "display" : "Plastic No.183"
  },
  {
    "code" : "4278",
    "display" : "Plastic No.6"
  },
  {
    "code" : "4279",
    "display" : "Plastic No.11"
  },
  {
    "code" : "428",
    "display" : "Casting, Slings, Triangular Calico BP (Peads) - 90cm x 50cm x 48cm"
  },
  {
    "code" : "4281",
    "display" : "Plastic No.178"
  },
  {
    "code" : "4282",
    "display" : "Plastic No.179"
  },
  {
    "code" : "4283",
    "display" : "Plastic No.1"
  },
  {
    "code" : "4284",
    "display" : "Plastic Double Ended No.6"
  },
  {
    "code" : "4285",
    "display" : "Plastic Double Ended No.18"
  },
  {
    "code" : "4286",
    "display" : "Broach Holder"
  },
  {
    "code" : "4288",
    "display" : "Rubber Dam Clamp, No.27N"
  },
  {
    "code" : "429",
    "display" : "Bandage, Elastic Cotton Crepe BPC 5cm x 5m"
  },
  {
    "code" : "4298",
    "display" : "Rubber Dam Clamp, Premolars"
  },
  {
    "code" : "430",
    "display" : "Bandage, Elastic Cotton Crepe BPC 7.5cm x 5m"
  },
  {
    "code" : "431",
    "display" : "Bandage, Elastic Adhesive BP 5cm x 5m (Stretched)"
  },
  {
    "code" : "4313",
    "display" : "Endo Gauge GC Wheel"
  },
  {
    "code" : "4314",
    "display" : "Packer Endodontic No.1"
  },
  {
    "code" : "4315",
    "display" : "Packer Endodontic No:2"
  },
  {
    "code" : "4316",
    "display" : "Packer Endodontic No.3"
  },
  {
    "code" : "4317",
    "display" : "Packer Endodontic No.151"
  },
  {
    "code" : "4318",
    "display" : "Packer Endodontic No.154"
  },
  {
    "code" : "432",
    "display" : "Bandage, Elastic Adhesive BP 7.5cm x 5m (Stretched)"
  },
  {
    "code" : "4323",
    "display" : "Root Canal Plugger No.30"
  },
  {
    "code" : "4324",
    "display" : "Root Canal Plugger No.40 Long Angle"
  },
  {
    "code" : "4325",
    "display" : "Root Canal Plugger No.50"
  },
  {
    "code" : "433",
    "display" : "Bandage, Elastic Conforming Gauze - 2.5cm x 2m"
  },
  {
    "code" : "4338",
    "display" : "Rubber Dam Medium"
  },
  {
    "code" : "4339",
    "display" : "Rubber Dam Heavy"
  },
  {
    "code" : "434",
    "display" : "Bandage, Elastic Conforming Gauze - 5cm x 2m"
  },
  {
    "code" : "4340",
    "display" : "Rubber Dam Clamp Forcep"
  },
  {
    "code" : "4341",
    "display" : "Rubber Dam Frame Plastic O Shape"
  },
  {
    "code" : "4342",
    "display" : "Rubber Dam Punch"
  },
  {
    "code" : "4343",
    "display" : "Bone File"
  },
  {
    "code" : "4344",
    "display" : "Currette Bone No.66/87"
  },
  {
    "code" : "4345",
    "display" : "Currette Bone No.660/1"
  },
  {
    "code" : "4348",
    "display" : "Excavator No. 125/126"
  },
  {
    "code" : "4349",
    "display" : "Excavator No. 127/128"
  },
  {
    "code" : "435",
    "display" : "Bandage, Elastic Conforming Gauze - 7.5cm x 2m"
  },
  {
    "code" : "4352",
    "display" : "Excavator No. 1"
  },
  {
    "code" : "4357",
    "display" : "Excavator No. 135/136"
  },
  {
    "code" : "4358",
    "display" : "Excavator No. 145/146"
  },
  {
    "code" : "4359",
    "display" : "Envision Flex High PH (AS) Kit"
  },
  {
    "code" : "436",
    "display" : "Casting Bandage, Plaster of Paris - Roll 5cm x 2.7m"
  },
  {
    "code" : "4360",
    "display" : "Flex Mo x Hu CD45, 2B11-PD"
  },
  {
    "code" : "4361",
    "display" : "Flex Mo x Hu Melan A, A103 (6mL)"
  },
  {
    "code" : "4362",
    "display" : "Flex Mo x Hu PR Clone PGR636 (6mL)"
  },
  {
    "code" : "4363",
    "display" : "Flex Mono RB x Hu ER Clone SP1 (6mL)"
  },
  {
    "code" : "4364",
    "display" : "Flex Mo x Hu SMA Clone 124 (6mL)"
  },
  {
    "code" : "4365",
    "display" : "Flex RB x S100 (6mL)"
  },
  {
    "code" : "4366",
    "display" : "Flex Mo x Hu EMA Clone E29 (6mL)"
  },
  {
    "code" : "4367",
    "display" : "Flex Mo x Hu NSE,BBS/NC/NI-H14 (6mL)"
  },
  {
    "code" : "4368",
    "display" : "Flex Mo x Hu CD20CY Clone L26 (6mL)"
  },
  {
    "code" : "4369",
    "display" : "Flex Mo x Hu CK Clone AE1/3 (6mL)"
  },
  {
    "code" : "437",
    "display" : "Casting Bandage, Plaster of Paris - Roll 7.5cm x 2.75m"
  },
  {
    "code" : "4370",
    "display" : "Flex Mo x Hu Desmin Clone D22 (6mL)"
  },
  {
    "code" : "4371",
    "display" : "Flex RB x Hu CD3 (6mL)"
  },
  {
    "code" : "4372",
    "display" : "Flex Mo x Hu Vimentin, Clone V9 (6mL)"
  },
  {
    "code" : "4373",
    "display" : "Antibody Diluent 125mL"
  },
  {
    "code" : "4375",
    "display" : "Elevator 720-28"
  },
  {
    "code" : "4378",
    "display" : "Elevator 1Rt"
  },
  {
    "code" : "4379",
    "display" : "Elevator 1Lt"
  },
  {
    "code" : "438",
    "display" : "Casting Bandage, Plaster of Paris - Roll 10cm x 2.75m"
  },
  {
    "code" : "439",
    "display" : "Casting Bandage, Plaster of Paris - Roll 15cm x 2.75m"
  },
  {
    "code" : "4395",
    "display" : "Elevator Rt-10 Medesy 700"
  },
  {
    "code" : "4397",
    "display" : "Elevator Rt-9 Medesy 700"
  },
  {
    "code" : "44",
    "display" : "Calcium Chloride Injection 10% (10mL)"
  },
  {
    "code" : "440",
    "display" : "Casting, Slings, Triangular Calico BP (Adult) - 110cm x 100cm x 110cm"
  },
  {
    "code" : "4401",
    "display" : "Elevator 720-27 Cryer"
  },
  {
    "code" : "4402",
    "display" : "Elevator 720-11"
  },
  {
    "code" : "4404",
    "display" : "Elevator 11 R (T)"
  },
  {
    "code" : "4406",
    "display" : "Elevator 12 L (T)"
  },
  {
    "code" : "441",
    "display" : "Stockinette, BP - 5cm x 20m"
  },
  {
    "code" : "4411",
    "display" : "Elevator No. 27 L"
  },
  {
    "code" : "4414",
    "display" : "Elevator No. 28 R"
  },
  {
    "code" : "4419",
    "display" : "Elevator No. 46 CD"
  },
  {
    "code" : "442",
    "display" : "Stockinette, BP - 7.5cm x 20m"
  },
  {
    "code" : "4424",
    "display" : "Elevator 720-29 Medesy"
  },
  {
    "code" : "4425",
    "display" : "Elevator 720-30 Medesy"
  },
  {
    "code" : "4426",
    "display" : "Elevator No. 30L"
  },
  {
    "code" : "4428",
    "display" : "Elevator No. 31R Cryer"
  },
  {
    "code" : "4429",
    "display" : "Forcep Articulating"
  },
  {
    "code" : "443",
    "display" : "Stockinette, BP - 10cm x 20m"
  },
  {
    "code" : "4432",
    "display" : "Elevator A79 Hufriedy"
  },
  {
    "code" : "4438",
    "display" : "Elevator Rt Teaser Right"
  },
  {
    "code" : "444",
    "display" : "Stockinette, BP - 15cm x 20m"
  },
  {
    "code" : "4440",
    "display" : "Elevator Exolever Left 79"
  },
  {
    "code" : "4441",
    "display" : "Elevator No. 81 R"
  },
  {
    "code" : "4445",
    "display" : "Elevator 81L"
  },
  {
    "code" : "4446",
    "display" : "Elevator Warwick James Left 796/3"
  },
  {
    "code" : "4447",
    "display" : "Elevator Warwick James Right 796/2"
  },
  {
    "code" : "4448",
    "display" : "Elevator Warwick James Straight 796/1"
  },
  {
    "code" : "4449",
    "display" : "Elevator Periosteal No. 9"
  },
  {
    "code" : "445",
    "display" : "Stockinette, Elasticated Surgical Tubular BP - 6.25cm x 10m"
  },
  {
    "code" : "4453",
    "display" : "Elevator 78R"
  },
  {
    "code" : "4457",
    "display" : "Forcep Artery Mosquito 3.5\" Curved"
  },
  {
    "code" : "4458",
    "display" : "Forcep Artery Halstead Hemostatic 18cm Straight"
  },
  {
    "code" : "4459",
    "display" : "Forcep Artery Halstead Hemostatic Curved"
  },
  {
    "code" : "446",
    "display" : "Stockinette Elasticated Surgical Tubular BP 10cm x 10m"
  },
  {
    "code" : "4465",
    "display" : "Forcep T/E No.138"
  },
  {
    "code" : "4466",
    "display" : "Forcep No.76"
  },
  {
    "code" : "4469",
    "display" : "Forcep Articulating Paper"
  },
  {
    "code" : "447",
    "display" : "Dressing, Cellulose Wadding BP - 500g"
  },
  {
    "code" : "4470",
    "display" : "Forcep T/E No.13"
  },
  {
    "code" : "4473",
    "display" : "Forcep Bone Rongeur No.1"
  },
  {
    "code" : "4474",
    "display" : "Forcep No.76N"
  },
  {
    "code" : "4476",
    "display" : "Forcep Rongeur 15cm Cleveland"
  },
  {
    "code" : "4477",
    "display" : "Forcep Ronguer No.3"
  },
  {
    "code" : "4478",
    "display" : "Forecep Ronguer No. 4"
  },
  {
    "code" : "4479",
    "display" : "Forcep No.107"
  },
  {
    "code" : "448",
    "display" : "Dressing, Absorbent Cotton BP - 500g"
  },
  {
    "code" : "4480",
    "display" : "Forcep No.150"
  },
  {
    "code" : "4481",
    "display" : "Forcep No.151"
  },
  {
    "code" : "4485",
    "display" : "Forcep No.157 (Upper Deciduos Molar)"
  },
  {
    "code" : "4486",
    "display" : "Forcep No.158 (Upper Deciduos Molar)"
  },
  {
    "code" : "4487",
    "display" : "Forcep No.73K (Lower Deciduos Molar)"
  },
  {
    "code" : "4488",
    "display" : "Forcep No.73"
  },
  {
    "code" : "4489",
    "display" : "Forcep No.210 (Upper)"
  },
  {
    "code" : "449",
    "display" : "Dressing, Absorbent Lint Material (Sterile) - 500g"
  },
  {
    "code" : "4490",
    "display" : "Forcep No.73L"
  },
  {
    "code" : "4491",
    "display" : "Forcep No.73S"
  },
  {
    "code" : "4492",
    "display" : "Forcep No.160"
  },
  {
    "code" : "4493",
    "display" : "Forcep No.13S"
  },
  {
    "code" : "4494",
    "display" : "Forcep No.17"
  },
  {
    "code" : "4496",
    "display" : "Forcep No.18"
  },
  {
    "code" : "4497",
    "display" : "Forcep No.19"
  },
  {
    "code" : "4498",
    "display" : "Forcep No.74"
  },
  {
    "code" : "4499",
    "display" : "Forcep No.74D"
  },
  {
    "code" : "450",
    "display" : "Eye Pads, Sterile, Individually Wrapped - 8cm x 6cm"
  },
  {
    "code" : "4500",
    "display" : "Forcep No.162"
  },
  {
    "code" : "4501",
    "display" : "Forcep No.113"
  },
  {
    "code" : "4502",
    "display" : "Forcep No.74N"
  },
  {
    "code" : "4503",
    "display" : "Forcep Extraction Routurier No.228R"
  },
  {
    "code" : "4504",
    "display" : "Forcep No.150 (Lower)"
  },
  {
    "code" : "4506",
    "display" : "Forcep No.136"
  },
  {
    "code" : "4507",
    "display" : "Forcep No.2"
  },
  {
    "code" : "4508",
    "display" : "Forcep No.33"
  },
  {
    "code" : "451",
    "display" : "Gauze Roll, Absorbent Cotton BP - 9cm x 5m (4 ply)"
  },
  {
    "code" : "452",
    "display" : "Gauze Roll, Absorbent Cotton BP - 90cm x 20m (4ply)"
  },
  {
    "code" : "4522",
    "display" : "Forcep No.2500-23 (Left)"
  },
  {
    "code" : "4523",
    "display" : "Forcep No.2500-24 (Right)"
  },
  {
    "code" : "4524",
    "display" : "Forcep No.51"
  },
  {
    "code" : "4525",
    "display" : "Forcep No.52"
  },
  {
    "code" : "4526",
    "display" : "Forcep No.2500/87"
  },
  {
    "code" : "4527",
    "display" : "Forcep No.86 Lower"
  },
  {
    "code" : "453",
    "display" : "Gauze Roll, Absorbent Cotton BP - 90cm x 100m (4ply)"
  },
  {
    "code" : "4530",
    "display" : "Forcep Dissecting 16cm Fine"
  },
  {
    "code" : "4533",
    "display" : "Forcep Dissecting Mcindoe 12cm Fine"
  },
  {
    "code" : "4537",
    "display" : "Mallet Surgical"
  },
  {
    "code" : "4538",
    "display" : "Needle Holder 12cm"
  },
  {
    "code" : "454",
    "display" : "Gauze Roll, Absorbent Cotton BP - X-ray Detectable 100cm x 90m"
  },
  {
    "code" : "4541",
    "display" : "Needle Holder 1743"
  },
  {
    "code" : "4543",
    "display" : "Needle Holder/Wire Holder Mayo Heger 18cm"
  },
  {
    "code" : "4544",
    "display" : "Needle Holder Mayo Hager 15cm"
  },
  {
    "code" : "455",
    "display" : "Gauze Ribbon, Absorbent Ribbon - 1.5cm x 5m"
  },
  {
    "code" : "4551",
    "display" : "Scalpel Handle No.3"
  },
  {
    "code" : "4555",
    "display" : "Syringe Cartridge 2.2mL S/Steel"
  },
  {
    "code" : "4558",
    "display" : "Periodontal Probe with Marker"
  },
  {
    "code" : "456",
    "display" : "Gauze Ribbon, Absorbent Ribbon - 2.5cm x 5m"
  },
  {
    "code" : "457",
    "display" : "Gauze Ribbon, Absorbent Ribbon - 5cm x 5m"
  },
  {
    "code" : "4571",
    "display" : "Scaler Morse Tips No. 0"
  },
  {
    "code" : "4576",
    "display" : "Scaler Curett No.14"
  },
  {
    "code" : "458",
    "display" : "Gauze Ribbon, Absorbent Ribbon - 7.5cm x 5m"
  },
  {
    "code" : "459",
    "display" : "Dental Gauze Pack 7.5cm x 7.5cm (Dental Use Only)"
  },
  {
    "code" : "4590",
    "display" : "Pliers Adam, Large"
  },
  {
    "code" : "4592",
    "display" : "Pliers Round Nose Wire Bender"
  },
  {
    "code" : "4593",
    "display" : "Pliers Light Wire Long Nose Round Flat 14cm"
  },
  {
    "code" : "4594",
    "display" : "Pliers Flat Nose Nance Serrated"
  },
  {
    "code" : "4596",
    "display" : "Pliers Flat Nose Round 13cm"
  },
  {
    "code" : "4597",
    "display" : "Pliers JABARAK"
  },
  {
    "code" : "4599",
    "display" : "Pliers Flat Nose Smooth 13.5cm"
  },
  {
    "code" : "46",
    "display" : "Cholecalciferol (Vitamin D) Tablets 50,000 units (1.25mg)"
  },
  {
    "code" : "460",
    "display" : "Sponge, Gelatine, Absorbable - 10mm x 50mm x 70mm"
  },
  {
    "code" : "4601",
    "display" : "Pliers Arch Forming Wire Bender"
  },
  {
    "code" : "4602",
    "display" : "Pliers Contouring and Band Removing"
  },
  {
    "code" : "4603",
    "display" : "Pliers Double Round Wire Bender"
  },
  {
    "code" : "4604",
    "display" : "Pliers Wire Bending 5131 Weldsache 12cm - 15cm"
  },
  {
    "code" : "4605",
    "display" : "Pliers Arrow Clasps Former"
  },
  {
    "code" : "4607",
    "display" : "Pliers Flat Nose 15 x 0.5cm"
  },
  {
    "code" : "4608",
    "display" : "Pliers Bird Beak 115"
  },
  {
    "code" : "4609",
    "display" : "Pliers Bird Beak for Heavier Wire Bending 13.05cm"
  },
  {
    "code" : "4610",
    "display" : "Pliers Bird Beak Heavy Tip 14cm"
  },
  {
    "code" : "4614",
    "display" : "Pliers Ortho 504 13cm"
  },
  {
    "code" : "463",
    "display" : "Tape, Hypoallergenic Microporous Adhesive Tape - 5cm x 9m"
  },
  {
    "code" : "4631",
    "display" : "Cotton Wool Dispenser Double"
  },
  {
    "code" : "4632",
    "display" : "Tray with Lid 10 x 8 x 4"
  },
  {
    "code" : "4633",
    "display" : "Dappen Dish"
  },
  {
    "code" : "4634",
    "display" : "Dish Kidney 210 x 90mm"
  },
  {
    "code" : "4635",
    "display" : "Gag Mouth, Large"
  },
  {
    "code" : "4636",
    "display" : "Gag Mouth, Small"
  },
  {
    "code" : "4639",
    "display" : "Mirror Heads"
  },
  {
    "code" : "464",
    "display" : "Tape, Hypoallergenic Microporous Adhesive Tape - 7.5cm x 9m"
  },
  {
    "code" : "4641",
    "display" : "Mirror Handle Serrated"
  },
  {
    "code" : "4642",
    "display" : "Pestle Glass"
  },
  {
    "code" : "4647",
    "display" : "Probe Double Ended No. 5"
  },
  {
    "code" : "465",
    "display" : "Casting, Orthopaedic Padding, Felt, Adhesive Back - approx 92cm x 46cm x 0.8cm"
  },
  {
    "code" : "4653",
    "display" : "Probe 5/6"
  },
  {
    "code" : "4654",
    "display" : "Probe Root Canal Explorer"
  },
  {
    "code" : "4656",
    "display" : "Probe No.555-23 Explorer Single Ended"
  },
  {
    "code" : "4659",
    "display" : "Probe Endodontic  No.16 Double Ended"
  },
  {
    "code" : "466",
    "display" : "Casting, Orthopaedic Padding, Felt, Plain Back - approx 92cm x 46cm x 0.8cm"
  },
  {
    "code" : "4661",
    "display" : "Probe No.5 126-206-5 Double Ended"
  },
  {
    "code" : "4665",
    "display" : "Prop Mouth Small"
  },
  {
    "code" : "4669",
    "display" : "Scissors Right Angle 12cm"
  },
  {
    "code" : "467",
    "display" : "Plaster Extension BPC 7.5cm"
  },
  {
    "code" : "4674",
    "display" : "Spatula Plaster S/S Single Ended 17cm"
  },
  {
    "code" : "468",
    "display" : "Plaster Zinc Oxide Elastic Self-adhesive 5cm x 5m"
  },
  {
    "code" : "469",
    "display" : "Plaster Zinc Oxide Elastic Self-adhesive 7.5cm x 5m"
  },
  {
    "code" : "4690",
    "display" : "Thymozin Instrument CaOH Applicator"
  },
  {
    "code" : "4691",
    "display" : "Toothbrushing Model"
  },
  {
    "code" : "4692",
    "display" : "Toothbrushing Model Brush"
  },
  {
    "code" : "4693",
    "display" : "Towel Clips"
  },
  {
    "code" : "4695",
    "display" : "Tray with Lid S/S 360 x 300 x 40mm"
  },
  {
    "code" : "4696",
    "display" : "Tray with Lid S/S 270 x 210 x 40mm"
  },
  {
    "code" : "4697",
    "display" : "Tumblers S/S"
  },
  {
    "code" : "47",
    "display" : "Enalapril Tablets 5mg"
  },
  {
    "code" : "470",
    "display" : "Casting, Orthopaedic Padding, Synthetic - 5cm x 2.7m"
  },
  {
    "code" : "4700",
    "display" : "Tweezer College Serrated 15cm"
  },
  {
    "code" : "4702",
    "display" : "Tweezer Endodontic"
  },
  {
    "code" : "4706",
    "display" : "Tweezer Tissue"
  },
  {
    "code" : "4708",
    "display" : "Waste Receiver"
  },
  {
    "code" : "4709",
    "display" : "Wire Cutter, Smooth, S/S"
  },
  {
    "code" : "471",
    "display" : "Casting, Orthopaedic Padding, Synthetic - 10cm x 2.7m"
  },
  {
    "code" : "4713",
    "display" : "Chromic Acid 5% 100mL"
  },
  {
    "code" : "4714",
    "display" : "Eosin Y Saturated Solution 5% 500mL"
  },
  {
    "code" : "4716",
    "display" : "Gram Colour Staining Kit 500mL"
  },
  {
    "code" : "4717",
    "display" : "Haemalum (Mayers) Gurr 500mL"
  },
  {
    "code" : "4718",
    "display" : "Iodine AR 500g"
  },
  {
    "code" : "4719",
    "display" : "Malachite Green Oxalate 100g"
  },
  {
    "code" : "472",
    "display" : "Casting, Orthopaedic Padding, Synthetic - 15cm x 2.7m"
  },
  {
    "code" : "4720",
    "display" : "Trichloroacetic Acid 250g"
  },
  {
    "code" : "4721",
    "display" : "Safranin O (C.I. 50240) 25g"
  },
  {
    "code" : "4722",
    "display" : "Schiffs Reagent 500mL"
  },
  {
    "code" : "4723",
    "display" : "Sodium Acetate 250g"
  },
  {
    "code" : "4724",
    "display" : "Trichloroacetic Acid 25g"
  },
  {
    "code" : "4725",
    "display" : "Bijou Bottles 7mL (288pcs)"
  },
  {
    "code" : "4726",
    "display" : "Shipper Complete - Infectious Carrier"
  },
  {
    "code" : "4727",
    "display" : "Gill III Haematoxylin Solution 4g/L"
  },
  {
    "code" : "4728",
    "display" : "Microscope Slide GE Single Frost 76 x 26, 1.0-1.2 with Interleave"
  },
  {
    "code" : "4729",
    "display" : "Needle, Multisample 21G x 1 1/2"
  },
  {
    "code" : "473",
    "display" : "Dressing, Paraffin Gauze BP (Sterile) - 10cm x 10cm"
  },
  {
    "code" : "4730",
    "display" : "Tube Holder for Multisample Needle (Venipucture)"
  },
  {
    "code" : "4731",
    "display" : "Biohazard Bag W/Pocket"
  },
  {
    "code" : "4732",
    "display" : "Tube Culture 12 x 75mm Rimless"
  },
  {
    "code" : "4733",
    "display" : "Coverslip No. 1 22 x 40mm"
  },
  {
    "code" : "4734",
    "display" : "Coverslip No. 1 22 x 50mm 1oz"
  },
  {
    "code" : "4735",
    "display" : "Filter, Paper Qualitative 110mm"
  },
  {
    "code" : "4736",
    "display" : "Filter, Paper Qualitative 270mm"
  },
  {
    "code" : "4737",
    "display" : "Tube Culture 13 x 100mm Rimless"
  },
  {
    "code" : "4738",
    "display" : "Stool Container 70mL"
  },
  {
    "code" : "4739",
    "display" : "Finnpipette Digital 10 (100uL)"
  },
  {
    "code" : "474",
    "display" : "Dressing, Paraffin Gauze BP (Sterile) - 10cm x 40cm"
  },
  {
    "code" : "4740",
    "display" : "Finnpipette Digital 20 (200uL)"
  },
  {
    "code" : "4741",
    "display" : "Finnpipette Digital 5 (50uL)"
  },
  {
    "code" : "4742",
    "display" : "Finnpipette Digital 40 (200uL)"
  },
  {
    "code" : "4743",
    "display" : "Finnpipette Digital MCP 50 (300uL) Ch. 8"
  },
  {
    "code" : "4744",
    "display" : "Finnpipette Digital MCP 5 (50uL) Ch. 8"
  },
  {
    "code" : "4745",
    "display" : "Finnpipette Stand Grey"
  },
  {
    "code" : "4746",
    "display" : "Differential Blood Cell Counter (8 Keys)"
  },
  {
    "code" : "4747",
    "display" : "Hand Tally Counter"
  },
  {
    "code" : "4748",
    "display" : "Microscope Objective x 10"
  },
  {
    "code" : "4749",
    "display" : "Microscope Objective x 40"
  },
  {
    "code" : "4750",
    "display" : "Microscope Objective x 50"
  },
  {
    "code" : "4751",
    "display" : "Microscope Objective x 100 Plain"
  },
  {
    "code" : "4752",
    "display" : "Microscope Objective x 100 Dark Ground Microscopy"
  },
  {
    "code" : "4753",
    "display" : "Pipettes, Glass 10mL"
  },
  {
    "code" : "4754",
    "display" : "Pipettes, Glass 10mL Bulb"
  },
  {
    "code" : "4755",
    "display" : "Parafilm Nesco Film 10cm x 40m Roll"
  },
  {
    "code" : "4757",
    "display" : "Laboratory Safety Spectacles"
  },
  {
    "code" : "4758",
    "display" : "Laboratory Thermometers 30mm Mercury"
  },
  {
    "code" : "4759",
    "display" : "Haemacytometer Counting Chamber Improved Neubauer 0.1mm Depth Double Cell"
  },
  {
    "code" : "4760",
    "display" : "Thermometer/Clock"
  },
  {
    "code" : "4761",
    "display" : "Scalpel Holder #4"
  },
  {
    "code" : "4762",
    "display" : "Colony Count Wire Loop 1/100mL"
  },
  {
    "code" : "48",
    "display" : "Carbamazepine Tablets 200mg"
  },
  {
    "code" : "4835",
    "display" : "Tracheostomy Tube (LPC) Size 6 - Shiley Brand"
  },
  {
    "code" : "4836",
    "display" : "Tracheostomy Tube, Cuffless Fenestrated (CFN) Size 6 - Shiley Brand"
  },
  {
    "code" : "4837",
    "display" : "Tracheostomy Tube (LPC) Size 8 - Shiley Brand"
  },
  {
    "code" : "4838",
    "display" : "Tracheostomy Tube, Cuffless Fenestrated (CFN) Size 8 - Shiley Brand"
  },
  {
    "code" : "4839",
    "display" : "Tracheostomy Tube (LPC) Size 4 - Shiley Brand"
  },
  {
    "code" : "4840",
    "display" : "Tracheostomy Tube, Cuffless Fenestrated (CFN) Size 4 - Shiley Brand"
  },
  {
    "code" : "485",
    "display" : "Dextrose 10% Injection 500mL Bag"
  },
  {
    "code" : "4897",
    "display" : "Upper Anterior Teeth - 1M1 - T49"
  },
  {
    "code" : "4898",
    "display" : "Upper Anterior Teeth - 1M1 - T50"
  },
  {
    "code" : "4899",
    "display" : "Upper Anterior Teeth 1M1-T43"
  },
  {
    "code" : "49",
    "display" : "Carbimazole Tablets 5mg"
  },
  {
    "code" : "4900",
    "display" : "Upper Anterior Teeth - 2M1 - T50"
  },
  {
    "code" : "4903",
    "display" : "Upper Anterior Teeth - 2MI - 49"
  },
  {
    "code" : "4904",
    "display" : "Upper Anterior Teeth 2M1-T43"
  },
  {
    "code" : "4906",
    "display" : "Acrylic Teeth - Lower Anterior - Acry-Rock - Mould A2 - Shade I67"
  },
  {
    "code" : "4914",
    "display" : "Acrylic Teeth - Lower Anterior - Mould 16 - Shade A2"
  },
  {
    "code" : "4915",
    "display" : "Acrylic Teeth - Upper Posterior - Mould 84 - Shade 01/Sm"
  },
  {
    "code" : "492",
    "display" : "Dextrose 50% Injection 500mL Bag"
  },
  {
    "code" : "4925",
    "display" : "Acrylic Teeth - Lower Posterior - Mould 84 - Shade A2/Sm"
  },
  {
    "code" : "4926",
    "display" : "Acrylic Teeth - Lower Posterior - Mould 45 - Shade A3"
  },
  {
    "code" : "4927",
    "display" : "Risperidone Tablets 4mg"
  },
  {
    "code" : "4969",
    "display" : "Elecsys 2010 Sample/Reagent Probe"
  },
  {
    "code" : "4970",
    "display" : "06656021190 Estradiol G3 Elecsys Cobas E 100"
  },
  {
    "code" : "4971",
    "display" : "06656048190 Estradiol G3 CS Elecsys"
  },
  {
    "code" : "4972",
    "display" : "03737551190 Ferritin Elecsys Cobas E 100 V2"
  },
  {
    "code" : "4973",
    "display" : "03737586190 Ferritin CS Elecsys V2"
  },
  {
    "code" : "4974",
    "display" : "07559992190 Folate G3 Elecsys Cobas E 100 V2"
  },
  {
    "code" : "4975",
    "display" : "07560001190 Folate G3 CS Elecsys V2"
  },
  {
    "code" : "4976",
    "display" : "11775863122 FSH Elecsys Cobas E100"
  },
  {
    "code" : "4977",
    "display" : "03032680122 FSH CS Elecsys V2"
  },
  {
    "code" : "4979",
    "display" : "06437206190 FT3 Elecsys G3 Cobas E 200"
  },
  {
    "code" : "4980",
    "display" : "06437222190 FT3 G3 CS Elecsys"
  },
  {
    "code" : "4981",
    "display" : "06437281190 FT4 G2 Elecsys Cobas E 200"
  },
  {
    "code" : "4982",
    "display" : "06437290190 FT4 G2 CS Elecsys"
  },
  {
    "code" : "4983",
    "display" : "11732234122 LH Elecsys Cobas E100"
  },
  {
    "code" : "4984",
    "display" : "03561097190 LH G2 CS Elecsys"
  },
  {
    "code" : "4985",
    "display" : "05618860190 PreciControl Varia Elecsys"
  },
  {
    "code" : "4986",
    "display" : "04917049190 PreciControl Cardiac G2 Elecsys V4"
  },
  {
    "code" : "4987",
    "display" : "05095107190 Troponin PC Elecsys"
  },
  {
    "code" : "4989",
    "display" : "11776452122 PreciControl TM Elecsys"
  },
  {
    "code" : "4990",
    "display" : "11731416190 PreciControl Universal Elecsys V2"
  },
  {
    "code" : "4991",
    "display" : "11662988122 ProCell Elecsys, Cobas E"
  },
  {
    "code" : "4992",
    "display" : "07092539190 Progesterone G3 Elecsys Cobas E 100"
  },
  {
    "code" : "4993",
    "display" : "07092547190 Progesterone G3 CS Elecsys"
  },
  {
    "code" : "4994",
    "display" : "03203093190 Prolactin G2 Elecsys Cobas E 100 V2.1"
  },
  {
    "code" : "4995",
    "display" : "03277356190 Prolactin G2 CS Elecsys"
  },
  {
    "code" : "4996",
    "display" : "04641655190 Total PSA Elecsys Cobas E 100 V2.1"
  },
  {
    "code" : "4997",
    "display" : "04485220190 Total PSA G2 CS Elecsys V2.1"
  },
  {
    "code" : "4999",
    "display" : "11930346122 Sys Wash Elecsys Cobas E"
  },
  {
    "code" : "5",
    "display" : "Acetylcysteine Injection 2g/10mL"
  },
  {
    "code" : "50",
    "display" : "Ceftriaxone Injection 250mg"
  },
  {
    "code" : "5000",
    "display" : "05200067190 Testosterone G2 Elecsys Cobas E 100"
  },
  {
    "code" : "50000",
    "display" : "Diathermy Machine"
  },
  {
    "code" : "50001",
    "display" : "Defibrillator"
  },
  {
    "code" : "50001A21",
    "display" : "Li-ion battery"
  },
  {
    "code" : "50002",
    "display" : "Scan Couch"
  },
  {
    "code" : "50004",
    "display" : "Nebuliser Machine"
  },
  {
    "code" : "50005",
    "display" : "Drip Stand (IV Pole)"
  },
  {
    "code" : "50009",
    "display" : "Oxygen Flow Meter"
  },
  {
    "code" : "50009A",
    "display" : "Oxygen Nut / Nipple"
  },
  {
    "code" : "5001",
    "display" : "05202230190 Testosterone G2 CS G2 Elecsys V2.1"
  },
  {
    "code" : "50010",
    "display" : "Oxyviva Resuscitator"
  },
  {
    "code" : "50010A",
    "display" : "Bodok Seal"
  },
  {
    "code" : "50011",
    "display" : "TABLE TOP AUTOCLAVE MACHINE (Medium)"
  },
  {
    "code" : "50012",
    "display" : "Electrosurgical Machine"
  },
  {
    "code" : "50012A21",
    "display" : "Disposable handle with switches (5pcs)"
  },
  {
    "code" : "50012A210",
    "display" : "Double water-proof foot switch (2 pcs)"
  },
  {
    "code" : "50012A211",
    "display" : "Power supply cable 5 mt"
  },
  {
    "code" : "50012A212",
    "display" : "Bar for Switch HF"
  },
  {
    "code" : "50012A213",
    "display" : "Lever for Main Switch"
  },
  {
    "code" : "50012A214",
    "display" : "Button for main Switch"
  },
  {
    "code" : "50012A22",
    "display" : "Reusable handle with switches"
  },
  {
    "code" : "50012A23",
    "display" : "Blade electrode 7 cm (3 pcs)"
  },
  {
    "code" : "50012A24",
    "display" : "Blade electrode 16 cm (3 pcs)"
  },
  {
    "code" : "50012A25",
    "display" : "Needle electrode 7 cm (3 pcs)"
  },
  {
    "code" : "50012A26",
    "display" : "Ball electrode 6 cm (3 pcs)"
  },
  {
    "code" : "50012A27",
    "display" : "Cable for neutral electrode"
  },
  {
    "code" : "50012A28",
    "display" : "Disposable split neutral electrode (5pcs"
  },
  {
    "code" : "50012A29",
    "display" : "Electrode cleaning sponge"
  },
  {
    "code" : "50013",
    "display" : "ECG Machine"
  },
  {
    "code" : "50013A",
    "display" : "Limb Electrode"
  },
  {
    "code" : "50013A1",
    "display" : "Chest Electrode"
  },
  {
    "code" : "50013A2",
    "display" : "Suction Chest Electrodes 24mm"
  },
  {
    "code" : "50013A3",
    "display" : "12 Lead ECG cable [Banana type connector- defibrillation proof]"
  },
  {
    "code" : "50013A4",
    "display" : "Chest Electrode [Adult]"
  },
  {
    "code" : "50013A5",
    "display" : "Limb electrode [adult]"
  },
  {
    "code" : "50013A6",
    "display" : "Chest Electrode [Pediatric]"
  },
  {
    "code" : "50013A7",
    "display" : "Limb electrode [Pediatric]"
  },
  {
    "code" : "50014",
    "display" : "Patient Monitor"
  },
  {
    "code" : "50014A",
    "display" : "General IBP Cable"
  },
  {
    "code" : "50014A1",
    "display" : "General Din Style ECG"
  },
  {
    "code" : "50014A10",
    "display" : "Cuff Re-usable Adult Single Hose"
  },
  {
    "code" : "50014A11",
    "display" : "Spo2 extension"
  },
  {
    "code" : "50014A12",
    "display" : "5 Lead Ecg Wire"
  },
  {
    "code" : "50014A13",
    "display" : "Main Board"
  },
  {
    "code" : "50014A14",
    "display" : "LCD Screen"
  },
  {
    "code" : "50014A15",
    "display" : "3 Lead wire SNAP(6000)"
  },
  {
    "code" : "50014A16",
    "display" : "ECG Cable"
  },
  {
    "code" : "50014A17",
    "display" : "Re-usable adult NIBP cuff (single Hose) with conector"
  },
  {
    "code" : "50014A18",
    "display" : "Re-usable large adult NIBP cuff (single Hose) with conector"
  },
  {
    "code" : "50014A19",
    "display" : "Re-usable cuff, infant (single Hose)"
  },
  {
    "code" : "50014A2",
    "display" : "Patient Lead"
  },
  {
    "code" : "50014A20",
    "display" : "Neonatal single-patient use cuff (single hose)-model: SAL-B1-NIBP-N1"
  },
  {
    "code" : "50014A21",
    "display" : "Neonatal single-patient use cuff (single hose)-model: SAL-B1-NIBP-N2"
  },
  {
    "code" : "50014A22",
    "display" : "Neonatal single-patient use cuff (single hose)-model: SAL-B1-NIBP-N3"
  },
  {
    "code" : "50014A23",
    "display" : "D 500 3xECG leads"
  },
  {
    "code" : "50014A3",
    "display" : "NIBP Hose"
  },
  {
    "code" : "50014A5",
    "display" : "Battery - YM6000"
  },
  {
    "code" : "50014A6",
    "display" : "Battery - BeneView T8 / T5"
  },
  {
    "code" : "50014A7",
    "display" : "Re-usasble Adult Finger Sensor"
  },
  {
    "code" : "50014A8",
    "display" : "Reusable Peds Spo2 sensor"
  },
  {
    "code" : "50014A9",
    "display" : "Reusable Neonate Spo2 sensor"
  },
  {
    "code" : "50015",
    "display" : "Vital Signs Monitor"
  },
  {
    "code" : "50015A",
    "display" : "Temperature Probe"
  },
  {
    "code" : "50015A1",
    "display" : "Ni-MH Battery"
  },
  {
    "code" : "50015A2",
    "display" : "Temperature Probe"
  },
  {
    "code" : "50015A3",
    "display" : "Re-usable Single Hose Adult Nibp Cuff"
  },
  {
    "code" : "50015A4",
    "display" : "NIBP CUFF , ADULT(THIGH)"
  },
  {
    "code" : "50015A5",
    "display" : "Re-usable Single Hose Paediatric Nibp Cuff"
  },
  {
    "code" : "50015A6",
    "display" : "Invasive Blood Pressure hose (adult / Neonate)"
  },
  {
    "code" : "50016",
    "display" : "Oxygen Concentrator"
  },
  {
    "code" : "50016A",
    "display" : "Filter"
  },
  {
    "code" : "50016A1",
    "display" : "Barbed Adaptor"
  },
  {
    "code" : "50016A10",
    "display" : "Purge Harn"
  },
  {
    "code" : "50016A11",
    "display" : "Circuit Breaker"
  },
  {
    "code" : "50016A12",
    "display" : "Exhaust Muffler"
  },
  {
    "code" : "50016A13",
    "display" : "Oxygen Nozzle"
  },
  {
    "code" : "50016A14",
    "display" : "Rotary Valve"
  },
  {
    "code" : "50016A15",
    "display" : "Sieve Bed"
  },
  {
    "code" : "50016A16",
    "display" : "Capacitor"
  },
  {
    "code" : "50016A17",
    "display" : "Pressure Rel Valve"
  },
  {
    "code" : "50016A18",
    "display" : "Cooling Fan"
  },
  {
    "code" : "50016A19",
    "display" : "Compressor"
  },
  {
    "code" : "50016A2",
    "display" : "Fuse"
  },
  {
    "code" : "50016A20",
    "display" : "Flow Meter"
  },
  {
    "code" : "50016A21",
    "display" : "PC Board"
  },
  {
    "code" : "50016A22",
    "display" : "Pressure Reg"
  },
  {
    "code" : "50016A3",
    "display" : "Castor Wheels"
  },
  {
    "code" : "50016A4",
    "display" : "Power Cord"
  },
  {
    "code" : "50016A5",
    "display" : "Air Filter"
  },
  {
    "code" : "50016A6",
    "display" : "Intake Bacteria Filter"
  },
  {
    "code" : "50016A7",
    "display" : "Final Bacteria Filter"
  },
  {
    "code" : "50016A8",
    "display" : "Compressor Filter"
  },
  {
    "code" : "50016A9",
    "display" : "Compressor Kit"
  },
  {
    "code" : "50017",
    "display" : "Oxygen Regulator (Bullnose)"
  },
  {
    "code" : "50018",
    "display" : "Oxygen Regulator (Pin Index)"
  },
  {
    "code" : "50021",
    "display" : "Blood Pressure (BP) Machine Digital"
  },
  {
    "code" : "50023",
    "display" : "Handheld Pulse Oximeter, Edan SPO2"
  },
  {
    "code" : "50024",
    "display" : "Infusion Pump"
  },
  {
    "code" : "50024A",
    "display" : "Transpac Re-usable cable (Plum A+)"
  },
  {
    "code" : "50025",
    "display" : "Syringe Pump"
  },
  {
    "code" : "50025A11",
    "display" : "Multiple Syringe Pumps  (4 Stacks)"
  },
  {
    "code" : "50025A110",
    "display" : "SP5 front cover and back cover FRU"
  },
  {
    "code" : "50025A12",
    "display" : "Multiple Syringe Pumps (6 Stacks)"
  },
  {
    "code" : "50025A13",
    "display" : "Syringe Pump Mount"
  },
  {
    "code" : "50025A14",
    "display" : "Li-ion Battery Kit"
  },
  {
    "code" : "50025A15",
    "display" : "SP5 pull/push assembly (FRU)"
  },
  {
    "code" : "50025A16",
    "display" : "SP5 pump running assembly (FRU)"
  },
  {
    "code" : "50025A17",
    "display" : "Keyboard PCBA (FRU)"
  },
  {
    "code" : "50025A18",
    "display" : "LCD (FRU)"
  },
  {
    "code" : "50025A19",
    "display" : "SP5 Cover Assembly FRU"
  },
  {
    "code" : "50026",
    "display" : "Baby Scale"
  },
  {
    "code" : "50027",
    "display" : "Bacterial Viral HMEF & Cover Port, Adult"
  },
  {
    "code" : "50028",
    "display" : "Air Turbine Handpiece"
  },
  {
    "code" : "50029",
    "display" : "Airvo2 Clean Storage Cover Disinfection Kit"
  },
  {
    "code" : "5003",
    "display" : "05092728190 Troponin T hs STAT Elecsys Cobas E 100"
  },
  {
    "code" : "50030",
    "display" : "Auto Transducer Disposable Pressure Transducer Set (Double)"
  },
  {
    "code" : "50031",
    "display" : "Aneroid Sphygmomanometer, Standard/Basic"
  },
  {
    "code" : "50032",
    "display" : "Blackbody Satir"
  },
  {
    "code" : "50033",
    "display" : "Breathcare PAP (Positive Airway Pressure) Unit"
  },
  {
    "code" : "50034",
    "display" : "Breathing Circuit Adult Disposable 1.5/60 inch"
  },
  {
    "code" : "50035",
    "display" : "Breathing Set T1 1.8m"
  },
  {
    "code" : "50036",
    "display" : "CTG Machine"
  },
  {
    "code" : "50036A",
    "display" : "CTG - Transducer FHR"
  },
  {
    "code" : "50036A1",
    "display" : "CTG - Transducer Toco"
  },
  {
    "code" : "50036A2",
    "display" : "CTG Paper"
  },
  {
    "code" : "50036A3",
    "display" : "Event Marker"
  },
  {
    "code" : "50039",
    "display" : "Acrylic Trimmer"
  },
  {
    "code" : "50039A21",
    "display" : "Motor Handpiece"
  },
  {
    "code" : "5004",
    "display" : "05092736190 Troponin T hs STAT CS Elecsys"
  },
  {
    "code" : "50040",
    "display" : "Fever Screening System"
  },
  {
    "code" : "50041",
    "display" : "Field Repairable Unit"
  },
  {
    "code" : "50042",
    "display" : "Ventilator -Servo I Maquet"
  },
  {
    "code" : "50042A21",
    "display" : "Battery- Servo I"
  },
  {
    "code" : "50042A210",
    "display" : "Ventilator Test Lung"
  },
  {
    "code" : "50042A211",
    "display" : "Service Key Servo-i/s"
  },
  {
    "code" : "50042A212",
    "display" : "Ventilator S/W Download Card"
  },
  {
    "code" : "50042A213",
    "display" : "Ventilator Circuit Board"
  },
  {
    "code" : "50042A214",
    "display" : "Gas module nozzle Air/O2"
  },
  {
    "code" : "50042A215",
    "display" : "Air Hose with fittings [wheel + cilp on fitting]"
  },
  {
    "code" : "50042A216",
    "display" : "Oxygen hose with fittings [wheel + clip on fitting]"
  },
  {
    "code" : "50042A217",
    "display" : "Expiratory Cassetts"
  },
  {
    "code" : "50042A218",
    "display" : "Battery Module"
  },
  {
    "code" : "50042A22",
    "display" : "PM Kit - Servo I"
  },
  {
    "code" : "50042A23",
    "display" : "Expiratory Cassette Servo I"
  },
  {
    "code" : "50042A24",
    "display" : "Internal Fan filter- Servo I, 2 each"
  },
  {
    "code" : "50042A25",
    "display" : "Ventilation cover filter- Servo I"
  },
  {
    "code" : "50042A26",
    "display" : "Connector Muff- Servo I"
  },
  {
    "code" : "50042A27",
    "display" : "Safety valve membrane (only)- Servo I"
  },
  {
    "code" : "50042A28",
    "display" : "O2 Sensor- Servo I"
  },
  {
    "code" : "50042A29",
    "display" : "Expiratory cassette valve membrane- Servo I, 10 each"
  },
  {
    "code" : "50042A30",
    "display" : "GE Dummy Battery Pack"
  },
  {
    "code" : "50042A31",
    "display" : "Ventilator Battery Module"
  },
  {
    "code" : "50042A32",
    "display" : "Ventilator Coupling"
  },
  {
    "code" : "50043",
    "display" : "Handle Set"
  },
  {
    "code" : "50044",
    "display" : "HP Desktop"
  },
  {
    "code" : "50045",
    "display" : "HP Monitor"
  },
  {
    "code" : "50046",
    "display" : "HP PC"
  },
  {
    "code" : "50047",
    "display" : "Humidifier Bubble Through Type"
  },
  {
    "code" : "50048",
    "display" : "Inlet Handweel O-Ring"
  },
  {
    "code" : "50049",
    "display" : "Otoscope"
  },
  {
    "code" : "50050",
    "display" : "Handheld Pulse Oximeter, Lifebox"
  },
  {
    "code" : "50051",
    "display" : "Manual Resuscitator, Adult"
  },
  {
    "code" : "50052",
    "display" : "Manual Resuscitator, Infant"
  },
  {
    "code" : "50053",
    "display" : "Mask, N0"
  },
  {
    "code" : "50054",
    "display" : "Mask, N00"
  },
  {
    "code" : "50055",
    "display" : "Mask, N1"
  },
  {
    "code" : "50056",
    "display" : "Mobile Trolley (with Dock D3)"
  },
  {
    "code" : "5006",
    "display" : "11731459122 TSH Elecsys Cobas E200"
  },
  {
    "code" : "50060",
    "display" : "Precision Health Scale"
  },
  {
    "code" : "50061",
    "display" : "Rotor with Hexagon Wrench"
  },
  {
    "code" : "50062",
    "display" : "Seca Scale"
  },
  {
    "code" : "50065",
    "display" : "Skin Temperature Sensor"
  },
  {
    "code" : "50066",
    "display" : "SmarTemp Probe Covers"
  },
  {
    "code" : "50067",
    "display" : "Ambu Spur II Resuscitator Bag, Adult"
  },
  {
    "code" : "50068",
    "display" : "Ambu Spur II Resuscitator Bag, Infant"
  },
  {
    "code" : "50069",
    "display" : "Ambu Spur II Resuscitator Bag, Paediatric"
  },
  {
    "code" : "5007",
    "display" : "04738551190 TSH Elecsys V2"
  },
  {
    "code" : "50070",
    "display" : "Therm-App MD Thermal Camera 8.7 Hz"
  },
  {
    "code" : "50072",
    "display" : "Wall Suction Unit"
  },
  {
    "code" : "50073",
    "display" : "Fingertip Pulse Oximeter"
  },
  {
    "code" : "50074",
    "display" : "Suction Machine"
  },
  {
    "code" : "50074A",
    "display" : "Suction Hose"
  },
  {
    "code" : "50074A1",
    "display" : "Suction Tube Connector"
  },
  {
    "code" : "50074A2",
    "display" : "Suction bottle (SP for DF 506K)"
  },
  {
    "code" : "50074A3",
    "display" : "Suction bottle (SP for DF 760C)"
  },
  {
    "code" : "50074A4",
    "display" : "Oiless Suction Pump"
  },
  {
    "code" : "50074A5",
    "display" : "Suction Motor"
  },
  {
    "code" : "50074A6",
    "display" : "Suction Filter"
  },
  {
    "code" : "50074A7",
    "display" : "Suction Screws"
  },
  {
    "code" : "50074A8",
    "display" : "Suction Bottle Hangs"
  },
  {
    "code" : "50075",
    "display" : "Operating Table (Multifunction, Electric & Hydraulic Driven)"
  },
  {
    "code" : "50076",
    "display" : "Necessary Accessories Code:71250_2, 1 PC"
  },
  {
    "code" : "50077",
    "display" : "Necessary Accessories Code 71144"
  },
  {
    "code" : "50078",
    "display" : "Necessary Accessories Code 71615_2, 1 pair"
  },
  {
    "code" : "50079",
    "display" : "Necessary Accessories Code 71640_300, 1 PC"
  },
  {
    "code" : "5008",
    "display" : "11732277122 Universal Diluent 2 x 16mL Elecsys Cobas E"
  },
  {
    "code" : "50080",
    "display" : "OPT Accessories for OT Table - Code 71100, 1 Pc"
  },
  {
    "code" : "50081",
    "display" : "OPT Accessories for OT Table-Code 61211, 1 Pc"
  },
  {
    "code" : "50082",
    "display" : "OPT Accessories for OT Table-Code 61900, 1 Pc"
  },
  {
    "code" : "50083",
    "display" : "OPT Accessories for OT Table - Code: EL 903, 1 Pc"
  },
  {
    "code" : "50084",
    "display" : "OPT Accessories for OT Table Code: 61940, 1 Pair"
  },
  {
    "code" : "50085",
    "display" : "OPT Accessories for OT Table - Code: 61910, 1 Pc"
  },
  {
    "code" : "50086",
    "display" : "Operating Microscope"
  },
  {
    "code" : "50086A",
    "display" : "Light switch (SP for operating microscope)"
  },
  {
    "code" : "50087",
    "display" : "Canon EOS M6"
  },
  {
    "code" : "50088",
    "display" : "Service OPT : Tivato 700 Spine Comfort Optime Advanced"
  },
  {
    "code" : "50089",
    "display" : "Sterile Drape Smart drape 28: Pack size 1 Bx 5"
  },
  {
    "code" : "5009",
    "display" : "07212771190 Vitamin B12 G2 Elecsys Cobas E 100"
  },
  {
    "code" : "50090",
    "display" : "Replacement Xenon Lamps, Pack Size 1Pc"
  },
  {
    "code" : "50091",
    "display" : "Virtual Assistance"
  },
  {
    "code" : "50092",
    "display" : "Intracranial Pressure Monitor"
  },
  {
    "code" : "50093",
    "display" : "Accessories Offered-Code: SND13.1.53/FV534P, 1Pc"
  },
  {
    "code" : "50094",
    "display" : "Accessories Offered-Code: SND 13.1.54, 1 Pc"
  },
  {
    "code" : "50095",
    "display" : "Neuro Navigation System"
  },
  {
    "code" : "50096",
    "display" : "Digital Dental X-Ray Wall Mounted Machine with Detector"
  },
  {
    "code" : "50097",
    "display" : "Biochemistry Analyzer"
  },
  {
    "code" : "50097A",
    "display" : "VS-600 TEMP Module (BS240)"
  },
  {
    "code" : "50097B",
    "display" : "BA24 (PCBA)"
  },
  {
    "code" : "50098",
    "display" : "Dental Chair"
  },
  {
    "code" : "50098A",
    "display" : "Dental Light, Elevance / Pro Console 2020-01-07"
  },
  {
    "code" : "50098A1",
    "display" : "Footswitch Assembly"
  },
  {
    "code" : "50098A10",
    "display" : "Main PCB (SP dental chair)"
  },
  {
    "code" : "50098A11",
    "display" : "Light Power PCB (SP dental chair)"
  },
  {
    "code" : "50098A12",
    "display" : "Water Manifold (SP dental chair)"
  },
  {
    "code" : "50098A13",
    "display" : "Bottle Holder (SP dental chair)"
  },
  {
    "code" : "50098A14",
    "display" : "Capacitor (SP dental chair)"
  },
  {
    "code" : "50098A15",
    "display" : "Power Supply Unit"
  },
  {
    "code" : "50098A16",
    "display" : "Cuspider Board"
  },
  {
    "code" : "50098A17",
    "display" : "Cuspider Bowl Filter"
  },
  {
    "code" : "50098A18",
    "display" : "Actuator Kit Valve"
  },
  {
    "code" : "50098A19",
    "display" : "Limit Switch"
  },
  {
    "code" : "50098A2",
    "display" : "Bottle holder"
  },
  {
    "code" : "50098A20",
    "display" : "Power Switch"
  },
  {
    "code" : "50098A21",
    "display" : "Air Tubing Dental 0.5 inch"
  },
  {
    "code" : "50098A22",
    "display" : "Air Tubing Dental 0.25 inch"
  },
  {
    "code" : "50098A23",
    "display" : "Adec Equipment Hose"
  },
  {
    "code" : "50098A24",
    "display" : "Cuspidor Solenoid Valve"
  },
  {
    "code" : "50098A25",
    "display" : "Tri-Syringe Service Kit"
  },
  {
    "code" : "50098A26",
    "display" : "Cuspidor Level Kit"
  },
  {
    "code" : "50098A27",
    "display" : "N Piece Tubing"
  },
  {
    "code" : "50098A28",
    "display" : "Control Board (SP dental chair)"
  },
  {
    "code" : "50098A29",
    "display" : "Dental Water Bottle"
  },
  {
    "code" : "50098A3",
    "display" : "Light Shield"
  },
  {
    "code" : "50098A30",
    "display" : "Dental Tubing"
  },
  {
    "code" : "50098A31",
    "display" : "Spare Tap Jar (400mL)"
  },
  {
    "code" : "50098A33",
    "display" : "Mian water inlet regulator valve"
  },
  {
    "code" : "50098A34",
    "display" : "Main Air inlet regulator valve with water trap"
  },
  {
    "code" : "50098A35",
    "display" : "Halogen lamp"
  },
  {
    "code" : "50098A36",
    "display" : "Dental Bulb"
  },
  {
    "code" : "50098A37",
    "display" : "Light Shield"
  },
  {
    "code" : "50098A38",
    "display" : "Water bottle with cover( 600ml) Transparent"
  },
  {
    "code" : "50098A39",
    "display" : "Water Filter"
  },
  {
    "code" : "50098A4",
    "display" : "Light Control PCB"
  },
  {
    "code" : "50098A40",
    "display" : "3 Way Syringe"
  },
  {
    "code" : "50098A41",
    "display" : "Aluminium Strong Suction"
  },
  {
    "code" : "50098A42",
    "display" : "Aluminium Weak Suction"
  },
  {
    "code" : "50098A43",
    "display" : "Water exchanging Valve"
  },
  {
    "code" : "50098A44",
    "display" : "Dirt Collector"
  },
  {
    "code" : "50098A45",
    "display" : "Complete tubings"
  },
  {
    "code" : "50098A46",
    "display" : "Magnetic Valve"
  },
  {
    "code" : "50098A47",
    "display" : "Sticker for instrument Tray"
  },
  {
    "code" : "50098A48",
    "display" : "Program – control box"
  },
  {
    "code" : "50098A49",
    "display" : "Instrument Board"
  },
  {
    "code" : "50098A5",
    "display" : "Control PC Board 240V"
  },
  {
    "code" : "50098A50",
    "display" : "Air Tubing Dental"
  },
  {
    "code" : "50098A51",
    "display" : "Lever water Mainfold (SP dental chair)"
  },
  {
    "code" : "50098A52",
    "display" : "Socket Housing 123016-6"
  },
  {
    "code" : "50098A53",
    "display" : "Socket kit-includes two wire connectors 002-0671-00"
  },
  {
    "code" : "50098A54",
    "display" : "Screw #4-40x5/8\" SS Pan Head 122806"
  },
  {
    "code" : "50098A55",
    "display" : "Spring 025-0067-00"
  },
  {
    "code" : "50098A56",
    "display" : "Hex Screw #10-32x1\" 040-0010-84"
  },
  {
    "code" : "50098A57",
    "display" : "Light Power Board w/Connector Kit 002-0997-00"
  },
  {
    "code" : "50098A58",
    "display" : "Light Power Board w/Connector Kit 002-1689-00"
  },
  {
    "code" : "50098A59",
    "display" : "Light Membrance Switch kit incL. Light Touchpad Bezel 002-0673-00/053-2078-00-21"
  },
  {
    "code" : "50098A6",
    "display" : "Main Water Inlet Regulator Valve"
  },
  {
    "code" : "50098A60",
    "display" : "Gromment 123013"
  },
  {
    "code" : "50098A61",
    "display" : "Main Board"
  },
  {
    "code" : "50098A62",
    "display" : "Solenoid Valve"
  },
  {
    "code" : "50098A63",
    "display" : "Motor, 220V base"
  },
  {
    "code" : "50098A64",
    "display" : "Connector, 3 Circuit Fem"
  },
  {
    "code" : "50098A65",
    "display" : "Hydraulic Valve Block Assembly"
  },
  {
    "code" : "50098A7",
    "display" : "Capicitor 204V"
  },
  {
    "code" : "50098A8",
    "display" : "Light Shield"
  },
  {
    "code" : "50098A9",
    "display" : "Foot Switch (SP dental chair)"
  },
  {
    "code" : "50099",
    "display" : "Water Distiller"
  },
  {
    "code" : "5010",
    "display" : "07212780190 Vitamin B12 G2 CS Elecsys V2"
  },
  {
    "code" : "50100",
    "display" : "Portable Drilling Unit (Tripac) with Compressor"
  },
  {
    "code" : "50101",
    "display" : "Ultrasound (Physio Use)"
  },
  {
    "code" : "50102",
    "display" : "Spirometer Calibration Unit (Matching for 50124)"
  },
  {
    "code" : "50103",
    "display" : "INFANT INCUBATOR"
  },
  {
    "code" : "50103A21",
    "display" : "Controller Ass’y"
  },
  {
    "code" : "50103A22",
    "display" : "Sensor box Ass’y"
  },
  {
    "code" : "50103A23",
    "display" : "Temperature sensor skin probe"
  },
  {
    "code" : "50103A24",
    "display" : "Filter"
  },
  {
    "code" : "50103A25",
    "display" : "Skin Sensor Probe"
  },
  {
    "code" : "50103A26",
    "display" : "Sleeve Iris"
  },
  {
    "code" : "50104",
    "display" : "GeneXpert machine with accessories"
  },
  {
    "code" : "50104A",
    "display" : "10-Color Module (SP Gene Xpert)"
  },
  {
    "code" : "50105",
    "display" : "Water Bath; Model: BARTSGP05 / PRECISION"
  },
  {
    "code" : "50106",
    "display" : "Serum Separator; Model: THR75007407 / THERMOF"
  },
  {
    "code" : "50107",
    "display" : "Amalgamator"
  },
  {
    "code" : "50109",
    "display" : "Autoclave Horizontal"
  },
  {
    "code" : "5011",
    "display" : "Valve Body A"
  },
  {
    "code" : "50110",
    "display" : "Portable Rechargeable Curing Light; Model : RADII Plus"
  },
  {
    "code" : "50111",
    "display" : "Sphygmomameter"
  },
  {
    "code" : "50111A",
    "display" : "NIBP Cuff Reusable, Adult Double Hose"
  },
  {
    "code" : "50111A1",
    "display" : "Sphymanometer - Control valve"
  },
  {
    "code" : "50111A10",
    "display" : "NIBP DH Large Adult Cuff"
  },
  {
    "code" : "50111A11",
    "display" : "Control Valve"
  },
  {
    "code" : "50111A12",
    "display" : "Straight Connector"
  },
  {
    "code" : "50111A13",
    "display" : "Inflation Bulb"
  },
  {
    "code" : "50111A14",
    "display" : "NIBP DH NB Cuff Cover"
  },
  {
    "code" : "50111A15",
    "display" : "NIBP DH Paeds Cuff"
  },
  {
    "code" : "50111A16",
    "display" : "Inflation Bulb"
  },
  {
    "code" : "50111A17",
    "display" : "Control Valve"
  },
  {
    "code" : "50111A18",
    "display" : "Outsize Adult Cuff Double Hose NIBP"
  },
  {
    "code" : "50111A2",
    "display" : "Sphymanometer - Inflation Bulb"
  },
  {
    "code" : "50111A3",
    "display" : "NIBP DH Large Adult Cuff Cover"
  },
  {
    "code" : "50111A4",
    "display" : "NIBP DH Adult Cuff Cover"
  },
  {
    "code" : "50111A5",
    "display" : "NIBP DH Latex Large Adult Bladder"
  },
  {
    "code" : "50111A6",
    "display" : "NIBP DH Latex Adult Bladder"
  },
  {
    "code" : "50111A7",
    "display" : "NIBP DH Latex NB Bladder"
  },
  {
    "code" : "50111A8",
    "display" : "NIBP SH Infant Cuff"
  },
  {
    "code" : "50111A9",
    "display" : "NIBP DH Small Adult Cuff"
  },
  {
    "code" : "50112",
    "display" : "Adult Scale"
  },
  {
    "code" : "50117",
    "display" : "Photo Therapy Light ; Model : Nice 4000 SPOT"
  },
  {
    "code" : "50118",
    "display" : "Oxygen Humidifier ; Model : GIC 515800"
  },
  {
    "code" : "50119",
    "display" : "Hand Dynamometer ; Model : Baseline Hand DYN Lite"
  },
  {
    "code" : "50120",
    "display" : "2 IN 1 INTERFERENTIAL (Muscle & Nerve) Manufacturer : PYSIOMED"
  },
  {
    "code" : "50121",
    "display" : "Portal Tens Machine ; Model : Prorelief Tens"
  },
  {
    "code" : "50122",
    "display" : "Hydrocollator Heater (Large) Model : T-8-M"
  },
  {
    "code" : "50123",
    "display" : "INFRA RED ; Model: IR Lamp 4003/2N"
  },
  {
    "code" : "50124",
    "display" : "Spirometer Machine"
  },
  {
    "code" : "50125",
    "display" : "STRESS TEST MACHINE"
  },
  {
    "code" : "50126",
    "display" : "WAM KIT WITH AHA SHORT LEAD SET"
  },
  {
    "code" : "50127",
    "display" : "THERMAL PAPER ELIZZ2XX"
  },
  {
    "code" : "50128",
    "display" : "Portable OT Theatre Light"
  },
  {
    "code" : "50128A",
    "display" : "Shadowless Lamp"
  },
  {
    "code" : "50129",
    "display" : "ICU BED"
  },
  {
    "code" : "50130",
    "display" : "PORTABLE ECHO MACHINE WITH TROLLEYS"
  },
  {
    "code" : "50131",
    "display" : "GENERAL ECHO MACHINE"
  },
  {
    "code" : "50132",
    "display" : "Blood Bank Refrigerator (For Storing Blood)"
  },
  {
    "code" : "50133",
    "display" : "Haematology Analyzer"
  },
  {
    "code" : "50133A",
    "display" : "PCB No. 10011"
  },
  {
    "code" : "50133A1",
    "display" : "ASP_ASSY (PM)No. 8"
  },
  {
    "code" : "50133A10",
    "display" : "Rotation Motor (Haematology Analyzer)"
  },
  {
    "code" : "50133A11",
    "display" : "HGB Component (Haematology Analyzer)"
  },
  {
    "code" : "50133A12",
    "display" : "Preventative Maintenance Kit (Haematology Analyzer)"
  },
  {
    "code" : "50133A13",
    "display" : "Fan (Haematology Analyzer)"
  },
  {
    "code" : "50133A14",
    "display" : "Valves (Haematology Analyzer)"
  },
  {
    "code" : "50133A15",
    "display" : "CAP Component for Einse (Haematology Analyzer)"
  },
  {
    "code" : "50133A16",
    "display" : "wall cleanout valve subassembly (BA2K)"
  },
  {
    "code" : "50133A17",
    "display" : "Syringe (Haematology Analyzer)"
  },
  {
    "code" : "50133A18",
    "display" : "CAP Component for Lyse (Haematology Analyzer)"
  },
  {
    "code" : "50133A19",
    "display" : "Drive Mech_Assy No. 19"
  },
  {
    "code" : "50133A2",
    "display" : "Cold Temp Sensor Connection (Haematology Analyzer)"
  },
  {
    "code" : "50133A3",
    "display" : "Level Test Board PCBA (Haematology Analyzer)"
  },
  {
    "code" : "50133A4",
    "display" : "Stepper Motor (Haematology Analyzer)"
  },
  {
    "code" : "50133A5",
    "display" : "BA80 Test Board PCBA (Haematology Analyzer)"
  },
  {
    "code" : "50133A6",
    "display" : "RBC Shielding Box (Haematology Analyzer)"
  },
  {
    "code" : "50133A7",
    "display" : "WBC Shielding Box (Haematology Analyzer)"
  },
  {
    "code" : "50133A8",
    "display" : "RBC Shielding Box (Haematology Analyzer)"
  },
  {
    "code" : "50133A9",
    "display" : "Stepper Motor (Haematology Analyzer)"
  },
  {
    "code" : "50134",
    "display" : "Refrigerator (For storing sample)"
  },
  {
    "code" : "50135",
    "display" : "Large Capacity Refrigerator (store cool storage reagent)"
  },
  {
    "code" : "50136",
    "display" : "Autoclave Verticle"
  },
  {
    "code" : "50137",
    "display" : "Anesthetic Trolley (Anesthetic Machine with Ventilator)"
  },
  {
    "code" : "50138",
    "display" : "Operating Light Model"
  },
  {
    "code" : "50138A",
    "display" : "GASTROSCOPE MODEL"
  },
  {
    "code" : "50138A2",
    "display" : "SPARE PARTS FOR GASTROSCOPE"
  },
  {
    "code" : "50139",
    "display" : "Microscope"
  },
  {
    "code" : "50139A",
    "display" : "Microscope Accessories"
  },
  {
    "code" : "50139A1",
    "display" : "Power Cord"
  },
  {
    "code" : "50139A11",
    "display" : "Lamp Socket"
  },
  {
    "code" : "50139A2",
    "display" : "Microscope Lense Cleaner"
  },
  {
    "code" : "50141",
    "display" : "Reuseable SPO2 Sensor Adult"
  },
  {
    "code" : "50142",
    "display" : "ECG Leads"
  },
  {
    "code" : "50143",
    "display" : "NIBP Cuff Reusable, Small Adult Single Hose"
  },
  {
    "code" : "50145",
    "display" : "Reusable SPO2 Sensor Paediatric"
  },
  {
    "code" : "50146",
    "display" : "Reusable SPO2 - Neonate (code: 0651-30-77016)"
  },
  {
    "code" : "50147",
    "display" : "NIBP Cuff Reusable, Paediatric"
  },
  {
    "code" : "50148",
    "display" : "Reusable Temp Probe - Adult (code: 0011-30-37393)"
  },
  {
    "code" : "50149",
    "display" : "Reusable Temp Probe - Paediatric (code: 0011-30-37395)"
  },
  {
    "code" : "50150",
    "display" : "Reusable Temp Probe - Infant (Code: 0011-30-37394)"
  },
  {
    "code" : "5018",
    "display" : "Gown, Disposable/Plastic"
  },
  {
    "code" : "5019",
    "display" : "Mask, N95"
  },
  {
    "code" : "50200",
    "display" : "Infant Warmer"
  },
  {
    "code" : "50200A",
    "display" : "Heater tube fru kit, lullaby warmer"
  },
  {
    "code" : "50200A1",
    "display" : "Element 230V 450W Spare Kit"
  },
  {
    "code" : "50200A10",
    "display" : "Infant Warmer Knob Control ( IW900)"
  },
  {
    "code" : "50200A11",
    "display" : "Infant Warmer Lamp"
  },
  {
    "code" : "50200A12",
    "display" : "Infant Warmer Power PCB ( IW900)"
  },
  {
    "code" : "50200A13",
    "display" : "PCB Assembly (Infant Warmer)"
  },
  {
    "code" : "50200A14",
    "display" : "Infant Warmer Heater Element"
  },
  {
    "code" : "50200A15",
    "display" : "Fascia Panel Warmer"
  },
  {
    "code" : "50200A16",
    "display" : "ROD RESISTANCE QUARTZ 560W 240V"
  },
  {
    "code" : "50200A17",
    "display" : "Cooling Fan 12V"
  },
  {
    "code" : "50200A18",
    "display" : "IMP.Mount.circuit of keyboard"
  },
  {
    "code" : "50200A19",
    "display" : "LED Lamp"
  },
  {
    "code" : "50200A2",
    "display" : "Fascial Panel Warmer Manual"
  },
  {
    "code" : "50200A20",
    "display" : "O2 hose (IW900)"
  },
  {
    "code" : "50200A21",
    "display" : "Knob"
  },
  {
    "code" : "50200A22",
    "display" : "Infant Warmer Fuse Holder Socket"
  },
  {
    "code" : "50200A23",
    "display" : "Infant Warmer Fuse Holder"
  },
  {
    "code" : "50200A24",
    "display" : "Warmer Control Panel"
  },
  {
    "code" : "50200A25",
    "display" : "Silicone Type Foot (IW900)"
  },
  {
    "code" : "50200A26",
    "display" : "Filter"
  },
  {
    "code" : "50200A27",
    "display" : "Warmer Shield"
  },
  {
    "code" : "50200A3",
    "display" : "PCB Assy Power IW900 230V"
  },
  {
    "code" : "50200A4",
    "display" : "Transformer (Infant warmer IW900)"
  },
  {
    "code" : "50200A5",
    "display" : "Panel Control keypad (Infant warmer IW900)"
  },
  {
    "code" : "50200A6",
    "display" : "Infant Warmer Bassinet Side"
  },
  {
    "code" : "50200A7",
    "display" : "Infant Warmer Control Panel ( IW900)"
  },
  {
    "code" : "50200A8",
    "display" : "Infant Warmer Switch Rocker ( IW900)"
  },
  {
    "code" : "50200A9",
    "display" : "Infant Warmer Skin Sensor ( IW900)"
  },
  {
    "code" : "50201",
    "display" : "Transport Incubators"
  },
  {
    "code" : "50201A01",
    "display" : "Printed Circuit for IT 158"
  },
  {
    "code" : "50201A02",
    "display" : "Main Display Board"
  },
  {
    "code" : "50201A03",
    "display" : "Load Board Assemble Printed Cct"
  },
  {
    "code" : "50201A04",
    "display" : "Skin Temperature Probe"
  },
  {
    "code" : "50201A05",
    "display" : "Sleeve Iris"
  },
  {
    "code" : "50201A06",
    "display" : "Double Suppressor"
  },
  {
    "code" : "50201A07",
    "display" : "Air Damper"
  },
  {
    "code" : "50201A08",
    "display" : "Mattress"
  },
  {
    "code" : "50201A09",
    "display" : "Niple Rubber Foot 5/32"
  },
  {
    "code" : "50201A10",
    "display" : "Port Mount"
  },
  {
    "code" : "50201A11",
    "display" : "Stainless stell 1/8 x 1/4"
  },
  {
    "code" : "50204",
    "display" : "TABLE TOP AUTOCLAVE MACHINE (Small)"
  },
  {
    "code" : "50205",
    "display" : "BINOCULAR MICORSCOPE"
  },
  {
    "code" : "50207",
    "display" : "UMEC12, 12.1 NON TOUCH SCREEN"
  },
  {
    "code" : "50208",
    "display" : "BENEFUSION VP5 EX POWER CORD"
  },
  {
    "code" : "5021",
    "display" : "Spatula Stainless Steel"
  },
  {
    "code" : "50210",
    "display" : "BENEFUSION SP5 EX POWER CORD"
  },
  {
    "code" : "50211",
    "display" : "MULTI PUMP BRACKET"
  },
  {
    "code" : "50212",
    "display" : "BENEHERAT D3 DEFIBRILLATOR/MONITOR"
  },
  {
    "code" : "50213",
    "display" : "BENEHEART C2 AUTOMATED"
  },
  {
    "code" : "50216",
    "display" : "Slow Speed Hand Piece"
  },
  {
    "code" : "50217",
    "display" : "Latch on Contra Angle Slow HandPiece"
  },
  {
    "code" : "50218",
    "display" : "Ultrasonic Scalar Inserts"
  },
  {
    "code" : "50219",
    "display" : "Straight Hand Piece for Surgery"
  },
  {
    "code" : "50219A",
    "display" : "Spray Handpiece Nozzle"
  },
  {
    "code" : "50220",
    "display" : "Apex Meter"
  },
  {
    "code" : "50221",
    "display" : "X-Ray Viewer"
  },
  {
    "code" : "50222",
    "display" : "Portable Suction Unit for Surgery"
  },
  {
    "code" : "50222A21",
    "display" : "Auto clavable jar set"
  },
  {
    "code" : "50222A22",
    "display" : "Suction tube 180cm"
  },
  {
    "code" : "50222A23",
    "display" : "Tube connector"
  },
  {
    "code" : "50222A24",
    "display" : "Filter - DF-760C Doctors Friend"
  },
  {
    "code" : "50222A25",
    "display" : "Piston Vaccum Pump"
  },
  {
    "code" : "50222A26",
    "display" : "Plastic Suction Bottle(complete set)"
  },
  {
    "code" : "50222A27",
    "display" : "oiless Pump"
  },
  {
    "code" : "50222A28",
    "display" : "Tube  connectors from Bottle to Machine"
  },
  {
    "code" : "50222A29",
    "display" : "Filter - Hospivac400"
  },
  {
    "code" : "50223",
    "display" : "Acrylic Trimmer"
  },
  {
    "code" : "50224",
    "display" : "Model Trimmer D/E#23"
  },
  {
    "code" : "50225",
    "display" : "Labor Mat (Water Bath)"
  },
  {
    "code" : "50226",
    "display" : "Pindex Laser Machine"
  },
  {
    "code" : "50227",
    "display" : "Triad Light Curing Unit"
  },
  {
    "code" : "50228",
    "display" : "Aqua Pressure Pot"
  },
  {
    "code" : "50230",
    "display" : "Hand Pieces (Stryker : NKH1038)"
  },
  {
    "code" : "50231",
    "display" : "Hand Pieces (Stryker : NKC 1010)"
  },
  {
    "code" : "50232",
    "display" : "Sagital Saw (Stryker)"
  },
  {
    "code" : "50232A01",
    "display" : "Sagittal blade SG-1"
  },
  {
    "code" : "50232A02",
    "display" : "Sagittal blade SG-2"
  },
  {
    "code" : "50233",
    "display" : "Denture Processing Tank"
  },
  {
    "code" : "50234",
    "display" : "Dental Officers Stool"
  },
  {
    "code" : "50235",
    "display" : "Oscillating Saw"
  },
  {
    "code" : "50235A01",
    "display" : "Oscillating blades SGO-1"
  },
  {
    "code" : "50235A02",
    "display" : "Oscillating blades SGO-2"
  },
  {
    "code" : "50235A03",
    "display" : "Oscillating blades SGO-3"
  },
  {
    "code" : "50235A04",
    "display" : "Oscillating blades SGO-4"
  },
  {
    "code" : "50235A05",
    "display" : "Oscillating blades SGO-5"
  },
  {
    "code" : "50235A06",
    "display" : "Oscillating blades SGO-6"
  },
  {
    "code" : "50236",
    "display" : "Reciprocating Saw"
  },
  {
    "code" : "50236A01",
    "display" : "Reciprocating blades SGR-1"
  },
  {
    "code" : "50236A02",
    "display" : "Reciprocating blades SGR-2"
  },
  {
    "code" : "50236A03",
    "display" : "Reciprocating blades SGR-3"
  },
  {
    "code" : "50237",
    "display" : "Model Duplication Machine"
  },
  {
    "code" : "50238",
    "display" : "Ultrasonic Scalar"
  },
  {
    "code" : "50238A",
    "display" : "Main Board"
  },
  {
    "code" : "50238A1",
    "display" : "Foot Control/Foot Switch"
  },
  {
    "code" : "50238A10",
    "display" : "Tubings with its connectors (sets)"
  },
  {
    "code" : "50238A2",
    "display" : "AC Power Cord Set"
  },
  {
    "code" : "50238A3",
    "display" : "PU Water Tubing"
  },
  {
    "code" : "50238A4",
    "display" : "ART IF-50 streamline Universal Plastic Handle Internal Flow Insert"
  },
  {
    "code" : "50238A5",
    "display" : "ART P-10 Straight angle universal Metal External Flow Insert"
  },
  {
    "code" : "50238A6",
    "display" : "Water Hose quick/Disconnect Assembly"
  },
  {
    "code" : "50238A7",
    "display" : "Power Switch"
  },
  {
    "code" : "50238A8",
    "display" : "Front Panel"
  },
  {
    "code" : "50238A9",
    "display" : "Solenoid valve (water)"
  },
  {
    "code" : "50239",
    "display" : "Digital Detector and Detector Printer"
  },
  {
    "code" : "50240",
    "display" : "High Speed Hand Piece"
  },
  {
    "code" : "50241",
    "display" : "Polishing Head for Slow C/A Hand Piece"
  },
  {
    "code" : "50242",
    "display" : "Lathe Machine"
  },
  {
    "code" : "50243",
    "display" : "Dental Spare Parts: PC-270"
  },
  {
    "code" : "50244",
    "display" : "Dental Spare Parts ; PC-2740"
  },
  {
    "code" : "50245",
    "display" : "Dental Spare Parts; PC-2720-BF"
  },
  {
    "code" : "50246",
    "display" : "Dental Spare Parts ; PC-2720-HR"
  },
  {
    "code" : "50247",
    "display" : "Dental Spare Parts ; PC-2790"
  },
  {
    "code" : "50248",
    "display" : "Pressure Regulator (0.25MPA)"
  },
  {
    "code" : "50249",
    "display" : "Vaccum Regulator (-0.04MPA)"
  },
  {
    "code" : "50250",
    "display" : "Compressor Unit"
  },
  {
    "code" : "50251",
    "display" : "PC for DRY PRO PRINTER 873"
  },
  {
    "code" : "50251A1",
    "display" : "Main Board Drypro 873"
  },
  {
    "code" : "50252",
    "display" : "Surgical Head Light"
  },
  {
    "code" : "50253",
    "display" : "Enscopy Scopes"
  },
  {
    "code" : "50254",
    "display" : "Orthopantomagram (OPG) Machine"
  },
  {
    "code" : "50254A",
    "display" : "Lan card (SP for OPG Machine)"
  },
  {
    "code" : "50255",
    "display" : "Electroencephalogram Machine"
  },
  {
    "code" : "50255A",
    "display" : "Dell Optiplex 7480 all-in one pc"
  },
  {
    "code" : "50255A01",
    "display" : "Neuvo System & Amplifier Kit"
  },
  {
    "code" : "50256",
    "display" : "Bronchoscope Machine"
  },
  {
    "code" : "50256A",
    "display" : "Hopkins straight forward telescope 0 dg (SP for rigid bronchoscope)"
  },
  {
    "code" : "50257",
    "display" : "Ultrasound Machine"
  },
  {
    "code" : "50257A",
    "display" : "Ultrasonic Transducer"
  },
  {
    "code" : "50257A1",
    "display" : "Convex Probe"
  },
  {
    "code" : "50257A10",
    "display" : "Convex Probe (Ultrasound Samsung R3)"
  },
  {
    "code" : "50257A11",
    "display" : "Monitor LCD SAR3"
  },
  {
    "code" : "50257A12",
    "display" : "TV Probe"
  },
  {
    "code" : "50257A2",
    "display" : "4.7 L5-12/60 Linear probe"
  },
  {
    "code" : "50257A3",
    "display" : "Fan Bracket (Ultrasound Samsung R3)"
  },
  {
    "code" : "50257A4",
    "display" : "LCD (Ultrasound Samsung R3)"
  },
  {
    "code" : "50257A5",
    "display" : "PC Module (Ultrasound Samsung R3)"
  },
  {
    "code" : "50257A6",
    "display" : "Control Panel (Ultrasound Samsung R3)"
  },
  {
    "code" : "50257A7",
    "display" : "Keypad Keys (Ultrasound Samsung R3)"
  },
  {
    "code" : "50257A8",
    "display" : "PSA Port(Ultrasound Samsung R3)"
  },
  {
    "code" : "50257A9",
    "display" : "Power Supply Unit (Ultrasound Samsung R3)"
  },
  {
    "code" : "50258",
    "display" : "Lithotripter Machine"
  },
  {
    "code" : "50258A",
    "display" : "Power supply smt monitor 24v 20090485 (SP for lithotripter)"
  },
  {
    "code" : "50258A1",
    "display" : "SLX F2 CARC MX Main Controller"
  },
  {
    "code" : "50258A2",
    "display" : "Coupling Cushion CPL. SLX-F2"
  },
  {
    "code" : "50258A21",
    "display" : "Button Emergency halt"
  },
  {
    "code" : "50258A22",
    "display" : "Helix Cable Emergency Haltslx-f2"
  },
  {
    "code" : "50258A3",
    "display" : "Cable Degassing Valve SLK2"
  },
  {
    "code" : "50259",
    "display" : "Anaesthetic Machine"
  },
  {
    "code" : "50259A",
    "display" : "Vaporise Manifold seals"
  },
  {
    "code" : "50259A1",
    "display" : "Complete Expiratory Valve"
  },
  {
    "code" : "50259A10",
    "display" : "Bellows"
  },
  {
    "code" : "50259A2",
    "display" : "Oxygen Sensor"
  },
  {
    "code" : "50259A3",
    "display" : "Oxygen Sensor Cable"
  },
  {
    "code" : "50259A4",
    "display" : "CO2 Absorber Seal"
  },
  {
    "code" : "50259A5",
    "display" : "Complete1 year maintenance kits"
  },
  {
    "code" : "50259A6",
    "display" : "Complete Breathing System"
  },
  {
    "code" : "50259A7",
    "display" : "Batteries"
  },
  {
    "code" : "50259A8",
    "display" : "Medical Air Hose with connectors"
  },
  {
    "code" : "50259A9",
    "display" : "Oxygen Hose with connectors"
  },
  {
    "code" : "50260",
    "display" : "Mammography Machine"
  },
  {
    "code" : "50260A",
    "display" : "Mammo Motor Set - Ganoray"
  },
  {
    "code" : "50261",
    "display" : "Digital Floor Mounted X-ray Machine"
  },
  {
    "code" : "50262",
    "display" : "AUTOMATIC VOLTAGE SWITCH"
  },
  {
    "code" : "50263",
    "display" : "Portable Digital X-ray machine"
  },
  {
    "code" : "50263A",
    "display" : "APC Easy UPS On-Line SRV 300VA & with wheel"
  },
  {
    "code" : "50264",
    "display" : "Dry Pro 873"
  },
  {
    "code" : "50264A",
    "display" : "Main Board"
  },
  {
    "code" : "50264A1",
    "display" : "Mech CTL Board"
  },
  {
    "code" : "50264A2",
    "display" : "H-DRV Board"
  },
  {
    "code" : "50264A3",
    "display" : "Filter"
  },
  {
    "code" : "50264A4",
    "display" : "CF Assy"
  },
  {
    "code" : "50265",
    "display" : "Fixed X-Ray Machine"
  },
  {
    "code" : "50265A",
    "display" : "Complete Collimator Assembly"
  },
  {
    "code" : "50267",
    "display" : "Xpert Flex Cardio Physiomonitoring System"
  },
  {
    "code" : "50268",
    "display" : "Opto-Scope"
  },
  {
    "code" : "50268A",
    "display" : "OPTO-Scope - accessories"
  },
  {
    "code" : "50269",
    "display" : "Fanem Warmer"
  },
  {
    "code" : "50269A",
    "display" : "Air Filter Incubator"
  },
  {
    "code" : "50269A1",
    "display" : "Temperature Sensor"
  },
  {
    "code" : "50269A2",
    "display" : "Warmer PCB"
  },
  {
    "code" : "50269A3",
    "display" : "Control PCB"
  },
  {
    "code" : "5027",
    "display" : "Radiography Film, Dry Film 35 x 43 SD-Q [Konica Drypro]"
  },
  {
    "code" : "50270",
    "display" : "GE Ventilator"
  },
  {
    "code" : "50270A",
    "display" : "Tube Support Ventilator"
  },
  {
    "code" : "50270A1",
    "display" : "D-Fend Pro and Water Trap"
  },
  {
    "code" : "50270A10",
    "display" : "Pro-Nebulizer Aerogen"
  },
  {
    "code" : "50270A11",
    "display" : "Exhalationb Valve Heater"
  },
  {
    "code" : "50270A12",
    "display" : "Intergrated PCB to NEBEFRU Cable"
  },
  {
    "code" : "50270A13",
    "display" : "Expiratory Cover"
  },
  {
    "code" : "50270A14",
    "display" : "Communication Cables"
  },
  {
    "code" : "50270A15",
    "display" : "Data Cables"
  },
  {
    "code" : "50270A16",
    "display" : "XDCR Flow 0-30 c/mm"
  },
  {
    "code" : "50270A17",
    "display" : "Fitter Cap"
  },
  {
    "code" : "50270A18",
    "display" : "Resusitator Mask"
  },
  {
    "code" : "50270A19",
    "display" : "Dovetail Accessories Track"
  },
  {
    "code" : "50270A2",
    "display" : "Bracket"
  },
  {
    "code" : "50270A20",
    "display" : "Bracket"
  },
  {
    "code" : "50270A21",
    "display" : "Data Transfer Cable"
  },
  {
    "code" : "50270A22",
    "display" : "Oxygen Sensor"
  },
  {
    "code" : "50270A23",
    "display" : "NAI: 1505-5604-000 Cable"
  },
  {
    "code" : "50270A24",
    "display" : "M1188723 Cable"
  },
  {
    "code" : "50270A25",
    "display" : "M1236496 Cable"
  },
  {
    "code" : "50270A26",
    "display" : "Ventilator Articulated Arm"
  },
  {
    "code" : "50270A27",
    "display" : "IV Pole Assy"
  },
  {
    "code" : "50270A3",
    "display" : "Exhalation Valve Heater"
  },
  {
    "code" : "50270A4",
    "display" : "Assy-MSN, EXH Valve Kit"
  },
  {
    "code" : "50270A5",
    "display" : "Inspiratory Safety Guard"
  },
  {
    "code" : "50270A6",
    "display" : "Nebulizer Assy, Kit"
  },
  {
    "code" : "50270A7",
    "display" : "Adjustable Mounting Rail and Adaptor"
  },
  {
    "code" : "50270A8",
    "display" : "Respiratory Module"
  },
  {
    "code" : "50270A9",
    "display" : "Respiratory AIM"
  },
  {
    "code" : "50271",
    "display" : "AIRVO 2"
  },
  {
    "code" : "50272",
    "display" : "Slow Hand Piece Motor"
  },
  {
    "code" : "50273",
    "display" : "Examination Light"
  },
  {
    "code" : "50274",
    "display" : "Thermal Scanner"
  },
  {
    "code" : "50275",
    "display" : "Flowmeter Splitter"
  },
  {
    "code" : "50276",
    "display" : "Handheld Ultrasound"
  },
  {
    "code" : "50276A",
    "display" : "AC Adaptor"
  },
  {
    "code" : "50276A1",
    "display" : "Extended Battery Pack"
  },
  {
    "code" : "50277",
    "display" : "ICP Monitor"
  },
  {
    "code" : "50278",
    "display" : "Oxygen Regulator"
  },
  {
    "code" : "50278A",
    "display" : "Pressure Oxygen Regulator"
  },
  {
    "code" : "50279",
    "display" : "Air Hand Wheel"
  },
  {
    "code" : "5028",
    "display" : "Radiography Film, Dry Film 10 X 12 SD-Q [Konica Drypro]"
  },
  {
    "code" : "50280",
    "display" : "Oxygen HandWheel"
  },
  {
    "code" : "50281",
    "display" : "Lab Machine"
  },
  {
    "code" : "50281A",
    "display" : "Haier Tray"
  },
  {
    "code" : "50282",
    "display" : "Twin-O-Vac"
  },
  {
    "code" : "50282A",
    "display" : "Spare Trap Jar 400mL"
  },
  {
    "code" : "50283",
    "display" : "Rotation Motor"
  },
  {
    "code" : "50284",
    "display" : "Elevation Motor"
  },
  {
    "code" : "50285",
    "display" : "Charger Stand"
  },
  {
    "code" : "50286",
    "display" : "Pulse Oximeter Casing"
  },
  {
    "code" : "50287",
    "display" : "UPS"
  },
  {
    "code" : "50288",
    "display" : "Light Bulb"
  },
  {
    "code" : "50289",
    "display" : "Surgical Handpiece"
  },
  {
    "code" : "50289A01",
    "display" : "Dental Surgical handpiece & Micro-saw"
  },
  {
    "code" : "5029",
    "display" : "Radiography Film, Dry Film 8 X 10 SD-Q [Konica Drypro]"
  },
  {
    "code" : "50290",
    "display" : "Concentrator"
  },
  {
    "code" : "50290A",
    "display" : "Concentrator Compressor"
  },
  {
    "code" : "50291",
    "display" : "CPAP"
  },
  {
    "code" : "50292",
    "display" : "Laboratory Scale"
  },
  {
    "code" : "50293",
    "display" : "Examination Couch"
  },
  {
    "code" : "50294",
    "display" : "Dental Handpiece"
  },
  {
    "code" : "50294A",
    "display" : "Handpiece Turbine"
  },
  {
    "code" : "50295",
    "display" : "Transformer"
  },
  {
    "code" : "50296",
    "display" : "Rechargeable battery (6V)"
  },
  {
    "code" : "50297",
    "display" : "SLEEE Microtome"
  },
  {
    "code" : "50297A",
    "display" : "SLEEE Dicing Handle"
  },
  {
    "code" : "50298",
    "display" : "Dark Room Indicator Light"
  },
  {
    "code" : "50299",
    "display" : "Heater Wire"
  },
  {
    "code" : "5030",
    "display" : "Konica Laser Image 14x17"
  },
  {
    "code" : "50300",
    "display" : "Temperature Sensor"
  },
  {
    "code" : "50301",
    "display" : "NIBP Straight Connector"
  },
  {
    "code" : "50302",
    "display" : "GE Portable DR"
  },
  {
    "code" : "50302A",
    "display" : "DR Battery Pack"
  },
  {
    "code" : "50302A1",
    "display" : "Rechargeable Lithium Ion Battery"
  },
  {
    "code" : "50302A10",
    "display" : "FRU Power Module"
  },
  {
    "code" : "50302A11",
    "display" : "Power Sonic Battery Pack Assembly"
  },
  {
    "code" : "50302A12",
    "display" : "Battery Lithium CR2032 3V with cable"
  },
  {
    "code" : "50302A13",
    "display" : "GE Portable DR Detector"
  },
  {
    "code" : "50302A14",
    "display" : "Power Adaptor"
  },
  {
    "code" : "50302A2",
    "display" : "PC Unit"
  },
  {
    "code" : "50302A3",
    "display" : "PC Monitor"
  },
  {
    "code" : "50302A4",
    "display" : "DR HDMI Cables"
  },
  {
    "code" : "50302A5",
    "display" : "Communication Cables"
  },
  {
    "code" : "50302A6",
    "display" : "VGA Cable"
  },
  {
    "code" : "50302A7",
    "display" : "Detector Holder"
  },
  {
    "code" : "50302A8",
    "display" : "Battery Charger for Donated DR"
  },
  {
    "code" : "50302A9",
    "display" : "PC CPU Unit (HP for DOnated DR)"
  },
  {
    "code" : "50303",
    "display" : "ZOLL Ventilator"
  },
  {
    "code" : "50303A",
    "display" : "ZOLL Ventilator Filter Disk"
  },
  {
    "code" : "50303A1",
    "display" : "ZOLL Ventilator Filter Foam"
  },
  {
    "code" : "50303A2",
    "display" : "Medical Hose Assembly"
  },
  {
    "code" : "50304",
    "display" : "Fanem Incubator"
  },
  {
    "code" : "50304A",
    "display" : "Incubator Shield"
  },
  {
    "code" : "50304A1",
    "display" : "Incubator Gasket"
  },
  {
    "code" : "50304A10",
    "display" : "Incubator Motors"
  },
  {
    "code" : "50304A11",
    "display" : "Incubator Spacers"
  },
  {
    "code" : "50304A12",
    "display" : "Incubator Fuses"
  },
  {
    "code" : "50304A13",
    "display" : "Incubator Motor Brackets"
  },
  {
    "code" : "50304A14",
    "display" : "Incubator Air Shields"
  },
  {
    "code" : "50304A15",
    "display" : "Incubator Ground Wheels"
  },
  {
    "code" : "50304A16",
    "display" : "Incubator Power Cable"
  },
  {
    "code" : "50304A17",
    "display" : "Incubator Warmer Sensors"
  },
  {
    "code" : "50304A2",
    "display" : "Incubator Fuse Holder"
  },
  {
    "code" : "50304A3",
    "display" : "Incubator Door Latch"
  },
  {
    "code" : "50304A4",
    "display" : "Incubator Door Hintch"
  },
  {
    "code" : "50304A5",
    "display" : "Incubator Motor Support Brackets"
  },
  {
    "code" : "50304A6",
    "display" : "Incubator Vent Latch"
  },
  {
    "code" : "50304A7",
    "display" : "Incubator Sealings"
  },
  {
    "code" : "50304A8",
    "display" : "Incubator Sensors"
  },
  {
    "code" : "50304A9",
    "display" : "Incubator Switch Rockets"
  },
  {
    "code" : "50305",
    "display" : "Localizer Sample probe Assy"
  },
  {
    "code" : "50306",
    "display" : "MR Degasser (FRU)"
  },
  {
    "code" : "50307",
    "display" : "Syringe Pump (HXT901A) Syadri"
  },
  {
    "code" : "50307A",
    "display" : "Collimator Assembly (Shimadzu)"
  },
  {
    "code" : "50308",
    "display" : "Portable X-Ray"
  },
  {
    "code" : "50308A",
    "display" : "Invertor Board"
  },
  {
    "code" : "50308A1",
    "display" : "Nexus Board"
  },
  {
    "code" : "50308A2",
    "display" : "X-Cont Board"
  },
  {
    "code" : "50308A3",
    "display" : "Power Input Board"
  },
  {
    "code" : "50308A4",
    "display" : "Power Convertor Board"
  },
  {
    "code" : "50308A5",
    "display" : "Power Switch"
  },
  {
    "code" : "50308A6",
    "display" : "Plastic Collimator Movement Knob"
  },
  {
    "code" : "50308A7",
    "display" : "Exposure Switch"
  },
  {
    "code" : "50308A8",
    "display" : "Collimator Electric Magnet"
  },
  {
    "code" : "50309",
    "display" : "Dental X-Ray Machine"
  },
  {
    "code" : "50310",
    "display" : "Mount E-Cylinder Basket"
  },
  {
    "code" : "50311",
    "display" : "Double Arm Rotary Pendent"
  },
  {
    "code" : "50312",
    "display" : "VSM Stand"
  },
  {
    "code" : "50313",
    "display" : "Bio-Safety Cabinet Machine"
  },
  {
    "code" : "50313A01",
    "display" : "Main Filter, Mildar MD(GS)"
  },
  {
    "code" : "50313A02",
    "display" : "Exhaust Filter, MGA"
  },
  {
    "code" : "50314",
    "display" : "Proteus Relief"
  },
  {
    "code" : "50315",
    "display" : "Hematology Analyzer Service Kits"
  },
  {
    "code" : "50316",
    "display" : "BS-800 ANALYSER"
  },
  {
    "code" : "50316A2",
    "display" : "BS-800 POWER SUPPLY BOARD"
  },
  {
    "code" : "50317",
    "display" : "BS-2000 ANALYSER"
  },
  {
    "code" : "50317A2",
    "display" : "BS-2000 OPTICAL MODEL"
  },
  {
    "code" : "50318A",
    "display" : "Micro Speed Uni"
  },
  {
    "code" : "50318A2",
    "display" : "GB757R HI-Line XS Handpiece Angled II"
  },
  {
    "code" : "50318A21",
    "display" : "GB758R HI-Line XS Handpiece Angled III"
  },
  {
    "code" : "50319",
    "display" : "Transport Infant Incubator Model: Fanem"
  },
  {
    "code" : "50319A21",
    "display" : "RECHARGEABLE BATTERY 12V 24 AH"
  },
  {
    "code" : "50319A210",
    "display" : "FUSE HOLDER SOCKET"
  },
  {
    "code" : "50319A211",
    "display" : "EXTINGUISHABLE FOAM MATTRESS WITH STRAPS"
  },
  {
    "code" : "50319A212",
    "display" : "MOISTURE FOAM"
  },
  {
    "code" : "50319A213",
    "display" : "AIR SENSOR SEALING RING"
  },
  {
    "code" : "50319A214",
    "display" : "O2 INLET SEALING RING"
  },
  {
    "code" : "50319A215",
    "display" : "BASE SEALING MOUNT"
  },
  {
    "code" : "50319A216",
    "display" : "LACK OF VENTILATOR SENSOR SET"
  },
  {
    "code" : "50319A217",
    "display" : "AIR SENSOR AND SAFETY SET"
  },
  {
    "code" : "50319A218",
    "display" : "FAN CLIP"
  },
  {
    "code" : "50319A219",
    "display" : "MOTOR SEALING LABEL"
  },
  {
    "code" : "50319A22",
    "display" : "WHITE SILICONE DOUBLE AIR DAMPER"
  },
  {
    "code" : "50319A220",
    "display" : "MOTOR FASTENING RING"
  },
  {
    "code" : "50319A221",
    "display" : "12 V MOTOR KIT IT 158"
  },
  {
    "code" : "50319A222",
    "display" : "MOTOR SUPPORT"
  },
  {
    "code" : "50319A223",
    "display" : "FAN SPACER"
  },
  {
    "code" : "50319A224",
    "display" : "MOTOR GUARD"
  },
  {
    "code" : "50319A225",
    "display" : "FILTER KIT 158 TS"
  },
  {
    "code" : "50319A226",
    "display" : "ACCESS PANEL CENTRAL HINGE WITH MOUNTING SCREWS"
  },
  {
    "code" : "50319A227",
    "display" : "ELASTIC HANDLE FOR DOUBLE WALL"
  },
  {
    "code" : "50319A228",
    "display" : "PORT MOUNT"
  },
  {
    "code" : "50319A229",
    "display" : "HINDGE SUPPORT"
  },
  {
    "code" : "50319A23",
    "display" : "SWIVEL CASTER WITH BRAKE"
  },
  {
    "code" : "50319A230",
    "display" : "ATOXIC PVC MOUNT FOR SIDE PANEL AND FRONT PANEL"
  },
  {
    "code" : "50319A231",
    "display" : "ACCESS PANEL LATCH SET COMPLETE"
  },
  {
    "code" : "50319A232",
    "display" : "EXTERNAL 12V POWER SUPPLY CORD"
  },
  {
    "code" : "50319A233",
    "display" : "Power Transformer 12V + 12V"
  },
  {
    "code" : "50319A234",
    "display" : "Power Supply Board"
  },
  {
    "code" : "50319A24",
    "display" : "PRINTED CIRCUIT BOARD FOR KEYPAD FOR IT158TS WITH SKIN SENSO"
  },
  {
    "code" : "50319A25",
    "display" : "HEAT RESISTANCE SET COMPLETE ASSEMBLY"
  },
  {
    "code" : "50319A26",
    "display" : "ON OFF SWITCH"
  },
  {
    "code" : "50319A27",
    "display" : "FUSE HOLDER 220 VOLTS"
  },
  {
    "code" : "50319A28",
    "display" : "FUSE HOLDER SOCKET 2CM FOR 220 VOLTS"
  },
  {
    "code" : "50319A29",
    "display" : "GLASS FUSE 2A 220V"
  },
  {
    "code" : "50320",
    "display" : "SIDE TRAY"
  },
  {
    "code" : "50321",
    "display" : "reverse osmosis"
  },
  {
    "code" : "50321A21",
    "display" : "Mains Distributor Board Aquawtu"
  },
  {
    "code" : "50321A22",
    "display" : "Microprocessor Unit Wo Display Aquawtu"
  },
  {
    "code" : "50321A23",
    "display" : "Ring Magnet Hard Ferrite"
  },
  {
    "code" : "50321A24",
    "display" : "Rotary Vane Pump 250L Version Aquawtu"
  },
  {
    "code" : "50321A25",
    "display" : "Curved Tooth Plug-in Coupling Aquawtu"
  },
  {
    "code" : "50322",
    "display" : "diathermy unit"
  },
  {
    "code" : "50322A21",
    "display" : "Display panel with keypad sticker"
  },
  {
    "code" : "50322A22",
    "display" : "Front Bezel"
  },
  {
    "code" : "50322A23",
    "display" : "Ready plug assembly with cable"
  },
  {
    "code" : "50323",
    "display" : "cassette reader, model: regius 110"
  },
  {
    "code" : "50323A21",
    "display" : "MDU Board"
  },
  {
    "code" : "50323A22",
    "display" : "Photo Sensor 1"
  },
  {
    "code" : "50323A23",
    "display" : "Photo Sensor 2"
  },
  {
    "code" : "50323A24",
    "display" : "Optical Unit"
  },
  {
    "code" : "50324",
    "display" : "Portable Digital radiography (DR)"
  },
  {
    "code" : "50324A21",
    "display" : "XCONT-2008X Assy"
  },
  {
    "code" : "50325",
    "display" : "Fluid Warming Plate"
  },
  {
    "code" : "50326",
    "display" : "Digital x-ray machine"
  },
  {
    "code" : "50326A21",
    "display" : "R-20J Cross line Indicating Plate"
  },
  {
    "code" : "50326A22",
    "display" : "Grid Assy"
  },
  {
    "code" : "50327",
    "display" : "Transcutaneous Bilirubinometer"
  },
  {
    "code" : "50328",
    "display" : "CTG machine"
  },
  {
    "code" : "50329",
    "display" : "cassette reader system Model: regius sigma 2"
  },
  {
    "code" : "50329A21",
    "display" : "Sigma CR Main Board"
  },
  {
    "code" : "50329A22",
    "display" : "Back up Hard drive"
  },
  {
    "code" : "50330",
    "display" : "table top speed centrifuge"
  },
  {
    "code" : "50330A21",
    "display" : "Display board"
  },
  {
    "code" : "50330A22",
    "display" : "Power supply board"
  },
  {
    "code" : "50331",
    "display" : "Endocrinology Analyser"
  },
  {
    "code" : "50331A21",
    "display" : "PCB ECPU 550 ASSY"
  },
  {
    "code" : "50331A22",
    "display" : "PCB DO1A"
  },
  {
    "code" : "50331A23",
    "display" : "PCB ASSY EMOT 300"
  },
  {
    "code" : "50331A24",
    "display" : "PCB ASSY EIO3(rep only)"
  },
  {
    "code" : "50331A25",
    "display" : "Gripper Mechanism"
  },
  {
    "code" : "50331A26",
    "display" : "carrier Z Assy"
  },
  {
    "code" : "50332",
    "display" : "Diagnostic DN PACS Computer  - HP Z Workstation"
  },
  {
    "code" : "50333",
    "display" : "Diagnostic Medical Monitor - LG 32HL12D-B - CWMREP5"
  },
  {
    "code" : "50334",
    "display" : "RIS/PACS WS Monitor - LG 27BL650C-B-CWMREP5"
  },
  {
    "code" : "50335",
    "display" : "hyperbaric chamber"
  },
  {
    "code" : "50335A01",
    "display" : "BIBS Mask breathing units"
  },
  {
    "code" : "50336",
    "display" : "Oxygen Flowmeter - HF 70LPM"
  },
  {
    "code" : "50337",
    "display" : "Reverse Osmosis"
  },
  {
    "code" : "50337A11",
    "display" : "CHECK VALVE VR3"
  },
  {
    "code" : "50337A110",
    "display" : "Mains Distributor Board Aquawtu"
  },
  {
    "code" : "50337A111",
    "display" : "Microprocessor Unit Wo Display Aquawtu"
  },
  {
    "code" : "50337A112",
    "display" : "Ring Magnet Hard Ferrite"
  },
  {
    "code" : "50337A113",
    "display" : "Rotary Vane Pump 250L Version Aquawtu"
  },
  {
    "code" : "50337A114",
    "display" : "Curved Tooth Plug-in Coupling Aquawtu"
  },
  {
    "code" : "50337A115",
    "display" : "Ultra-Filter CF-609N"
  },
  {
    "code" : "50337A116",
    "display" : "Filter Membrance"
  },
  {
    "code" : "50337A117",
    "display" : "Solenoid Valve"
  },
  {
    "code" : "50337A118",
    "display" : "Motor Pump"
  },
  {
    "code" : "50337A119",
    "display" : "Pressure Gauge - RO"
  },
  {
    "code" : "50337A12",
    "display" : "ROTARY VANE PUMP"
  },
  {
    "code" : "50337A120",
    "display" : "F/M Connector"
  },
  {
    "code" : "50337A122",
    "display" : "BI Directional valve"
  },
  {
    "code" : "50337A123",
    "display" : "Control Panel"
  },
  {
    "code" : "50337A124",
    "display" : "Floater"
  },
  {
    "code" : "50337A125",
    "display" : "Connector Kit"
  },
  {
    "code" : "50337A126",
    "display" : "Carbon Filter"
  },
  {
    "code" : "50337A127",
    "display" : "Membrane"
  },
  {
    "code" : "50337A128",
    "display" : "Carbon Block/Filter for Aqua Cleer SDS MD-EVO"
  },
  {
    "code" : "50337A13",
    "display" : "FLOW METER"
  },
  {
    "code" : "50337A14",
    "display" : "CURVED TOOTH PLUG-IN COUPLING"
  },
  {
    "code" : "50337A15",
    "display" : "SOLENOID VALVE"
  },
  {
    "code" : "50337A16",
    "display" : "CHECK VALVE VR2"
  },
  {
    "code" : "50337A17",
    "display" : "LEVEL MEASURING ROD"
  },
  {
    "code" : "50337A18",
    "display" : "UV-LAMP"
  },
  {
    "code" : "50337A19",
    "display" : "SILICA TUBE"
  },
  {
    "code" : "50338",
    "display" : "Haemodialysis machine"
  },
  {
    "code" : "50338A11",
    "display" : "Maint KIT WITHOUT OPTIONS 4008"
  },
  {
    "code" : "50338A110",
    "display" : "BUBBLECATCHERHOLDER 22 MM W.SENS4008SV10"
  },
  {
    "code" : "50338A111",
    "display" : "GRIP DISC SET 4008B/H/S/HDF/4008S V10"
  },
  {
    "code" : "50338A112",
    "display" : "DOOR 22MM BUBBLE C.HOLDER 4008SV10"
  },
  {
    "code" : "50338A113",
    "display" : "DOOR FOR BLOOD PUMP/SN PUMP 4008SV10"
  },
  {
    "code" : "50338A114",
    "display" : "STATOR FOR BLOOD PUMP 4008SV10"
  },
  {
    "code" : "50338A115",
    "display" : "ULTRAFILTRATION PUMP 4008B/H/S/S V10"
  },
  {
    "code" : "50338A12",
    "display" : "FILTER 7.0/7.0MM 265µM 4008/5008 (BAG OF 10)"
  },
  {
    "code" : "50338A13",
    "display" : "UNIVERSAL MEMBRANE PUMP"
  },
  {
    "code" : "50338A14",
    "display" : "GEAR PUMP PPS COMPLETE 4008 5008 6008"
  },
  {
    "code" : "50338A15",
    "display" : "DEGASS.PUMP MOTOR W.PLUG 4008/4008S V10"
  },
  {
    "code" : "50338A16",
    "display" : "FLOW PUMP MOTOR WITH PLUG 4008E"
  },
  {
    "code" : "50338A17",
    "display" : "FILTER FOR SUCTION TUBE 4008 5008 6008 ( BAG OF 10)"
  },
  {
    "code" : "50338A18",
    "display" : "CONCENTRATE SUCTION TUBE RED 4008SV10"
  },
  {
    "code" : "50338A19",
    "display" : "BICARBONATE SUCTION TUBE BLUE 4008SV10"
  },
  {
    "code" : "50339",
    "display" : "centrifuge; Model: BKC-TL6II"
  },
  {
    "code" : "50339A11",
    "display" : "LCD Display"
  },
  {
    "code" : "50339A12",
    "display" : "Locking Mechanism"
  },
  {
    "code" : "50339A13",
    "display" : "Bucket"
  },
  {
    "code" : "50340",
    "display" : "low speed centrifuge"
  },
  {
    "code" : "50340A21",
    "display" : "Single phase induction motor"
  },
  {
    "code" : "50340A22",
    "display" : "Tube holder + Drum cover"
  },
  {
    "code" : "50341",
    "display" : "Sphygmanometer"
  },
  {
    "code" : "50341A21",
    "display" : "Male Tubing Connector"
  },
  {
    "code" : "50341A22",
    "display" : "Standard Adult Double Hose Nibp cuff"
  },
  {
    "code" : "50341A23",
    "display" : "Alternative Adult Double Tube Nibp cuff"
  },
  {
    "code" : "50341A24",
    "display" : "Child cuff double hose Nibp cuff"
  },
  {
    "code" : "50342",
    "display" : "Diagnotic Sets"
  },
  {
    "code" : "50342A21",
    "display" : "Complete Set"
  },
  {
    "code" : "50343",
    "display" : "Manual Suction Machine"
  },
  {
    "code" : "50343A21",
    "display" : "Complete set"
  },
  {
    "code" : "50344",
    "display" : "Automated Hematology Stainer"
  },
  {
    "code" : "50344A1",
    "display" : "Stainer Kit Giemsa"
  },
  {
    "code" : "50344A2",
    "display" : "Gram Stainer"
  },
  {
    "code" : "50344A3",
    "display" : "Stainer Gram Nicolle"
  },
  {
    "code" : "50344A4",
    "display" : "Stainer Fluo-Ral"
  },
  {
    "code" : "50344A5",
    "display" : "Kit Stainer Cold ZN"
  },
  {
    "code" : "50344A6",
    "display" : "Methylene Blue"
  },
  {
    "code" : "50344A7",
    "display" : "Stainer 555 kit"
  },
  {
    "code" : "50345",
    "display" : "*-80 degrees  Freezer"
  },
  {
    "code" : "50346",
    "display" : "Immunofuge Centrifuge"
  },
  {
    "code" : "50347",
    "display" : "Laboratory digital weighing scale"
  },
  {
    "code" : "50348",
    "display" : "Serum separator centrifuge"
  },
  {
    "code" : "50348A01",
    "display" : "Fixed Angle Rotor 12168 Tube Capacity 10ml"
  },
  {
    "code" : "50349",
    "display" : "Hot Plate"
  },
  {
    "code" : "50350",
    "display" : "Automated Urine Analyzer"
  },
  {
    "code" : "50350A1",
    "display" : "Reagent A 5Litre"
  },
  {
    "code" : "50350A2",
    "display" : "Reagent B 5Litre"
  },
  {
    "code" : "50350A3",
    "display" : "Cleanser 230ml"
  },
  {
    "code" : "50351",
    "display" : "Cryostat"
  },
  {
    "code" : "50352",
    "display" : "Refrigerated Centrifuge for Coagulation"
  },
  {
    "code" : "50353",
    "display" : "Automated Special Stainer (multi stains)H&E"
  },
  {
    "code" : "50354",
    "display" : "Solvent Recycler"
  },
  {
    "code" : "50355",
    "display" : "Microtome"
  },
  {
    "code" : "50356",
    "display" : "Solvent Recycler"
  },
  {
    "code" : "50357",
    "display" : "Dual Chamber Pacemaker + 2 Leads"
  },
  {
    "code" : "50358",
    "display" : "Treatment Trolley, Stainless Steel"
  },
  {
    "code" : "50359",
    "display" : "ADULT CHAERDAL"
  },
  {
    "code" : "50360",
    "display" : "Ophthalmoscope Paediatric"
  },
  {
    "code" : "50361",
    "display" : "Ultrasound Portable"
  },
  {
    "code" : "50362",
    "display" : "Stadiometer"
  },
  {
    "code" : "50363",
    "display" : "HUMIDIFIER RESPIRATOR"
  },
  {
    "code" : "50364",
    "display" : "Drug Trolley"
  },
  {
    "code" : "50365",
    "display" : "NIBP CUFF,ADULT (LONG)"
  },
  {
    "code" : "50366",
    "display" : "NIBP Cuff Reusable, Neonatal"
  },
  {
    "code" : "50367",
    "display" : "CONCENTRATOR HUMIDIFIER_7600-0"
  },
  {
    "code" : "50368",
    "display" : "ASSY-MSN, EXH VALVE REPL PARTS KIT"
  },
  {
    "code" : "50369",
    "display" : "Cool Spin"
  },
  {
    "code" : "50369A01",
    "display" : "Rotor Identification"
  },
  {
    "code" : "50370",
    "display" : "Manual Nebulizer"
  },
  {
    "code" : "50371",
    "display" : "EMERGENCY TROLLEY"
  },
  {
    "code" : "5047",
    "display" : "Determine HepBsAntigen SP 100T"
  },
  {
    "code" : "5048",
    "display" : "Determine HIV 1/2 SP 100T"
  },
  {
    "code" : "5049",
    "display" : "DT7D2543 - Determine Syphilis SP 100T"
  },
  {
    "code" : "5050",
    "display" : "Determine C. Buffer"
  },
  {
    "code" : "5052",
    "display" : "UNICEF - Safety Box for AD Syringes (Cardboard Box - White)"
  },
  {
    "code" : "5055",
    "display" : "Coverslip No. 1 22 x 22mm 1oz"
  },
  {
    "code" : "5056",
    "display" : "Leishman Stain 100g"
  },
  {
    "code" : "5060",
    "display" : "Mask, Surgical 3ply"
  },
  {
    "code" : "5064",
    "display" : "Mask, Respiration, Disposable"
  },
  {
    "code" : "5066",
    "display" : "Test Tube Glass 13 x 100mm Rimless"
  },
  {
    "code" : "5067",
    "display" : "Bio-Bottle Blue Top Bottle Only"
  },
  {
    "code" : "5069",
    "display" : "Economy Counters 8 Key"
  },
  {
    "code" : "5070",
    "display" : "Stain Kit Elastic"
  },
  {
    "code" : "5071",
    "display" : "Tissue Marking Dye Black"
  },
  {
    "code" : "5072",
    "display" : "Tissue Marking Dye Blue"
  },
  {
    "code" : "5073",
    "display" : "Reticulin Silver Kit"
  },
  {
    "code" : "50732",
    "display" : "Anaesthetic machine- REF: BMEM Suv 37/20"
  },
  {
    "code" : "50732A1",
    "display" : "Maintain Kit"
  },
  {
    "code" : "50732A10",
    "display" : "Sodalime Canister Assembly"
  },
  {
    "code" : "50732A2",
    "display" : "Upper cover assembly FRU"
  },
  {
    "code" : "50732A3",
    "display" : "O2 flush button service kit"
  },
  {
    "code" : "50732A4",
    "display" : "Bellows Dome Aseries"
  },
  {
    "code" : "50732A5",
    "display" : "APL valve Assembly"
  },
  {
    "code" : "50732A6",
    "display" : "LCD TFT 10.4 1024 1024*768 3.3V LED-BL"
  },
  {
    "code" : "50732A7",
    "display" : "AGGS passive scavenging tube assembly"
  },
  {
    "code" : "50732A8",
    "display" : "AGGS transfer tube"
  },
  {
    "code" : "50732A9",
    "display" : "AGGS low flow receiving hose assembly"
  },
  {
    "code" : "50733",
    "display" : "ventilator: model: Synovent;  Manufacturer: Mindray - REF:BMEM Suv 37/20"
  },
  {
    "code" : "50733A1",
    "display" : "O2 Sensor (E5)"
  },
  {
    "code" : "50733A2",
    "display" : "Expiration Valve Assembly"
  },
  {
    "code" : "50734",
    "display" : "Coagulation analyzers"
  },
  {
    "code" : "50734A1",
    "display" : "Catch Hold Plate DM1358"
  },
  {
    "code" : "50734A2",
    "display" : "Catch Box"
  },
  {
    "code" : "50734A3",
    "display" : "Filter No. 598 #AS244534"
  },
  {
    "code" : "50735",
    "display" : "DR unit: model: optima XR 240"
  },
  {
    "code" : "50735A1",
    "display" : "LVLE2 Board"
  },
  {
    "code" : "50736",
    "display" : "Micro-speed uni - REF: BMED Suv 347/22"
  },
  {
    "code" : "50736A1",
    "display" : "HI-LINE XS CRANIOTOME HANDPIECE"
  },
  {
    "code" : "50736A2",
    "display" : "HI-LINE XS HANDPIECE STRAIGHT I"
  },
  {
    "code" : "50737",
    "display" : "Aqua-Cleer S>D>S Single Dialysis System"
  },
  {
    "code" : "50737A",
    "display" : "Filter/Parts for Aqua-Cleer S>D>S Single Dialysis System [copy]"
  },
  {
    "code" : "50737A1",
    "display" : "Filter, haemodialysis RO filter system [Aqua-Cleer SDS MD-EVO]"
  },
  {
    "code" : "50738",
    "display" : "Umed II Case-set"
  },
  {
    "code" : "50739",
    "display" : "HSM Neurosurgery Drill"
  },
  {
    "code" : "50740",
    "display" : "H-DRV BOARD"
  },
  {
    "code" : "50741",
    "display" : "CF CARD"
  },
  {
    "code" : "50742",
    "display" : "DRYPRO FILTER"
  },
  {
    "code" : "50743",
    "display" : "ECG PAPER - MEDIANA"
  },
  {
    "code" : "50744",
    "display" : "PCB ASSY D02A"
  },
  {
    "code" : "50745",
    "display" : "Diagnostic CDN PACS Server - HPE DL 380GI0"
  },
  {
    "code" : "50746",
    "display" : "Electronic tourniquet [Zimmer ATS 750]"
  },
  {
    "code" : "50746A01",
    "display" : "Battery, electronic tourniquet system [Zimmer ATS 750]"
  },
  {
    "code" : "50747",
    "display" : "Immunology Analyzer"
  },
  {
    "code" : "50747A01",
    "display" : "Power supply DC Unit C1"
  },
  {
    "code" : "50748A01",
    "display" : "Suport Motor"
  },
  {
    "code" : "50748A02",
    "display" : "Case"
  },
  {
    "code" : "50748A03",
    "display" : "LCD Display"
  },
  {
    "code" : "50748A04",
    "display" : "Fuse (0.5A – 230V)"
  },
  {
    "code" : "50748A05",
    "display" : "Transformer 230V"
  },
  {
    "code" : "50748A06",
    "display" : "Motor(230V)"
  },
  {
    "code" : "50749A01",
    "display" : "Lamp FLFT5EH54W865"
  },
  {
    "code" : "50750",
    "display" : "Safety Analyzer (Model: Flucke ESA620)"
  },
  {
    "code" : "50751",
    "display" : "Automatic Tourniquet"
  },
  {
    "code" : "50751A01",
    "display" : "Reusable Tourniquet Cuff-Arm -IVRA/Biers block"
  },
  {
    "code" : "50751A02",
    "display" : "Reusable Tourniquet Cuff-Large Arm/ small leg"
  },
  {
    "code" : "50751A03",
    "display" : "Reusable Tourniquet Cuff- large arm/small leg-Narrow"
  },
  {
    "code" : "50751A04",
    "display" : "Reusable Tourniquet Cuff Large Arm/ small leg -Double"
  },
  {
    "code" : "50751A05",
    "display" : "Reusable Tourniquet Cuff- leg"
  },
  {
    "code" : "50751A06",
    "display" : "Reusable Tourniquet Cuff-Large leg"
  },
  {
    "code" : "50752",
    "display" : "Baby scale - Mech"
  },
  {
    "code" : "50753",
    "display" : "low speed serum separator centrifuge - (Model:CombI 508)"
  },
  {
    "code" : "50754",
    "display" : "low speed serum separator centrifuge - (Model:CombI 508) [copy]"
  },
  {
    "code" : "50755",
    "display" : "Cobas Pro Transport line- Model: 22K0-06"
  },
  {
    "code" : "50756",
    "display" : "Cobas E 801 Analytical Unit- Model: 42A7-10"
  },
  {
    "code" : "50757",
    "display" : "Cobas Pro 5B - Model: C2B5-01"
  },
  {
    "code" : "50758",
    "display" : "Cobas Link 2 -Model: SCL230685"
  },
  {
    "code" : "50759",
    "display" : "Fortigste 60 F - Model: TK2109ANAJ"
  },
  {
    "code" : "50760",
    "display" : "Cobas Pro BL - Model: C258-09"
  },
  {
    "code" : "50761",
    "display" : "Alberex UPS 6KVA/5.4Kw (20 x 12v, 9Ah)-Model: 2021D2N001"
  },
  {
    "code" : "50762",
    "display" : "Micpon2 Clinical reagent waterboard V2"
  },
  {
    "code" : "50763",
    "display" : "Filter 4FC Fibredyne"
  },
  {
    "code" : "50764",
    "display" : "Filter D1 Vumbo Cartridges"
  },
  {
    "code" : "50765",
    "display" : "Midicap Nylon 0.2um Capsule filters"
  },
  {
    "code" : "50766",
    "display" : "HP laserjet M203dn Printer (230 Volt)"
  },
  {
    "code" : "50767",
    "display" : "Slopes c 6000/c 8000 modules"
  },
  {
    "code" : "50768",
    "display" : "Cobas 8000 cobas Transport Belt 2"
  },
  {
    "code" : "50769",
    "display" : "Cobas 8000 cable UL Module 1,2"
  },
  {
    "code" : "50770",
    "display" : "Micron2 Clinical Reagent Waterboard V.2"
  },
  {
    "code" : "50771",
    "display" : "Filter Di Jumbo Cartridges"
  },
  {
    "code" : "50772",
    "display" : "Filter 4FC Fibredyne"
  },
  {
    "code" : "50773",
    "display" : "Midicap Nylon 0.2um Capsule filters"
  },
  {
    "code" : "50774",
    "display" : "HO Laserjet M203dn Printer (230 Volt)"
  },
  {
    "code" : "50775",
    "display" : "Slopes c 6000/c 8000 modules"
  },
  {
    "code" : "50776",
    "display" : "Alberex UPS 6KVA/5.4Kw (20 x 12v, 9Ah)-Model: 2021D2N002"
  },
  {
    "code" : "50777",
    "display" : "Sagital Saw 30"
  },
  {
    "code" : "50778",
    "display" : "Surgical Drill"
  },
  {
    "code" : "50778A01",
    "display" : "Aesculap Oil Spray"
  },
  {
    "code" : "50778A02",
    "display" : "Sterilit Power Systems Oil Spray"
  },
  {
    "code" : "50779",
    "display" : "Switch Rocker 10A 250V (Infant Warmer Parts)"
  },
  {
    "code" : "50780",
    "display" : "Neonate Wrap"
  },
  {
    "code" : "50781",
    "display" : "Reusable SPO2 Sensor Bandage"
  },
  {
    "code" : "50782",
    "display" : "Infant Warmer Matress"
  },
  {
    "code" : "50783",
    "display" : "Infant Warmer Tubing"
  },
  {
    "code" : "50784",
    "display" : "Arvo Pole"
  },
  {
    "code" : "50785",
    "display" : "Incubator Heating Plate"
  },
  {
    "code" : "50786",
    "display" : "Pediatric blood oxygen probe extension tube"
  },
  {
    "code" : "50787",
    "display" : "Ground wire for patient monitor"
  },
  {
    "code" : "50788",
    "display" : "Adult disposable ECG electrode"
  },
  {
    "code" : "50789",
    "display" : "Pediatric disposal ECG electrode"
  },
  {
    "code" : "50790",
    "display" : "Adult nasal CO2 sampling canula"
  },
  {
    "code" : "50791",
    "display" : "Disposable CO2 sampling line with male luer lock"
  },
  {
    "code" : "50792",
    "display" : "Disposable sensor"
  },
  {
    "code" : "50793",
    "display" : "Pediatric blood oxygen sensor"
  },
  {
    "code" : "50794",
    "display" : "Monitoring cardiac conductivity wire (12 lead and"
  },
  {
    "code" : "50795",
    "display" : "Stethescope (Adult)"
  },
  {
    "code" : "50796",
    "display" : "AIRVO Bracket"
  },
  {
    "code" : "50797",
    "display" : "Series Patient Cable"
  },
  {
    "code" : "50798",
    "display" : "Reusable finger clip sensor"
  },
  {
    "code" : "50799",
    "display" : "PRO filler cap"
  },
  {
    "code" : "508",
    "display" : "Dextrose 5% Injection 1000mL Bag"
  },
  {
    "code" : "50800",
    "display" : "PRO Pediatric T-Piece 15mm"
  },
  {
    "code" : "50801",
    "display" : "T-Piece"
  },
  {
    "code" : "50802",
    "display" : "Diathemy Display Board"
  },
  {
    "code" : "50803",
    "display" : "Precision Balance"
  },
  {
    "code" : "50804",
    "display" : "PM Balance"
  },
  {
    "code" : "50805",
    "display" : "Solar Inverter"
  },
  {
    "code" : "50806",
    "display" : "APC Trolley"
  },
  {
    "code" : "50807",
    "display" : "Baby Resus Trolley"
  },
  {
    "code" : "50808",
    "display" : "OT Light Pendant"
  },
  {
    "code" : "50809",
    "display" : "DELL Optiplex 3050 Smallform Factor CTO"
  },
  {
    "code" : "50809A",
    "display" : "EIZO 24 Eco Flexiscreen View IPS/LED/FLEXSTAND"
  },
  {
    "code" : "50809AA",
    "display" : "CS7 KONICA License"
  },
  {
    "code" : "50810",
    "display" : "Gastroscopy Machine"
  },
  {
    "code" : "50811",
    "display" : "Colonoscopy Machine"
  },
  {
    "code" : "50812",
    "display" : "Gas Analyzer"
  },
  {
    "code" : "50813",
    "display" : "Intergrated Chemistry & Immunoassay Modular System Analyzer"
  },
  {
    "code" : "50813A01",
    "display" : "Tool S Nozzle Jig Assy"
  },
  {
    "code" : "50813A02",
    "display" : "Tool Usm Adjustment"
  },
  {
    "code" : "50813A03",
    "display" : "Tool Rack SDisk Adjustment"
  },
  {
    "code" : "50813A04",
    "display" : "Gripper Adjusting Tool 3"
  },
  {
    "code" : "50813A05",
    "display" : "Graduated Cylinder 100"
  },
  {
    "code" : "50813A06",
    "display" : "USM Jig Full Set (C50X)"
  },
  {
    "code" : "50813A07",
    "display" : "Tool Dummy Vessel"
  },
  {
    "code" : "50813A08",
    "display" : "Jig Positioning S.Probe to Botom T.Tube"
  },
  {
    "code" : "50813A09",
    "display" : "Jig Sipper Nozzle"
  },
  {
    "code" : "50813A10",
    "display" : "Jig Tip Dummy"
  },
  {
    "code" : "50813A11",
    "display" : "Tool Rack Carrier Adjustment"
  },
  {
    "code" : "50813A12",
    "display" : "Jig BCR"
  },
  {
    "code" : "50813A13",
    "display" : "Jig Reagent Disk"
  },
  {
    "code" : "50813A14",
    "display" : "Tool Gripper Adjustment"
  },
  {
    "code" : "50813A15",
    "display" : "Tool Nozzle Jig Assy"
  },
  {
    "code" : "50813A16",
    "display" : "Jig DU Magnet"
  },
  {
    "code" : "50813A17",
    "display" : "Tool Unloader rack Transfer Adjusting"
  },
  {
    "code" : "50813A18",
    "display" : "Jig Magazine"
  },
  {
    "code" : "50813A19",
    "display" : "Jig PW Waste Guide"
  },
  {
    "code" : "50813A20",
    "display" : "Jig Rack Rotor"
  },
  {
    "code" : "50814",
    "display" : "Thin Prep Machine"
  },
  {
    "code" : "50815",
    "display" : "C-Arm Image Intensifier"
  },
  {
    "code" : "50816",
    "display" : "ECG PAPER - EDEN"
  },
  {
    "code" : "50817",
    "display" : "Reulator O Series Medical Air Pin Index"
  },
  {
    "code" : "50818",
    "display" : "Food Trolley"
  },
  {
    "code" : "50819",
    "display" : "Room Divider"
  },
  {
    "code" : "50820",
    "display" : "Examination Table"
  },
  {
    "code" : "50821",
    "display" : "Instrument Cabinet double door swing"
  },
  {
    "code" : "50822",
    "display" : "Bedside Cabinet"
  },
  {
    "code" : "50823",
    "display" : "Tissue Processor"
  },
  {
    "code" : "50823A",
    "display" : "Comprehensive start up package- UPS,cons, supplies, service"
  },
  {
    "code" : "5094",
    "display" : "Cefinase"
  },
  {
    "code" : "5096",
    "display" : "Zym A Reagent Kit (2 x 5mL)"
  },
  {
    "code" : "5097",
    "display" : "Zym B Reagent Kit (2 x 5mL)"
  },
  {
    "code" : "5098",
    "display" : "Embedding Wax Gurr 10kg"
  },
  {
    "code" : "5099",
    "display" : "Shandon MX35 Premier Microtome Blade"
  },
  {
    "code" : "51",
    "display" : "Ceftriaxone Injection 1g"
  },
  {
    "code" : "5100",
    "display" : "Syringe Cartridge 1.8mL"
  },
  {
    "code" : "5102",
    "display" : "Stainless Steel Kidney Dish 250mm x 100mm"
  },
  {
    "code" : "5103",
    "display" : "Forcep Utility 1280 x 300mm"
  },
  {
    "code" : "5107",
    "display" : "Propofol Injection 200mg/20mL"
  },
  {
    "code" : "511",
    "display" : "Mannitol Solution 20% Injection 500mL Bag"
  },
  {
    "code" : "5118",
    "display" : "Diamond Burs Long Fissure 837/012"
  },
  {
    "code" : "5128",
    "display" : "Burs Straight RD1/2 High Speed"
  },
  {
    "code" : "5130",
    "display" : "Periodontal Probe 8mm"
  },
  {
    "code" : "5131",
    "display" : "Periodontal Probe 6mm"
  },
  {
    "code" : "5132",
    "display" : "Root Elevator Thin Point (strt)"
  },
  {
    "code" : "5133",
    "display" : "Root Elevator Thin Point 705/3"
  },
  {
    "code" : "5135",
    "display" : "Root Elevator Short Blade No. 39"
  },
  {
    "code" : "5137",
    "display" : "Root Elevator Curved - 705/1"
  },
  {
    "code" : "5138",
    "display" : "Bone Rongeur 16cm"
  },
  {
    "code" : "5139",
    "display" : "Amalgam Filler - D/E 521/2"
  },
  {
    "code" : "514",
    "display" : "Peritoneal Dialysis (PD) Solution 1.5% Injection 2 Litre Bag"
  },
  {
    "code" : "5141",
    "display" : "Currette Double Ended 627/4"
  },
  {
    "code" : "5147",
    "display" : "Root Forcep No.69 Serrated"
  },
  {
    "code" : "5148",
    "display" : "Forcep Upper Wisdom (Left)"
  },
  {
    "code" : "5152",
    "display" : "Forcep Artery Dissecting s/s 18cm"
  },
  {
    "code" : "5153",
    "display" : "Forcep Haemostatic 160mm"
  },
  {
    "code" : "5154",
    "display" : "Forcep Left Cryer 700/9"
  },
  {
    "code" : "5155",
    "display" : "Forcep Left Cryer 700/10"
  },
  {
    "code" : "5156",
    "display" : "Forcep Root Separator"
  },
  {
    "code" : "5159",
    "display" : "Matrix Retainer (Ivory Pattern)"
  },
  {
    "code" : "5160",
    "display" : "Matrix Retainer (Sequivalent, Narrow)"
  },
  {
    "code" : "5163",
    "display" : "Rubber Dam Clamp, No.211"
  },
  {
    "code" : "5167",
    "display" : "Fuji 1 x Capsules Shade A2 Powder / Liquid"
  },
  {
    "code" : "517",
    "display" : "Peritoneal Dialysis (PD) Solution 4.25% Injection 2 Litre Bag"
  },
  {
    "code" : "5176",
    "display" : "Bar Broach"
  },
  {
    "code" : "5188",
    "display" : "Methanol 2.5 Litres"
  },
  {
    "code" : "519",
    "display" : "Volume Expander Solution Injection 500mL Bag"
  },
  {
    "code" : "5192",
    "display" : "11298500316 ISE Cleaning Solution Sys Clean"
  },
  {
    "code" : "5197",
    "display" : "ECG Electrode, Disposable (ECG Dots)"
  },
  {
    "code" : "52",
    "display" : "Cefalotin (Cephalothin) Injection 1g"
  },
  {
    "code" : "5216",
    "display" : "Cardiograph ECG Paper"
  },
  {
    "code" : "5218",
    "display" : "Ultrasound Transmission Gel 250mL (X-ray)"
  },
  {
    "code" : "522",
    "display" : "Bed Sheet"
  },
  {
    "code" : "5289",
    "display" : "Pliers Lingual Bar Bending"
  },
  {
    "code" : "5290",
    "display" : "Pliers Adam, Small"
  },
  {
    "code" : "5291",
    "display" : "Vibrator Machine (Prosth Lab)"
  },
  {
    "code" : "5293",
    "display" : "Expansion Screws Kit"
  },
  {
    "code" : "5294",
    "display" : "Ciprofloxacin Tablets 250mg"
  },
  {
    "code" : "53",
    "display" : "Charcoal Activated Suspension"
  },
  {
    "code" : "530",
    "display" : "Bath Towels"
  },
  {
    "code" : "5303",
    "display" : "Soldering Stick"
  },
  {
    "code" : "5314",
    "display" : "Lower Anterior - Acryrock - Mould I67 - Shade A2"
  },
  {
    "code" : "532",
    "display" : "Blanket, Adult 150cm x 200cm (60 x 80)"
  },
  {
    "code" : "5321",
    "display" : "Ciprofloxacin Injection 200mg/100mL (2mg/mL)"
  },
  {
    "code" : "5324",
    "display" : "Beta Direct Plus Beta hCG 100T Kit"
  },
  {
    "code" : "5327",
    "display" : "Rapid Test for P. falciparum 100T"
  },
  {
    "code" : "5328",
    "display" : "Microbact Mineral Oil 50mL"
  },
  {
    "code" : "5329",
    "display" : "OD053 - Avitex IM 100T"
  },
  {
    "code" : "5330",
    "display" : "MIC Penicillin G Etest (10 x 50/pkt)"
  },
  {
    "code" : "5331",
    "display" : "MIC Oxacillin Etest"
  },
  {
    "code" : "5332",
    "display" : "MIC Gentamycin Etest (10 x 50/pkt)"
  },
  {
    "code" : "5333",
    "display" : "Catalase Droppers 3%"
  },
  {
    "code" : "5334",
    "display" : "Phenol Red Broth Base 500g"
  },
  {
    "code" : "5335",
    "display" : "H. influenzae ATCC 49247 Strain"
  },
  {
    "code" : "5336",
    "display" : "H. influenzae ATCC 49766 Strain"
  },
  {
    "code" : "5337",
    "display" : "N. gonorrhoeae ATCC 49226 Strain"
  },
  {
    "code" : "5338",
    "display" : "API Listeria Kit 10T"
  },
  {
    "code" : "5339",
    "display" : "VPI and VP2 Reagent Kit 4 x 5mL"
  },
  {
    "code" : "5340",
    "display" : "Nitrate 1 and 2 Reagent Kit 4 x 5mL"
  },
  {
    "code" : "5341",
    "display" : "NIN Reagent 2 x 5mL for use with API Kits"
  },
  {
    "code" : "5342",
    "display" : "PYZ Reagent 2 x 5mL"
  },
  {
    "code" : "5343",
    "display" : "Labsystems Digital Single Channel Pipette 50 - 200mL"
  },
  {
    "code" : "5344",
    "display" : "LBH Blood Bank Labels"
  },
  {
    "code" : "5345",
    "display" : "LBM Blood Bank Labels"
  },
  {
    "code" : "5361",
    "display" : "Chromogranin A 7mL"
  },
  {
    "code" : "5363",
    "display" : "Colony Count Wire Loop 1ul"
  },
  {
    "code" : "5364",
    "display" : "Container Sterile 70mL Screw to pp Labelled Pink Cap (Sputum Bottle)"
  },
  {
    "code" : "5365",
    "display" : "Conical Tube Plastic, Disposable"
  },
  {
    "code" : "5367",
    "display" : "Methanol 20 Litres"
  },
  {
    "code" : "5368",
    "display" : "Flask, 5 Litre Pyrex"
  },
  {
    "code" : "5369",
    "display" : "Flask, Pyrex, Flat Bottom 2L"
  },
  {
    "code" : "5371",
    "display" : "Slide Filing Tray Kartell"
  },
  {
    "code" : "5372",
    "display" : "Tungstophosphoric Acid Hydrate 250g"
  },
  {
    "code" : "5377",
    "display" : "Kidney Dish 250 x 100mm"
  },
  {
    "code" : "5380",
    "display" : "Forcep Utility 1200 Curved"
  },
  {
    "code" : "5381",
    "display" : "Needle Holder 16cm"
  },
  {
    "code" : "5382",
    "display" : "Needle Holder 14cm"
  },
  {
    "code" : "5384",
    "display" : "Typhoid Vaccine (5 Doses/Vial)"
  },
  {
    "code" : "5385",
    "display" : "Chloramphenicol Disc 30mcg (10 x 50/pkt)"
  },
  {
    "code" : "5393",
    "display" : "GC Fuji 1X Shade A2"
  },
  {
    "code" : "5395",
    "display" : "Dentine Conditioner 10mL Bottle"
  },
  {
    "code" : "5397",
    "display" : "Zinc Oxide Euginol Liquid (Temporary Filling) 100/250mL"
  },
  {
    "code" : "5398",
    "display" : "Zinc Oxide Euginol Powder (Temporary Filling) 60g"
  },
  {
    "code" : "5399",
    "display" : "Acrylic Resin Powder Heat Cured Pink Veined 1kg"
  },
  {
    "code" : "54",
    "display" : "Chlorhexidine Gluconate Solution 20% w/v (4.5L)"
  },
  {
    "code" : "5402",
    "display" : "Fluoride Gel Acidulated 1000mLs"
  },
  {
    "code" : "5403",
    "display" : "Rubber Cups (Latch, Webbed, Hard, White)"
  },
  {
    "code" : "5404",
    "display" : "Paper Points Size 15"
  },
  {
    "code" : "5405",
    "display" : "Paper Points Size 20"
  },
  {
    "code" : "5406",
    "display" : "Paper Points Size 25"
  },
  {
    "code" : "5407",
    "display" : "Paper Points Size 30"
  },
  {
    "code" : "5408",
    "display" : "Paper Points Size 35"
  },
  {
    "code" : "5409",
    "display" : "Paper Points Size 40"
  },
  {
    "code" : "5410",
    "display" : "Paper Points Size 45"
  },
  {
    "code" : "5412",
    "display" : "Paper Point size 55"
  },
  {
    "code" : "5413",
    "display" : "Paper Points Size 60"
  },
  {
    "code" : "5415",
    "display" : "Etchant Phosphoric Acid (Blue) 2mL Syringes"
  },
  {
    "code" : "5424",
    "display" : "Cold Cure Powder - Pink Veined Polymethacrylate Shade 5"
  },
  {
    "code" : "5425",
    "display" : "Separating Medium/Cold Mould Seal/Divosep"
  },
  {
    "code" : "5426",
    "display" : "Matrix Band Retainer, Wide"
  },
  {
    "code" : "5430",
    "display" : "Acrylic Teeth - Upper Posterior - Mould 86 - Shade A3/Med"
  },
  {
    "code" : "5431",
    "display" : "Acrylic Teeth - Upper Posterior - Mould 88 - Shade A3/L"
  },
  {
    "code" : "5459",
    "display" : "Elevator Hopkins Periosteal #1"
  },
  {
    "code" : "5463",
    "display" : "Shandon HP35 Microtome Blade"
  },
  {
    "code" : "5466",
    "display" : "Filter, Activated Charcoal Filter with Pre-filter"
  },
  {
    "code" : "547",
    "display" : "Calico U/B Material"
  },
  {
    "code" : "5484",
    "display" : "Forcep Extracting Serrated No. 101 (Upper Adult Premolar)"
  },
  {
    "code" : "5492",
    "display" : "Forcep Extracting No.150 Children Upper"
  },
  {
    "code" : "5493",
    "display" : "Forcep Extracting  No.18 Right Serrated Upper Adult Molar"
  },
  {
    "code" : "5494",
    "display" : "Forcep Extracting No.18 Left Serrated Upper Adult Molar"
  },
  {
    "code" : "55",
    "display" : "Chlorhexidine Gluconate Obstetric Cream 1% (500mL)"
  },
  {
    "code" : "5501",
    "display" : "MIC Ciprofloxacin Etest (10 x 50/pkt)"
  },
  {
    "code" : "5502",
    "display" : "MIC Chloramphenicol Etest (10 x 50/pkt)"
  },
  {
    "code" : "5506",
    "display" : "Laboratory Cutters, Tapered, Medium, Size 2"
  },
  {
    "code" : "5507",
    "display" : "Laboratory Cutters, Tapered, Small"
  },
  {
    "code" : "5508",
    "display" : "Laboratory Cutters, Tapered, Large"
  },
  {
    "code" : "5509",
    "display" : "Acrylic Finishing & Polishing Kit"
  },
  {
    "code" : "5510",
    "display" : "Tungsten Carbide, Komet Fissure Bures, Size 7"
  },
  {
    "code" : "5511",
    "display" : "Diomond Fissure Burs, Size 4"
  },
  {
    "code" : "5513",
    "display" : "Jet Carbide Burs Latch, Regular Round (Slow), Size 9"
  },
  {
    "code" : "5531",
    "display" : "Excavator 1.20mm"
  },
  {
    "code" : "5534",
    "display" : "Carver 601/4 (Medesy)"
  },
  {
    "code" : "5535",
    "display" : "Packer Assorted"
  },
  {
    "code" : "5537",
    "display" : "Reamers Endo 31mm No.20"
  },
  {
    "code" : "5557",
    "display" : "Colistin Injection 150mg"
  },
  {
    "code" : "556",
    "display" : "Draw Sheet (Calico Material) 1m (W) x 2.5m (L)"
  },
  {
    "code" : "5561",
    "display" : "Clamp for Non-hydraulic Press - Ainsworth 2 Flask Clamp"
  },
  {
    "code" : "5562",
    "display" : "Wash Bottle 500mL"
  },
  {
    "code" : "5563",
    "display" : "Container Unlabelled Natural Cap 400mL"
  },
  {
    "code" : "5564",
    "display" : "Container Unlabelled Natural Cap Separate 500mL"
  },
  {
    "code" : "5565",
    "display" : "Resin 50L Single"
  },
  {
    "code" : "5566",
    "display" : "Bio-Bottle White Top Bottle Only"
  },
  {
    "code" : "5567",
    "display" : "Bio-Bottle Red Top Bottle Only"
  },
  {
    "code" : "5568",
    "display" : "Bag Autoclave Biohazard Yellow, Small"
  },
  {
    "code" : "5569",
    "display" : "Bag Autoclave Biohazard Yellow, Medium"
  },
  {
    "code" : "5571",
    "display" : "Articulators Brass - Large size"
  },
  {
    "code" : "5572",
    "display" : "Flask, Zahn, Upper"
  },
  {
    "code" : "5582",
    "display" : "Styrofoam Box 10 Litres"
  },
  {
    "code" : "5583",
    "display" : "Styrofoam Box 15 Litres"
  },
  {
    "code" : "5585",
    "display" : "Composite L/C Kit - Shade A2 syringe etchant, Primer, Bond & App Tips Alfa 2 AP"
  },
  {
    "code" : "5586",
    "display" : "Composite L/C Kit - Shade A3 syringe Etchant, Primer, Bond & App Tips Alfa 3 AP"
  },
  {
    "code" : "5587",
    "display" : "Composite L/C Kit - Shade A3.5 syringe Etchant, Primer, Bond & App Tips Alfa 3.5"
  },
  {
    "code" : "559",
    "display" : "Dressing Tray Cover"
  },
  {
    "code" : "5595",
    "display" : "Paper Tape, Surgical 25mm x 9m"
  },
  {
    "code" : "5596",
    "display" : "Cervical Collar Universal, 2.5 x 21"
  },
  {
    "code" : "5597",
    "display" : "Cervical Collar Universal, 3.25 x 21"
  },
  {
    "code" : "5598",
    "display" : "Cervical Collar Universal, 4.25 x 21"
  },
  {
    "code" : "560",
    "display" : "Hand Towel"
  },
  {
    "code" : "5613",
    "display" : "Styrofoam 24 x 24 x 1/2 inch"
  },
  {
    "code" : "5621",
    "display" : "Blood Glucose Monitoring Meter (Performa)"
  },
  {
    "code" : "5622",
    "display" : "Blood Glucose Monitoring Strips (Performa)"
  },
  {
    "code" : "5655",
    "display" : "Perry Cotton Plier Tweezer"
  },
  {
    "code" : "5657",
    "display" : "Straight Fissure Cylindrical Square No.1"
  },
  {
    "code" : "5658",
    "display" : "Straight Round Surgery Burs #3"
  },
  {
    "code" : "5661",
    "display" : "Scissors Straight #9"
  },
  {
    "code" : "5662",
    "display" : "Excavator Large Double Ended"
  },
  {
    "code" : "5663",
    "display" : "Retractor Cheek, Adult"
  },
  {
    "code" : "5664",
    "display" : "Retractor Cheek, Paediatric"
  },
  {
    "code" : "5666",
    "display" : "Fissure Slow Speed Burs - H23/012"
  },
  {
    "code" : "5669",
    "display" : "Diamond Burs Flame 831/016"
  },
  {
    "code" : "567",
    "display" : "Mosquito Net Adult"
  },
  {
    "code" : "5714",
    "display" : "Kiwi Omni Cup"
  },
  {
    "code" : "5723",
    "display" : "Glycerel M/Medium (15mL)"
  },
  {
    "code" : "5724",
    "display" : "Flex IHC M/Slides"
  },
  {
    "code" : "5740",
    "display" : "Treadmill ECG Paper A4 Size"
  },
  {
    "code" : "5777",
    "display" : "Biopsy Gun 2.2"
  },
  {
    "code" : "5778",
    "display" : "Core Biopsy Needle for Ultra ProMag Biopsy Gun"
  },
  {
    "code" : "5784",
    "display" : "Omnipaque (Non-ionic Monomer) 350mg/mL"
  },
  {
    "code" : "5788",
    "display" : "Needle, Disposable Sterile 18G x 38mm"
  },
  {
    "code" : "579",
    "display" : "Tea Towels"
  },
  {
    "code" : "58",
    "display" : "Chlorhexidine/Cetrimide Solution 1.5/15% (500mL)"
  },
  {
    "code" : "580",
    "display" : "Calico O.T Green Material (Cotton Material)"
  },
  {
    "code" : "582",
    "display" : "Curtain Material, Floral Design"
  },
  {
    "code" : "5826",
    "display" : "Tungsten Carbide Latch, Komet Round, Size 7 (021)"
  },
  {
    "code" : "5827",
    "display" : "Tungsten Carbide Latch, Round, Size 4 (014)"
  },
  {
    "code" : "583",
    "display" : "Medical Hanging Bag - Haversack"
  },
  {
    "code" : "584",
    "display" : "Laundry Bags, Green"
  },
  {
    "code" : "5846",
    "display" : "Thermal Paper Mitsubishi K61B-CE/KP61B-CE - 110mm x 21m"
  },
  {
    "code" : "5852",
    "display" : "Dressing Drum"
  },
  {
    "code" : "5855",
    "display" : "Sodium Chloride 0.9% Irrigation 3000mL Bag"
  },
  {
    "code" : "5859",
    "display" : "Envision Flex Antibody Diluent 0.12 Litres"
  },
  {
    "code" : "586",
    "display" : "Mattress with Vinyl Cover (1880cm x 900cm x 10cm)"
  },
  {
    "code" : "5866",
    "display" : "Stress Test Record Paper for Mortara Portrait Stress Machine"
  },
  {
    "code" : "587",
    "display" : "Pillow with Vinyl Cover"
  },
  {
    "code" : "589",
    "display" : "Shroud Material"
  },
  {
    "code" : "5896",
    "display" : "Periodontal Probe WHO Standard"
  },
  {
    "code" : "5898",
    "display" : "Stop TB Cat I & III Patient Kit A"
  },
  {
    "code" : "5899",
    "display" : "Stop TB Cat II Patient Kit A1"
  },
  {
    "code" : "59",
    "display" : "Chlorambucil Tablets 2mg"
  },
  {
    "code" : "5900",
    "display" : "Rifampicin/Isoniazid Dispersible Tablets 60mg/30mg"
  },
  {
    "code" : "5902",
    "display" : "Rifampicin/Isoniazid Film Coated Tablets 150mg/150mg"
  },
  {
    "code" : "5903",
    "display" : "Isoniazid Tablets 300mg"
  },
  {
    "code" : "5914",
    "display" : "Acrylic Teeth - Upper Posterior - Mould 86 - Shade 01/Med"
  },
  {
    "code" : "5915",
    "display" : "Acrylic Teeth - Upper Posterior - Mould 88 - Shade 01/L"
  },
  {
    "code" : "5916",
    "display" : "Acrylic Teeth - Upper Posterior - Mould 84 - Shade 1A/Sm"
  },
  {
    "code" : "5917",
    "display" : "Acrylic Teeth - Lower Anterior - Mould 15 - Shade 01/Med"
  },
  {
    "code" : "5918",
    "display" : "Acrylic Teeth - Lower Anterior - Mould 16 - Shade 01/L"
  },
  {
    "code" : "5919",
    "display" : "Acrylic Teeth - Lower Anterior - Mould 13 - Shade 1A/Sm"
  },
  {
    "code" : "592",
    "display" : "Gown, Surgeon Size L"
  },
  {
    "code" : "5920",
    "display" : "Acrylic Teeth - Lower Anterior - Mould 15 - Shade 1A/Med"
  },
  {
    "code" : "5921",
    "display" : "Acrylic Teeth - Lower Anterior - Mould 16 - Shade 1A/L"
  },
  {
    "code" : "5922",
    "display" : "Acrylic Teeth - Lower Posterior - Mould 86 - Shade 01/Med"
  },
  {
    "code" : "5923",
    "display" : "Acrylic Teeth - Lower Posterior - Mould 88 - Shade 01/L"
  },
  {
    "code" : "5924",
    "display" : "Acrylic Teeth - Lower Posterior - Mould D86 - Shade 1A/Med"
  },
  {
    "code" : "5925",
    "display" : "Acrylic Teeth - Lower Posterior - Mould D88 - Shade 1A/L"
  },
  {
    "code" : "5926",
    "display" : "Risperidone Tablets 2mg"
  },
  {
    "code" : "5932",
    "display" : "Disposable Dental Mirror"
  },
  {
    "code" : "5933",
    "display" : "Kidney Dish Traditional 25cm"
  },
  {
    "code" : "5940",
    "display" : "Sodium Hyaluronate Intraocular Injection 1.4% (Aurogel)"
  },
  {
    "code" : "5942",
    "display" : "Epoetin Alfa Injection Pre-filled Syringe 4,000 IU/0.4mL"
  },
  {
    "code" : "5951",
    "display" : "Azithromycin Tablets 250mg"
  },
  {
    "code" : "5977",
    "display" : "CTG Corometric Paper (170 Series) 152mm x 90mm Sheets"
  },
  {
    "code" : "5991",
    "display" : "Nasogastric Tube 10FG"
  },
  {
    "code" : "5993",
    "display" : "Nasogastric Tube Drainage 14FG"
  },
  {
    "code" : "6",
    "display" : "Aciclovir Injection 250mg"
  },
  {
    "code" : "60",
    "display" : "Chloramphenicol Capsules 250mg"
  },
  {
    "code" : "600",
    "display" : "Applicator Wooden for Oral Use"
  },
  {
    "code" : "60001",
    "display" : "Valproate Sodium Tablets Slow-Release (SR) 200mg"
  },
  {
    "code" : "60002",
    "display" : "Lamivudine Oral Solution 1mg/mL"
  },
  {
    "code" : "60003",
    "display" : "Nevirapine Oral Solution 50mg/5mL"
  },
  {
    "code" : "60004",
    "display" : "Efavirenz Comprimes 200mg Tabs"
  },
  {
    "code" : "60005",
    "display" : "Omeprazole Injection 40mg"
  },
  {
    "code" : "60006",
    "display" : "Diclofenac Tablet 50mg"
  },
  {
    "code" : "60007",
    "display" : "Clindamycin injection 300mg/2mL"
  },
  {
    "code" : "60008",
    "display" : "Epoetin Alpha Injection 10,000 units"
  },
  {
    "code" : "60009",
    "display" : "Hand Sanitiser"
  },
  {
    "code" : "60010",
    "display" : "Potassium Chloride Injection 14.9%"
  },
  {
    "code" : "60011",
    "display" : "Amoxicillin/Clavulanic Acid Suspension 125mg/31.25mg per 5mL"
  },
  {
    "code" : "60012",
    "display" : "Apixaban Tablets 5mg"
  },
  {
    "code" : "60013",
    "display" : "Bag Disposable 10 x 15cm"
  },
  {
    "code" : "60014",
    "display" : "Bedaquiline Tablet 100mg"
  },
  {
    "code" : "60015",
    "display" : "Rifampicin/Isoniazid 75mg/50mg Dispersible Tablet"
  },
  {
    "code" : "60016",
    "display" : "Rifampicin/Isoniazid/Pyrazinamide 75mg/50mg/150mg Tablet"
  },
  {
    "code" : "60017",
    "display" : "Clofazimine 100mg"
  },
  {
    "code" : "60018",
    "display" : "Levetiracetam Tablets 500mg"
  },
  {
    "code" : "60019",
    "display" : "Levofloxacin Tablet 250mg"
  },
  {
    "code" : "6002",
    "display" : "Lamivudine/Tenofovir/Efavirenz Tablets 300mg/300mg/600mg"
  },
  {
    "code" : "60020",
    "display" : "Levofloxacin Tablet 500mg"
  },
  {
    "code" : "60021",
    "display" : "Loperamide Tablets 2mg"
  },
  {
    "code" : "60022",
    "display" : "Methylergometrine (Methylergonovine) Maleate Injection 0.2mg/1mL"
  },
  {
    "code" : "60023",
    "display" : "Rivaroxaban Tablets 10mg"
  },
  {
    "code" : "60024",
    "display" : "Sodium Chloride Injection 9mg/1mL"
  },
  {
    "code" : "60025",
    "display" : "Anastrozole Tablets 1mg"
  },
  {
    "code" : "60026",
    "display" : "Bicalutamide Tablets 50mg"
  },
  {
    "code" : "60027",
    "display" : "Erlotinib Tablets 150mg"
  },
  {
    "code" : "60028",
    "display" : "Famotidine Tablets 20mg"
  },
  {
    "code" : "60029",
    "display" : "Moxifloxacin Tablet 400mg"
  },
  {
    "code" : "60030",
    "display" : "Prothionamide Tablet 250mg"
  },
  {
    "code" : "60031",
    "display" : "Rifapentine 300mg + Isoniazid 300mg Tablet"
  },
  {
    "code" : "60032",
    "display" : "Rifapentine Tablet 150mg"
  },
  {
    "code" : "60033",
    "display" : "Vanilla Flavouring Agent for Extemporaneous Manufacturing"
  },
  {
    "code" : "60034",
    "display" : "Linezolid Tablet 600mg"
  },
  {
    "code" : "60036",
    "display" : "Ipratropium Nebulizing Solution"
  },
  {
    "code" : "60037",
    "display" : "Sodium Chloride 0.9% 100mL (Freeflex or Viaflex Bag) - ONCOLOGY ONLY"
  },
  {
    "code" : "60038",
    "display" : "Sodium Chloride 0.9% 500mL (Freeflex or Viaflex Bag) - ONCOLOGY ONLY"
  },
  {
    "code" : "60039",
    "display" : "Fluorouracil 5% Cream"
  },
  {
    "code" : "60040",
    "display" : "Anti-D Immunoglobulin Injection 300mcg (1500 IU)/2mL Pre-filled Syringe"
  },
  {
    "code" : "60041",
    "display" : "SVM 100%"
  },
  {
    "code" : "60042",
    "display" : "Cefalexin (Cephalexin) Capsules 250mg"
  },
  {
    "code" : "60043",
    "display" : "Vitamin C (Ascorbic Acid) Tablets 250mg"
  },
  {
    "code" : "60044",
    "display" : "COVID-19 Vaccine, AstraZeneca"
  },
  {
    "code" : "60045",
    "display" : "COVID-19 Vaccine, Moderna"
  },
  {
    "code" : "60046",
    "display" : "Pneumococcal (PCV13) conjugate vaccine"
  },
  {
    "code" : "60047",
    "display" : "Haemophilus influenzae type B vaccine"
  },
  {
    "code" : "60048",
    "display" : "Meningococcal B multicomponent vaccine"
  },
  {
    "code" : "60049",
    "display" : "Meningococcal (groups A, C, Y and W-135) conjugate vaccine"
  },
  {
    "code" : "60050",
    "display" : "Plastic Strips Spot 23mm"
  },
  {
    "code" : "60051",
    "display" : "Alprazolam Tablets 0.5mg"
  },
  {
    "code" : "60052",
    "display" : "Benzatropine Tablets 1mg"
  },
  {
    "code" : "60053",
    "display" : "Bupivacaine Injection 0.5% (5mg/mL) with Adrenaline 1:200,000 (5mcg/mL)"
  },
  {
    "code" : "60054",
    "display" : "Caffeine Injection 60mg/3mL (20mg/mL)"
  },
  {
    "code" : "60054A",
    "display" : "Caffeine Injection 40mg/2mL (20mg/mL)"
  },
  {
    "code" : "60055",
    "display" : "Cholera Oral Vaccine 3mL"
  },
  {
    "code" : "60056",
    "display" : "Clobetasol Ointment 0.05%"
  },
  {
    "code" : "60057",
    "display" : "Clotrimazole Ear Drops 1%"
  },
  {
    "code" : "60058",
    "display" : "Glyceryl Trinitrate (GTN) Ointment 2%"
  },
  {
    "code" : "60059",
    "display" : "Goserelin Acetate Implant 3.6mg"
  },
  {
    "code" : "60060",
    "display" : "Lamivudine/Stavudine Tablets 150mg/30mg"
  },
  {
    "code" : "60061",
    "display" : "Lamivudine/Stavudine/Nevirapine Tablets 150mg/30mg/200mg"
  },
  {
    "code" : "60062",
    "display" : "Lorazepam Injection 1mg/mL (2mL)"
  },
  {
    "code" : "60063",
    "display" : "Lorazepam Tablets 2.5mg"
  },
  {
    "code" : "60064",
    "display" : "Measles/Mumps/Rubella (MMR) Vaccine (10 Doses/Vial)"
  },
  {
    "code" : "60065",
    "display" : "Miconazole Vaginal Cream 2%"
  },
  {
    "code" : "60066",
    "display" : "Neomycin/Polymyxin B/Bacitracin Eye Drops"
  },
  {
    "code" : "60067",
    "display" : "Neomycin/Polymyxin B/Dexamethasone Eye Ointment (3.5g)"
  },
  {
    "code" : "60068",
    "display" : "Normal Human Gamma Globulin (IgG) Injection 16% (2mL)"
  },
  {
    "code" : "60069",
    "display" : "Peritoneal Dialysis (PD) Solution 2.5% Injection 2 Litre Bag"
  },
  {
    "code" : "60070",
    "display" : "Pethidine Injection 100mg/1mL"
  },
  {
    "code" : "60071",
    "display" : "Phenylephrine/Lidocaine Nasal Spray 5mg/50mg/mL (50mL)"
  },
  {
    "code" : "60072",
    "display" : "Phenylephrine/Prednisolone Eye Drops 1.2mg/10mg/mL (10mL)"
  },
  {
    "code" : "60073",
    "display" : "Auto Disposable Syringe (0.3mL)"
  },
  {
    "code" : "60074",
    "display" : "Prednisolone Eye Drops 1mg/mL (10mL)"
  },
  {
    "code" : "60075",
    "display" : "Rifampicin/Isoniazid/Ethambutol Tablets 150mg/75mg/275mg"
  },
  {
    "code" : "60076",
    "display" : "Stavudine Oral Liquid 1mg/mL"
  },
  {
    "code" : "60077",
    "display" : "Theophylline Tablets 250mg"
  },
  {
    "code" : "60077A",
    "display" : "Theophylline Tablets 200mg"
  },
  {
    "code" : "60078",
    "display" : "Triamcinolone Cream 0.02% (100g)"
  },
  {
    "code" : "60079",
    "display" : "Tropicamide Eye Drops 0.5% (15mL)"
  },
  {
    "code" : "6008",
    "display" : "Close Wound Suction/Redivac Drains"
  },
  {
    "code" : "60080",
    "display" : "Ciprofloxacin Ear Drops 0.3%"
  },
  {
    "code" : "60081",
    "display" : "Epoetin Alpha Injection 4000 IU/mL (1mL)"
  },
  {
    "code" : "60082",
    "display" : "Adrenaline (epinephrine) Nebulised Ampoule 1mg/mL"
  },
  {
    "code" : "60083",
    "display" : "Amphotericin Eye Ointment 3%"
  },
  {
    "code" : "60084",
    "display" : "Clindamycin Injection 600mg/4mL"
  },
  {
    "code" : "60085",
    "display" : "Didanosine Capsules 200mg"
  },
  {
    "code" : "60086",
    "display" : "Didanosine Capsules 400mg"
  },
  {
    "code" : "60087",
    "display" : "Indomethacin Injection 1mg/mL"
  },
  {
    "code" : "60088",
    "display" : "Metoprolol CR Tablets 47.5mg"
  },
  {
    "code" : "60089",
    "display" : "Midazolam Oral Solution 2mg/mL (200mL)"
  },
  {
    "code" : "60090",
    "display" : "Phenobarbital (Phenobarbitone) Oral Liquid 100mg/5mL"
  },
  {
    "code" : "60091",
    "display" : "Sodium Hypochlorite Disinfectant Solution 1% (5L)"
  },
  {
    "code" : "60092",
    "display" : "Tiabendazole Chewable Tablet 250mg"
  },
  {
    "code" : "60093",
    "display" : "Tamsulosin Tablets/Capsules 0.4mg"
  },
  {
    "code" : "60094",
    "display" : "F-100 Therapeutic Milk 400g"
  },
  {
    "code" : "60095",
    "display" : "Sevoflurane 250mL Liquid"
  },
  {
    "code" : "60096",
    "display" : "Nevirapine Dispersible Tablets 50mg"
  },
  {
    "code" : "60097",
    "display" : "Abacavir/Zidovudine/Lamivudine Tablets 60mg/60mg/30mg"
  },
  {
    "code" : "60098",
    "display" : "Abacavir/Lamivudine/Lopinavir/Ritonavir Tablets 60mg/30mg/40mg/10mg"
  },
  {
    "code" : "60099",
    "display" : "Pilocarpine Eye Drops 2%"
  },
  {
    "code" : "60100",
    "display" : "Ferrous Sulphate Mixture (6mg/mL Elemental Iron)"
  },
  {
    "code" : "60101",
    "display" : "Oxaliplatin Injection 100mg/20mL"
  },
  {
    "code" : "60102",
    "display" : "Trastuzumab Injection 150mg"
  },
  {
    "code" : "60103",
    "display" : "Docetaxel Injection 80mg / 8mL"
  },
  {
    "code" : "60104",
    "display" : "Hand Sanitiser 48ml"
  },
  {
    "code" : "60105",
    "display" : "Influenza Vaccine"
  },
  {
    "code" : "60106",
    "display" : "Pegylated Asparaginase (3750IU/5ML)"
  },
  {
    "code" : "60107",
    "display" : "Bacillus Calmette-Guerin (BCG) vaccine - Inj 40mg"
  },
  {
    "code" : "60108",
    "display" : "Gentamicin Injection 40mg/2ml"
  },
  {
    "code" : "60109",
    "display" : "Molnupivavir Capsule 200mg"
  },
  {
    "code" : "6011",
    "display" : "Diluent 20L - BC 3000 Analyser"
  },
  {
    "code" : "60110",
    "display" : "Dolutegravir Capsule 5mg"
  },
  {
    "code" : "60111",
    "display" : "Rituximab Injection 500mg/50ml"
  },
  {
    "code" : "60112",
    "display" : "Rituximab Injection 100mg/10ml"
  },
  {
    "code" : "60113",
    "display" : "Glyceryl Trinitrate (GTN, Nitroglycerin) Tablet 400mcg (0.4mg)"
  },
  {
    "code" : "60113A",
    "display" : "Nitrofurantoin Capsules 25mg"
  },
  {
    "code" : "60114",
    "display" : "Efavirenz/Emtricitabine/Tenofovir Tablet 600mg/200mg/300mg"
  },
  {
    "code" : "60115",
    "display" : "Carvedilol Tablet 25mg"
  },
  {
    "code" : "60115A",
    "display" : "Carvedilol Tablet 6.25mg"
  },
  {
    "code" : "60116",
    "display" : "Minoxidil Tablet 2.5mg"
  },
  {
    "code" : "60116A",
    "display" : "Minoxidil Tablet 10mg"
  },
  {
    "code" : "60117",
    "display" : "Iron Polymaltose 318mg (eqivalent to 100mg iron III) per 2ml ampoule"
  },
  {
    "code" : "60118",
    "display" : "Paracetamol codeine 500mg/30mg"
  },
  {
    "code" : "60119",
    "display" : "Dexamethsone 0.5mg Tabs"
  },
  {
    "code" : "6012",
    "display" : "CFL Lyse 500mL - BC 3000 Plus"
  },
  {
    "code" : "60120",
    "display" : "Digoxin Injection 0.5mg/2ml"
  },
  {
    "code" : "60121",
    "display" : "Moxifloxcin Tablet"
  },
  {
    "code" : "60122",
    "display" : "Itraconazole Elixir 10mg/ml"
  },
  {
    "code" : "60123",
    "display" : "Sterile Water for Irrigation 1000ml"
  },
  {
    "code" : "60123A",
    "display" : "Sterile Water for Irrigation 250ml"
  },
  {
    "code" : "60124",
    "display" : "Leucovorin Calcium Tablets"
  },
  {
    "code" : "60125",
    "display" : "Tranexamic Acid Suspension 20mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60125A",
    "display" : "Tranexamic Acid Suspension 100mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60126",
    "display" : "Bimatoprost Eye Drops"
  },
  {
    "code" : "60127",
    "display" : "Sodium Chloride 0.9% Irrigation 1000ml"
  },
  {
    "code" : "60127A",
    "display" : "Sodium Chloride 0.9% Irrigation 250ml"
  },
  {
    "code" : "60128",
    "display" : "Nortriptyline HCI Tablet"
  },
  {
    "code" : "60129",
    "display" : "Pfizer COVID-19 Vaccine"
  },
  {
    "code" : "60130",
    "display" : "Autodisable Syringe with 27G Needle (0.05mL)"
  },
  {
    "code" : "60131",
    "display" : "Diluent for BCG Vaccine"
  },
  {
    "code" : "60132",
    "display" : "Amoxicillin/clavulanic acid (Co-amoxiclav) 625g"
  },
  {
    "code" : "60133",
    "display" : "Haemorrhois ointment 20g"
  },
  {
    "code" : "60134",
    "display" : "Esomeprazole 20mg"
  },
  {
    "code" : "60135",
    "display" : "Diclofenac Sodium Injection 75mg/ml 1ml"
  },
  {
    "code" : "60136",
    "display" : "KOFF-EASE DXM Cough Syrup 100ml"
  },
  {
    "code" : "60137",
    "display" : "Gastro-Ease Suspension 200ml"
  },
  {
    "code" : "60138",
    "display" : "Diclofenac sodium 50mg/Paracetamol 500mg Tablet"
  },
  {
    "code" : "60139",
    "display" : "Diltiazem Tablet 120mg"
  },
  {
    "code" : "6014",
    "display" : "Rinse 20L - BC 3000 Plus"
  },
  {
    "code" : "60140",
    "display" : "Celecoxib Capsules 50mg"
  },
  {
    "code" : "60141",
    "display" : "Diltiazem HCL Tablet 240mg"
  },
  {
    "code" : "60142",
    "display" : "Magnesium Sulphate - Dextrose 1g-5%/ 100ml"
  },
  {
    "code" : "60143",
    "display" : "Mesalazine (Mesalamine) Capsules (ER) 0.375g"
  },
  {
    "code" : "60144",
    "display" : "Atenolol Tablets 25mg"
  },
  {
    "code" : "60145",
    "display" : "Colchicine Tablets 0.6mg"
  },
  {
    "code" : "60146",
    "display" : "Cefixime Tablets 200mg"
  },
  {
    "code" : "60147",
    "display" : "Losartan Tablets 50mg"
  },
  {
    "code" : "60148",
    "display" : "Salt (Sodium Chloride) 1KG"
  },
  {
    "code" : "60149",
    "display" : "Ethanol 98%"
  },
  {
    "code" : "60150",
    "display" : "Azithromycin (Powder for Oral Suspension)  200mg/5ml"
  },
  {
    "code" : "60151",
    "display" : "Amlodipine 10mg"
  },
  {
    "code" : "60152",
    "display" : "Celecoxib Capsules 200mg"
  },
  {
    "code" : "60153",
    "display" : "Celecoxib Capsules100mg"
  },
  {
    "code" : "60154",
    "display" : "Dangerous Drugs (DD) Prescription Book"
  },
  {
    "code" : "60155",
    "display" : "Ethanol / SVM 200L"
  },
  {
    "code" : "60156",
    "display" : "Dolutegravir/Lamivudine/Tenofovir 50mg/300mg/300mg"
  },
  {
    "code" : "60157",
    "display" : "Ethionamide 125mg Tablets (Donated)"
  },
  {
    "code" : "60158",
    "display" : "Ethionamide 250mg Tablets (Donated)"
  },
  {
    "code" : "60159",
    "display" : "Abacavir Sulfate/Lamivudine 60mg/30mg"
  },
  {
    "code" : "60160",
    "display" : "Tocilizumab Injection"
  },
  {
    "code" : "60161",
    "display" : "Hand Sanitizer 70% 20L"
  },
  {
    "code" : "60162",
    "display" : "Nilotinib Capsules 200mg"
  },
  {
    "code" : "60163",
    "display" : "Imatinib Capsules 100mg"
  },
  {
    "code" : "60164",
    "display" : "Hand Sanitizers - 550mL"
  },
  {
    "code" : "60165",
    "display" : "Amoxicillin Suspension 400mg/5mL"
  },
  {
    "code" : "60167",
    "display" : "Formalin 10% in Sodium Chloride 0.9%"
  },
  {
    "code" : "60168",
    "display" : "Chlorhexidine 0.5% in SVM 70% (Cord Care Solution)"
  },
  {
    "code" : "60169",
    "display" : "Pegfilgrastim-cbqv 6mg/0.6ml"
  },
  {
    "code" : "60170",
    "display" : "Iron (III) - Hydroxide Polymaltose Complex Syrup (Orofer) 150ml"
  },
  {
    "code" : "60171",
    "display" : "Multivitamin and Multimineral A-Z Syrup (Proviten JR) 100ml"
  },
  {
    "code" : "60172",
    "display" : "Atropine Injection 1mg/1ml"
  },
  {
    "code" : "60173",
    "display" : "Bag Plastic for Dispensing 25 x 24 x 42mm"
  },
  {
    "code" : "60174",
    "display" : "Methylprednisolone Acetate Suspension Injection 40mg/mL"
  },
  {
    "code" : "60175",
    "display" : "Prednisolone Oral Solution 15mg/5mL (240mL Bottle)"
  },
  {
    "code" : "60176",
    "display" : "Cyproterone Tablets 50mg"
  },
  {
    "code" : "60177",
    "display" : "Vaseline Intensive Care Lotion Tube 60mL"
  },
  {
    "code" : "60178",
    "display" : "Emendaprepitant 125mg+80mg"
  },
  {
    "code" : "60179",
    "display" : "Oxygen Compressed Medical Grade"
  },
  {
    "code" : "60180",
    "display" : "Alcohol Based Hand Gel 4L Bottle"
  },
  {
    "code" : "60181",
    "display" : "Alcohol Based Hand Gel 100mL Bottle"
  },
  {
    "code" : "60182",
    "display" : "Triamcinolone Acetonide Nasal Spray 55mcg/Dose (120 Sprays/Bottle)"
  },
  {
    "code" : "60183",
    "display" : "Labetalol Injection 50mg/10mL"
  },
  {
    "code" : "60184",
    "display" : "Total Parenteral Nutrition (TPN) for PICU/NICU (EXTEMPORANEOUS)"
  },
  {
    "code" : "60185",
    "display" : "Zidovudine Suspension 20mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60186",
    "display" : "Ursodeoxycholic Acid Suspension 20mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60187",
    "display" : "Trimethoprim Suspension 10mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60188",
    "display" : "Oseltamivir (Tamiflu) Suspension 12mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60189",
    "display" : "Sulfasalazine (Sulphasalazine) Suspension 100mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "6019",
    "display" : "Hepatitis B Surface Antibody Kit Test"
  },
  {
    "code" : "60190",
    "display" : "Spironolactone Suspension 6.25mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60191",
    "display" : "Sildenafil Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60192",
    "display" : "Risperidone Suspension 0.5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60193",
    "display" : "Rifampicin Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60194",
    "display" : "Pyridoxine Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60195",
    "display" : "Pyrazinamide Suspension 100mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60196",
    "display" : "Propranolol Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60197",
    "display" : "Primidone Suspension 25mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60198",
    "display" : "Prednisolone Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60199",
    "display" : "Phenobarbital (Phenobarbitone) Suspension 12mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "6020",
    "display" : "Filter, Vacuum Filter, Trinity Biotec Washer"
  },
  {
    "code" : "60200",
    "display" : "Peppermint Water Suspension 2% v/v (EXTEMPORANEOUS)"
  },
  {
    "code" : "60201",
    "display" : "Oxybutynin Suspension 1mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60202",
    "display" : "Ondansetron Suspension 2mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60203",
    "display" : "Olanzapine Suspension 2.5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60204",
    "display" : "Nitrofurantoin Suspension 10mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60205",
    "display" : "Nifedipine Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60206",
    "display" : "Nevirapine Suspension 10mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60207",
    "display" : "Lamivudine Suspension 20mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60208",
    "display" : "Isoniazid Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60209",
    "display" : "Hydroxycarbamide (Hydroxyurea) Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "6021",
    "display" : "Ortho Coombs Control Cell (1 x 10mL)"
  },
  {
    "code" : "60210",
    "display" : "Hydroxychloroquine Suspension 40mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60211",
    "display" : "Hydrocortisone Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60212",
    "display" : "Hydrochlorothiazide Suspension 1mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60213",
    "display" : "Hydralazine Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60214",
    "display" : "Haloperidol Suspension 2mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60215",
    "display" : "Furosemide (Frusemide) Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60216",
    "display" : "Folic Acid Suspension 1mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60217",
    "display" : "Folic Acid Suspension 50mcg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60218",
    "display" : "Fluoxetine Suspension 4mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60219",
    "display" : "Fludrocortisone Suspension 100mcg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "6022",
    "display" : "Shandon Embedding Cassettes"
  },
  {
    "code" : "60220",
    "display" : "Fluconazole Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60221",
    "display" : "Ethambutol Suspension 60mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60222",
    "display" : "Enalapril Suspension 1mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60223",
    "display" : "Efavirenz Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60224",
    "display" : "Digoxin Suspension 40mcg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60225",
    "display" : "Diazepam Suspension 1mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60226",
    "display" : "Dexamethasone Suspension 2mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60227",
    "display" : "Compound Hydroxybenzoate Solution 0.1% w/v (EXTEMPORANEOUS)"
  },
  {
    "code" : "60228",
    "display" : "Clopidogrel Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60229",
    "display" : "Clonazepam Suspension 0.1mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "6023",
    "display" : "Tissue Biopsy Pad"
  },
  {
    "code" : "60230",
    "display" : "Ciprofloxacin Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60231",
    "display" : "Carbamazepine Suspension 40mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60232",
    "display" : "Calcium Carbonate Suspension 100mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60233",
    "display" : "Caffeine Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60234",
    "display" : "Baclofen Suspension 2mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60235",
    "display" : "Azithromycin Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60236",
    "display" : "Atenolol Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60237",
    "display" : "Aspirin (acetylsalicylic acid) Suspension 100mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60238",
    "display" : "Anti-TB Combo [R150/H75/Z400/E275mg] Suspension 1 Tab/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60239",
    "display" : "Amlodipine Suspension 2mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "6024",
    "display" : "Tissue Marking Dye Green"
  },
  {
    "code" : "60240",
    "display" : "Amitriptyline Suspension 10mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60241",
    "display" : "Allopurinol Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60242",
    "display" : "Aciclovir Suspension 50mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60243",
    "display" : "Acetazolamide Suspension 25mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60244",
    "display" : "Abacavir Suspension 20mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60245",
    "display" : "Ceftazidime with avibactam - inj 2g with 500mg avibactam (powder for infusion)"
  },
  {
    "code" : "60246",
    "display" : "Aztreonam - inj 1g (powder for injection)"
  },
  {
    "code" : "60247",
    "display" : "Tigecycline - Inj 50mg (powder for injection)"
  },
  {
    "code" : "60248",
    "display" : "Cefiderocol - Inj 1g (powder for injection)"
  },
  {
    "code" : "60249",
    "display" : "Nevirapine Tablet 400mg"
  },
  {
    "code" : "6025",
    "display" : "Tissue Marking Dye Yellow"
  },
  {
    "code" : "60250",
    "display" : "Metoprolol Tablet 25mg"
  },
  {
    "code" : "60251",
    "display" : "Carvedilol Tablet 12.5mg"
  },
  {
    "code" : "60252",
    "display" : "Potassium Chloride Elixir 10% (20mg/15ml)"
  },
  {
    "code" : "60253",
    "display" : "Doxazosin Mesylate Tablet 1mg"
  },
  {
    "code" : "60254",
    "display" : "Atenolol Tablet 100mg"
  },
  {
    "code" : "60255",
    "display" : "Fluconazole Tablet 100mg5kg"
  },
  {
    "code" : "60256",
    "display" : "Amlodipine Tablet 2.5mg"
  },
  {
    "code" : "60257",
    "display" : "Betamethasone Ointment 0.05%"
  },
  {
    "code" : "60258",
    "display" : "Prazosin HCI Capsule 1mg"
  },
  {
    "code" : "60259",
    "display" : "Metformin Tablet 1000mg"
  },
  {
    "code" : "6026",
    "display" : "BD Lithium Heparin 6mL"
  },
  {
    "code" : "60260",
    "display" : "Pantoprazole Sodium Tablet 40mg"
  },
  {
    "code" : "60261",
    "display" : "Sodium Bicarbonate 840mg"
  },
  {
    "code" : "60262",
    "display" : "Calcium and Vit D [Caltrate 600mg]"
  },
  {
    "code" : "60263",
    "display" : "Denosumab Injection 120mg (Esentra)"
  },
  {
    "code" : "60264",
    "display" : "Triptorelin Injection 22.5mg (Pamorelin)"
  },
  {
    "code" : "60265",
    "display" : "Thyroxine (Levothyroxine) Suspension 50mcg/1ml"
  },
  {
    "code" : "60266",
    "display" : "Abacavir Sulphate and Lamivudine - Tab dispersible 120mg/60mg (bottle)"
  },
  {
    "code" : "60266A",
    "display" : "Abacavir Sulphate and Lamivudine - Tab dispersible 120mg/60mg (Single Score)"
  },
  {
    "code" : "60267",
    "display" : "Deferoxamine (Deferasirox) tablets 500mg"
  },
  {
    "code" : "60268",
    "display" : "Deferoxamine (Deferasirox) tablets 360mg"
  },
  {
    "code" : "60269",
    "display" : "Sodium Chloride Injection 20%"
  },
  {
    "code" : "6027",
    "display" : "BD Lithium Heparin 2mL"
  },
  {
    "code" : "60270",
    "display" : "Obstetric Cream 50g"
  },
  {
    "code" : "60271",
    "display" : "Abacavir sulphate with lamivudine - Tab 600mg/300 mg"
  },
  {
    "code" : "60272",
    "display" : "Abacavir with Lamivudine - Tab dispersible 120mg/60mg"
  },
  {
    "code" : "60273",
    "display" : "Terbinafine Suspension 25mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "60274",
    "display" : "Ciclosporin (Cyclosporin) Tablet/Capsule 100mg"
  },
  {
    "code" : "60275",
    "display" : "Calcitonin Injection 100mg"
  },
  {
    "code" : "60276",
    "display" : "Pamidronate Injection 300mg"
  },
  {
    "code" : "60277",
    "display" : "Tranexamic Acid 500mg/5ml"
  },
  {
    "code" : "60278",
    "display" : "Human HepTITIS Immunoglobulin 100IU"
  },
  {
    "code" : "60279",
    "display" : "Pneumococcal Cojugate Vaccine (20vPCV)"
  },
  {
    "code" : "6028",
    "display" : "Staining Racks Steel 24 Slides"
  },
  {
    "code" : "60280",
    "display" : "Nirmatreliv 150mg/Ritonavir 100mg Tablets"
  },
  {
    "code" : "60281",
    "display" : "Ketoconazole Shampoo"
  },
  {
    "code" : "60282",
    "display" : "Whitfields (Benzoic acid and salicylic acid) Cream 50g"
  },
  {
    "code" : "60283",
    "display" : "Terbinafine 1% Topical Cream"
  },
  {
    "code" : "60284",
    "display" : "Metoprolol Tablets 25/50mg"
  },
  {
    "code" : "60285",
    "display" : "Metoprolol Tablets 47.5mg"
  },
  {
    "code" : "60286",
    "display" : "Calcium Carbonate Injection"
  },
  {
    "code" : "60287",
    "display" : "Calcium Gluconate Injection"
  },
  {
    "code" : "60288",
    "display" : "First Aid Kit Class A"
  },
  {
    "code" : "60289",
    "display" : "IEHK2017 Kit"
  },
  {
    "code" : "6029",
    "display" : "Staining Racks Plastic 24 Slides"
  },
  {
    "code" : "60290",
    "display" : "IEHK2017 Kit Basic Unit"
  },
  {
    "code" : "60291",
    "display" : "Midwifery Kit"
  },
  {
    "code" : "60292",
    "display" : "Abacavir + Lamivudine 120mg/60mg"
  },
  {
    "code" : "60293",
    "display" : "Abacavir + Lamivudine 600mg/300mg"
  },
  {
    "code" : "60294",
    "display" : "Darunavir (ethanolate)/ Ritonavir Tablet  800mg/100mg"
  },
  {
    "code" : "60295",
    "display" : "Empaglifozin 10mg tablets"
  },
  {
    "code" : "60295A",
    "display" : "Empagliflozin 25mg tablets"
  },
  {
    "code" : "60296",
    "display" : "Clobetasol [Dermosol] Cream"
  },
  {
    "code" : "60297",
    "display" : "Dolutegravir 20mg Dispersible Tablets"
  },
  {
    "code" : "60298",
    "display" : "Abacavir/Lamivudine 300/150 dispersible Tablet"
  },
  {
    "code" : "60299",
    "display" : "Lopinavir/Ritonavir 100/25 dispersible tablet"
  },
  {
    "code" : "6030",
    "display" : "Slide Trays Plastic 20 Slides"
  },
  {
    "code" : "60300",
    "display" : "Lopinavir/ Ritonavir 40/10 dispersible tablet"
  },
  {
    "code" : "60301",
    "display" : "Paromomycin 250mg"
  },
  {
    "code" : "60302",
    "display" : "Infant Soya Milk Formula (eg, S26 soya or karicare soy formula)"
  },
  {
    "code" : "60303",
    "display" : "Preterm infant Formula (eg Enfamil, premature SMA, Similac 24)"
  },
  {
    "code" : "60304",
    "display" : "Human Breast milk fortifiers (HMF) (S26 HMF, NAN HMF, NUTRIPREM)"
  },
  {
    "code" : "60305",
    "display" : "Tenofovir alafenamide+emtricitabine25mg/200mg"
  },
  {
    "code" : "60306",
    "display" : "Medicine Counting Tray with Spatula"
  },
  {
    "code" : "6031",
    "display" : "Slide Trays Cardboard 20 Slides"
  },
  {
    "code" : "6032",
    "display" : "Slide Trays Metals 20 Slides"
  },
  {
    "code" : "60321",
    "display" : "Sodium picosulfate/magnesium carbonate/citric acid - Powder for oral solution"
  },
  {
    "code" : "60326",
    "display" : "Cefazolin Injection 1g"
  },
  {
    "code" : "6033",
    "display" : "Slide Trays Plastic Kartel 100 Slides"
  },
  {
    "code" : "6034",
    "display" : "Digital Dual Timer"
  },
  {
    "code" : "60349",
    "display" : "Nimodipine 30mg Tablets"
  },
  {
    "code" : "6035",
    "display" : "Digital Dual Temperature Record/Timer"
  },
  {
    "code" : "6036",
    "display" : "Pipettes, Volumetric Glass 5mL"
  },
  {
    "code" : "60369",
    "display" : "Cefazolin Injection 2gm"
  },
  {
    "code" : "6037",
    "display" : "Pipettes, Volumetric Glass 3mL"
  },
  {
    "code" : "60374",
    "display" : "Diclofenac Sodium 100mg Gel x 1 Tube"
  },
  {
    "code" : "60376",
    "display" : "Amoxicillin-Clavulanate Potassium 875mg-125mg"
  },
  {
    "code" : "6038",
    "display" : "Pipettes, Volumetric Glass 2mL"
  },
  {
    "code" : "60385",
    "display" : "Carboplatin Injection 10mg/ml"
  },
  {
    "code" : "6039",
    "display" : "Pipettes, Volumetric Glass 1mL"
  },
  {
    "code" : "6040",
    "display" : "Stopwatch"
  },
  {
    "code" : "60401",
    "display" : "Rifapentine/isoniazid 300mg/300mg"
  },
  {
    "code" : "6041",
    "display" : "API Coryne Kit (12T) 20900"
  },
  {
    "code" : "6042",
    "display" : "Bacteroides Fragilis ATCC 252855"
  },
  {
    "code" : "6043",
    "display" : "Azithromycin Tablets 500mg"
  },
  {
    "code" : "60434",
    "display" : "Pretonamid Tablets 200mg"
  },
  {
    "code" : "60438",
    "display" : "Bedaquiline 20 mg uncoated tablets, pack of 60, HDPE container(s): Bdq-20-(L)-60"
  },
  {
    "code" : "6044",
    "display" : "Hydroxycarbamide (Hydroxyurea) Capsules 500mg"
  },
  {
    "code" : "6045",
    "display" : "Composite Polishing System, Disc , Strip , Moore Mandrels (Disc Kit Pop On/Flexi"
  },
  {
    "code" : "60451",
    "display" : "Linezolid 150 mg dispersible tablets, pack of 100, Strip(s): Lzd-150-(B-DT)-100"
  },
  {
    "code" : "60454",
    "display" : "Moxifloxacin hydrochloride 100 mg dispersible tablets, pack of 100, Blister(s): Mfx-100-(B-DT)-100"
  },
  {
    "code" : "60458",
    "display" : "Rifanpetine-Isoniazid 300mg/300mg Tablet  (for TPT)"
  },
  {
    "code" : "6046",
    "display" : "Mandrels for Disc Screw"
  },
  {
    "code" : "60473",
    "display" : "Letrozole 2.5mg"
  },
  {
    "code" : "60477",
    "display" : "Fluconazole Suspension 50mg/ml  (EXTEMPORANEOUS)"
  },
  {
    "code" : "6048",
    "display" : "Burs Air Rotor for Cavity Prep, TC High Speed Fiss Size 018"
  },
  {
    "code" : "6049",
    "display" : "Burs Air Rotor for Cavity Prep, TC High Speed Fiss Size 016"
  },
  {
    "code" : "6050",
    "display" : "Burs Air Rotor for Cavity Prep, TC High Speed Fiss Size 014"
  },
  {
    "code" : "6052",
    "display" : "Burs Air Rotor for Cavity Prep, TC High Speed Round Size 021"
  },
  {
    "code" : "6053",
    "display" : "Burs Diamond Cutting Tapered Coarse Size 016"
  },
  {
    "code" : "6054",
    "display" : "Burs Diamond Cutting Tapered Fine Size 016"
  },
  {
    "code" : "6055",
    "display" : "Burs Diamond Cutting Tapered Coarse Size 012"
  },
  {
    "code" : "6056",
    "display" : "Burs Diamond Cutting Tapered Fine Size 012"
  },
  {
    "code" : "6057",
    "display" : "Burs Diamond Finishing, Assorted, Fine & Extra Fine"
  },
  {
    "code" : "6058",
    "display" : "E-Z Cleanser - 100mL BC3000 Plus Analyser"
  },
  {
    "code" : "6059",
    "display" : "105-002225-00 PROBE CLEANSER (M-68/EN 50ml x 1) BC-3000Plus Analyser"
  },
  {
    "code" : "6060",
    "display" : "S30 Calibrator: 1 x 3.0mL BC3000 Plus Analyser"
  },
  {
    "code" : "6062",
    "display" : "S30 Calibrator: 2 x 3.0mL BC3000 Plus Analyser"
  },
  {
    "code" : "6063",
    "display" : "B30 Control: 6 x 3.0mL (2L/2N/2H) BC-3000 Plus Analyser"
  },
  {
    "code" : "607",
    "display" : "Bag Autoclave Code C Size 159 x 79 x 235mm"
  },
  {
    "code" : "6081",
    "display" : "BS200 Preventive Maintenance Kit"
  },
  {
    "code" : "6082",
    "display" : "BS200 Liquid System Maintenance Kit"
  },
  {
    "code" : "6083",
    "display" : "CD80 Detergent 2L Bottle - BS-800M1 Consumables"
  },
  {
    "code" : "6084",
    "display" : "MR Buffer Solution 2L Bottle"
  },
  {
    "code" : "6085",
    "display" : "MR Detergent Solution 100mL Bottle - BS800M1 Consumables"
  },
  {
    "code" : "6086",
    "display" : "MR Serum Standard 100mL Bottle, High, Low - BS800M1 Consumables"
  },
  {
    "code" : "6088",
    "display" : "Podophyllin Tincture 0.5%"
  },
  {
    "code" : "6089",
    "display" : "MR Urine Standard - BS800M1 Consumables"
  },
  {
    "code" : "6090",
    "display" : "MR Na/K Check Solution - BS800M1 Consumables"
  },
  {
    "code" : "6091",
    "display" : "MR Urine Quality Control - BS800M1 Consumables"
  },
  {
    "code" : "6092",
    "display" : "Sodium Electrode BS800"
  },
  {
    "code" : "6093",
    "display" : "Potassium Electrode BS800"
  },
  {
    "code" : "6094",
    "display" : "Chloride Electrode BS800"
  },
  {
    "code" : "6095",
    "display" : "Reference Electrode - BS800"
  },
  {
    "code" : "6096",
    "display" : "Calibrator Pack (A/B)"
  },
  {
    "code" : "6097",
    "display" : "Electrode (Na) - Carelyte 503 Electrolyte Analyser"
  },
  {
    "code" : "6098",
    "display" : "Electrode (K) - Carelyte 503 Electrode Analyser"
  },
  {
    "code" : "6099",
    "display" : "Electrode (CI) - Carelyte 503 Electrolyte Analyser"
  },
  {
    "code" : "61",
    "display" : "Chloramphenicol Injection 1g"
  },
  {
    "code" : "6100",
    "display" : "Electrode Filling Solution - Carelyte 503 Electrolyte Analyser"
  },
  {
    "code" : "6101",
    "display" : "Cleaning Solution - Carelyte 503 Electrolyte Analyser"
  },
  {
    "code" : "6102",
    "display" : "Pump Tubing, Carelyte 503 Electrolyte Analyser"
  },
  {
    "code" : "6104",
    "display" : "Albumin 60mL - BS-800M1 Reagent"
  },
  {
    "code" : "6105",
    "display" : "ALP - BS800M1 Reagent"
  },
  {
    "code" : "6106",
    "display" : "ALT - BS800M1 Reagent"
  },
  {
    "code" : "6107",
    "display" : "Amylase - BS-800M1 Reagent"
  },
  {
    "code" : "6108",
    "display" : "AST - BS800M1 Reagent"
  },
  {
    "code" : "6109",
    "display" : "Direct Bilirubin (VOX) - BS800M1 Reagent"
  },
  {
    "code" : "611",
    "display" : "Bag Autoclave Code E Size 190 x 65 x 250mm"
  },
  {
    "code" : "6110",
    "display" : "Total Bilirubin (VOX) - BS800M1 Reagent"
  },
  {
    "code" : "6111",
    "display" : "Calcium BS-800M1 Reagent"
  },
  {
    "code" : "6112",
    "display" : "CK - BS800M1 Reagent"
  },
  {
    "code" : "6119",
    "display" : "Creatinine J - BS800M1 Reagent"
  },
  {
    "code" : "6120",
    "display" : "GGT - BS-800M1 Reagent"
  },
  {
    "code" : "6121",
    "display" : "Glucose HK - BS-800M1 Reagent"
  },
  {
    "code" : "6122",
    "display" : "HDL Cholesterol - BS-800M1 Reagent"
  },
  {
    "code" : "6123",
    "display" : "LDH - BS800M1 Reagent"
  },
  {
    "code" : "6124",
    "display" : "LDL Cholesterol - BS800M1 Reagent"
  },
  {
    "code" : "6125",
    "display" : "Magnesium - BS800M1 Reagent"
  },
  {
    "code" : "6126",
    "display" : "Phosphorous - BS-800M1 Reagent"
  },
  {
    "code" : "6127",
    "display" : "Total Cholesterol - BS800M1 Reagent"
  },
  {
    "code" : "6128",
    "display" : "Triglycerides - BS800M1 Reagent"
  },
  {
    "code" : "6129",
    "display" : "Total Protein - BS800M1 Reagent"
  },
  {
    "code" : "6130",
    "display" : "Uric Acid - BS800M1 Reagent"
  },
  {
    "code" : "6131",
    "display" : "Urea - BS800M1 Reagent"
  },
  {
    "code" : "6132",
    "display" : "HbA1c BS800M1 Reagent"
  },
  {
    "code" : "6133",
    "display" : "RF - BS-800M1 Reagent"
  },
  {
    "code" : "6134",
    "display" : "ASO: BS800M1 Reagent"
  },
  {
    "code" : "6138",
    "display" : "Multi Control Sera N 5mL - BS800M1 Consumables"
  },
  {
    "code" : "6139",
    "display" : "Multi Control Sera P 5mL - BS800M1 Consumables"
  },
  {
    "code" : "6140",
    "display" : "Multi Sera Calibrator 3mL - BS800M1 Consumables"
  },
  {
    "code" : "6141",
    "display" : "Lipids Calibrator 1mL - BS800M1 Consumables"
  },
  {
    "code" : "6142",
    "display" : "Lipids Control N 3mL - BS800M1 Consumables"
  },
  {
    "code" : "6143",
    "display" : "Lipids Control P 3mL - BS800M1 Consumables"
  },
  {
    "code" : "6145",
    "display" : "Glucose - BS 200 Reagent"
  },
  {
    "code" : "6146",
    "display" : "Urea - BS200 Reagent"
  },
  {
    "code" : "6147",
    "display" : "Creatinine - BS200 Reagent"
  },
  {
    "code" : "6148",
    "display" : "Cholesterol - BS200 Reagent"
  },
  {
    "code" : "6149",
    "display" : "Triglyceride - BS200 Reagent"
  },
  {
    "code" : "6150",
    "display" : "HDL Cholesterol - BS 200 Reagent"
  },
  {
    "code" : "6151",
    "display" : "Bilirubin Total - BS 200 Reagent"
  },
  {
    "code" : "6152",
    "display" : "Creatinine Kinase - BS200 Reagent"
  },
  {
    "code" : "6153",
    "display" : "Na Electrode ISE Module - BS200 Reagent"
  },
  {
    "code" : "6154",
    "display" : "K Electrode ISE Module - BS200 Reagent"
  },
  {
    "code" : "6155",
    "display" : "Cl Electrode ISE Module - BS200 Reagent"
  },
  {
    "code" : "6156",
    "display" : "Reference Electrode ISE Module - BS200 Reagent"
  },
  {
    "code" : "6157",
    "display" : "Reagent Module (Cal A, Cal B, Waste) ISE Module - BS200 Reagent"
  },
  {
    "code" : "6158",
    "display" : "Urine Diluent 125mL - BS200 Reagent"
  },
  {
    "code" : "6159",
    "display" : "Cleaning Solution Kit - BS200 Reagent"
  },
  {
    "code" : "616",
    "display" : "Bag Autoclave Code F Size 140 x 50 x 330mm"
  },
  {
    "code" : "6160",
    "display" : "Tri Level Quality Control Kit - BS200 Reagent"
  },
  {
    "code" : "6161",
    "display" : "Reaction Cuvette - BS200 Reagent"
  },
  {
    "code" : "6163",
    "display" : "CD80 Detergent 1L - BS 200 Reagent"
  },
  {
    "code" : "6166",
    "display" : "Microtube 2.0mL, Cryogenic Vial"
  },
  {
    "code" : "6169",
    "display" : "Phosphoric Acid 100g"
  },
  {
    "code" : "6173",
    "display" : "Aniline Blue"
  },
  {
    "code" : "6175",
    "display" : "Silver Nitrate 250g"
  },
  {
    "code" : "6179",
    "display" : "Valve Module"
  },
  {
    "code" : "6182",
    "display" : "Pipettes, Glass 5mL Bulb"
  },
  {
    "code" : "6186",
    "display" : "Lead Eye Glass Standard"
  },
  {
    "code" : "6187",
    "display" : "Inflator & Pump for Enema Kits"
  },
  {
    "code" : "6188",
    "display" : "Apron, Lead Aprons with Back Strapping (X-Ray Protective), Thickness 0.5mm, Size"
  },
  {
    "code" : "6189",
    "display" : "Apron, Lead Aprons with Back Strapping (X-Ray Protective), Thickness 0.5mm, Size"
  },
  {
    "code" : "619",
    "display" : "Bag Autoclave Code H Size 180 x 95 x 380mm"
  },
  {
    "code" : "6190",
    "display" : "Apron, Lead Aprons with Back Strapping (X-Ray Protective), Thickness 0.5mm, Size"
  },
  {
    "code" : "6191",
    "display" : "Apron, Lead Aprons with Back Strapping (X-Ray Protective), Thickness 0.5mm, Size"
  },
  {
    "code" : "6192",
    "display" : "Apron, Lead Aprons with Back Strapping (X-Ray Protective), Thickness 0.5mm, Size"
  },
  {
    "code" : "6193",
    "display" : "Stationary Grid Plate 17 x 14 Parallel"
  },
  {
    "code" : "62",
    "display" : "Chloramphenicol Eye Drops 0.5%"
  },
  {
    "code" : "6202",
    "display" : "Sodium Hypochlorite Disinfectant Solution 12.5% (20L or 25L)"
  },
  {
    "code" : "6203",
    "display" : "Noradrenaline Injection 1mg/mL"
  },
  {
    "code" : "6208",
    "display" : "Terbinafine Tablets 250mg"
  },
  {
    "code" : "6212",
    "display" : "Cortex Screw 4.5mm, Self-Tapping 46mm"
  },
  {
    "code" : "6213",
    "display" : "Cortex Screw 4.5mm, 50mm"
  },
  {
    "code" : "6214",
    "display" : "Locking Bolt, 3.9mm, 44mm"
  },
  {
    "code" : "6215",
    "display" : "Locking Bolt, 4.9mm, 26mm"
  },
  {
    "code" : "6216",
    "display" : "Locking Bolt, 4.9mm, 28mm"
  },
  {
    "code" : "6217",
    "display" : "Locking Bolt, 4.9mm, 30mm"
  },
  {
    "code" : "6218",
    "display" : "Locking Bolt, 4.9mm, 32mm"
  },
  {
    "code" : "6219",
    "display" : "Locking Bolt, 4.9mm, 34mm"
  },
  {
    "code" : "622",
    "display" : "Bag Autoclave Code Q Size 128 x 50 x 190mm"
  },
  {
    "code" : "6220",
    "display" : "Locking Bolt, 4.9mm, 36mm"
  },
  {
    "code" : "6221",
    "display" : "Locking Bolt, 4.9mm, 38mm"
  },
  {
    "code" : "6222",
    "display" : "Locking Bolt, 4.9mm, 40mm"
  },
  {
    "code" : "6223",
    "display" : "Locking Bolt, 4.9mm, 42mm"
  },
  {
    "code" : "6224",
    "display" : "Locking Bolt, 4.9mm, 46mm"
  },
  {
    "code" : "6225",
    "display" : "Locking Bolt, 4.9mm, 54mm"
  },
  {
    "code" : "6226",
    "display" : "Locking Bolt, 4.9mm, 56mm"
  },
  {
    "code" : "6227",
    "display" : "Locking Bolt, 4.9mm, 58mm"
  },
  {
    "code" : "6228",
    "display" : "Locking Bolt, 4.9mm, 60mm"
  },
  {
    "code" : "6229",
    "display" : "Drill Bit 3.2mm L 195/170mm"
  },
  {
    "code" : "6230",
    "display" : "Reamer Head 10.0mm"
  },
  {
    "code" : "6231",
    "display" : "Reamer Head 12.0mm"
  },
  {
    "code" : "6233",
    "display" : "Ventriculoperitoneal Shunt, Fixed, Low Pressure SH223 System"
  },
  {
    "code" : "6234",
    "display" : "Suction Tube 2m, Non-toxic Medical Grade PVC (Soft Tube & Tube with Rib)"
  },
  {
    "code" : "6235",
    "display" : "Endotracheal Tube Size 8.5, Cuffed Hi Vol/Low Press X-ray Detectable, Oral Rae"
  },
  {
    "code" : "6236",
    "display" : "Endotracheal Tube Size 8.5, Cuffed Hi Vol/Low Press X-ray Detectable, Reinforced"
  },
  {
    "code" : "6237",
    "display" : "Endotracheal Tube, Neonatal Size 4.5, Uncuffed X-ray Det, Oral Rae, Vocal Guide"
  },
  {
    "code" : "6238",
    "display" : "Endotracheal Tube, Neonatal Size 5, Cuffed X-ray Detectable, Normal"
  },
  {
    "code" : "6239",
    "display" : "Endotracheal Tube, Neonatal Size 5, Uncuffed X-ray Detectable, Oral Rae"
  },
  {
    "code" : "6240",
    "display" : "Endotracheal Tube, Neonatal Size 5.5, Cuffed X-ray Detectable, Oral Rae"
  },
  {
    "code" : "6241",
    "display" : "Laryngeal Masks Size 3 Individually Wrapped"
  },
  {
    "code" : "6242",
    "display" : "Laryngeal Mask Size 2 Individually Wrapped"
  },
  {
    "code" : "6243",
    "display" : "Laryngeal Masks Size 4 Individually Wrapped"
  },
  {
    "code" : "6247",
    "display" : "Cefotaxime Injection 500mg"
  },
  {
    "code" : "625",
    "display" : "Bag Autoclave Code V Size 90 x 50 x 155mm"
  },
  {
    "code" : "6262",
    "display" : "Syringe Caps Sterile"
  },
  {
    "code" : "6263",
    "display" : "Sodium Chloride 0.9% Injection 250mL Bag"
  },
  {
    "code" : "6265",
    "display" : "Label, Cytotoxic Waste Warning"
  },
  {
    "code" : "6266",
    "display" : "Football/EGG Diamond Finishing Bur"
  },
  {
    "code" : "6267",
    "display" : "Carbide Fissure"
  },
  {
    "code" : "6273",
    "display" : "Giemsa Stain Solution 500mL"
  },
  {
    "code" : "6282",
    "display" : "Thermal Printer Paper"
  },
  {
    "code" : "6283",
    "display" : "Serum Sample Tube (Blue Cap) - Spotchem EZ SP4430"
  },
  {
    "code" : "6284",
    "display" : "Centrifuge Cup - Spotchem SP-4430"
  },
  {
    "code" : "6285",
    "display" : "Tip Set (EZ) - Spotchem SP4430"
  },
  {
    "code" : "6286",
    "display" : "Sample Rack (for 30 Sample Tubes) - Spotchem SP4430"
  },
  {
    "code" : "6287",
    "display" : "Glucose Strips #77160 - Spotchem EZ SP4430"
  },
  {
    "code" : "6288",
    "display" : "Uric Acid Strips #77161 - Spotchem EZ SP4430"
  },
  {
    "code" : "6289",
    "display" : "Total Cholesterol Strips #77162 - Spotchem EZ SP4430"
  },
  {
    "code" : "6290",
    "display" : "Triglyceride Strips #77163 - Spotchem EZ SP4430"
  },
  {
    "code" : "6291",
    "display" : "Blood Urea Nitrogen Strips #77164 - Spotchem EZ SP-4430"
  },
  {
    "code" : "6292",
    "display" : "Total Bilirubin Strips #77165 - Spotchem EZ SP4430"
  },
  {
    "code" : "6293",
    "display" : "Glutamic Oxalacetic Transaminase (AST) Strips #77169 - Spotchem EZ SP4430"
  },
  {
    "code" : "6294",
    "display" : "Glutamic Pyruvic Transaminase (ALT) Strips #77170 - Spotchem EZ SP4430"
  },
  {
    "code" : "6295",
    "display" : "Lactate Dehydrogenase Strips #77171 - Spotchem EZ SP-4430"
  },
  {
    "code" : "6296",
    "display" : "Creatine Phosphokinase Strips #77172 - Spotchem EZ SP4430"
  },
  {
    "code" : "6297",
    "display" : "Amylase Strips #77174 - Spotchem EZ SP4430"
  },
  {
    "code" : "6298",
    "display" : "Alkaline Phosphatase Strips #77176 - Spotchem EZ SP4430"
  },
  {
    "code" : "6299",
    "display" : "Creatinine Strips #77177 - Spotchem EZ SP4430"
  },
  {
    "code" : "63",
    "display" : "Chloramphenicol Eye Ointment 1%"
  },
  {
    "code" : "6300",
    "display" : "HDL Cholesterol #77181 - Spotchem EZ SP4430"
  },
  {
    "code" : "6303",
    "display" : "Gown, Surgical, Sterile"
  },
  {
    "code" : "6305",
    "display" : "Bag Spikes"
  },
  {
    "code" : "6306",
    "display" : "Dispensing Pins (Codan Spikes)"
  },
  {
    "code" : "6307",
    "display" : "Port Seals"
  },
  {
    "code" : "6308",
    "display" : "Bag Empty Sterile, 500mL"
  },
  {
    "code" : "6309",
    "display" : "Needle 5 micron Filter"
  },
  {
    "code" : "6310",
    "display" : "Syringe Tip Connectors"
  },
  {
    "code" : "6311",
    "display" : "Isopropyl Alcohol (Azo) Wipes"
  },
  {
    "code" : "6312",
    "display" : "Arm Sleeves, Protective, Sterile"
  },
  {
    "code" : "6313",
    "display" : "Label, Caution - Cytotoxic Warning (Purple Coloured)"
  },
  {
    "code" : "6314",
    "display" : "Spill Kit"
  },
  {
    "code" : "6315",
    "display" : "Dextrose 5% Injection 500mL Bag"
  },
  {
    "code" : "6316",
    "display" : "Combi Lock Luer Pug"
  },
  {
    "code" : "6322",
    "display" : "Rotavirus Oral Vaccine (Rotarix) 1.5mL (1 Dose)"
  },
  {
    "code" : "6323",
    "display" : "Synflorix Vaccine"
  },
  {
    "code" : "6324",
    "display" : "HPV (Human Papillomavirus) Vaccine 0.5mL (Cervarix) (1 Dose/Syringe)"
  },
  {
    "code" : "6327",
    "display" : "Oxycodone Tablets 20mg"
  },
  {
    "code" : "634",
    "display" : "Bag Blood Triple Circle with Citrate Phosphate Double Dextrose"
  },
  {
    "code" : "6341",
    "display" : "Bilirubin Direct Kit (Vox Method)"
  },
  {
    "code" : "6364",
    "display" : "Excavator Medium 1.5mm"
  },
  {
    "code" : "638",
    "display" : "Gloves Elbow"
  },
  {
    "code" : "6383",
    "display" : "Reference Electrode - Carelyte"
  },
  {
    "code" : "64",
    "display" : "Chloramphenicol Suspension 125mg/5mL"
  },
  {
    "code" : "640",
    "display" : "Bag Colostomy Stoma Drainable Pouch 45mm, Skin Barrier, Flange Cut Fit 45mm-70mm"
  },
  {
    "code" : "6400",
    "display" : "Shoe Covers, Sterile"
  },
  {
    "code" : "6401",
    "display" : "Pheumococcal 23G Needle"
  },
  {
    "code" : "6402",
    "display" : "Syringe Insulin (Luer-Lock) 3mL"
  },
  {
    "code" : "6403",
    "display" : "Syringe Insulin (Luer-Lock) 10mL"
  },
  {
    "code" : "6404",
    "display" : "Syringe Insulin (Luer-Lock) 30mL"
  },
  {
    "code" : "6405",
    "display" : "Syringe Insulin (Luer-Lock) 50/60mL"
  },
  {
    "code" : "6406",
    "display" : "Mask, Face Mask, 3ply High Filtration"
  },
  {
    "code" : "6407",
    "display" : "Shoe Covers Plastic"
  },
  {
    "code" : "6410",
    "display" : "BD MGIT 7mL Indicator Tubes"
  },
  {
    "code" : "6411",
    "display" : "BD MGIT OADC"
  },
  {
    "code" : "6412",
    "display" : "Orthophosphoric Acid 85%, Liquid Form"
  },
  {
    "code" : "6413",
    "display" : "Lowenstein-Jensen Slopes with Pyruvate - (Bulk Pack)"
  },
  {
    "code" : "6414",
    "display" : "Ammonium Iron (III) Citrate (Green) Ajax 892"
  },
  {
    "code" : "6415",
    "display" : "Bromothymol Blue, 5g"
  },
  {
    "code" : "6416",
    "display" : "Phenol Mallinckrodt - Loose Crystals, 0028-04"
  },
  {
    "code" : "6417",
    "display" : "MPT64 Immunochromatographic Test Kits, Identification Test"
  },
  {
    "code" : "6419",
    "display" : "BD Bactec MGIT 960 SIRE Kit"
  },
  {
    "code" : "6420",
    "display" : "BD Bactec MGIT 960 PZA Medium"
  },
  {
    "code" : "6421",
    "display" : "BD MGIT PZA KITS"
  },
  {
    "code" : "6423",
    "display" : "Cryotube 2mL Graduated Free Standing Screw Cap Microtube, Sterile, O-Ring"
  },
  {
    "code" : "6424",
    "display" : "pH Indicator Strips, pH 5-10, Non-bleeding"
  },
  {
    "code" : "6425",
    "display" : "Pipette Tips - Pipettes for Size Pipettes P200"
  },
  {
    "code" : "6426",
    "display" : "Pipette Tips - Pipettes for Size 100"
  },
  {
    "code" : "6427",
    "display" : "Pipette Tips - Pipettes for Size Pipettes P1000"
  },
  {
    "code" : "6428",
    "display" : "UVC Bottles - Yellow Cap for Specimen Decontamination, Sterile (30mL)"
  },
  {
    "code" : "6429",
    "display" : "Small Size Biohazards - Autoclave Bag, Yellow 300 x 560mm"
  },
  {
    "code" : "643",
    "display" : "Bag Urine Drainage, Adult w Outlet Non-Return Valve 2000mL, Longtube, Unsterile"
  },
  {
    "code" : "6430",
    "display" : "Biohazardous Waste Container"
  },
  {
    "code" : "6431",
    "display" : "Bench Roll - White Bench Roll Cover"
  },
  {
    "code" : "6432",
    "display" : "Parafilm Nesco Film"
  },
  {
    "code" : "6433",
    "display" : "Raven Spore Strips"
  },
  {
    "code" : "6434",
    "display" : "Universal Spill Kits"
  },
  {
    "code" : "6438",
    "display" : "BC3000 Printer Paper"
  },
  {
    "code" : "6439",
    "display" : "Barcode Label Size"
  },
  {
    "code" : "6448",
    "display" : "Ciclosporin (Cyclosporin) Tablets 25mg"
  },
  {
    "code" : "645",
    "display" : "Blade Skin Grafting Sterile Watson"
  },
  {
    "code" : "6452",
    "display" : "Stand Holder"
  },
  {
    "code" : "6455",
    "display" : "Forcep Deciduous Upper Molar No.39"
  },
  {
    "code" : "6456",
    "display" : "Forcep Deciduous Lower Molar No. 22"
  },
  {
    "code" : "6457",
    "display" : "Forcep Deciduous Upper Incisor No.37"
  },
  {
    "code" : "6458",
    "display" : "Forcep Deciduous Lower Premolar No. 8"
  },
  {
    "code" : "6460",
    "display" : "065101677001 Cellpack DCL 20L"
  },
  {
    "code" : "6461",
    "display" : "03337006001 Sulfolyser 5L"
  },
  {
    "code" : "6462",
    "display" : "06510213001 Lysercell WNR 2 x 5L"
  },
  {
    "code" : "6463",
    "display" : "06510248001 Fluorocell WNR 2 x 82ml"
  },
  {
    "code" : "6464",
    "display" : "06510221001 Lysercell WDF 2 x 5L"
  },
  {
    "code" : "6465",
    "display" : "06510256001 Fluorocell WDF 2 x 42mL"
  },
  {
    "code" : "6466",
    "display" : "06510205001 Cellpack DFL 2 x 1L"
  },
  {
    "code" : "6467",
    "display" : "06510272001 Fluorocell RET 2 x 12mL"
  },
  {
    "code" : "6468",
    "display" : "12215292001 Cellclean CL 50 Detergente"
  },
  {
    "code" : "6471",
    "display" : "06510388001 XN Check Level 1, 8 x 3.0 mL"
  },
  {
    "code" : "6472",
    "display" : "06510396001 XN Check Level 2, 8 x 3.0 mL"
  },
  {
    "code" : "6473",
    "display" : "06510400001 XN Check Level 3, 8 x 3.0 mL"
  },
  {
    "code" : "6477",
    "display" : "Midazolam Injection 15mg/3mL"
  },
  {
    "code" : "6478",
    "display" : "Midazolam Injection 5mg/1mL"
  },
  {
    "code" : "648",
    "display" : "Blade Surgical Scalpel No. 10 Sterile Individually Wrappled"
  },
  {
    "code" : "6483",
    "display" : "Drill Bit for Mini Quick Coupling"
  },
  {
    "code" : "6484",
    "display" : "Mandible Cortex Screw 1.55, Self-tapping Pure Titanium"
  },
  {
    "code" : "6485",
    "display" : "IMF Screw Set with Stainless Steel Implants"
  },
  {
    "code" : "6487",
    "display" : "Handle Medium with Mini Quick Coupling"
  },
  {
    "code" : "6488",
    "display" : "Double Drill Sleeve 2.0/1.5"
  },
  {
    "code" : "6489",
    "display" : "Depth Gauge for 1.5 to 2.0mm Screw"
  },
  {
    "code" : "6490",
    "display" : "Forcep Plate Holding for Plates"
  },
  {
    "code" : "6491",
    "display" : "Forcep Screw Holding"
  },
  {
    "code" : "6492",
    "display" : "Plate Holding Instruments"
  },
  {
    "code" : "6493",
    "display" : "Bending Cutting Pliers"
  },
  {
    "code" : "6494",
    "display" : "Universal Pliers Pointed for Plates"
  },
  {
    "code" : "6495",
    "display" : "X-ray Film Holder Positioning Device with Ring Anterior"
  },
  {
    "code" : "6498",
    "display" : "Endodontic Needles 23G"
  },
  {
    "code" : "6499",
    "display" : "Elevator Double Ended Stainless Steel"
  },
  {
    "code" : "65",
    "display" : "Chloroquine Sulphate Tablets 200mg"
  },
  {
    "code" : "650",
    "display" : "Blade Surgical Scalpel No. 11 Sterile Individually Wrapped"
  },
  {
    "code" : "6500",
    "display" : "Lamp 801-BA-80-00001-00"
  },
  {
    "code" : "6501",
    "display" : "Drill Bit for Coupling Screw 2mm, L-100mm, Usable Length 75mm"
  },
  {
    "code" : "6502",
    "display" : "Drill Bit for Coupling Screw 2mm, L-135mm, Usable Length 110mm"
  },
  {
    "code" : "6503",
    "display" : "Stardrive Screwdriver 2.0 Dynamic for Coupling L-42mm"
  },
  {
    "code" : "6504",
    "display" : "Stardrive Screwdriver 2.0 Dynamic for Coupling L-86mm"
  },
  {
    "code" : "6505",
    "display" : "Forcep Deciduous Upper Molar No.101"
  },
  {
    "code" : "6507",
    "display" : "Mandible Cortex Screw 1.55, Self-tapping Pure Titanium L-8mm"
  },
  {
    "code" : "6508",
    "display" : "Mandible Cortex Screw 1.55, Self-tapping Pure Titanium L-10mm"
  },
  {
    "code" : "6513",
    "display" : "Infant Soy Milk"
  },
  {
    "code" : "6514",
    "display" : "CA Clean I"
  },
  {
    "code" : "6515",
    "display" : "SU-40 Reaction Tube"
  },
  {
    "code" : "6517",
    "display" : "Thermal Paper for CA-500"
  },
  {
    "code" : "6519",
    "display" : "Potassium Ferrocyanide Crystals 500g"
  },
  {
    "code" : "6525",
    "display" : "Reference Electrode - Carelyte Filing Solution"
  },
  {
    "code" : "6530",
    "display" : "Litmus Paper Book Red"
  },
  {
    "code" : "6533",
    "display" : "X-ray Sticker Label Size: 14.5 x 17"
  },
  {
    "code" : "6536",
    "display" : "Plumset with Convertable Pin"
  },
  {
    "code" : "6545",
    "display" : "Rifampicin/Isoniazid Tablets 150mg/75mg"
  },
  {
    "code" : "6547",
    "display" : "Rifampicin/Isoniazid Dispersible Tablets 60mg/60mg"
  },
  {
    "code" : "6550",
    "display" : "Aspirin (acetylsalicylic acid) Tablets 100mg"
  },
  {
    "code" : "6552",
    "display" : "Albumin - BS 380 Reagent"
  },
  {
    "code" : "6553",
    "display" : "ALP - BS380 Reagent"
  },
  {
    "code" : "6554",
    "display" : "ALT - BS380 Reagent"
  },
  {
    "code" : "6555",
    "display" : "Amylase - BS 380 Reagent"
  },
  {
    "code" : "6556",
    "display" : "AST - BS380 Reagent"
  },
  {
    "code" : "6557",
    "display" : "Total Bilirubin (VOX) - BS380 Reagent"
  },
  {
    "code" : "6558",
    "display" : "Direct Bilirubin (VOX) - BS380 Reagent"
  },
  {
    "code" : "6559",
    "display" : "CK - BS380 Reagent"
  },
  {
    "code" : "6560",
    "display" : "CKMB - BS380 Reagent"
  },
  {
    "code" : "6561",
    "display" : "Creatinine - BS380 Reagent"
  },
  {
    "code" : "6562",
    "display" : "Glucose - BS 380 Reagent"
  },
  {
    "code" : "6563",
    "display" : "HDL Cholesterol - BS 380 Reagent"
  },
  {
    "code" : "6564",
    "display" : "LDH - BS380 Reagent"
  },
  {
    "code" : "6565",
    "display" : "Total Cholesterol - BS380 Reagent"
  },
  {
    "code" : "6566",
    "display" : "Triglyceride - BS380 Reagent"
  },
  {
    "code" : "6567",
    "display" : "Total Protein - BS380 Reagent"
  },
  {
    "code" : "6568",
    "display" : "Uric Acid - BS380 Reagent"
  },
  {
    "code" : "6569",
    "display" : "Urea - BS380 Reagent"
  },
  {
    "code" : "657",
    "display" : "Blade Surgical Scalpel No. 15 Sterile Individually Wrapped"
  },
  {
    "code" : "6571",
    "display" : "DCP 3.5mm, 7 Hole"
  },
  {
    "code" : "6572",
    "display" : "Assayed Chemistry Premium +L2"
  },
  {
    "code" : "6573",
    "display" : "Assayed Chemistry Premium +L3"
  },
  {
    "code" : "6574",
    "display" : "Endodontic Gel"
  },
  {
    "code" : "6576",
    "display" : "Centering Sleeve for DHS/DCS Wrench"
  },
  {
    "code" : "6577",
    "display" : "DHS Plate 145 deg, 5 Hole, Sterile"
  },
  {
    "code" : "6578",
    "display" : "Introducer, Slide Port, 0.038 inch, Size-6F, Sheath L-11cm"
  },
  {
    "code" : "6579",
    "display" : "Introducer, Slide Port, 0.038 inch, Size-7F, Sheath L-11cm"
  },
  {
    "code" : "658",
    "display" : "Blade Surgical Scalpel No. 24 Sterile Individually Wrappled"
  },
  {
    "code" : "6580",
    "display" : "Catheter Size 5 Fr - JL 3.5"
  },
  {
    "code" : "6581",
    "display" : "Catheter Size 5 Fr - JL 4.0"
  },
  {
    "code" : "6582",
    "display" : "Catheter Size 6 Fr - JL 3.5"
  },
  {
    "code" : "6583",
    "display" : "Catheter Size 6 Fr - JL 4.0"
  },
  {
    "code" : "6584",
    "display" : "Catheter Size 6 Fr - JL 5.0"
  },
  {
    "code" : "6585",
    "display" : "Catheter Size 6 Fr - JL 1.0"
  },
  {
    "code" : "6586",
    "display" : "Catheter Size 6 Fr - JL 2.0"
  },
  {
    "code" : "6587",
    "display" : "Catheter Size 6 Fr - LCB"
  },
  {
    "code" : "6588",
    "display" : "Catheter Size 6 Fr - JR 3.5"
  },
  {
    "code" : "6589",
    "display" : "Catheter Size 6 Fr - JR 4"
  },
  {
    "code" : "659",
    "display" : "Bottle MRC Glass 500mL"
  },
  {
    "code" : "6590",
    "display" : "Catheter Size 6 Fr - JR 5"
  },
  {
    "code" : "6591",
    "display" : "Catheter Size 6 Fr - AR"
  },
  {
    "code" : "6592",
    "display" : "Catheter Size 6 Fr - AR 2"
  },
  {
    "code" : "6593",
    "display" : "Catheter Size 6 Fr - Pig Tail"
  },
  {
    "code" : "6594",
    "display" : "Catheter Size 5 Fr - Pig Tail"
  },
  {
    "code" : "6595",
    "display" : "Catheter Size 6 Fr - IM"
  },
  {
    "code" : "6596",
    "display" : "Guiding Catheter Size 6 Fr - EBU 3.5"
  },
  {
    "code" : "6597",
    "display" : "Guiding Catheter Size 6 Fr - Jr 4"
  },
  {
    "code" : "6598",
    "display" : "Angiography Kit"
  },
  {
    "code" : "6599",
    "display" : "Enalapril Tablets 10mg"
  },
  {
    "code" : "66",
    "display" : "Chlorpromazine Tablets 25mg"
  },
  {
    "code" : "660",
    "display" : "Bottle Suction 1.5L (CIG)"
  },
  {
    "code" : "6601",
    "display" : "Lamivudine/Zidovudine/Nevirapine Tablets 30mg/60mg/50mg"
  },
  {
    "code" : "6603",
    "display" : "Delivery Kit"
  },
  {
    "code" : "6612",
    "display" : "Rifampicin/Isoniazid/Pyrazinamide Dispersible Tablets 60mg/30mg/150mg"
  },
  {
    "code" : "6613",
    "display" : "Rifampicin/Isoniazid/Pyrazinamide/Ethambutol Tablets 150mg/75mg/400mg/275mg"
  },
  {
    "code" : "6615",
    "display" : "Etchant Kit Stae (Blue) 2 x 2mL Syringes"
  },
  {
    "code" : "6616",
    "display" : "MRI Contrast Medium (Gadodiamide Omniscan)"
  },
  {
    "code" : "6617",
    "display" : "Lamivudine/Tenofovir Tablets 300mg/300mg"
  },
  {
    "code" : "6625",
    "display" : "Menzel Glaser Coverslip 24 x 50mm #1"
  },
  {
    "code" : "6628",
    "display" : "Acrylic Trimming BURS Straight Fine Medium"
  },
  {
    "code" : "6629",
    "display" : "Acrylic Trimming BURS Bullet Coarse Medium"
  },
  {
    "code" : "663",
    "display" : "Cervix Brush (Cytobrush)"
  },
  {
    "code" : "6630",
    "display" : "Acrylic Trimming BURS Pear Coarse Medium"
  },
  {
    "code" : "6631",
    "display" : "Acrylic Trimming BURS Tapered Coarse Medium"
  },
  {
    "code" : "6634",
    "display" : "Ligature Clip, Small"
  },
  {
    "code" : "6635",
    "display" : "Ligature Clip, Medium"
  },
  {
    "code" : "6636",
    "display" : "Ligature Clip, Medium/Large"
  },
  {
    "code" : "6637",
    "display" : "Ligature Clip, Large"
  },
  {
    "code" : "6638",
    "display" : "Multifire Clip Applicator 10mm"
  },
  {
    "code" : "6639",
    "display" : "Clip Applicator 5mm"
  },
  {
    "code" : "664",
    "display" : "Brush Nail Nylon Surgeon, Size 10 x 5cm"
  },
  {
    "code" : "6642",
    "display" : "Filter, Activated Filter 10 inch 5um (Wire Wound/String Wound)"
  },
  {
    "code" : "6643",
    "display" : "Filter, Activated Filter 10 inch 1um"
  },
  {
    "code" : "6644",
    "display" : "Filter, Carbon Filter 10 inch 5um"
  },
  {
    "code" : "6645",
    "display" : "Filter, 5 0.2um"
  },
  {
    "code" : "6646",
    "display" : "Total Protein - #77167"
  },
  {
    "code" : "6647",
    "display" : "Albumin - #77168"
  },
  {
    "code" : "6648",
    "display" : "HDL Cholesterol - #77181"
  },
  {
    "code" : "6649",
    "display" : "Filter, Formaldehyde, Shandon"
  },
  {
    "code" : "665",
    "display" : "Cannula Epidural Set (Thoracic Trochal) Cannula 16G, Radio-opaque, 915mm"
  },
  {
    "code" : "6650",
    "display" : "Filter, Charcoal Vapour, Shandon"
  },
  {
    "code" : "6651",
    "display" : "Lorazepam Tablets 1mg"
  },
  {
    "code" : "6652",
    "display" : "Sertraline Tablets 50mg"
  },
  {
    "code" : "6653",
    "display" : "BS200 Liquid System"
  },
  {
    "code" : "6654",
    "display" : "BS380 Liquid System"
  },
  {
    "code" : "6655",
    "display" : "BS800 Liquid System"
  },
  {
    "code" : "6656",
    "display" : "BS800 Cuvettes"
  },
  {
    "code" : "6657",
    "display" : "ISE Pump Tubing BS200"
  },
  {
    "code" : "6658",
    "display" : "HbA1c Kit BS-200"
  },
  {
    "code" : "6659",
    "display" : "HbA1c Kit BS-380"
  },
  {
    "code" : "666",
    "display" : "Cannula IV 16G x 57mm, Sterile, Individually Wrapped"
  },
  {
    "code" : "6660",
    "display" : "Filter, Inlet - BS-800"
  },
  {
    "code" : "6661",
    "display" : "Resin BS800"
  },
  {
    "code" : "6662",
    "display" : "Resin BS200"
  },
  {
    "code" : "6663",
    "display" : "India INNK"
  },
  {
    "code" : "667",
    "display" : "Cannula IV 18G x 44mm, Sterile, Individually Wrapped (Green)"
  },
  {
    "code" : "6670",
    "display" : "Alprazolam Tablets 1mg"
  },
  {
    "code" : "6673",
    "display" : "Preserve Cyt Solution"
  },
  {
    "code" : "6674",
    "display" : "Filter, Thin Prep (Gyn)"
  },
  {
    "code" : "6675",
    "display" : "Thin Prep Microscope Slides (Gyn)"
  },
  {
    "code" : "6676",
    "display" : "Thin Prep CytoLyt Solution"
  },
  {
    "code" : "6677",
    "display" : "Thin Prep Vials"
  },
  {
    "code" : "6678",
    "display" : "Thin Prep Nuclear Stain"
  },
  {
    "code" : "6679",
    "display" : "Thin Prep Orange G Solution"
  },
  {
    "code" : "668",
    "display" : "Cannula IV 20G x 32mm, Sterile, Individually Wrapped (Pink)"
  },
  {
    "code" : "6680",
    "display" : "Thin Prep Rinse Solution"
  },
  {
    "code" : "6681",
    "display" : "Thin Prep EA Solution"
  },
  {
    "code" : "6682",
    "display" : "Thin Prep Bluing Solution"
  },
  {
    "code" : "6683",
    "display" : "Lignocaine/Adrenaline Injection 2%/1:80,000 (Dental) (1.8 mL)"
  },
  {
    "code" : "6684",
    "display" : "Carboplatin Injection 10mg/mL (15mL)"
  },
  {
    "code" : "669",
    "display" : "Cannula IV 22G x 25mm, Sterile, Individually Wrapped (Blue)"
  },
  {
    "code" : "6693",
    "display" : "Amlodipine Tablets 5mg"
  },
  {
    "code" : "6694",
    "display" : "Endodontic Ruler"
  },
  {
    "code" : "6695",
    "display" : "Endodontic X-Ray Positioner Kit"
  },
  {
    "code" : "6696",
    "display" : "Broom Collective Device (Cervical Brush)"
  },
  {
    "code" : "6697",
    "display" : "Mandible Cortex Screw L-6mm"
  },
  {
    "code" : "6698",
    "display" : "Mandible Cortex Screw L-12mm"
  },
  {
    "code" : "67",
    "display" : "Chlorpromazine Tablets 50mg (Conventional and Scored in Half)"
  },
  {
    "code" : "670",
    "display" : "Cannula Umbilical 6fg x 35cm, Sterile, Individually Wrapped"
  },
  {
    "code" : "6701",
    "display" : "CTG Thermal Paper, PDJ-800G/Mediana/FM 20"
  },
  {
    "code" : "6702",
    "display" : "Nasal Circuit Kit, Infant No. 00"
  },
  {
    "code" : "6703",
    "display" : "Nasal Circuit Kit, Infant No. 0"
  },
  {
    "code" : "6704",
    "display" : "Nasal Circuit Kit, Infant No. 1"
  },
  {
    "code" : "6705",
    "display" : "Nasal Circuit Kit, Infant No. 2"
  },
  {
    "code" : "6706",
    "display" : "Nasal Circuit Kit, Infant No. 3"
  },
  {
    "code" : "6707",
    "display" : "Relief Valve Assembly"
  },
  {
    "code" : "6708",
    "display" : "Humidifier Cap with O-Ring"
  },
  {
    "code" : "6709",
    "display" : "Bubble Generator Bottle"
  },
  {
    "code" : "6710",
    "display" : "Pneumococcal (PPV23) polysaccharide vaccine"
  },
  {
    "code" : "6715",
    "display" : "Amikacin Injection 500mg/2mL"
  },
  {
    "code" : "6717",
    "display" : "Odontopaste 8g"
  },
  {
    "code" : "6719",
    "display" : "Oxygen Mask, Small"
  },
  {
    "code" : "672",
    "display" : "Catheter Foley Silicone Treated 14FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "6720",
    "display" : "Oxygen Mask, Medium"
  },
  {
    "code" : "6721",
    "display" : "Oxygen Mask, Large"
  },
  {
    "code" : "6722",
    "display" : "Tacrolimus Tablets 1mg"
  },
  {
    "code" : "6726",
    "display" : "S.S Drill Bits for M.M 1.5mm x 100mm Length"
  },
  {
    "code" : "6727",
    "display" : "Titanium Screws, Slotted 2mm x 5mm"
  },
  {
    "code" : "6728",
    "display" : "Titanium Screws, Slotted 2mm x 8mm"
  },
  {
    "code" : "6729",
    "display" : "Titanium Screws, Slotted 2mm x 11mm"
  },
  {
    "code" : "673",
    "display" : "Catheter Foley Silicone Treated 16FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "6737",
    "display" : "Enoxaparin Sodium Injection 100mg/1mL (10,000 IU)"
  },
  {
    "code" : "674",
    "display" : "Catheter Foley Silicone Treated 18FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "6741",
    "display" : "Dry Film Cassette 35 x 43cm"
  },
  {
    "code" : "6742",
    "display" : "Dry Film Cassette 24 x 30cm"
  },
  {
    "code" : "6746",
    "display" : "Lamivudine/Zidovudine Dispersible Tablets 30mg/60mg"
  },
  {
    "code" : "6748",
    "display" : "Acrylic Komet S/S Burs Assorted"
  },
  {
    "code" : "675",
    "display" : "Catheter Foley Silicone Treated 20FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "6750",
    "display" : "Silicone Polisher, Grey, Small H338M"
  },
  {
    "code" : "6752",
    "display" : "Silicone Polisher, Grey, Large HM332 KM"
  },
  {
    "code" : "6756",
    "display" : "GIC Caps Self Cure Shade A2"
  },
  {
    "code" : "6757",
    "display" : "GIC Caps Self Cure Shade A3"
  },
  {
    "code" : "6758",
    "display" : "GIC Light Cure Powder/Liquid Shade A2 Ceram II LC"
  },
  {
    "code" : "6759",
    "display" : "GIC Light Cure Powder/Liquid Shade A3 Ceram II LC"
  },
  {
    "code" : "676",
    "display" : "Catheter Foley Silicone Treated 22FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "6762",
    "display" : "Safety Eye Wear Glass/Goggle"
  },
  {
    "code" : "6763",
    "display" : "BS380 Cuvettes"
  },
  {
    "code" : "677",
    "display" : "Catheter Foley Silicone Treated 24FG, 3-way, Sterile, Individually Wrapped"
  },
  {
    "code" : "678",
    "display" : "Catheter Foley Silicone Treated 26FG, Sterile, Individually Wrapped"
  },
  {
    "code" : "6780",
    "display" : "Bur Brush"
  },
  {
    "code" : "679",
    "display" : "Catheter Introducer"
  },
  {
    "code" : "68",
    "display" : "Chlorpromazine Tablets 100mg"
  },
  {
    "code" : "680",
    "display" : "Catheter Peritoneal Dialysis Set, Adult (Tenckhoff) Length 42 cm"
  },
  {
    "code" : "682",
    "display" : "Catheter Peritoneal Dialysis Set, Paediatric (Tenckhoff) Length 37cm"
  },
  {
    "code" : "684",
    "display" : "Catheter Suction Sterile PVC 12FG Fingertip Control"
  },
  {
    "code" : "6841",
    "display" : "PR20198 - Transset Duo"
  },
  {
    "code" : "6842",
    "display" : "PR21379 - Transflux CT45"
  },
  {
    "code" : "6849",
    "display" : "Hepatitis A Virus - Rapid Kit"
  },
  {
    "code" : "685",
    "display" : "Catheter Suction Sterile PVC 16FG Fingertip Control"
  },
  {
    "code" : "6850",
    "display" : "Eliza Printer Ribbon"
  },
  {
    "code" : "6853",
    "display" : "TENS Conductive Gel"
  },
  {
    "code" : "6854",
    "display" : "Nuprep Skin Prep Gel"
  },
  {
    "code" : "686",
    "display" : "Catheter Suction Sterile PVC 18FG Fingertip Control"
  },
  {
    "code" : "6866",
    "display" : "Carbide Surgical Bur Tapered Fissure Cross Cut 016"
  },
  {
    "code" : "687",
    "display" : "Catheter Suction Sterile PVC 20FG Fingertip Control"
  },
  {
    "code" : "6872",
    "display" : "Lopinavir/Ritonavir Oral Solution 80mg/20mg/mL (60mL)"
  },
  {
    "code" : "688",
    "display" : "Catheter Suction Sterile PVC 10FG Fingertip Control"
  },
  {
    "code" : "6880",
    "display" : "Sodium Hyaluronate Intraocular Injection 1.6% (Aurogel Plus)"
  },
  {
    "code" : "6886",
    "display" : "Blood Glucose Monitoring Meter (Omnitest Plus)"
  },
  {
    "code" : "6887",
    "display" : "Blood Glucose Monitoring Strips (Omnitest Plus)"
  },
  {
    "code" : "6889",
    "display" : "Paclitaxel Injection 100mg/16.7mL"
  },
  {
    "code" : "689",
    "display" : "Catheter Suction Sterile PVC 14FG Fingertip Control"
  },
  {
    "code" : "6890",
    "display" : "Forcep Dental Extracting Upper Molars Right Cowhorn Beak"
  },
  {
    "code" : "6891",
    "display" : "Elevator Dental Extraction Coupland Chiesel #1"
  },
  {
    "code" : "6892",
    "display" : "Elevator Dental Extraction Coupland Chiesel #2"
  },
  {
    "code" : "6893",
    "display" : "Elevator Dental Extraction Bein #2"
  },
  {
    "code" : "6894",
    "display" : "Elevator Septum, Freer, 19cm, 5cm Head, Double-ended, Sharp/Blunt"
  },
  {
    "code" : "6895",
    "display" : "Elevator Dental Extraction Apical #4"
  },
  {
    "code" : "6896",
    "display" : "Elevator Dental Extraction Cryer #4"
  },
  {
    "code" : "6897",
    "display" : "Elevator Dental Extraction Cryer #1"
  },
  {
    "code" : "6898",
    "display" : "Elevator Dental Extraction Cryer #2"
  },
  {
    "code" : "6899",
    "display" : "Elevator Dental Extraction Cryer #28S"
  },
  {
    "code" : "69",
    "display" : "Chlorpromazine Injection 50mg/2mL"
  },
  {
    "code" : "690",
    "display" : "Catheter Urinary OD 1.32mm, Sterile, Ureteric Blue Size 4 (Portex 300/520/040)"
  },
  {
    "code" : "6900",
    "display" : "Bowl, Mixing, Silicone, 75mL"
  },
  {
    "code" : "6901",
    "display" : "Bowl, Mixing, Silicone, 25mL"
  },
  {
    "code" : "6902",
    "display" : "Flask, Denture, Large, Lower, Bronze"
  },
  {
    "code" : "6903",
    "display" : "Kit Luxation, 4 Instruments & Sharpening Stone"
  },
  {
    "code" : "6904",
    "display" : "Frame, Rubber Dam, Dental, Young 105 x 95mm, Stainless Steel"
  },
  {
    "code" : "6905",
    "display" : "Rubber Dam Clamp, Small Lower Molars, Winged, Stainless Steel"
  },
  {
    "code" : "6906",
    "display" : "Rubber Dam Clamp, Round Upper Molars, Winged, Stainless Steel"
  },
  {
    "code" : "6907",
    "display" : "Rubber Dam Clamp, Premolars with Elongated Collar, Winged, Stainless Steel"
  },
  {
    "code" : "6908",
    "display" : "Rubber Dam Clamp, Premolars #29, with Elongated Collar, Winged"
  },
  {
    "code" : "6909",
    "display" : "Rubber Dam Clamp (Pliers), Ivory, Light Weight, 17cm"
  },
  {
    "code" : "691",
    "display" : "Catheter Urinary OD 1.32mm, Sterile, Ureteric Red Size 4 (Portex 300/500/040)"
  },
  {
    "code" : "6910",
    "display" : "Bowl, Mixing, Silicone, APPR 850mL"
  },
  {
    "code" : "6911",
    "display" : "Elevator Dental Extraction Cryer #27S"
  },
  {
    "code" : "692",
    "display" : "Catheter Urinary OD 1.65mm, Sterile, Ureteric Blue Size 5 (Portex 300/520/050)"
  },
  {
    "code" : "6920",
    "display" : "10500114100 CK-MB Control N 3mL"
  },
  {
    "code" : "6921",
    "display" : "10500114200 CK-MB Control P 3mL"
  },
  {
    "code" : "6922",
    "display" : "10500113200 CK-MB Calibrator 1mL"
  },
  {
    "code" : "6923",
    "display" : "10500213800 Control of HbA1c (Pathal, CE)"
  },
  {
    "code" : "6924",
    "display" : "10500214000 Control of HbA1c (N,CE)"
  },
  {
    "code" : "6925",
    "display" : "10500368000 HbA1c Calibrator Kit (CE)"
  },
  {
    "code" : "6937",
    "display" : "Paracetamol/Codeine Tablets 500mg/8mg"
  },
  {
    "code" : "6938",
    "display" : "Griseofulvin Tablets 500mg"
  },
  {
    "code" : "6939",
    "display" : "Benzyl Benzoate Lotion 25%"
  },
  {
    "code" : "694",
    "display" : "Catheter Urinary OD 1.65mm, Sterile, Ureteric Red Size 5 (Portex 300/500/050)"
  },
  {
    "code" : "6941",
    "display" : "Pholcodine Linctus Syrup 100mL"
  },
  {
    "code" : "695",
    "display" : "Catheter Urinary OD 2.00mm, Sterile, Ureteric Blue Size 6 (Portex 300/520/060)"
  },
  {
    "code" : "6957",
    "display" : "Ophthalmoscope Adult"
  },
  {
    "code" : "6960",
    "display" : "Blanket, Baby"
  },
  {
    "code" : "697",
    "display" : "Catheter Urinary OD 2.00mm, Sterile, Ureteric Red Size 6 (Portex 300/500/060)"
  },
  {
    "code" : "6970",
    "display" : "Gauze Sponges 4x4 12ply"
  },
  {
    "code" : "6971",
    "display" : "Gauze Sponges 4x4 8ply"
  },
  {
    "code" : "6972",
    "display" : "Pads, Non-stick"
  },
  {
    "code" : "6973",
    "display" : "Gauze Pads 2x2 Small"
  },
  {
    "code" : "6974",
    "display" : "Gloves Disposable Polythene/Vinyl, Latex-Free and Powder-Free, Medium"
  },
  {
    "code" : "6975",
    "display" : "Gloves Disposable Polythene/Vinyl, Latex-Free and Powder-Free, Small"
  },
  {
    "code" : "6976",
    "display" : "Gloves Disposable Polythene/Vinyl, Latex-Free and Powder-Free, XL"
  },
  {
    "code" : "6981",
    "display" : "F-75 Therapeutic Milk 400g"
  },
  {
    "code" : "6982",
    "display" : "Therapeutic Food (Plumpy Nut)"
  },
  {
    "code" : "6992",
    "display" : "Ranitidine Tablets 150mg"
  },
  {
    "code" : "6995",
    "display" : "Shoe Covers Plastic XL (Pair)"
  },
  {
    "code" : "6996",
    "display" : "Coverall Protective Large"
  },
  {
    "code" : "6997",
    "display" : "Coverall Protective XL"
  },
  {
    "code" : "7",
    "display" : "Aciclovir Eye Ointment 30mg/g"
  },
  {
    "code" : "70",
    "display" : "Cotrimoxazole (Trimethoprim/Sulfamethoxazole) Tablets 480mg"
  },
  {
    "code" : "70000",
    "display" : "Neurosurgical Patties Plain 10*10"
  },
  {
    "code" : "70001",
    "display" : "Neurosurgical Patties Plain 20*20"
  },
  {
    "code" : "70002",
    "display" : "NeuroPatties 1/2*1 Inch"
  },
  {
    "code" : "70003",
    "display" : "NeuroPatties 1*2 inch"
  },
  {
    "code" : "70004",
    "display" : "Surgi-Orc Original Sterile Double packed size 5.1*7.6"
  },
  {
    "code" : "70005",
    "display" : "Cotton Balls"
  },
  {
    "code" : "70007",
    "display" : "Fibrin Sealant Kit"
  },
  {
    "code" : "70008",
    "display" : "Bone Wax 0.5GM"
  },
  {
    "code" : "70009",
    "display" : "Gelfoam 1.0*1.5*1.0"
  },
  {
    "code" : "70010",
    "display" : "Gelfoam_1.5*1.5*1.0"
  },
  {
    "code" : "70011",
    "display" : "G-Dress Transparent with Pad size 20*10.5cm"
  },
  {
    "code" : "70012",
    "display" : "Sophy SM1A-L Kit BO19-10"
  },
  {
    "code" : "70013",
    "display" : "Sophy SM1A-H Kit BO19-10 Level 50"
  },
  {
    "code" : "70014",
    "display" : "Sophy SM1A-H Kit BO19-10 Level 170"
  },
  {
    "code" : "70015",
    "display" : "Synicem 3G-(60GR Powder/30mL Liquid) with Gentamicine"
  },
  {
    "code" : "70017",
    "display" : "AV Fistula Needle G16"
  },
  {
    "code" : "70018",
    "display" : "Male Nurses Shoes"
  },
  {
    "code" : "70019",
    "display" : "Female Nurses Shoes"
  },
  {
    "code" : "70020",
    "display" : "ZOLLs Ventilator Circuti (Adult/Paeds single limb 6ft)"
  },
  {
    "code" : "70021",
    "display" : "Pro-Mag Biopsy Needle 18GA*25cm"
  },
  {
    "code" : "70022",
    "display" : "Y Tube Irrigation Set"
  },
  {
    "code" : "70023",
    "display" : "Double J/J Stent, 6F"
  },
  {
    "code" : "70024",
    "display" : "Double J/J Stent, 5F"
  },
  {
    "code" : "70025",
    "display" : "Double J/J Stent, 4F"
  },
  {
    "code" : "70026",
    "display" : "Tipless Stone Basket (Cooks Medical)"
  },
  {
    "code" : "70027",
    "display" : "Sensura Mio 1 Piece Urostomy Midi Opaque"
  },
  {
    "code" : "70028",
    "display" : "Mono J Stent - 50cm Long 6F"
  },
  {
    "code" : "70029",
    "display" : "Mono J Stent - 50cm long 5F"
  },
  {
    "code" : "70030",
    "display" : "3/0 Ethibond Round Needle"
  },
  {
    "code" : "70031",
    "display" : "4/0 Ethibond Round Needle"
  },
  {
    "code" : "70032",
    "display" : "5/0 Vicryl Round Tip Needle"
  },
  {
    "code" : "70033",
    "display" : "6/0 Vicryl Rapide on Cutting Needle"
  },
  {
    "code" : "70034",
    "display" : "5/0 Vicryl Rapide on Cutting Needle"
  },
  {
    "code" : "70035",
    "display" : "Esophageal Partially covered Stent"
  },
  {
    "code" : "70036",
    "display" : "Percutnous Gastronomy Feeding Tube (Introducer & Guide Wire)"
  },
  {
    "code" : "70037",
    "display" : "MICROVASCULAR ANASTOMOTIC VENOUS COUPLERS 3.5MM COUPLER"
  },
  {
    "code" : "70038",
    "display" : "MICROVASCULAR ANASTOMOTIC VENOUS COUPLERS 3.0MM COUPLER"
  },
  {
    "code" : "70039",
    "display" : "MICROVASCULAR ANASTOMOTIC VENOUS COUPLERS 2.5MM COUPLER"
  },
  {
    "code" : "7004",
    "display" : "Atazanavir/Ritonavir (ATV/R) Tablets 300mg/100mg"
  },
  {
    "code" : "70040",
    "display" : "MICROVASCULAR ANASTOMOTIC VENOUS COUPLERS 2.0MM COUPLER"
  },
  {
    "code" : "70041",
    "display" : "MICROVASCULAR ANASTOMOTIC VENOUS COUPLERS 1.5MM COUPLER"
  },
  {
    "code" : "70042",
    "display" : "MICROVASCULAR ANASTOMOTIC VENOUS COUPLERS 1.0MM COUPLER"
  },
  {
    "code" : "70043",
    "display" : "WECK BLADES"
  },
  {
    "code" : "70044",
    "display" : "10/0 NYLON SUTURES ON SPATULA"
  },
  {
    "code" : "70045",
    "display" : "8/0 NYLON SUTURES ON SPATULA NEEDLE"
  },
  {
    "code" : "70046",
    "display" : "9/0 NYLON SUTURES ON SPATULA NEEDLE"
  },
  {
    "code" : "70047",
    "display" : "6/0 PROLENE SUTURES ON ROUND BODY NEEDLE"
  },
  {
    "code" : "70048",
    "display" : "7/0 PROLENE SUTURES ON ROUND BODY"
  },
  {
    "code" : "70049",
    "display" : "MICROVASCULAR ANASTOMOTIC VENOUS COUPLERS 4.0MM COUPLER"
  },
  {
    "code" : "7005",
    "display" : "Abacavir (ABC) Oral Solution 20mg/mL"
  },
  {
    "code" : "70050",
    "display" : "STERILISATION TRAY"
  },
  {
    "code" : "70051",
    "display" : "MICRO FORCEPS, COUPLER, 18CM"
  },
  {
    "code" : "70052",
    "display" : "ANASTOMOTIC INSTRUMENRT REUSABLE TITANIUM TIPPED"
  },
  {
    "code" : "70053",
    "display" : "Vessel measuring gauge non-glare, s/steel double ended"
  },
  {
    "code" : "70054",
    "display" : "ABTHERATM SENSAT .R.A.C.TM DRESSING KIT"
  },
  {
    "code" : "70056",
    "display" : "Chiba Needle 18G x 15cm"
  },
  {
    "code" : "70057",
    "display" : "Chiba Needle 16G x 20cm"
  },
  {
    "code" : "70058",
    "display" : "Chiba Needle 14G x 20cm"
  },
  {
    "code" : "70059",
    "display" : "Multi Purpose Drainage Pigtail Catheters 8F"
  },
  {
    "code" : "7006",
    "display" : "Efavirenz (EFV) Oral Solution 30mg/mL"
  },
  {
    "code" : "70060",
    "display" : "Multi Purpose Drainage Pigtail Catheters 12F"
  },
  {
    "code" : "70061",
    "display" : "Add-A-Cath Suprapubic Catheter + Trocar Disposable 14F"
  },
  {
    "code" : "70062",
    "display" : "Add-A-Cath Suprapubic Catheter + Trocar Disposable 16F"
  },
  {
    "code" : "70063",
    "display" : "Open End Uretic Catheter 6F"
  },
  {
    "code" : "70064",
    "display" : "Open End Uretic Catheter 5F"
  },
  {
    "code" : "70065",
    "display" : "Open End Uretic Catheter 4F"
  },
  {
    "code" : "70066",
    "display" : "Disposable Urology Drapes"
  },
  {
    "code" : "70067",
    "display" : "Disposable Gown Sterile L"
  },
  {
    "code" : "70068",
    "display" : "Disposable Gown Sterile XL"
  },
  {
    "code" : "70069",
    "display" : "Disposable Gown Sterile 2XL"
  },
  {
    "code" : "7007",
    "display" : "Alteplase Injection"
  },
  {
    "code" : "70070",
    "display" : "Nalation Catheters (Round Tip) 12F"
  },
  {
    "code" : "70071",
    "display" : "Nalation Catheters (Round Tip) 14F"
  },
  {
    "code" : "70072",
    "display" : "Nalation Catheters (Round Tip) 16F"
  },
  {
    "code" : "70073",
    "display" : "Nalation Catheters (Round Tip) 20F"
  },
  {
    "code" : "70074",
    "display" : "Silicone Oil - 100 (for ESWL)"
  },
  {
    "code" : "70075",
    "display" : "Ultra Scan Gel"
  },
  {
    "code" : "70076",
    "display" : "Whistle Tip Catheters 18F"
  },
  {
    "code" : "70077",
    "display" : "Whistle Tip Catheters 20F"
  },
  {
    "code" : "70078",
    "display" : "Whistle Tip Catheters 24F"
  },
  {
    "code" : "70079",
    "display" : "Sphygot 13mm"
  },
  {
    "code" : "70080",
    "display" : "Coombs Urethral Dilator 14F"
  },
  {
    "code" : "70081",
    "display" : "Coombs Urethral Dilator 16F"
  },
  {
    "code" : "70082",
    "display" : "Coombs Urethral Dilator 18F"
  },
  {
    "code" : "70083",
    "display" : "S-Urethral Dilators (Cooks Medical)"
  },
  {
    "code" : "70084",
    "display" : "Guide wire 1 slippery hydrophillic"
  },
  {
    "code" : "70085",
    "display" : "Guide wire 2 Nitinol Coil"
  },
  {
    "code" : "70086",
    "display" : "Guide wire 3 Sensor Dual Flex PTFE-Nitinol Guidewire"
  },
  {
    "code" : "70087",
    "display" : "50cc Syringe Catheter Tip"
  },
  {
    "code" : "70088",
    "display" : "20cc Syringe Catheter Tip"
  },
  {
    "code" : "70089",
    "display" : "Urodom"
  },
  {
    "code" : "70090",
    "display" : "Metzenbaum Scissors, Diameter 5mm, length 31cm"
  },
  {
    "code" : "70091",
    "display" : "Meryland Dissecting Forcep, Diameter 5mm, Length 31cm"
  },
  {
    "code" : "70092",
    "display" : "Bowel Grasping Forcep, Diameter 5mm, length 31cm/Jaw 20mm"
  },
  {
    "code" : "70093",
    "display" : "Right Angle Dissector, Diameter 5mm, Length 31cm/Jaw 12mm"
  },
  {
    "code" : "70094",
    "display" : "Alligator Grasping Force, Diameter 5mm, length 31cm"
  },
  {
    "code" : "70095",
    "display" : "Dorsey Intestinal Forcep, Diameter 5mm, Length 31cm, Jaw 40mm"
  },
  {
    "code" : "70096",
    "display" : "Allis Laproscopic Forcep, Diameter 5mm, Length 31cm, Jaw 34mm"
  },
  {
    "code" : "70097",
    "display" : "Clip Applicator"
  },
  {
    "code" : "70098",
    "display" : "Ligating Clips - Lateral and Tranverse Grooves"
  },
  {
    "code" : "70099",
    "display" : "Hasson Trocars - Robust"
  },
  {
    "code" : "701",
    "display" : "Connector Polythene Straight ID 4.5mm OD 6mm (Portex 700/170/670)"
  },
  {
    "code" : "70100",
    "display" : "Diathermy Probe"
  },
  {
    "code" : "70101",
    "display" : "Endoloop"
  },
  {
    "code" : "70102",
    "display" : "Laproscopic Insulator Tubing"
  },
  {
    "code" : "70103",
    "display" : "5mm Laproscopic Trocars - Complete Trocars with Sharp Obturator"
  },
  {
    "code" : "70104",
    "display" : "Plastic Rings 5mm Trocars with Accessories"
  },
  {
    "code" : "70105",
    "display" : "Plastic Rings for 100mm Trocars with Accessories"
  },
  {
    "code" : "70106",
    "display" : "Plastic Rings for 13mm Trocars with Accessories"
  },
  {
    "code" : "70107",
    "display" : "Sealing Cap for Insufflation Connectors for Modular 7mm"
  },
  {
    "code" : "70108",
    "display" : "Sealing Cap for Insufflation Connectors for Modular 12.5mm"
  },
  {
    "code" : "70109",
    "display" : "Cannulated Ployaxial Screw 5.5mm 25mm"
  },
  {
    "code" : "7011",
    "display" : "Influenza Vaccine"
  },
  {
    "code" : "70110",
    "display" : "Cannulated Ployaxial Screw 5.5mm 30mm"
  },
  {
    "code" : "70111",
    "display" : "Cannulated Ployaxial Screw 5.5mm 35mm"
  },
  {
    "code" : "70112",
    "display" : "Cannulated Ployaxial Screw 5.5mm 40mm"
  },
  {
    "code" : "70113",
    "display" : "Cannulated Ployaxial Screw 5.5mm 45mm"
  },
  {
    "code" : "70114",
    "display" : "Cannulated Ployaxial Screw 5.5mm 50mm"
  },
  {
    "code" : "70115",
    "display" : "Cannulated Ployaxial Screw 6.5mm 25mm"
  },
  {
    "code" : "70116",
    "display" : "Cannulated Ployaxial Screw 6.5mm 30mm"
  },
  {
    "code" : "70117",
    "display" : "Cannulated Ployaxial Screw 6.5mm 35mm"
  },
  {
    "code" : "70118",
    "display" : "Cannulated Ployaxial Screw 6.5mm 40mm"
  },
  {
    "code" : "70119",
    "display" : "Cannulated Ployaxial Screw 6.5mm 45mm"
  },
  {
    "code" : "7012",
    "display" : "Everolimus Tablets 0.5mg"
  },
  {
    "code" : "70120",
    "display" : "Cannulated Ployaxial Screw 6.5mm 50mm"
  },
  {
    "code" : "70121",
    "display" : "Cannulated Ployaxial Screw 6.5mm 55mm"
  },
  {
    "code" : "70122",
    "display" : "Cannulated Ployaxial Screw 7.5mm 25mm"
  },
  {
    "code" : "70123",
    "display" : "Cannulated Ployaxial Screw 7.5mm 30mm"
  },
  {
    "code" : "70124",
    "display" : "Cannulated Ployaxial Screw 7.5mm 35mm"
  },
  {
    "code" : "70125",
    "display" : "Cannulated Ployaxial Screw 7.5mm 40mm"
  },
  {
    "code" : "70126",
    "display" : "Cannulated Ployaxial Screw 7.5mm 45mm"
  },
  {
    "code" : "70127",
    "display" : "Cannulated Ployaxial Screw 7.5mm 50mm"
  },
  {
    "code" : "70128",
    "display" : "Cannulated Ployaxial Screw 7.5mm 55mm"
  },
  {
    "code" : "70129",
    "display" : "Cannulated Set Screws"
  },
  {
    "code" : "7013",
    "display" : "Mycophenolic acid (Mycophenolate) Sodium Tablets 360mg (MYFORTIC)"
  },
  {
    "code" : "70130",
    "display" : "ROD 40mm"
  },
  {
    "code" : "70131",
    "display" : "ROD 50mm"
  },
  {
    "code" : "70132",
    "display" : "ROD 60mm"
  },
  {
    "code" : "70133",
    "display" : "ROD 70mm"
  },
  {
    "code" : "70134",
    "display" : "ROD 120mm"
  },
  {
    "code" : "70135",
    "display" : "ROD 100mm"
  },
  {
    "code" : "70136",
    "display" : "COR Angiography Kit Pack for CATH LAB"
  },
  {
    "code" : "70137",
    "display" : "Valley Lab Reusable Neonates (Diathermy Pads)"
  },
  {
    "code" : "70138",
    "display" : "HI LINE DISP ROSEN BURR IIID4.0MM (GE607SU)"
  },
  {
    "code" : "70139",
    "display" : "Ventricular Peritoneal Shunt (Medium Pressure) complete set"
  },
  {
    "code" : "70140",
    "display" : "SCRAPPER/ CHORSI"
  },
  {
    "code" : "70141",
    "display" : "SPEED RIVIT/LOT BUTTON"
  },
  {
    "code" : "70142",
    "display" : "HEATER WITH ELEMENT"
  },
  {
    "code" : "70143",
    "display" : "Purisetril 340 Disinfectant (3.36%)"
  },
  {
    "code" : "70144",
    "display" : "AESCULAP Dermatome Blade"
  },
  {
    "code" : "70145",
    "display" : "Dressing, Antimicrobial Dressings, Silver Coated - 40cm x 40cm"
  },
  {
    "code" : "70146",
    "display" : "Dressing, Antimicrobial Dressings, Silver Coated - 10cm x 20cm"
  },
  {
    "code" : "70147",
    "display" : "Dressing, Antimicrobial Dressings, Silver Coated - 10cm x 12.5cm"
  },
  {
    "code" : "70148",
    "display" : "NPWT, [3M V.A.C. Therapy] Antimicrobial Foam Dressing Kit - Large"
  },
  {
    "code" : "70149",
    "display" : "NPWT, [3M V.A.C. Therapy] Antimicrobial Foam Dressing Kit - Medium"
  },
  {
    "code" : "70150",
    "display" : "Suture Polyamide Monofilament,2,50cm 76mm cutting (Non-absorbable) Dafilon"
  },
  {
    "code" : "70151",
    "display" : "Suture Braided Coated 3/0,75cm,13mm,taper (Non-absorbable) Premicron"
  },
  {
    "code" : "70152",
    "display" : "Endotracheal Tube , size 9.5, Cuffed, Oral / Nasal"
  },
  {
    "code" : "70153",
    "display" : "CTG Paper (210x140mm - 140-P)"
  },
  {
    "code" : "70154",
    "display" : "Patient Circuit Kit (Pediatric , Reusable) GE Ventilator"
  },
  {
    "code" : "70155",
    "display" : "Patient Circuit Kit (Adult , Reusable) GE Ventilator"
  },
  {
    "code" : "70156",
    "display" : "Add-A-Cath Suprapubic Catheter + Trocar Disposable 18F"
  },
  {
    "code" : "70157",
    "display" : "Catheter Foley Silicone treated 2way (sterile) individually wrapped 22FG"
  },
  {
    "code" : "70158",
    "display" : "Aesculape Dematome Blades"
  },
  {
    "code" : "70159",
    "display" : "Premeline suture round body 6/0"
  },
  {
    "code" : "70160",
    "display" : "Premeline suture round body 5/0"
  },
  {
    "code" : "70161",
    "display" : "Premeline suture round body 4/0"
  },
  {
    "code" : "70162",
    "display" : "Premeline suture round body 3/0"
  },
  {
    "code" : "70163",
    "display" : "Suture polydioxanone (PDS) round body 5/0"
  },
  {
    "code" : "70164",
    "display" : "Suture polydioxanone (PDS) round body 4/0"
  },
  {
    "code" : "70165",
    "display" : "Suture polydioxanone (PDS) round body 3/0"
  },
  {
    "code" : "70166",
    "display" : "Suture monocryl(poliglecaprone 25) cutting needle 4/0"
  },
  {
    "code" : "70167",
    "display" : "Suture monocryl(poliglecaprone 25) cutting needle 3/0"
  },
  {
    "code" : "70168",
    "display" : "Suture monocryl(poliglecaprone 25) round body 5/0"
  },
  {
    "code" : "70169",
    "display" : "Suture monocryl(poliglecaprone 25) round body 4/0"
  },
  {
    "code" : "70170",
    "display" : "Ventilator/Anasthesia Circuit elbow connector"
  },
  {
    "code" : "70171",
    "display" : "INFANT DELIVERY SYS-SMCP - (Buble CPAP)"
  },
  {
    "code" : "70172",
    "display" : "Infant Nasal Circuit Kit No000"
  },
  {
    "code" : "70173",
    "display" : "CPAP/BIPAP Mask with straps-Large"
  },
  {
    "code" : "70174",
    "display" : "CPAP/BIPAP Mask with straps-Medium"
  },
  {
    "code" : "70175",
    "display" : "CPAP/BIPAP Mask with straps-Small"
  },
  {
    "code" : "70176",
    "display" : "GE Ventilator Tubings"
  },
  {
    "code" : "70177",
    "display" : "Zoll Vebtilator Tubings"
  },
  {
    "code" : "70178",
    "display" : "BeneHart R12 ECG Thermal Paper A4 210mm×295mm-(100P)"
  },
  {
    "code" : "70179",
    "display" : "Edan ECG thermal paper RXJ304Z"
  },
  {
    "code" : "7018",
    "display" : "Plaque Disclosing Tablets"
  },
  {
    "code" : "70180",
    "display" : "Edan ECG thermal paper SE301-rRxB301Z"
  },
  {
    "code" : "70181",
    "display" : "Biocare ECG paper 210mm×140mm"
  },
  {
    "code" : "70182",
    "display" : "Catheter Suction Sterile PVC 4FG Fingertip Control"
  },
  {
    "code" : "70183",
    "display" : "Catheter Umbilical Arterial 5F"
  },
  {
    "code" : "70184",
    "display" : "Catheter Umbilical Arterial 6F"
  },
  {
    "code" : "70185",
    "display" : "PICC line single-lumen 7Fr x 60cm (length)"
  },
  {
    "code" : "70186",
    "display" : "Sterile Gowns - prefer moon suit (Small)"
  },
  {
    "code" : "70187",
    "display" : "Sterile Spill Proof Mat"
  },
  {
    "code" : "70188",
    "display" : "Cytotoxic waste Bags [Purple Color]"
  },
  {
    "code" : "70189",
    "display" : "Chest Drain Tubes, Paediatrics(SIZE 6)"
  },
  {
    "code" : "70190",
    "display" : "Chest Drain Tubes, Size  26"
  },
  {
    "code" : "70191",
    "display" : "Chest Drain Tubes, Size  28"
  },
  {
    "code" : "70192",
    "display" : "Chest Drain Tubes, Size  30"
  },
  {
    "code" : "70193",
    "display" : "Endotracheal Tubes Neonatal size 2.0 uncuffed Xray detectable"
  },
  {
    "code" : "70194",
    "display" : "Endotracheal Tubes Neonatal Size 2.5, cuffed, x ray detectable"
  },
  {
    "code" : "70195",
    "display" : "Endotracheal Tubes Neonatal Size 3.0, cuffed, x ray detectable"
  },
  {
    "code" : "70196",
    "display" : "Endotracheal Tubes Neonatal Size 3.5, uncuffed, x ray detectable with vocal guid"
  },
  {
    "code" : "70197",
    "display" : "Endotracheal Tubes,  Size 4.0, cuffed, X-Ray detectable"
  },
  {
    "code" : "70198",
    "display" : "Endotracheal Tubes, Size 4.5, cuffed, X-Ray detectable                (with voca"
  },
  {
    "code" : "70199",
    "display" : "Endotracheal Tubes, Size 5.0, cuffed, X-Ray detectable (Normal)"
  },
  {
    "code" : "702",
    "display" : "Connector Polythene Straight ID 6.0mm OD 8mm (Portex 700/170/671)"
  },
  {
    "code" : "70200",
    "display" : "Endotracheal Tubes, Size 5.5,cuffed, X-Ray detectable"
  },
  {
    "code" : "70201",
    "display" : "Endotracheal Tubes, Size 6.5, cuffed, X-Ray detectable"
  },
  {
    "code" : "70202",
    "display" : "Endotracheal Tube, Double Lumen s28"
  },
  {
    "code" : "70203",
    "display" : "Endotracheal Tube, Double Lumen s39"
  },
  {
    "code" : "70204",
    "display" : "Endotracheal tube tie (Twine)"
  },
  {
    "code" : "70205",
    "display" : "Laryngeal Masks Each size 2.5 - Individually wrapped"
  },
  {
    "code" : "70206",
    "display" : "Laryngeal Masks Each size 5 (Individually wrapped)"
  },
  {
    "code" : "70207",
    "display" : "Naso Gastric Tube 16FG Normal Xray detectable"
  },
  {
    "code" : "70208",
    "display" : "Needle Spinal Pencil Point G 25 -15cm (Long)"
  },
  {
    "code" : "70209",
    "display" : "Peripheral Nerve Block needles (Ultra Sound Scan visible) G22 x 80mm"
  },
  {
    "code" : "70210",
    "display" : "Peripheral Nerve Block needles (Ultra Sound Scan visible) G20 x 150mm"
  },
  {
    "code" : "70211",
    "display" : "Surgical Mask 3ply -Tie"
  },
  {
    "code" : "70212",
    "display" : "Trachyostomy Tubes, sterile, Size 2.5"
  },
  {
    "code" : "70213",
    "display" : "Trachyostomy Tubes, sterile, Size 3"
  },
  {
    "code" : "70214",
    "display" : "Trachyostomy Tubes, sterile, Size3.5"
  },
  {
    "code" : "70215",
    "display" : "Trachyostomy Tubes, sterile, Size 4"
  },
  {
    "code" : "70216",
    "display" : "V-CARRIERS/ 1:1.5"
  },
  {
    "code" : "70217",
    "display" : "V-CARRIERS/ 1:2"
  },
  {
    "code" : "70218",
    "display" : "V-CARRIERS/ 1:3"
  },
  {
    "code" : "70219",
    "display" : "STAPLES"
  },
  {
    "code" : "70220",
    "display" : "AESCULAP DERMATOME BLADES- ITEM DESCRIPTION: Humeca Blade model 4245 compatible"
  },
  {
    "code" : "70221",
    "display" : "NEGATIVE PRESSURE DRESSINGS (NPWT)"
  },
  {
    "code" : "70222",
    "display" : "V.A.C. GranuFoam Hand Dressings"
  },
  {
    "code" : "70223",
    "display" : "V.A.C. Abdominal Dressing System"
  },
  {
    "code" : "70224",
    "display" : "V.A.C. GranuFoam  Dressings Large"
  },
  {
    "code" : "70225",
    "display" : "V.A.C. GranuFoam  Dressings Medium"
  },
  {
    "code" : "70226",
    "display" : "NPWT, [3M V.A.C. Therapy] Antimicrobial Foam Dressing Kit - Small"
  },
  {
    "code" : "70227",
    "display" : "V.A.C. Simplace Dressings"
  },
  {
    "code" : "70228",
    "display" : "NPWT, [ActiV.A.C.] Canister with Gel - 300mL"
  },
  {
    "code" : "70229",
    "display" : "V.A.C VeraFlo Dressings 5 pack small"
  },
  {
    "code" : "7023",
    "display" : "Intravenous Immunogloblin (IVIG) 20g"
  },
  {
    "code" : "70230",
    "display" : "V.A.C VeraFlo Dressings 5 pack medium"
  },
  {
    "code" : "70231",
    "display" : "V.A.C VeraFlo Cleanse Dressings 5 pack medium"
  },
  {
    "code" : "70232",
    "display" : "V.A.C VeraLink Cassette 5 pack"
  },
  {
    "code" : "70233",
    "display" : "V.A.C VeraT.R.A.C.  DuoTube Set, 5 pack"
  },
  {
    "code" : "70234",
    "display" : "V.A.C. GranuFoam Silver Dressings Family"
  },
  {
    "code" : "70235",
    "display" : "SUTURES"
  },
  {
    "code" : "70236",
    "display" : "3/0 ETHIBOND round needle"
  },
  {
    "code" : "70237",
    "display" : "4/0 ETHIBOND round needle"
  },
  {
    "code" : "70238",
    "display" : "2/0 ETHIBOND round needle"
  },
  {
    "code" : "70239",
    "display" : "3/0  Vicryl round tip needle"
  },
  {
    "code" : "70240",
    "display" : "4/0 Vicryl round tip needle"
  },
  {
    "code" : "70241",
    "display" : "5/0 Vicryl round tip needle"
  },
  {
    "code" : "70242",
    "display" : "3/0 Nylon on cutting needle"
  },
  {
    "code" : "70243",
    "display" : "4/0 Nylon on cutting needle"
  },
  {
    "code" : "70244",
    "display" : "5/0 Nylon on cutting needle"
  },
  {
    "code" : "70245",
    "display" : "3/0  Monocryl on cutting needle"
  },
  {
    "code" : "70246",
    "display" : "4/0 Monocryl on cutting needle"
  },
  {
    "code" : "70247",
    "display" : "5/0 Monocryl on cutting needle"
  },
  {
    "code" : "70248",
    "display" : "6/0 Vicryl rapide on cutting needle"
  },
  {
    "code" : "70249",
    "display" : "5/0 Vicryl rapide on cutting needle"
  },
  {
    "code" : "70250",
    "display" : "4/0 Vicryl rapide on cutting needle"
  },
  {
    "code" : "70251",
    "display" : "3/0 Vicryl on cutting needle"
  },
  {
    "code" : "70252",
    "display" : "4/0  Vicryl on cutting needle"
  },
  {
    "code" : "70253",
    "display" : "DRESSINGS"
  },
  {
    "code" : "70254",
    "display" : "Jelonete (Parraffin Gauze) 10x 10cm"
  },
  {
    "code" : "70255",
    "display" : "Jelonete (Parraffin Gauze) 10x 40cm"
  },
  {
    "code" : "70256",
    "display" : "Bactigrass   10cm x 10cm"
  },
  {
    "code" : "70257",
    "display" : "Acticoat 7  - 16\" x 16\" (40 x40 cm)"
  },
  {
    "code" : "70258",
    "display" : "Acticoat 7 -  4\"x 8\" (10 x 20 cm)"
  },
  {
    "code" : "70259",
    "display" : "Acticoat 7 -  4\" x 5\"cm"
  },
  {
    "code" : "70260",
    "display" : "Double ended K-WIRES 0.6mm x 150mm"
  },
  {
    "code" : "70261",
    "display" : "DOUBLE ended K-WIRES 0.8mm x 150mm"
  },
  {
    "code" : "70262",
    "display" : "DOUBLE ended K-WIRES 1mm x 150mm"
  },
  {
    "code" : "70263",
    "display" : "Dressing, Film, Transparent with Pad - 6cm x 10cm"
  },
  {
    "code" : "70264",
    "display" : "Alcohol Wipes (Large)"
  },
  {
    "code" : "70265",
    "display" : "Dressing, Film, Transparent with Pad - 8.2cm x 6 cm"
  },
  {
    "code" : "70266",
    "display" : "Permacath-Precurved Tunnel Hemo Catheter-Adult 14.5fr*28cm"
  },
  {
    "code" : "70267",
    "display" : "5 Fr TiG 4.0 110cm Diagnostic Catheters (without side hole)"
  },
  {
    "code" : "70268",
    "display" : "Drug Eluting Stents - 2.25mm x 12mm"
  },
  {
    "code" : "70269",
    "display" : "Drug Eluting Stents - 2.25 x 14mm"
  },
  {
    "code" : "7027",
    "display" : "Filter Cartridge, String Wound 20 inch/5m"
  },
  {
    "code" : "70270",
    "display" : "Drug Eluting Stents - 2.25 x 16"
  },
  {
    "code" : "70271",
    "display" : "Drug Eluting Stents - 2.25mm x 18mm"
  },
  {
    "code" : "70272",
    "display" : "Drug Eluting Stents - 2.25mm x 26mm"
  },
  {
    "code" : "70273",
    "display" : "Drug Eluting Stents - 2.25mm x 30mm"
  },
  {
    "code" : "70274",
    "display" : "Drug Eluting Stents - 2.5mm x 8mm"
  },
  {
    "code" : "70275",
    "display" : "Drug Eluting Stents - 2.5mm x 12mm"
  },
  {
    "code" : "70276",
    "display" : "Drug Eluting Stents - 2.5 x 14"
  },
  {
    "code" : "70277",
    "display" : "Drug Eluting Stents - 2.5mm x 15mm"
  },
  {
    "code" : "70278",
    "display" : "Drug Eluting Stents - 2.5mm x 22mm"
  },
  {
    "code" : "70279",
    "display" : "Drug Eluting Stents - 2.5mm x 26mm"
  },
  {
    "code" : "7028",
    "display" : "Filter, Carbon Filter 20 inch 5um"
  },
  {
    "code" : "70280",
    "display" : "Drug Eluting Stents - 2.75 x 12"
  },
  {
    "code" : "70281",
    "display" : "Drug Eluting Stents - 2.75 x 14"
  },
  {
    "code" : "70282",
    "display" : "Drug Eluting Stents - 2.75mm x 16mm"
  },
  {
    "code" : "70283",
    "display" : "Drug Eluting Stents - 2.75mm x 18mm"
  },
  {
    "code" : "70284",
    "display" : "Drug Eluting Stents - 2.75 x 22"
  },
  {
    "code" : "70285",
    "display" : "Drug Eluting Stents - 2.75mm x 30mm"
  },
  {
    "code" : "70286",
    "display" : "Drug Eluting Stents - 3.0mm x 12mm"
  },
  {
    "code" : "70287",
    "display" : "Drug Eluting Stents - 3.0mm x 15mm"
  },
  {
    "code" : "70288",
    "display" : "Drug Eluting Stents - 3.0mm x 18mm"
  },
  {
    "code" : "70289",
    "display" : "Drug Eluting Stents - 3.0mm x 22mm"
  },
  {
    "code" : "70290",
    "display" : "Drug Eluting Stents - 3.0mm x 26mm"
  },
  {
    "code" : "70291",
    "display" : "Drug Eluting Stents - 3.0mm x  30mm"
  },
  {
    "code" : "70292",
    "display" : "Drug Eluting Stents - 3.5mm x 15mm"
  },
  {
    "code" : "70293",
    "display" : "Drug Eluting Stents - 3.5mm x 18mm"
  },
  {
    "code" : "70294",
    "display" : "Drug Eluting Stents - 3.5mm x 22mm"
  },
  {
    "code" : "70295",
    "display" : "Drug Eluting Stents - 3.5mm x 26mm"
  },
  {
    "code" : "70296",
    "display" : "Drug Eluting Stents - 3.5mm x 30mm"
  },
  {
    "code" : "70297",
    "display" : "Drug Eluting Stents - 4.0mm x 18mm"
  },
  {
    "code" : "70298",
    "display" : "Drug Eluting Stents - 4.0 x 26"
  },
  {
    "code" : "70299",
    "display" : "Drug Eluting Stents - 4.0 x 32"
  },
  {
    "code" : "703",
    "display" : "Connector Polythene Straight ID 8.0mm OD 10mm (Portex 700/110/200)"
  },
  {
    "code" : "70300",
    "display" : "GUIDE CATHETERS - SF JL 3.5"
  },
  {
    "code" : "70301",
    "display" : "GUIDE CATHETERS - 5F AL 1"
  },
  {
    "code" : "70302",
    "display" : "GUIDE CATHETERS - 6F EBU 3.0"
  },
  {
    "code" : "70303",
    "display" : "GUIDE CATHETERS - 6F EBU 3.5"
  },
  {
    "code" : "70304",
    "display" : "GUIDE CATHETERS - 6F JL 4.0"
  },
  {
    "code" : "70305",
    "display" : "GUIDE CATHETERS - 6 F JR 4.0"
  },
  {
    "code" : "70306",
    "display" : "GUIDE CATHETERS - 6F EBU 4.0"
  },
  {
    "code" : "70307",
    "display" : "GUIDE CATHETERS - 6F AL 75"
  },
  {
    "code" : "70308",
    "display" : "GUIDE CATHETERS - 6F AL 1.0"
  },
  {
    "code" : "70309",
    "display" : "PRE-DILATION BALLOON - 15mm x 10mm"
  },
  {
    "code" : "70310",
    "display" : "PRE-DILATION BALLOON - 1.5mm x 12mm"
  },
  {
    "code" : "70311",
    "display" : "PRE-DILATION BALLOON - 1.5mm x 15mm"
  },
  {
    "code" : "70312",
    "display" : "PRE-DILATION BALLOON - 2.0 x 10"
  },
  {
    "code" : "70313",
    "display" : "PRE-DILATION BALLOON - 2.0mm x 12mm"
  },
  {
    "code" : "70314",
    "display" : "PRE-DILATION BALLOON - 2.0mm x 15mm"
  },
  {
    "code" : "70315",
    "display" : "PRE-DILATION BALLOON - 2.0mm x 2.0mm"
  },
  {
    "code" : "70316",
    "display" : "PRE-DILATION BALLOON - 2.5mm x 10mm"
  },
  {
    "code" : "70317",
    "display" : "PRE-DILATION BALLOON - 2.5mm x 12mm"
  },
  {
    "code" : "70318",
    "display" : "PRE-DILATION BALLOON -2.5mm x 15mm"
  },
  {
    "code" : "70319",
    "display" : "PRE-DILATION BALLOON - 2.75mm x 12mm"
  },
  {
    "code" : "70320",
    "display" : "PRE-DILATION BALLOON - 2.75mm x 20mm"
  },
  {
    "code" : "70321",
    "display" : "PRE-DILATION BALLOON - 3.0 x 10"
  },
  {
    "code" : "70322",
    "display" : "PRE-DILATION BALLOON - 3.0 x 15"
  },
  {
    "code" : "70323",
    "display" : "Non Compliant Balloons - 2.25mm x 8mm"
  },
  {
    "code" : "70324",
    "display" : "Non Compliant Balloons - 2.25mm x 12mm"
  },
  {
    "code" : "70325",
    "display" : "Non Compliant Balloons - 2.5mm x 8mm"
  },
  {
    "code" : "70326",
    "display" : "Non Compliant Balloons - 2.5 x 10"
  },
  {
    "code" : "70327",
    "display" : "Non Compliant Balloons - 2.5mm x 12mm"
  },
  {
    "code" : "70328",
    "display" : "Non Compliant Balloons - 2.5mm x 15mm"
  },
  {
    "code" : "70329",
    "display" : "Non Compliant Balloons - 2.5 x 18"
  },
  {
    "code" : "70330",
    "display" : "Non Compliant Balloons - 2.5 x 20"
  },
  {
    "code" : "70331",
    "display" : "Non Compliant Balloons - 2.75mm x 8mm"
  },
  {
    "code" : "70332",
    "display" : "Non Compliant Balloons - 2.75mm x 12mm"
  },
  {
    "code" : "70333",
    "display" : "Non Compliant Balloons - 2.75mm x 15mm"
  },
  {
    "code" : "70334",
    "display" : "Non Compliant Balloons - 2.75mm x 20mm"
  },
  {
    "code" : "70335",
    "display" : "Non Compliant Balloons - 3.0mm x 8mm"
  },
  {
    "code" : "70336",
    "display" : "Non Compliant Balloons - 3.0mm x 12mm"
  },
  {
    "code" : "70337",
    "display" : "Non Compliant Balloons - 3.0mm x 15mm"
  },
  {
    "code" : "70338",
    "display" : "Non Compliant Balloons - 3.0mm x 20mm"
  },
  {
    "code" : "70339",
    "display" : "Non Compliant Balloons - 3.25mm x 20mm"
  },
  {
    "code" : "70340",
    "display" : "Non Compliant Balloons - 3.25 x 15"
  },
  {
    "code" : "70341",
    "display" : "Non Compliant Balloons - 3.5mm x 8mm"
  },
  {
    "code" : "70342",
    "display" : "Non Compliant Balloons - 3.5 x 12"
  },
  {
    "code" : "70343",
    "display" : "Non Compliant Balloons - 3.5mm x 15mm"
  },
  {
    "code" : "70344",
    "display" : "Non Compliant Balloons - 3.5mm x 20mm"
  },
  {
    "code" : "70345",
    "display" : "Non Compliant Balloons - 3.75 x 8"
  },
  {
    "code" : "70346",
    "display" : "Non Compliant Balloons - 3.75 x 15"
  },
  {
    "code" : "70347",
    "display" : "Non Compliant Balloons - 4.0 x 8"
  },
  {
    "code" : "70348",
    "display" : "Non Compliant Balloons - 4.0mm x 12mm"
  },
  {
    "code" : "70349",
    "display" : "Non Compliant Balloons - 4.0 x 15"
  },
  {
    "code" : "70350",
    "display" : "Non Compliant Balloons - 4.5 x 10"
  },
  {
    "code" : "70351",
    "display" : "Non Compliant Balloons - 5.0 x 10"
  },
  {
    "code" : "70352",
    "display" : "ISOVUE 370/Omnipaque- 50mls"
  },
  {
    "code" : "70353",
    "display" : "EXCAHNGE WIRES - 260CM"
  },
  {
    "code" : "70354",
    "display" : "Surgical retractor"
  },
  {
    "code" : "70356",
    "display" : "Opathalmoscope"
  },
  {
    "code" : "70357",
    "display" : "UNO Mixing Cann 14cm Uster (1000x5000) INT"
  },
  {
    "code" : "70358",
    "display" : "UNO Female CH12/16cm (100/800) AUS"
  },
  {
    "code" : "70359",
    "display" : "Casting Bandage, Plaster of Paris - Roll 20cm x 3.5m"
  },
  {
    "code" : "7036",
    "display" : "Prednisolone Tablets 25mg"
  },
  {
    "code" : "70360",
    "display" : "UNO FEMALE CH14/16CM (100/80) AUS"
  },
  {
    "code" : "70361",
    "display" : "UNO NELATEON CH12/40CM (100/1000) AUS"
  },
  {
    "code" : "70362",
    "display" : "UNO NELATON CH10/40CM (100/1000) AUS"
  },
  {
    "code" : "70363",
    "display" : "UNO TRACHEA SET REVERSED (50/300) AUS"
  },
  {
    "code" : "70364",
    "display" : "UNO FEED METRIC XRAY CH8/40CM (100/1000) INT"
  },
  {
    "code" : "70365",
    "display" : "UNO DRG BAG 2000ML NRV 100CM (1X250) INT"
  },
  {
    "code" : "70366",
    "display" : "UNO DRG BAG 2000ML NRV 120CM (1X250) INT"
  },
  {
    "code" : "70367",
    "display" : "UNO FEMALE CH16/16CM (100/800) AUS"
  },
  {
    "code" : "70368",
    "display" : "UNO FOLEY SLCN 2W CH14/10ML (10/X200) INT"
  },
  {
    "code" : "70369",
    "display" : "UNO NELATON CH14/40CM (100/800) AUS"
  },
  {
    "code" : "7037",
    "display" : "Measuring Cylinder (Glass), 2000mL"
  },
  {
    "code" : "70370",
    "display" : "UNO MIXING CANNULA 14CM STER (100X500) INT"
  },
  {
    "code" : "70371",
    "display" : "UNO WIPE RESO-CLEAR ANTI-FOG  (24) INT"
  },
  {
    "code" : "70372",
    "display" : "UNO RYLES XRAY TIP CH14/125CM (50/300) AUS"
  },
  {
    "code" : "70373",
    "display" : "UNO SOF-TOUCH NOC PED CRV 2.1M (10X50) INT"
  },
  {
    "code" : "70374",
    "display" : "UNO MULLY CATH VCT CH12/53CM (75/450) AUS"
  },
  {
    "code" : "70375",
    "display" : "UNO DRG BAG 2000ML NRV 90CM (1X250) INT"
  },
  {
    "code" : "70376",
    "display" : "UNO NELATON CH8/40CM (100/1000) AUS"
  },
  {
    "code" : "70377",
    "display" : "UNO NELATON CH16/40CM (100/800) AUS"
  },
  {
    "code" : "70378",
    "display" : "UNO SOF-TOUCH NOC INFT STR 2.1M (10X50) INT"
  },
  {
    "code" : "70379",
    "display" : "UNO TUBE ADAPTOR M/L CLEAR (50X100) INT"
  },
  {
    "code" : "7038",
    "display" : "Kimax Beaker (Glass) 500mL"
  },
  {
    "code" : "70380",
    "display" : "UNO MULLY CATH VCT CH6/35CM (75/450) AUS"
  },
  {
    "code" : "70381",
    "display" : "UNO RYLES XRAY TIP CH12/125CM (100/400) AUS"
  },
  {
    "code" : "70382",
    "display" : "UNO FEMALE CH8/22.5CN (100/1000) AUS"
  },
  {
    "code" : "70383",
    "display" : "UNO FEMALE CH10/22.5CM (100/800) AUS"
  },
  {
    "code" : "70384",
    "display" : "UNO FEED METRIC XRAY CH6/40CN (100/1000) INT"
  },
  {
    "code" : "70385",
    "display" : "UNO FOLEY CATHETER ADAPTOR (50X250PK) INT"
  },
  {
    "code" : "70386",
    "display" : "UNO NELATON CH6/40CM (100/1000) AUS"
  },
  {
    "code" : "70387",
    "display" : "UNO FEMALE CH10/16CM (100/800) AUS"
  },
  {
    "code" : "70388",
    "display" : "UNO FE,ALE W/SLV CH10/16CM (100/800) AUS"
  },
  {
    "code" : "70389",
    "display" : "UNO FEMALE CH12/22.5CM (100/800) AUS"
  },
  {
    "code" : "7039",
    "display" : "Flask, Pyrex (Glass) 500mL"
  },
  {
    "code" : "70390",
    "display" : "UNO 4L BLADDER WASH BAG BO (20) INT"
  },
  {
    "code" : "70391",
    "display" : "UNO TIEMAN CH16/40CM (100/800) AUS"
  },
  {
    "code" : "70392",
    "display" : "UNO FEED METRIC XRAY CH5/40CM (100/1000) AUS"
  },
  {
    "code" : "70393",
    "display" : "UNO FEED TBE XRAY CH8/75CM (100/600) AUS"
  },
  {
    "code" : "70394",
    "display" : "UNO BASIC URINE BAG HANGER (200) AUS"
  },
  {
    "code" : "70395",
    "display" : "UNO DRG BAG 2000ML NRV 90CM (1X250) INT"
  },
  {
    "code" : "70396",
    "display" : "UNO LEG BAG 500ML LONG TBE (10/100) INT"
  },
  {
    "code" : "70397",
    "display" : "UNO MULLY CATH VCT CH6/53CM (75/450) INT"
  },
  {
    "code" : "70398",
    "display" : "UNO MULLY CATH VCT CH08/35CM (75/450) AUS"
  },
  {
    "code" : "70399",
    "display" : "Threadx Peanut Swab In Tray XRD"
  },
  {
    "code" : "70400",
    "display" : "Biopsy needle (Bard) (18G x 25cm)"
  },
  {
    "code" : "70401",
    "display" : "Disposable Biopsy Gun (18G x 16cm) (Soft Core with Guiding Cannula and Plastic T"
  },
  {
    "code" : "70402",
    "display" : "Reusable Biopsy Gun (Bard)"
  },
  {
    "code" : "70403",
    "display" : "ABC Cervical Plating System Implants  uni-cortical screws 4.0mm x 10mm"
  },
  {
    "code" : "70404",
    "display" : "ABC Cervical Plating System Implants  uni-cortical screws 4.0mm x 12mm"
  },
  {
    "code" : "70405",
    "display" : "ABC Cervical Plating System Implants  uni-cortical screws 4.0mm x 14mm"
  },
  {
    "code" : "70406",
    "display" : "ABC Cervical Plating System Implants  uni-cortical screws 4.0mm x 16mm"
  },
  {
    "code" : "70407",
    "display" : "ABC Cervical Plating System Implants  uni-cortical screws 4.0mm x 18mm"
  },
  {
    "code" : "70408",
    "display" : "ABC Cervical Plating System Implants  revision screws 4.5mm x 13mm"
  },
  {
    "code" : "70409",
    "display" : "ABC Cervical Plating System Implants  revision screws 4.5mm x 15mm"
  },
  {
    "code" : "70410",
    "display" : "ABC Cervical Plating System Implants  revision screws 4.5mm x 17mm"
  },
  {
    "code" : "70411",
    "display" : "Mantis screws 5.5mm x 30mm (Stryker)"
  },
  {
    "code" : "70412",
    "display" : "Mantis screws 5.5mm x 35mm (Stryker)"
  },
  {
    "code" : "70413",
    "display" : "Mantis screws 5.5mm x 40mm (Stryker)"
  },
  {
    "code" : "70414",
    "display" : "Mantis screws 5.5mm x 45mm (Stryker)"
  },
  {
    "code" : "70415",
    "display" : "Set screws (blockers)-Stryker"
  },
  {
    "code" : "70416",
    "display" : "Hex Rad Rods 5.5 mm x 40mm (Stryker)"
  },
  {
    "code" : "70417",
    "display" : "Hex Rad Rods 5.5 mm x 50mm (Stryker)"
  },
  {
    "code" : "70418",
    "display" : "Screws 5.5 mm x 30mm (WEGO)"
  },
  {
    "code" : "70419",
    "display" : "Screws 5.5 mm x 35mm (WEGO)"
  },
  {
    "code" : "70420",
    "display" : "Screws 5.5 mm x 40mm (WEGO)"
  },
  {
    "code" : "70421",
    "display" : "Screws 5.5 mm x 45mm (WEGO)"
  },
  {
    "code" : "70422",
    "display" : "Set Screws (WEGO)"
  },
  {
    "code" : "70423",
    "display" : "Rods  (Pre bent) 5.5.mm x 40mm (WEGO)"
  },
  {
    "code" : "70424",
    "display" : "Rods  (Pre bent) 5.5.mm x 50mm (WEGO)"
  },
  {
    "code" : "70425",
    "display" : "Rods  (Pre bent) 5.5.mm x 60mm (WEGO)"
  },
  {
    "code" : "70426",
    "display" : "Rods (Straight) 5.5mm x 100mm (WEGO)"
  },
  {
    "code" : "70427",
    "display" : "Rods (Straight) 5.5mm x 110mm (WEGO)"
  },
  {
    "code" : "70428",
    "display" : "Vessel Loop Red"
  },
  {
    "code" : "70429",
    "display" : "Corrugated Drainage Sheet Rubber 30 x 15cm"
  },
  {
    "code" : "7043",
    "display" : "Sulfosalicylic Acid 500g"
  },
  {
    "code" : "70430",
    "display" : "TERUMO GLIDE WIRE - STRAIGHT TIP 150cm"
  },
  {
    "code" : "70431",
    "display" : "1.6mm Kieschner Wire, Double Ended, Length 200mm"
  },
  {
    "code" : "70432",
    "display" : "1.6mm Kirschner Wire, Double Ended, Length 250mm"
  },
  {
    "code" : "70433",
    "display" : "1.6mm Kirschner Wire, Double Ended, Length 400mm"
  },
  {
    "code" : "70434",
    "display" : "2.2mm Kirschner Wire, Double Ended, Length 150mm"
  },
  {
    "code" : "70435",
    "display" : "2.2mm Kirschner Wire, Double Ended, Length 200mm"
  },
  {
    "code" : "70436",
    "display" : "2.2mm Kirschner Wire, Double Ended, Length 300mm"
  },
  {
    "code" : "70437",
    "display" : "2.2mm Kirschner Wire, Double Ended, Length 400mm"
  },
  {
    "code" : "70438",
    "display" : "2.5mm Kirschner Wire, Double Ended, Length 300mm"
  },
  {
    "code" : "70439",
    "display" : "Suture Wire Stainless Steel, 18 SWG"
  },
  {
    "code" : "70440",
    "display" : "Suture Wire Stainless Steel, 22 SWG"
  },
  {
    "code" : "70441",
    "display" : "Suture Wire Stainless Steel, 28 SWG"
  },
  {
    "code" : "70442",
    "display" : "Dynamic Compression Plate 3.5; 10 holes"
  },
  {
    "code" : "70443",
    "display" : "Dynamic Compression Plate 3.5; 12 holes"
  },
  {
    "code" : "70444",
    "display" : "Dynamic Compression Plate 3.5; 14 holes"
  },
  {
    "code" : "70445",
    "display" : "One Third Tubular Plate 3.5; 7 holes"
  },
  {
    "code" : "70446",
    "display" : "T-plate 3.5, right angled (3 head holes) - 3 holes"
  },
  {
    "code" : "70447",
    "display" : "T-plate 3.5, right angled (3 head holes) - 4 holes"
  },
  {
    "code" : "70448",
    "display" : "T-plate 3.5, right angled (3 head holes) - 5 holes"
  },
  {
    "code" : "70449",
    "display" : "T-plate 3.5, right angled (3 head holes) - 6 holes"
  },
  {
    "code" : "7045",
    "display" : "Cavex Plastic Spatula"
  },
  {
    "code" : "70450",
    "display" : "T-plate 3.5, right angled (4 head holes) - 3 holes"
  },
  {
    "code" : "70451",
    "display" : "T-plate 3.5, right angled (4 head holes) - 4 holes"
  },
  {
    "code" : "70452",
    "display" : "T-plate 3.5, right angled (4 head holes) - 5 holes"
  },
  {
    "code" : "70453",
    "display" : "T-plate 3.5, right angled (4 head holes) - 6 holes"
  },
  {
    "code" : "70454",
    "display" : "Reconstruction Plate 3.5mm; 6 holes"
  },
  {
    "code" : "70455",
    "display" : "Reconstruction Plate 3.5mm; 8 holes"
  },
  {
    "code" : "70456",
    "display" : "LC-LCP Plate 3.5; 6 holes"
  },
  {
    "code" : "70457",
    "display" : "LC-LCP Plate 3.5; 8 holes"
  },
  {
    "code" : "70458",
    "display" : "LC-LCP Plate 3.5; 10 holes"
  },
  {
    "code" : "70459",
    "display" : "LC-LCP Plate 3.5; 12 holes"
  },
  {
    "code" : "70460",
    "display" : "LC-LCP Plate 3.5; 14 holes"
  },
  {
    "code" : "70461",
    "display" : "Distal Tibial Lock Plate 3.5; Anterolateral; 7 holes"
  },
  {
    "code" : "70462",
    "display" : "Distal Tibial Lock Plate 3.5; Anterolateral; 9 holes"
  },
  {
    "code" : "70463",
    "display" : "Distal Tibial Lock Plate 3.5; Anterolateral; 11 holes"
  },
  {
    "code" : "70464",
    "display" : "Distal Tibial Lock Plate 3.5; Anterolateral; 13 holes"
  },
  {
    "code" : "70465",
    "display" : "Safety Lock Screw L 12mm"
  },
  {
    "code" : "70466",
    "display" : "Safety Lock Screw L 14mm"
  },
  {
    "code" : "70467",
    "display" : "Safety Lock Screw L 16mm"
  },
  {
    "code" : "70468",
    "display" : "Safety Lock Screw L 18mm"
  },
  {
    "code" : "70469",
    "display" : "Safety Lock Screw L 20mm"
  },
  {
    "code" : "7047",
    "display" : "Sharps Container, 1.4L"
  },
  {
    "code" : "70470",
    "display" : "Safety Lock Screw L 22mm"
  },
  {
    "code" : "70471",
    "display" : "Safety Lock Screw L 24mm"
  },
  {
    "code" : "70472",
    "display" : "Safety Lock Screw L 26mm"
  },
  {
    "code" : "70473",
    "display" : "Safety Lock Screw L 30mm"
  },
  {
    "code" : "70474",
    "display" : "Safety Lock Screw L 32mm"
  },
  {
    "code" : "70475",
    "display" : "Safety Lock Screw L 34mm"
  },
  {
    "code" : "70476",
    "display" : "Safety Lock Screw L 36mm"
  },
  {
    "code" : "70477",
    "display" : "Safety Lock Screw L 38mm"
  },
  {
    "code" : "70478",
    "display" : "Safety Lock Screw L 40mm"
  },
  {
    "code" : "70479",
    "display" : "Safety Lock Screw L 42mm"
  },
  {
    "code" : "7048",
    "display" : "Test Tube Rack, Plastic 16mm Assorted Colours"
  },
  {
    "code" : "70480",
    "display" : "Safety Lock Screw L 44mm"
  },
  {
    "code" : "70481",
    "display" : "Safety Lock Screw L 46mm"
  },
  {
    "code" : "70482",
    "display" : "Safety Lock Screw L 47mm"
  },
  {
    "code" : "70483",
    "display" : "Safety Lock Screw L 48mm"
  },
  {
    "code" : "70484",
    "display" : "Safety Lock Screw L 50mm"
  },
  {
    "code" : "70485",
    "display" : "Safety Lock Screw L 52mm"
  },
  {
    "code" : "70486",
    "display" : "Safety Lock Screw L 54mm"
  },
  {
    "code" : "70487",
    "display" : "Herbert Screw 3.0mm; 12mm"
  },
  {
    "code" : "70488",
    "display" : "Herbert Screw 3.0mm; 14mm"
  },
  {
    "code" : "70489",
    "display" : "Herbert Screw 3.0mm; 16mm"
  },
  {
    "code" : "7049",
    "display" : "Test Tube Rack, Plastic 13mm"
  },
  {
    "code" : "70490",
    "display" : "Herbert Screw 3.0mm; 18mm"
  },
  {
    "code" : "70491",
    "display" : "Herbert Screw 3.0mm; 20mm"
  },
  {
    "code" : "70492",
    "display" : "Herbert Screw 3.0mm; 22mm"
  },
  {
    "code" : "70493",
    "display" : "Cannulated Drill bit 2.2mm"
  },
  {
    "code" : "70494",
    "display" : "Cannulated Drill bit 3.0mm"
  },
  {
    "code" : "70495",
    "display" : "Guide wire 1.0 x 150mm"
  },
  {
    "code" : "70496",
    "display" : "Cannulated hex Screw driver SW 2.0mm"
  },
  {
    "code" : "70497",
    "display" : "Cannulated hex Screw driver SW 2.5mm"
  },
  {
    "code" : "70498",
    "display" : "Quick coupling handle (Herbert Screw)"
  },
  {
    "code" : "70499",
    "display" : "4.5mm Cortex Screw, Self Tapping, L 65mm"
  },
  {
    "code" : "705",
    "display" : "Connector Tubing Adaptor ID 3.0mm OD 4mm (Portex 700/150/630)"
  },
  {
    "code" : "7050",
    "display" : "Filter Housing Kit"
  },
  {
    "code" : "70500",
    "display" : "4.5mm Cortex Screw, Self Tapping, L 70mm"
  },
  {
    "code" : "70501",
    "display" : "Safety Lock Screw 5.0mm; 30mm"
  },
  {
    "code" : "70502",
    "display" : "Safety Lock Screw 5.0mm; 34mm"
  },
  {
    "code" : "70503",
    "display" : "Safety Lock Screw 5.0mm; 38mm"
  },
  {
    "code" : "70504",
    "display" : "Safety Lock Screw 5.0mm; 40mm"
  },
  {
    "code" : "70505",
    "display" : "Safety Lock Screw 5.0mm; 44mm"
  },
  {
    "code" : "70506",
    "display" : "Safety Lock Screw 5.0mm; 48mm"
  },
  {
    "code" : "70507",
    "display" : "Safety Lock Screw 5.0mm; 50mm"
  },
  {
    "code" : "70508",
    "display" : "Safety Lock Screw 5.0mm; 55mm"
  },
  {
    "code" : "70509",
    "display" : "Safety Lock Screw 5.0mm; 60m"
  },
  {
    "code" : "7051",
    "display" : "Measuring Cylinder (Glass), 250mL"
  },
  {
    "code" : "70510",
    "display" : "Safety Lock Screw 5.0mm; 65mm"
  },
  {
    "code" : "70511",
    "display" : "Safety Lock Screw 5.0mm; 70mm"
  },
  {
    "code" : "70512",
    "display" : "Safety Lock Screw 5.0mm; 75mm"
  },
  {
    "code" : "70513",
    "display" : "Safety Lock Screw 5.0mm; 80mm"
  },
  {
    "code" : "70514",
    "display" : "Safety Lock Screw 5.0mm; 85mm"
  },
  {
    "code" : "70515",
    "display" : "Safety Lock Screw 5.0mm;90mm"
  },
  {
    "code" : "70516",
    "display" : "6.5mm Cancellous Screw, 16mm Thread, 50mm"
  },
  {
    "code" : "70517",
    "display" : "6.5mm Cancellous Screw, 16mm Thread, 55mm"
  },
  {
    "code" : "70518",
    "display" : "6.5mm Cancellous Screw, 16mm Thread, 60mm"
  },
  {
    "code" : "70519",
    "display" : "6.5mm Cancellous Screw, 16 mm Thread, 65mm"
  },
  {
    "code" : "7052",
    "display" : "Flask, Round Bottom (Glass) 2L"
  },
  {
    "code" : "70520",
    "display" : "6.5mm Cancellous Screw, 16mm Thread, 70mm"
  },
  {
    "code" : "70521",
    "display" : "Narrow Dynamic Compression Plate 4.5, 7 holes"
  },
  {
    "code" : "70522",
    "display" : "Broad Dynamic Compression Plate 4.5, 7 holes"
  },
  {
    "code" : "70523",
    "display" : "LC-DCP Plate 4.5; 6 holes"
  },
  {
    "code" : "70524",
    "display" : "LC-DCP Plate 4.5; 7 holes"
  },
  {
    "code" : "70525",
    "display" : "LC-DCP Plate 4.5; 8 holes"
  },
  {
    "code" : "70526",
    "display" : "LC-DCP Plate 4.5; 10 holes"
  },
  {
    "code" : "70527",
    "display" : "LC-DCP Plate 4.5; 12 holes"
  },
  {
    "code" : "70528",
    "display" : "Distal Femur Safety Lock Plate (S.S) 4.5/5.0, 5 holes right"
  },
  {
    "code" : "70529",
    "display" : "Distal Femur Safety Lock Plate (S.S) 4.5/5.0, 6 holes right"
  },
  {
    "code" : "7053",
    "display" : "Flask, Pyrex (Glass) 250mL"
  },
  {
    "code" : "70530",
    "display" : "Distal Femur Safety Lock Plate (S.S) 4.5/5.0, 8 holes right"
  },
  {
    "code" : "70531",
    "display" : "Dsital Femur Safety Lock Plate (S.S) 4.5/5.0, 11 holes right"
  },
  {
    "code" : "70532",
    "display" : "Distal Femur Safety Lock Plate (S.S) 4.5/5.0, 13 holes right"
  },
  {
    "code" : "70533",
    "display" : "Distal Femur Safety Lock Plate (s.s) 4.5/5.0, 5 holes left"
  },
  {
    "code" : "70534",
    "display" : "Distal Femur Safety Lock Plate (s.s) 4.5/5.0, 6 holes left"
  },
  {
    "code" : "70535",
    "display" : "Distal Femur Safety Lock Plate (s.s) 4.5/5.0, 8 holes left"
  },
  {
    "code" : "70536",
    "display" : "Distal Femur Safety Lock Plate (s.s) 4.5/5.0, 11 holes left"
  },
  {
    "code" : "70537",
    "display" : "Distal Femur SafetyLock Plate (s.s) 4.5/5.0, 13 holes left"
  },
  {
    "code" : "70538",
    "display" : "Minimally Invasive LISS Distal Femur Safety Lock Plate 4.5/5.0, 7 holes,  right"
  },
  {
    "code" : "70539",
    "display" : "Minimally Invasive LISS Distal Femur Safety Lock Plate 4.5/5.0, 9 holes, right"
  },
  {
    "code" : "70540",
    "display" : "Minimally Invasive LISS Distal Femur  Safety Lock Plate 4.5/5.0, 11 holes, right"
  },
  {
    "code" : "70541",
    "display" : "Minimally Invasive LISS Distal Femur Safety Lock Plate 4.5/5.0, 13 holes, right"
  },
  {
    "code" : "70542",
    "display" : "Minimally Invasive LISS Distal Femur Safety Lock Plate 4.5/5.0, 7 holes, left (s"
  },
  {
    "code" : "70543",
    "display" : "Minimally Invasive LISS Distal Femur Safety Lock Plate 4.5/5.0, 9 holes, left"
  },
  {
    "code" : "70544",
    "display" : "Minimally Invasive LISS Distal Femur Safety Lock Plate 4.5/5.0, 11 holes, left"
  },
  {
    "code" : "70545",
    "display" : "Minimally Invasive LISS Distal Femur Safety Lock Plate 4.5/5.0, 13 holes,left"
  },
  {
    "code" : "70546",
    "display" : "Reconstruction Plate 4.5mm; 6 holes"
  },
  {
    "code" : "70547",
    "display" : "Reconstruction Plate 4.5mm; 8 holes"
  },
  {
    "code" : "70548",
    "display" : "Reconstruction Plate 4.5mm; 10 holes"
  },
  {
    "code" : "70549",
    "display" : "T-Buttress Plate 4.5; 7 holes"
  },
  {
    "code" : "70550",
    "display" : "T-Buttress Plate 4.5; 8 holes"
  },
  {
    "code" : "70551",
    "display" : "6.5mm Cannulated Screw, 16mm Thread, 50mm"
  },
  {
    "code" : "70552",
    "display" : "6.5mm Cannulated Screw, 16mm Thread, 55mm"
  },
  {
    "code" : "70553",
    "display" : "6.5mm Cannulated Screw, 16mm Thread, 60mm"
  },
  {
    "code" : "70554",
    "display" : "6.5mm Cannulated Screw, 16mm Thread, 65mm"
  },
  {
    "code" : "70555",
    "display" : "6.5mm Cannulated Screw, 16mm Thread, 70mm"
  },
  {
    "code" : "70556",
    "display" : "6.5mm Cannulated Screw, 16mm Thread, 75mm"
  },
  {
    "code" : "70557",
    "display" : "6.5mm Cannulated Screw, 16mm Thread, 80mm"
  },
  {
    "code" : "70558",
    "display" : "7.0mm Cannulated Screw, 16mm Thread 70mm"
  },
  {
    "code" : "70559",
    "display" : "7.0mm Cannulated Screw, 16mm Thread 65mm"
  },
  {
    "code" : "7056",
    "display" : "Inactivated Polio Vaccine (IPV) (5 Doses/Vial)"
  },
  {
    "code" : "70560",
    "display" : "7.0mm Cannuated Screw, 16mm Thread 55mm"
  },
  {
    "code" : "70561",
    "display" : "7.0mm Cannulated Screw, 16mm Thread 50mm"
  },
  {
    "code" : "70562",
    "display" : "7.0mm Cannulated Screw, 16mm Thread, 80mm"
  },
  {
    "code" : "70563",
    "display" : "Cannulated Hexagonal Screw Driver, 6.5mm Tip"
  },
  {
    "code" : "70564",
    "display" : "Guide Wire with threaded tip 2.0mm x 230mm"
  },
  {
    "code" : "70565",
    "display" : "Guide Wire with threaded tip 2.5mm x 230mm"
  },
  {
    "code" : "70566",
    "display" : "Cannulated Hexagonal Screw Driver, 3.5mm Tip"
  },
  {
    "code" : "70567",
    "display" : "Cannulated Tap 6.5mm x 230mm"
  },
  {
    "code" : "70568",
    "display" : "Easy Universal Femoral Nail 10 x 380mm"
  },
  {
    "code" : "70569",
    "display" : "Easy Universal Femoral Nail 11 x 340mm"
  },
  {
    "code" : "70570",
    "display" : "Easy Universal Femoral Nail 11 x 380mm"
  },
  {
    "code" : "70571",
    "display" : "Easy Universal Tibial Nail 10 x 340mm"
  },
  {
    "code" : "70572",
    "display" : "Easy Universal Tibial Nail 10 x 360mm"
  },
  {
    "code" : "70573",
    "display" : "Easy Universal TibialNail 10 x 380mm"
  },
  {
    "code" : "70574",
    "display" : "Easy Universal Femoral 11 x 400mm"
  },
  {
    "code" : "70575",
    "display" : "Easy Universal Tibial Nail 11 x 32mm"
  },
  {
    "code" : "70576",
    "display" : "Easy Universal Tibial Nail 11 x 34mm"
  },
  {
    "code" : "70577",
    "display" : "Easy Universal Tibial Nail 11 x 36mm"
  },
  {
    "code" : "70578",
    "display" : "Easy Universal Tibial Nail 11 x 38mm"
  },
  {
    "code" : "70579",
    "display" : "3.9mm Locking Bolt, L 32mm"
  },
  {
    "code" : "70580",
    "display" : "3.9mm Locking Bolt, L 36mm"
  },
  {
    "code" : "70581",
    "display" : "3.9mm Locking Bolt, L 40mm"
  },
  {
    "code" : "70582",
    "display" : "3.9mm Locking Bolt, L 46mm"
  },
  {
    "code" : "70583",
    "display" : "3.9mm Locking Bolt, L 48mm"
  },
  {
    "code" : "70584",
    "display" : "3.9mm Locking Bolt, L 50mm"
  },
  {
    "code" : "70585",
    "display" : "4.9mm Locking Bolt, L 60mm"
  },
  {
    "code" : "70586",
    "display" : "4.9mm Locking Bolt, L 65mm"
  },
  {
    "code" : "70587",
    "display" : "4.9mm Locking Bolt, L 70mm"
  },
  {
    "code" : "70588",
    "display" : "Locking Bolts 6.0mm, for PFN & Recon nail, L 60mm"
  },
  {
    "code" : "70589",
    "display" : "Locking Bolts 6.0mm, for PFN & Recon nail, L 75mm"
  },
  {
    "code" : "70590",
    "display" : "Locking Bolts 6.0mm, for PFN & Recon nail, L 85mm"
  },
  {
    "code" : "70591",
    "display" : "Locking Bolts 6.0mm, for PFN & Recon nail L 90mm"
  },
  {
    "code" : "70592",
    "display" : "Locking Bolts 6.0mm, for PFN & Recon nail L 100mm"
  },
  {
    "code" : "70593",
    "display" : "Locking Bolts 8.0mm, for PFN & Recon Nail; L 60mm"
  },
  {
    "code" : "70594",
    "display" : "Locking Bolts 8.0mm, for PFN & Recon Nail; L 70mm"
  },
  {
    "code" : "70595",
    "display" : "Locking Bolts 8.0mm, for PFN & Recon Nail; L 80mm"
  },
  {
    "code" : "70596",
    "display" : "Locking Bolts 8.0mm, for PFN & Recon Nail; L 85mm"
  },
  {
    "code" : "70597",
    "display" : "Locking Bolts 8.0mm, for PFN & Recon Nail; L 90mm"
  },
  {
    "code" : "70598",
    "display" : "Locking Bolts 8.0mm, for PFN & Recon Nail; L 100mm"
  },
  {
    "code" : "70599",
    "display" : "DHS Plate short barrel 140deg; 5 holes"
  },
  {
    "code" : "7060",
    "display" : "Burs Surgery, Fissure Straight Cross Cut TC, 018"
  },
  {
    "code" : "70600",
    "display" : "DHS Plate short barrel 145deg; 5 holes"
  },
  {
    "code" : "70601",
    "display" : "DHS Triple Reamer"
  },
  {
    "code" : "70602",
    "display" : "DHS Triple Reamer for Short Barrel"
  },
  {
    "code" : "70603",
    "display" : "Bone Cement with antibiotic"
  },
  {
    "code" : "70604",
    "display" : "Stimula Rapid Cure"
  },
  {
    "code" : "70605",
    "display" : "Gene X Biocomposites"
  },
  {
    "code" : "70606",
    "display" : "Protosan Wound Gel"
  },
  {
    "code" : "70607",
    "display" : "Protosan Wound Irrigation Solution"
  },
  {
    "code" : "70608",
    "display" : "Titanium elastic Nail (Ti-TEN)1.5mm L30cm"
  },
  {
    "code" : "70609",
    "display" : "Titanium elastic Nail (Ti-TEN)1.5mmL-40cm"
  },
  {
    "code" : "7061",
    "display" : "Burs Surgery, Fissure Taper Cross Cut TC, 018"
  },
  {
    "code" : "70610",
    "display" : "Titanium elastic Nail (Ti-TEN)2.0mm L-30cm"
  },
  {
    "code" : "70611",
    "display" : "Titanium elastic Nail (Ti-TEN)2.0mm L-40cm"
  },
  {
    "code" : "70612",
    "display" : "Titanium elastic Nail (Ti-TEN)2.0mm L-44cm"
  },
  {
    "code" : "70613",
    "display" : "Titanium elastic Nail (Ti-TEN)2.5mm L-30cm"
  },
  {
    "code" : "70614",
    "display" : "Titanium elastic Nail (Ti-TEN)2.5mm L-40cm"
  },
  {
    "code" : "70615",
    "display" : "Titanium elastic Nail (Ti-TEN)2.5mm L-44cm"
  },
  {
    "code" : "70616",
    "display" : "Titanium elastic Nail (Ti-TEN)3.0mm L-30cm"
  },
  {
    "code" : "70617",
    "display" : "Titanium elastic Nail (Ti-TEN)3.0mm L-40cm"
  },
  {
    "code" : "70618",
    "display" : "Titanium elastic Nail (Ti-TEN)3.0mm L-44cm"
  },
  {
    "code" : "70619",
    "display" : "Titanium elastic Nail (Ti-TEN)3.5mm L-30cm"
  },
  {
    "code" : "7062",
    "display" : "Burs Surgery, Round, TC 018, SS White Brand"
  },
  {
    "code" : "70620",
    "display" : "Titanium elastic Nail (Ti-TEN)3.5mm L-40cm"
  },
  {
    "code" : "70621",
    "display" : "Titanium elastic Nail (Ti-TEN)3.5mm L-44cm"
  },
  {
    "code" : "70622",
    "display" : "Titanium elastic Nail (Ti-TEN)4.0mm L-30cm"
  },
  {
    "code" : "70623",
    "display" : "Titanium elastic Nail (Ti-TEN)4.0mm L-40cm"
  },
  {
    "code" : "70624",
    "display" : "Titanium elastic Nail (Ti-TEN)4.0mm L-44cm"
  },
  {
    "code" : "70625",
    "display" : "Titanium elastic Nail (Ti-TEN)4.5mm L-30cm"
  },
  {
    "code" : "70626",
    "display" : "Titanium elastic Nail (Ti-TEN)4.5mm L-40cm"
  },
  {
    "code" : "70627",
    "display" : "Titanium elastic Nail (Ti-TEN)4.5mm L-44cm"
  },
  {
    "code" : "70628",
    "display" : "MDT Combi MDT MB Adult"
  },
  {
    "code" : "70629",
    "display" : "Colostomy Bag (Paediatric): Disposable, Size 8cm x 20cm-Cutting range 15mm-45mm"
  },
  {
    "code" : "7063",
    "display" : "Burs Surgery, Tapered Fissure, Spiral Cutting Edge 702"
  },
  {
    "code" : "70630",
    "display" : "Optiflow  Jnr Nasal Cannula (medium) (OJR 414)"
  },
  {
    "code" : "70631",
    "display" : "Optiflow  Jnr Nasal Cannula (small) (OJR 412)"
  },
  {
    "code" : "70632",
    "display" : "Optiflow  Jnr Nasal Cannula (extra small) (OJR 410)"
  },
  {
    "code" : "70633",
    "display" : "Pro-Mag Utra Automatic Biopsy Gun"
  },
  {
    "code" : "70634",
    "display" : "Laminated Therapist"
  },
  {
    "code" : "70635",
    "display" : "Patient Handouts"
  },
  {
    "code" : "70636",
    "display" : "Triangular Bandages"
  },
  {
    "code" : "70637",
    "display" : "Self-Adherent Wrap, Box - 2.5cm (1\") x 5 yards"
  },
  {
    "code" : "70638",
    "display" : "Self-Adherent Wrap, Box -  7.5cm (3\") x 5 yards Blue"
  },
  {
    "code" : "70639",
    "display" : "Coban Rolls (Beige)"
  },
  {
    "code" : "7064",
    "display" : "Impression S/S Perforated Upper Tray Small"
  },
  {
    "code" : "70640",
    "display" : "Coban Rolls (7.5cm)"
  },
  {
    "code" : "70641",
    "display" : "Isotoner Gloves (Medium)"
  },
  {
    "code" : "70642",
    "display" : "Isotoner Gloves (Large)"
  },
  {
    "code" : "70643",
    "display" : "ISOVUE 370/Omnipaque - 100mls"
  },
  {
    "code" : "70644",
    "display" : "PTCA PILOT 100"
  },
  {
    "code" : "70645",
    "display" : "PTCA PILOT 50"
  },
  {
    "code" : "70646",
    "display" : "PTCA WIRES - HI-TORQUE WHISPER EXTRA SUPPORT"
  },
  {
    "code" : "70647",
    "display" : "PTCA WIRES - Runthrough ns"
  },
  {
    "code" : "70648",
    "display" : "PTCA WIRES - BMW UNIVERSAL 190CM"
  },
  {
    "code" : "70649",
    "display" : "PTCA WIRES - BMW"
  },
  {
    "code" : "7065",
    "display" : "Impression Tray Non Perforated Upper Small"
  },
  {
    "code" : "70650",
    "display" : "Inflation Device"
  },
  {
    "code" : "70651",
    "display" : "TR BAND"
  },
  {
    "code" : "70652",
    "display" : "DIAGNOSTIC CATHETER - 5F PIGTAIL"
  },
  {
    "code" : "70653",
    "display" : "DIAGNOSTIC CATHETER - 5F LCB"
  },
  {
    "code" : "70654",
    "display" : "DIAGNOSTIC CATHETER - 5F JL 3.5"
  },
  {
    "code" : "70655",
    "display" : "DIAGNOSTIC CATHETER - 5F JR4"
  },
  {
    "code" : "70656",
    "display" : "DIAGNOSTIC CATHETER - 5F JL4"
  },
  {
    "code" : "70657",
    "display" : "FEMORAL SHEATH 6F"
  },
  {
    "code" : "70658",
    "display" : "RADIAL SHEATH 5F with ouncture needle"
  },
  {
    "code" : "70659",
    "display" : "RADIAL SHEATH 6F with puncture needle"
  },
  {
    "code" : "7066",
    "display" : "Impression S/S Non Perforated Lower Small Tray"
  },
  {
    "code" : "70660",
    "display" : "TERUMO GLDE WIRE - angled TIP 260cm"
  },
  {
    "code" : "70662",
    "display" : "ANAESTHESIA CIRCUIT (PAEDS)"
  },
  {
    "code" : "70663",
    "display" : "PROBE 3PN"
  },
  {
    "code" : "70664",
    "display" : "Needle, Post Mortem"
  },
  {
    "code" : "70665",
    "display" : "MDT-Combi MDT MB Child"
  },
  {
    "code" : "70666",
    "display" : "Petrol / Premix 200L"
  },
  {
    "code" : "70667",
    "display" : "Freezer 206mL"
  },
  {
    "code" : "70668",
    "display" : "Freezer 418L"
  },
  {
    "code" : "70669",
    "display" : "Syringe 0.3cc"
  },
  {
    "code" : "7067",
    "display" : "Impression Tray S/S Perforated Upper Large"
  },
  {
    "code" : "70670",
    "display" : "Stretcher Bed"
  },
  {
    "code" : "70672",
    "display" : "Danger Contaminated Sharps"
  },
  {
    "code" : "70673",
    "display" : "SURFORM BLADE ROUND"
  },
  {
    "code" : "70674",
    "display" : "STOCKINET 4\""
  },
  {
    "code" : "70675",
    "display" : "STOCKINET 2.5\""
  },
  {
    "code" : "70676",
    "display" : "PEDILEN SHEET (OTTO BOCK TYPE LINER SIZE 41\" X 41\""
  },
  {
    "code" : "70677",
    "display" : "ORTHOFLEX 8MM (35CMX35CM)"
  },
  {
    "code" : "70678",
    "display" : "STEEL SCREW 39MM 1.5INCH"
  },
  {
    "code" : "70679",
    "display" : "H.D.P.E Pipe 90mm (in 3 mtr length)"
  },
  {
    "code" : "7068",
    "display" : "Impression S/S Tray Non-Perforated Set (Lower: L,M,S) (Upper: L,M,S)"
  },
  {
    "code" : "70680",
    "display" : "SEAL WRAP"
  },
  {
    "code" : "70681",
    "display" : "WOODBRIDGE FACE MASK_POLYURETHANE FOAM"
  },
  {
    "code" : "70682",
    "display" : "Acorn burr 6.0mm (Hi Line XS)"
  },
  {
    "code" : "70683",
    "display" : "Craniofix burr hole clamp absorbable 16mm (sterile)"
  },
  {
    "code" : "70684",
    "display" : "SURFORM BADE HALF ROUND"
  },
  {
    "code" : "70685",
    "display" : "Craniotome cutter III (Hi Line XS Disp)"
  },
  {
    "code" : "70686",
    "display" : "Bipolar cable 4mm fixed pin 29mm sterile"
  },
  {
    "code" : "70687",
    "display" : "Aseculap Instrument Oil (JG600)"
  },
  {
    "code" : "70688",
    "display" : "Neuro Cutter 2.3mm (Hi Line XS Disp)"
  },
  {
    "code" : "70689",
    "display" : "Wound Closure Glue"
  },
  {
    "code" : "7069",
    "display" : "Impression S/S Perforated Upper Medium"
  },
  {
    "code" : "70690",
    "display" : "Craniotome cutter (Hi Line XS Disp)"
  },
  {
    "code" : "70691",
    "display" : "Suction Cannula D 2.0mm (Blunt) (MINOP)"
  },
  {
    "code" : "70692",
    "display" : "Craniofix Absorbable Clamp 11mm (sterile)"
  },
  {
    "code" : "70693",
    "display" : "Barrel Burr 6.0mm (Hi Line XS)"
  },
  {
    "code" : "70694",
    "display" : "Twin cut burr 6.0mm (Hi Line XS Disp)"
  },
  {
    "code" : "70695",
    "display" : "Hi Line XS Rosen Burr H 1.8mm"
  },
  {
    "code" : "70696",
    "display" : "Hi Line XS Disp Rosen Burr D 4.0mm"
  },
  {
    "code" : "70697",
    "display" : "Pin Point Cut II D 1.0 (Hi Line XS Disp) (GE521SU)"
  },
  {
    "code" : "70698",
    "display" : "Aseculap Power System Oil (GB600)"
  },
  {
    "code" : "70699",
    "display" : "Dura Substitute, Synthetic 12cm x 14cm"
  },
  {
    "code" : "707",
    "display" : "Connector Tubing Adaptor ID 5.0mm OD 7mm (Portex 700/110/200)"
  },
  {
    "code" : "7070",
    "display" : "Impression S/S Non Perforated Upper Medium Tray"
  },
  {
    "code" : "70700",
    "display" : "Hydrocephalus Titanium Connector STRT"
  },
  {
    "code" : "70701",
    "display" : "Neuro Cutter 3.1mm (Hi Line XS) (GE 653R)"
  },
  {
    "code" : "70702",
    "display" : "Introducer 19FR Disposable (MINOP)"
  },
  {
    "code" : "70703",
    "display" : "Pin Cutter 1.0mm (Hi Line XS) (GE 392R)"
  },
  {
    "code" : "70704",
    "display" : "Emergency Trauma Kit"
  },
  {
    "code" : "70707",
    "display" : "Gown, PPE Full Suit, Size L"
  },
  {
    "code" : "70709",
    "display" : "Gown, Isolation, 2XL"
  },
  {
    "code" : "7071",
    "display" : "Impression Tray Non-Perforated Lower Large"
  },
  {
    "code" : "70710",
    "display" : "Gown, Isolation, XL"
  },
  {
    "code" : "70711",
    "display" : "Gown, Isolation, Large"
  },
  {
    "code" : "70716",
    "display" : "LOCKING TITANIUM ADAPTER (BAXTER)"
  },
  {
    "code" : "70717",
    "display" : "BETA-CAP CLAMP (BAXTER)"
  },
  {
    "code" : "70718",
    "display" : "DISCONNECT CAP WITH POVIDONE-IODINE (BAXTER)"
  },
  {
    "code" : "70719",
    "display" : "MICHELS MEDIA SOLUTION"
  },
  {
    "code" : "70720",
    "display" : "Mobile Pole Stand"
  },
  {
    "code" : "70721",
    "display" : "ULTRASOUND PROBE COVER WITH GEL"
  },
  {
    "code" : "70722",
    "display" : "Peritoneal Dialysis (PD) Transfer Set"
  },
  {
    "code" : "70723",
    "display" : "PERITONEAL DIALYSIS (PD) KIT"
  },
  {
    "code" : "70724",
    "display" : "Sharps Container 64L"
  },
  {
    "code" : "70725",
    "display" : "Nasogastric Tube 6FG"
  },
  {
    "code" : "70726",
    "display" : "Tracheal Tube Introducer 5"
  },
  {
    "code" : "70727",
    "display" : "Syringe Disposable 1mL"
  },
  {
    "code" : "70728",
    "display" : "Embolectomy Catheter 5F"
  },
  {
    "code" : "70729",
    "display" : "Catheter Umbilical 8fg"
  },
  {
    "code" : "7073",
    "display" : "Impression S/S Perforated Lower Medium"
  },
  {
    "code" : "70730",
    "display" : "Bed Pad"
  },
  {
    "code" : "70731",
    "display" : "NEEDLE HOLDER, DELICATE TAPERED TIP LIGHT 6 1/4\""
  },
  {
    "code" : "70732",
    "display" : "Forcep Spencer Well, Curved and Straight"
  },
  {
    "code" : "70733",
    "display" : "MISC-MOSQUITO ARTERY FORCEPS-CUREVED"
  },
  {
    "code" : "70734",
    "display" : "Forcep Artery Curved"
  },
  {
    "code" : "70735",
    "display" : "MISC-METZENBAUM SCISSORS DELICATE CURVED 5 1/2\" (14CM)"
  },
  {
    "code" : "70736",
    "display" : "MISC-TENOTOMY SCISSORS (CUREVED) 4\" (11CM)"
  },
  {
    "code" : "70737",
    "display" : "Thermometer Infrared Body Temperature"
  },
  {
    "code" : "70738",
    "display" : "Scissors Mayo Curved 5.5\""
  },
  {
    "code" : "70739",
    "display" : "MISC-UNIVERSAL SHEARS"
  },
  {
    "code" : "7074",
    "display" : "Impression S/S Non Perforated Lower Medium"
  },
  {
    "code" : "70740",
    "display" : "MISC DEBAKEYT TISSUE STRAIGHT FKAT HANDLE"
  },
  {
    "code" : "70741",
    "display" : "Catheter Umbilical 3.5fg"
  },
  {
    "code" : "70742",
    "display" : "Hudsons Mask Tubing 7ft"
  },
  {
    "code" : "70743",
    "display" : "Cotton Tipped Applicator"
  },
  {
    "code" : "70744",
    "display" : "HUMIDIFIER WITH TUBING"
  },
  {
    "code" : "70745",
    "display" : "Catheter Umbilical 3fg"
  },
  {
    "code" : "70746",
    "display" : "Non-Rebreathing Mask with Safety Vent"
  },
  {
    "code" : "70747",
    "display" : "Sterilization Roll 25cm x 200m"
  },
  {
    "code" : "70748",
    "display" : "Biohazard Bag, Zip Lock 150 x 225 x 20mm"
  },
  {
    "code" : "70749",
    "display" : "SUCTION CATHETER 20FG"
  },
  {
    "code" : "7075",
    "display" : "Fluoride Varnish in tube x 5% x 10mL Durafat"
  },
  {
    "code" : "70750",
    "display" : "Hand Soap 750ml"
  },
  {
    "code" : "70751",
    "display" : "BELOW KNEE BELT 22\" OR 24\" Rt/Lt"
  },
  {
    "code" : "70752",
    "display" : "ABOVE KNEE BELT"
  },
  {
    "code" : "70753",
    "display" : "11 No. Jaipur Foot 20 LT. 20RT."
  },
  {
    "code" : "70754",
    "display" : "10 No. Jaipur Foot 20 Lt. Rt"
  },
  {
    "code" : "70755",
    "display" : "9 No. Jaipur Foot 15 Lt. 15 Rt"
  },
  {
    "code" : "70756",
    "display" : "8 No. Jaipur Foot 15 Lt. 15 Rt."
  },
  {
    "code" : "70757",
    "display" : "Adhesive Plaster (5 x 5)"
  },
  {
    "code" : "70758",
    "display" : "DHS Plate short barrel 145deg; 5 holes"
  },
  {
    "code" : "70759",
    "display" : "Disposal Surgical Lavage System"
  },
  {
    "code" : "7076",
    "display" : "New Impression Trays S/S Perforated Lower Large"
  },
  {
    "code" : "70760",
    "display" : "Fogger - 287 Premix"
  },
  {
    "code" : "70761",
    "display" : "Husqvana Chainsaw - 125 Premix"
  },
  {
    "code" : "70762",
    "display" : "Blower - 349pi Premix"
  },
  {
    "code" : "70763",
    "display" : "Honda Genset EU1000i Unleaded"
  },
  {
    "code" : "70764",
    "display" : "Husqvana Genset - G5500p Unleaded"
  },
  {
    "code" : "70765",
    "display" : "Honda Genset - EU70is Unleaded"
  },
  {
    "code" : "70766",
    "display" : "Honda Genset EU30 Unleaded"
  },
  {
    "code" : "70767",
    "display" : "Honda Genset - EU22i Unleaded"
  },
  {
    "code" : "70768",
    "display" : "Ford Genset - FG4650E Unleaded"
  },
  {
    "code" : "70769",
    "display" : "Ford Genset - FG4050 Unleaded"
  },
  {
    "code" : "7077",
    "display" : "Senna Tablets 7.5mg"
  },
  {
    "code" : "70770",
    "display" : "Battery 18V"
  },
  {
    "code" : "70771",
    "display" : "Rapid Charger"
  },
  {
    "code" : "70772",
    "display" : "LED Jobsite Torch 18V-DML815"
  },
  {
    "code" : "70773",
    "display" : "Angle Grinder 18V-DGA452"
  },
  {
    "code" : "70774",
    "display" : "Circular Saw 18V-DSS611"
  },
  {
    "code" : "70775",
    "display" : "Recipro Saw 18V-DJR186"
  },
  {
    "code" : "70776",
    "display" : "Impact Driver 18V-DTD152"
  },
  {
    "code" : "70777",
    "display" : "Hammer Driver Drill 18V-DHP458"
  },
  {
    "code" : "70778",
    "display" : "TRS Junction Box"
  },
  {
    "code" : "70779",
    "display" : "Single Connector"
  },
  {
    "code" : "7078",
    "display" : "Ofloxacin Eye Drops 3mg/mL (0.3%)"
  },
  {
    "code" : "70780",
    "display" : "Self-Tapping Screw"
  },
  {
    "code" : "70781",
    "display" : "Power Board 6-Way"
  },
  {
    "code" : "70782",
    "display" : "Insulation Tape"
  },
  {
    "code" : "70783",
    "display" : "GPO Single 10A"
  },
  {
    "code" : "70784",
    "display" : "Double Connector"
  },
  {
    "code" : "70785",
    "display" : "Velcro Type MVH Size 1 Wide: Self Adhesive - [per roll] (Tape&hook female)"
  },
  {
    "code" : "70786",
    "display" : "Walker Wheel"
  },
  {
    "code" : "70787",
    "display" : "Walker With Wheels"
  },
  {
    "code" : "70788",
    "display" : "Wheelchair, Lightweight Detachable"
  },
  {
    "code" : "70789",
    "display" : "Walker Without Wheels"
  },
  {
    "code" : "70790",
    "display" : "Circuit Breaker 16A"
  },
  {
    "code" : "70791",
    "display" : "Circuit Breaker 10A"
  },
  {
    "code" : "70792",
    "display" : "Cable Tie 290mm"
  },
  {
    "code" : "70793",
    "display" : "Cable Tie 200mm"
  },
  {
    "code" : "70794",
    "display" : "LED Comp 4ft"
  },
  {
    "code" : "70795",
    "display" : "Flexible Hose 20mm"
  },
  {
    "code" : "70796",
    "display" : "Light Cable 2.5mm"
  },
  {
    "code" : "70797",
    "display" : "Grey Flex Cable 2.5mm"
  },
  {
    "code" : "70798",
    "display" : "Floodlight 150 Watts"
  },
  {
    "code" : "70799",
    "display" : "Male Plug 10A"
  },
  {
    "code" : "708",
    "display" : "Connector Y (Portex 700/140/002)"
  },
  {
    "code" : "7080",
    "display" : "Isosorbide Mononitrate Tablets 60mg"
  },
  {
    "code" : "70800",
    "display" : "Male Plug Industrial 10A"
  },
  {
    "code" : "70801",
    "display" : "Female Plug Industrial 10A"
  },
  {
    "code" : "70802",
    "display" : "Light Cable 1.5mm"
  },
  {
    "code" : "70803",
    "display" : "Grey Flex Cable 1.5mm"
  },
  {
    "code" : "70804",
    "display" : "Fingertip Pulse Oximeter, AEON"
  },
  {
    "code" : "70805",
    "display" : "Hand Sanitizer Stand"
  },
  {
    "code" : "70806",
    "display" : "Radio MP3 and Recorder, Encore 703"
  },
  {
    "code" : "70807",
    "display" : "Deck Scrub with Scraper Handle"
  },
  {
    "code" : "70808",
    "display" : "MAYO FINE DISSECTING SCISSORS 43MM BLADES (14CM)"
  },
  {
    "code" : "70809",
    "display" : "Protex Bar Soap 75g"
  },
  {
    "code" : "7081",
    "display" : "Nitrofurantoin Tablets 50mg"
  },
  {
    "code" : "70810",
    "display" : "Sleeves Disposable"
  },
  {
    "code" : "70811",
    "display" : "Wash and Dignity Kit"
  },
  {
    "code" : "70812",
    "display" : "TV Screen Samsung"
  },
  {
    "code" : "70813",
    "display" : "Female Plug 10A"
  },
  {
    "code" : "70814",
    "display" : "Transport & Reservation Medium for Viral Molecular Diagnostic Testing & Flexib"
  },
  {
    "code" : "70815",
    "display" : "Toilet Paper"
  },
  {
    "code" : "70816",
    "display" : "Pole Mounting Tray"
  },
  {
    "code" : "70817",
    "display" : "Temptale Ultra Sensitech"
  },
  {
    "code" : "70818",
    "display" : "Swab Disposable Sampling Kit"
  },
  {
    "code" : "70819",
    "display" : "Swab and Viral Transport Medium"
  },
  {
    "code" : "7082",
    "display" : "Amitriptyline Tablets 10mg"
  },
  {
    "code" : "70820",
    "display" : "Strip Plastic Spot Sterile 23mm"
  },
  {
    "code" : "70821",
    "display" : "Sharps Container, 6L"
  },
  {
    "code" : "70822",
    "display" : "Chin Strap 26-32mm"
  },
  {
    "code" : "70823",
    "display" : "Paper Towels"
  },
  {
    "code" : "70824",
    "display" : "Suction Tube 210cm x 6mm"
  },
  {
    "code" : "70825",
    "display" : "Healband Plastic Sports"
  },
  {
    "code" : "70826",
    "display" : "Instrument Tray 18\""
  },
  {
    "code" : "70827",
    "display" : "Hand Soap"
  },
  {
    "code" : "70828",
    "display" : "Generator"
  },
  {
    "code" : "70829",
    "display" : "Garbage Bag White"
  },
  {
    "code" : "7083",
    "display" : "Olanzapine Tablets 2.5mg"
  },
  {
    "code" : "70830",
    "display" : "Garbage Bag Black"
  },
  {
    "code" : "70831",
    "display" : "Gloves Free Size"
  },
  {
    "code" : "70832",
    "display" : "Food Ration"
  },
  {
    "code" : "70833",
    "display" : "Floor Broom"
  },
  {
    "code" : "70834",
    "display" : "First Aid Kit"
  },
  {
    "code" : "70835",
    "display" : "Water, Fiji Water 500mL"
  },
  {
    "code" : "70836",
    "display" : "Water, Fiji Water 1L"
  },
  {
    "code" : "70837",
    "display" : "Evika Knapsack 16L"
  },
  {
    "code" : "70838",
    "display" : "Gown, Isolation, Free Size"
  },
  {
    "code" : "70839",
    "display" : "Tracheal Tube Introducer 6 Fr x 535mm"
  },
  {
    "code" : "7084",
    "display" : "Metoclopromide Tablets 10mg"
  },
  {
    "code" : "70840",
    "display" : "Gown, Isolation, Medium"
  },
  {
    "code" : "70841",
    "display" : "Gown, Isolation, Small"
  },
  {
    "code" : "70842",
    "display" : "Gloves Disposable Examination, Latex, Ambidextrous, XL"
  },
  {
    "code" : "70843",
    "display" : "Disinfectant Spray 500mL"
  },
  {
    "code" : "70844",
    "display" : "Disinfectant Spray 100mL"
  },
  {
    "code" : "70845",
    "display" : "Pouch Diplomatics"
  },
  {
    "code" : "70846",
    "display" : "Bandage Elastic Curity"
  },
  {
    "code" : "70847",
    "display" : "Coverall Protective Free Size"
  },
  {
    "code" : "70848",
    "display" : "Coverall Protective Medium"
  },
  {
    "code" : "70849",
    "display" : "Coverall Protective 2XL"
  },
  {
    "code" : "7085",
    "display" : "Enoxaparin Sodium Injection 80mg/0.8mL (8,000 IU)"
  },
  {
    "code" : "70850",
    "display" : "Coverall Protective 3XL"
  },
  {
    "code" : "70851",
    "display" : "Coverall Protective Small"
  },
  {
    "code" : "70852",
    "display" : "Clothes Dryer"
  },
  {
    "code" : "70853",
    "display" : "Cloth Tape 50mm x 25m Red"
  },
  {
    "code" : "70854",
    "display" : "Chemical Fiji Pine o Clean 5L"
  },
  {
    "code" : "70855",
    "display" : "Chair"
  },
  {
    "code" : "70856",
    "display" : "Body Bag"
  },
  {
    "code" : "70857",
    "display" : "Biopsy Needle 18 x 16cm"
  },
  {
    "code" : "70858",
    "display" : "Auto Washer"
  },
  {
    "code" : "70859",
    "display" : "Water, AquaSafe 1.5L"
  },
  {
    "code" : "7086",
    "display" : "Latanoprost Eye Drops 50mcg/mL (0.005%)"
  },
  {
    "code" : "70860",
    "display" : "Pad Adult"
  },
  {
    "code" : "70861",
    "display" : "Diaper Adult"
  },
  {
    "code" : "70862",
    "display" : "Bag Disposable Yellow"
  },
  {
    "code" : "70863",
    "display" : "22G NEEDLE FOR COVID (0.7MMX30MM)"
  },
  {
    "code" : "70864",
    "display" : "Mesh Prolene 7.5 x 7.5cm"
  },
  {
    "code" : "70865",
    "display" : "MoH Covid -19 Consumable - 100 Dose KIT NEW"
  },
  {
    "code" : "70866",
    "display" : "MoH Covid-19 Consumable - 700 Dose Kit"
  },
  {
    "code" : "70867",
    "display" : "DERMAPLAST SENSITIVE INJ PLASTER"
  },
  {
    "code" : "70868",
    "display" : "Paeds Mannequins"
  },
  {
    "code" : "70869",
    "display" : "Guedel Airway, Adult, Size 5 - 110mm"
  },
  {
    "code" : "70870",
    "display" : "Adult Mannequins"
  },
  {
    "code" : "70871",
    "display" : "DIAGNOSTIC CATHETER SF JL 3.5 125CM"
  },
  {
    "code" : "70873",
    "display" : "MINOP DISPOSABLE INTRODUCER 19FR"
  },
  {
    "code" : "70874",
    "display" : "MINOP SUCTION CANULA BLUNT0*D:2.0MM"
  },
  {
    "code" : "70875",
    "display" : "Tunnel Instrument 300mm"
  },
  {
    "code" : "70876",
    "display" : "Tunnel Instrument 600mm"
  },
  {
    "code" : "70877",
    "display" : "MAIPLER AZ-35W SKINSTAPLER (783100)"
  },
  {
    "code" : "70878",
    "display" : "HI LINE XS PIN CUTTER 1.0MM (GE392R)"
  },
  {
    "code" : "70879",
    "display" : "Guedel Airway, Adult, Size 2 - 80mm"
  },
  {
    "code" : "7088",
    "display" : "Metronidazole Suspension 200mg/5mL"
  },
  {
    "code" : "70880",
    "display" : "Water Works Total Hardness"
  },
  {
    "code" : "70881",
    "display" : "Guedel Airway, Paediatric, Size 2 - 70mm"
  },
  {
    "code" : "70882",
    "display" : "Urostomy Bags"
  },
  {
    "code" : "70883",
    "display" : "Ureteroscopic Y Tube Irrigation with Plumbing Catheter"
  },
  {
    "code" : "70885",
    "display" : "Sandals, Leather (Pairs)"
  },
  {
    "code" : "70886",
    "display" : "HAPB"
  },
  {
    "code" : "70887",
    "display" : "Blade, Lama Miller NR00 Oxy/Premature"
  },
  {
    "code" : "70888",
    "display" : "Forcep, Standard Tissue 180mm"
  },
  {
    "code" : "70889",
    "display" : "Scissors, Metzenbaum Delicate Curved 5.5\" (14cm)"
  },
  {
    "code" : "7089",
    "display" : "Bisacodyl Suppository 5mg"
  },
  {
    "code" : "70890",
    "display" : "Baby Diapers, Size 2-3"
  },
  {
    "code" : "70891",
    "display" : "Bloodline, Fresenius LifeLine Beta AV-Set FMC Paed-R 6.4mm x 22mm"
  },
  {
    "code" : "70892",
    "display" : "Biopsy Forceps, Single-Use/Disposable, 2.4mm x 2.8mm x 230cm x 9mm"
  },
  {
    "code" : "70893",
    "display" : "Universal Shear 7.5\" (BC980R)"
  },
  {
    "code" : "70894",
    "display" : "Floor Pad, Absorbent"
  },
  {
    "code" : "70895",
    "display" : "Dialyser FX CorDiax 40"
  },
  {
    "code" : "70896",
    "display" : "Endotracheal Tube Size 8, Uncuffed X-ray Detectable"
  },
  {
    "code" : "70897",
    "display" : "Chin Strap 20-26cm"
  },
  {
    "code" : "70898",
    "display" : "Forceps Backhaus Towel 13cm"
  },
  {
    "code" : "70899",
    "display" : "Skin Hooks, Small"
  },
  {
    "code" : "709",
    "display" : "Dropper Medicine Glass Pipette"
  },
  {
    "code" : "7090",
    "display" : "Docusate Ear Drops 0.5%"
  },
  {
    "code" : "70900",
    "display" : "Apron, Coat"
  },
  {
    "code" : "70901",
    "display" : "Forceps DeBakey Tissue Straight Flat Handle"
  },
  {
    "code" : "70902",
    "display" : "Biopatch Protective Disk"
  },
  {
    "code" : "70903",
    "display" : "Scissors Tenotomy Curved 4\" (11cm)"
  },
  {
    "code" : "70904",
    "display" : "Vacuum Cap (Ortho)"
  },
  {
    "code" : "70905",
    "display" : "Vacuum Container"
  },
  {
    "code" : "70906",
    "display" : "Ground Pads, Single Use Adult"
  },
  {
    "code" : "70907",
    "display" : "Connecting Tubing Size 1/4"
  },
  {
    "code" : "70908",
    "display" : "Catheter Thoracic Trocar"
  },
  {
    "code" : "70909",
    "display" : "Swan Lock"
  },
  {
    "code" : "70910",
    "display" : "Flow Sensor"
  },
  {
    "code" : "70911",
    "display" : "Dropper for Oral Poliomyelitis Vaccine (OPV Dropper)"
  },
  {
    "code" : "70913",
    "display" : "Close Wound Suction/Redivac Drains 18FG"
  },
  {
    "code" : "70914",
    "display" : "Close Wound Suction/Redivac Drains 16FG"
  },
  {
    "code" : "70915",
    "display" : "Close Wound Suction/Redivac Drains 10FG"
  },
  {
    "code" : "70916",
    "display" : "Close Wound Suction/Redivac Drains 14FG"
  },
  {
    "code" : "70917",
    "display" : "Gown, Surgeon Size XXL"
  },
  {
    "code" : "70918",
    "display" : "Catheter Urethral 5Fr - 70cm"
  },
  {
    "code" : "70919",
    "display" : "Turp Drape"
  },
  {
    "code" : "70920",
    "display" : "Catheter Urethral 6Fr - 70cm"
  },
  {
    "code" : "70921",
    "display" : "Catheter Urethral 4Fr - 70cm"
  },
  {
    "code" : "70922",
    "display" : "Nasal Cannula, Adult 2.1m"
  },
  {
    "code" : "70923",
    "display" : "IV Catheter, Safety 22G 0.9 x 25mm"
  },
  {
    "code" : "70924",
    "display" : "Oxygen Mask with Reservoir Bag"
  },
  {
    "code" : "70925",
    "display" : "Oxygen Mask, Adult, Safety Hose 2.1m"
  },
  {
    "code" : "70926",
    "display" : "Chest Drain Tubes, Size 8"
  },
  {
    "code" : "70927",
    "display" : "Endotracheal Tube, Neonatal Size 3, Cuffed X-ray Detectable"
  },
  {
    "code" : "70928",
    "display" : "Endotracheal Tube, Neonatal Size 5.5, Cuffed X-ray Detectable"
  },
  {
    "code" : "70929",
    "display" : "Bandage Triangular 1m x 1m x 1.4m"
  },
  {
    "code" : "70930",
    "display" : "Bandage Kerlix Roll 11.4cm x 3.7m"
  },
  {
    "code" : "70931",
    "display" : "Biopsy Forceps, Single-Use/Disposable, 2.3mm x 2.8mm x 230cm x 6.8mm"
  },
  {
    "code" : "70932",
    "display" : "Guedel Airway, Adult, Size 5 - 100mm"
  },
  {
    "code" : "70933",
    "display" : "Guedel Airway, Adult, Size 4 - 90mm"
  },
  {
    "code" : "70934",
    "display" : "Guedel Airway, Neonatal, Size 000 - 40mm"
  },
  {
    "code" : "70935",
    "display" : "Film Kavica OPG Cassette and Screen 15 x 30cm"
  },
  {
    "code" : "70936",
    "display" : "Guedel Airway, Paediatric, Size 0 - 30mm"
  },
  {
    "code" : "70937",
    "display" : "Sharps Container, 8L"
  },
  {
    "code" : "70938",
    "display" : "Sharps Container, 19L"
  },
  {
    "code" : "70939",
    "display" : "Transducer for HD Bloodlines"
  },
  {
    "code" : "7094",
    "display" : "Vitamin B1, Vitamin B6 + Vitamin B12 Tablets"
  },
  {
    "code" : "70940",
    "display" : "Sterile Wrap 4501-059 60g 120cm x 120cm"
  },
  {
    "code" : "70941",
    "display" : "Sterile Wrap 4501-057 60g 100cm x 100cm"
  },
  {
    "code" : "70942",
    "display" : "Sterile Wrap 4501-056 60g 900mm x 90cm"
  },
  {
    "code" : "70943",
    "display" : "Sterile Wrap 4501-006 40g 75cm x 75cm"
  },
  {
    "code" : "70944",
    "display" : "Sterile Wrap 4501-054 60g 60cm x 60cm"
  },
  {
    "code" : "70945",
    "display" : "Sterile Wrap 4501-005 40g 60cm x 60cm"
  },
  {
    "code" : "70946",
    "display" : "Sterile Wrap 4501-007 40g 90cm x 90cm"
  },
  {
    "code" : "70947",
    "display" : "Sterile Wrap 4501-010 40g 120cm x 120cm"
  },
  {
    "code" : "70948",
    "display" : "Sterile Wrap 4501-003 40g 45cm x 45cm"
  },
  {
    "code" : "70949",
    "display" : "Sterile Wrap 4501-011 40g 130cm x 130cm"
  },
  {
    "code" : "7095",
    "display" : "Amoxicillin Suspension 250mg/5mL"
  },
  {
    "code" : "70950",
    "display" : "Cholestrol Machine (Meter)"
  },
  {
    "code" : "70951",
    "display" : "Cholestrol Strips"
  },
  {
    "code" : "70952",
    "display" : "External Ventricular Drainage and Monitoring System"
  },
  {
    "code" : "70953",
    "display" : "Spinal Neede W/O Introducer 7G x 90mm"
  },
  {
    "code" : "70954",
    "display" : "Surgical Scarf (Tie-back)"
  },
  {
    "code" : "70955",
    "display" : "Screening Plain (Peach)"
  },
  {
    "code" : "70956",
    "display" : "Luer 1ml Syringe"
  },
  {
    "code" : "70957",
    "display" : "Perforated tray S/S (Small)"
  },
  {
    "code" : "70958",
    "display" : "Oropharyngeal Airway (Guedal)-Child size 0"
  },
  {
    "code" : "70959",
    "display" : "Scissors Dressing S/S 7\" SHARP"
  },
  {
    "code" : "7096",
    "display" : "Aciclovir Tablets 400mg"
  },
  {
    "code" : "70960",
    "display" : "Magills Forcep PAEDS"
  },
  {
    "code" : "70961",
    "display" : "Allis Forcep"
  },
  {
    "code" : "70962",
    "display" : "Babcock Forcep"
  },
  {
    "code" : "70963",
    "display" : "Dunhill Forcep"
  },
  {
    "code" : "70964",
    "display" : "Lane Tissue Forcep"
  },
  {
    "code" : "70965",
    "display" : "Littlewood Forcep"
  },
  {
    "code" : "70966",
    "display" : "Sawtell Forcep"
  },
  {
    "code" : "70967",
    "display" : "Lanes Forcep"
  },
  {
    "code" : "70968",
    "display" : "Gillies Forcep"
  },
  {
    "code" : "70969",
    "display" : "Lister’s Sinus Forcep"
  },
  {
    "code" : "7097",
    "display" : "Clotrimazole Pessary"
  },
  {
    "code" : "70970",
    "display" : "McIndoe Scissors"
  },
  {
    "code" : "70971",
    "display" : "Heaths Suture Cutting Scissors"
  },
  {
    "code" : "70972",
    "display" : "Retractor (Langenbachs)"
  },
  {
    "code" : "70973",
    "display" : "Retractor (Morris)"
  },
  {
    "code" : "70974",
    "display" : "Retractor (Deavers)"
  },
  {
    "code" : "70975",
    "display" : "Metallic Probe"
  },
  {
    "code" : "70976",
    "display" : "Lahey’s right Angled Forcep"
  },
  {
    "code" : "70977",
    "display" : "Choledocholithiotomy Forcep"
  },
  {
    "code" : "70978",
    "display" : "Metallic Bougies"
  },
  {
    "code" : "70979",
    "display" : "Bake’s Dilator"
  },
  {
    "code" : "70980",
    "display" : "Intestinal Clamps (Doyens)"
  },
  {
    "code" : "70981",
    "display" : "Cystolithotomy Forcep (suprapubic)"
  },
  {
    "code" : "70982",
    "display" : "Rectal Speculum (Kellys)"
  },
  {
    "code" : "70983",
    "display" : "Corrugated Drain"
  },
  {
    "code" : "70984",
    "display" : "Bone Cutter"
  },
  {
    "code" : "70985",
    "display" : "Bone Nibbler"
  },
  {
    "code" : "70986",
    "display" : "Episotomy Scissors-Steel Angles 9\"(Blunt edge)"
  },
  {
    "code" : "70987",
    "display" : "Medical Tray with cover 12\"x15 \""
  },
  {
    "code" : "70988",
    "display" : "Medical Tray with cover 12\"x10 \""
  },
  {
    "code" : "70989",
    "display" : "Medical Tray with cover 9\"x6 \""
  },
  {
    "code" : "7099",
    "display" : "Bromhexine Syrup 100mL"
  },
  {
    "code" : "70990",
    "display" : "Spencer Well Forceps - Straight, S/S short jaw length with a rigid mouth 5 inch"
  },
  {
    "code" : "70991",
    "display" : "Spencer Well Forceps - Curved, S/S short jaw length with a rigid mouth 5 inch"
  },
  {
    "code" : "70992",
    "display" : "Spencer Well Forceps - Straight, S/S short jaw length with a rigid mouth 6 inch"
  },
  {
    "code" : "70993",
    "display" : "Spencer Well Forceps - Curved, S/S short jaw length with a rigid mouth 6 inch"
  },
  {
    "code" : "70994",
    "display" : "Spencer Well Forceps - Straight, S/S short jaw length with a rigid mouth 7 inch"
  },
  {
    "code" : "70995",
    "display" : "Spencer Well Forceps - Curved, S/S short jaw length with a rigid mouth 7 inch"
  },
  {
    "code" : "70996",
    "display" : "Book Walter Retractor Set"
  },
  {
    "code" : "70997",
    "display" : "Metzenbaum Thin-tipped dissecting S/S scissors with light, have long handles and"
  },
  {
    "code" : "70998",
    "display" : "Metzenbaum Thin-tipped dissecting S/S scissors with light, have long handles and"
  },
  {
    "code" : "70999",
    "display" : "Jolls thyroid retractor S/S, 2 self retaining pincher blades and fluted handle"
  },
  {
    "code" : "71",
    "display" : "Cotrimoxazole (Trimethoprim/Sulfamethoxazole) Suspension 240mg/5mL"
  },
  {
    "code" : "7100",
    "display" : "Metoprolol Tablets 50mg"
  },
  {
    "code" : "71000",
    "display" : "Speculum Ducks Bill Vaginal Disposable-Large"
  },
  {
    "code" : "71001",
    "display" : "Speculum Ducks Bill Vaginal Disposable-Medium"
  },
  {
    "code" : "71002",
    "display" : "Speculum Ducks Bill Vaginal Disposable-Small"
  },
  {
    "code" : "71003",
    "display" : "Universal Trauma Scissors 19cm"
  },
  {
    "code" : "71004",
    "display" : "Disinfecting Wipes, Hospital Grade"
  },
  {
    "code" : "71005",
    "display" : "Hand Sanitiser, Alcohol, Hospital Grade - 500mL"
  },
  {
    "code" : "71006",
    "display" : "Swab-pad, alcohol preparation pads, single use"
  },
  {
    "code" : "71007",
    "display" : "Surface Disinfectant, effervescent tablets - Hospital Grade"
  },
  {
    "code" : "71008",
    "display" : "Cleaning Cloths, Disposable, Multipurpose"
  },
  {
    "code" : "71009",
    "display" : "Sterilisation Wrap, single use - 18\" x 18\" - Pack"
  },
  {
    "code" : "7101",
    "display" : "Magnesium Trisilicate Suspension (MMT) 100mL"
  },
  {
    "code" : "71010",
    "display" : "Sterilisation Wrap, single use -  48\" x 48\" - Each"
  },
  {
    "code" : "71011",
    "display" : "PPE, Gown, disposable, waterproof non- sterile with elastic cuff"
  },
  {
    "code" : "71012",
    "display" : "PPE, Gown, non-sterile, disposable - Size Small (Blue)"
  },
  {
    "code" : "71013",
    "display" : "PPE, Gown, non-sterile, disposable - Size Medium (Blue)"
  },
  {
    "code" : "71014",
    "display" : "PPE, Gown, non-sterile, disposable - Size Large (Blue)"
  },
  {
    "code" : "71015",
    "display" : "PPE, Gown, non-sterile, disposable - Size X Large (Blue)"
  },
  {
    "code" : "71016",
    "display" : "PPE, Gown, non-sterile, disposable - Size XXL (Blue)"
  },
  {
    "code" : "71017",
    "display" : "PPE, Gown, non-sterile, disposable - Size XXXL (Blue)"
  },
  {
    "code" : "71018",
    "display" : "Container, Waste disposal, Sharps - 1.25L (Yellow with Red Lid)"
  },
  {
    "code" : "71019",
    "display" : "Container, Waste disposal, Sharps - 5L (Yellow with Red Lid)"
  },
  {
    "code" : "7102",
    "display" : "Pantoprazole Tablets 20mg"
  },
  {
    "code" : "71020",
    "display" : "Container, Waste disposal, Sharps - 10L (Yellow with Red Lid)"
  },
  {
    "code" : "71021",
    "display" : "Container, Waste disposal, Sharps - 23L (Yellow with Red Lid)"
  },
  {
    "code" : "71022",
    "display" : "Container, Waste disposal, Cytotoxic - 5L (Purple)"
  },
  {
    "code" : "71023",
    "display" : "Container, Waste disposal, Cytotoxic - 10L (Purple)"
  },
  {
    "code" : "71024",
    "display" : "Container, Waste disposal, Cytotoxic - 23L (Purple)"
  },
  {
    "code" : "71025",
    "display" : "Stickers, self-adhesive - Red dot stickers"
  },
  {
    "code" : "71026",
    "display" : "Fluorescent Gel Polymeric - for cleaning assessment"
  },
  {
    "code" : "71027",
    "display" : "UV light mist"
  },
  {
    "code" : "71028",
    "display" : "Drape, surgical, general-purpose, sterile"
  },
  {
    "code" : "71029",
    "display" : "Curtain, disposable, opaque bedside"
  },
  {
    "code" : "7103",
    "display" : "Ramipril Tablets 5mg"
  },
  {
    "code" : "71030",
    "display" : "Portable screen, adjustable, 4-fold with PVC upholstery - 2m height"
  },
  {
    "code" : "71031",
    "display" : "Trolly, 3-tier with mounting receptacle for sharps container"
  },
  {
    "code" : "71032",
    "display" : "Mattress Cover, disposable for hospital use"
  },
  {
    "code" : "71033",
    "display" : "CHEST DRAINAGE BOTTLE"
  },
  {
    "code" : "71034",
    "display" : "Hand Grip Exercisor"
  },
  {
    "code" : "71035",
    "display" : "Goniometer"
  },
  {
    "code" : "71036",
    "display" : "Long Portable Mirror and stand with Wheels"
  },
  {
    "code" : "71037",
    "display" : "Gym Balls  -size 55cm / 22\""
  },
  {
    "code" : "71038",
    "display" : "Gym Balls  -size 65cm / 26\""
  },
  {
    "code" : "71039",
    "display" : "Gym Balls  -size 75cm / 30\""
  },
  {
    "code" : "7104",
    "display" : "Murex HIV AG/AB Combination 96 Wells-7G79-09"
  },
  {
    "code" : "71040",
    "display" : "Gym Balls  -size 85cm / 34\""
  },
  {
    "code" : "71041",
    "display" : "Dumbbell Set - 1kg to 5kg"
  },
  {
    "code" : "71042",
    "display" : "Auxillary crutches"
  },
  {
    "code" : "71043",
    "display" : "Auxillary crutches - Rubber Tips"
  },
  {
    "code" : "71044",
    "display" : "Elbow crutches"
  },
  {
    "code" : "71045",
    "display" : "Elbow crutches - Rubber Tips"
  },
  {
    "code" : "71046",
    "display" : "Spirometry Machnie Papers"
  },
  {
    "code" : "71047",
    "display" : "Elbow crutches - Rubber Tips"
  },
  {
    "code" : "71048",
    "display" : "Treatment plinth"
  },
  {
    "code" : "71049",
    "display" : "High hand stool"
  },
  {
    "code" : "71050",
    "display" : "Jamar dynamometer"
  },
  {
    "code" : "71051",
    "display" : "Portal TENS machine [Pro combo 3 plus]"
  },
  {
    "code" : "71052",
    "display" : "Hydrocollator pack [large]"
  },
  {
    "code" : "71053",
    "display" : "Portable spirometry machine"
  },
  {
    "code" : "71054",
    "display" : "Ultrasound  machine"
  },
  {
    "code" : "71055",
    "display" : "Interferential machine"
  },
  {
    "code" : "71056",
    "display" : "Low exercise plinth"
  },
  {
    "code" : "71057",
    "display" : "High hand stool"
  },
  {
    "code" : "71058",
    "display" : "Stationery exercise bike"
  },
  {
    "code" : "71059",
    "display" : "Elliptical cycle [battery operated]"
  },
  {
    "code" : "7106",
    "display" : "Mupirocin Ointment 2% (10g)"
  },
  {
    "code" : "71060",
    "display" : "Static walking frames"
  },
  {
    "code" : "71061",
    "display" : "Forearm gutter frame"
  },
  {
    "code" : "71062",
    "display" : "Wheelchair, standard"
  },
  {
    "code" : "71063",
    "display" : "Treadmill"
  },
  {
    "code" : "71064",
    "display" : "Parallel bars"
  },
  {
    "code" : "71065",
    "display" : "Ice maker machine, cubes"
  },
  {
    "code" : "71066",
    "display" : "Incentive Spirometer"
  },
  {
    "code" : "71067",
    "display" : "Philadelphia Collar - XL"
  },
  {
    "code" : "71068",
    "display" : "Philadelphia Collar - L"
  },
  {
    "code" : "71069",
    "display" : "Philadelphia Collar - M"
  },
  {
    "code" : "71070",
    "display" : "Philadelphia Collar - S"
  },
  {
    "code" : "71071",
    "display" : "POST MORTEM BAG"
  },
  {
    "code" : "71072",
    "display" : "CONTINU-FLO SOLUTION SET WITH DUO VENT"
  },
  {
    "code" : "71073",
    "display" : "Autodisable Syringe 0.2ml"
  },
  {
    "code" : "71074",
    "display" : "ACUTE DUAL LUMEN CATHETER TRAY"
  },
  {
    "code" : "71075",
    "display" : "IN - STOPPER"
  },
  {
    "code" : "71076",
    "display" : "TUBE WITH PUMPING"
  },
  {
    "code" : "71077",
    "display" : "Mixing Bottle for Actichlor Solution 1L"
  },
  {
    "code" : "71078",
    "display" : "Intraocular ienses (PC IOL)( +15 D to + 27D"
  },
  {
    "code" : "71079",
    "display" : "Intraocular ienses (AC IOL)( +13 D to + 21D"
  },
  {
    "code" : "7108",
    "display" : "Surfactant Intratracheal Suspension 25mg/mL (8mL)"
  },
  {
    "code" : "71080",
    "display" : "Keratome blades (2.8mm Bevel up,angled)"
  },
  {
    "code" : "71081",
    "display" : "Cresent Blade (Bevel up, angled)"
  },
  {
    "code" : "71082",
    "display" : "Cannula angled 22G, Angled to Tip 10mm"
  },
  {
    "code" : "71083",
    "display" : "Cannula angled 27G, Angled to Tip 5mm"
  },
  {
    "code" : "71084",
    "display" : "Eye Sheild"
  },
  {
    "code" : "71085",
    "display" : "Trypan Blue Solution [0.06%w/v - 1ml"
  },
  {
    "code" : "71086",
    "display" : "Eye Pads 8X6cm Sterile, individually wrapped or"
  },
  {
    "code" : "71087",
    "display" : "Ophthalmoscope"
  },
  {
    "code" : "71088",
    "display" : "Core Biopsy Needle (Disposable) 16G x 16cm"
  },
  {
    "code" : "71089",
    "display" : "Core Biopsy Needle (Disposable) 18G x 10cm"
  },
  {
    "code" : "7109",
    "display" : "Atorvastatin Tablets 20mg"
  },
  {
    "code" : "71090",
    "display" : "Total Chlorine Test Strip"
  },
  {
    "code" : "71091",
    "display" : "Magills Forcep ADULTS"
  },
  {
    "code" : "71092",
    "display" : "Clinelle Universal Wipes"
  },
  {
    "code" : "71093",
    "display" : "Clinelle Hand and Surface Wipes"
  },
  {
    "code" : "71094",
    "display" : "Clinelle Universal Spray"
  },
  {
    "code" : "71095",
    "display" : "Disposable blunt trocar with Harsenss port (10mm)"
  },
  {
    "code" : "71096",
    "display" : "Disposable sharp trocar with port 10mm"
  },
  {
    "code" : "71097",
    "display" : "Hasson Port Trocar 12mm blunt tip"
  },
  {
    "code" : "71098",
    "display" : "Laparoscopic Diathermy Insulated 5mm Exposed Hook"
  },
  {
    "code" : "71099",
    "display" : "Diathermy 3mm cable"
  },
  {
    "code" : "7110",
    "display" : "Clopidogrel Tablets 75mg"
  },
  {
    "code" : "71100",
    "display" : "Measuring Tape"
  },
  {
    "code" : "71101",
    "display" : "Esophageal partially covered stents"
  },
  {
    "code" : "71102",
    "display" : "Percutnous Gastronomy feding tube (with introduer and guide wire)"
  },
  {
    "code" : "71103",
    "display" : "10mm Axillo-Bifemoral prosthetic graft"
  },
  {
    "code" : "71104",
    "display" : "Trumpet endoscopic suction device 5mm"
  },
  {
    "code" : "71105",
    "display" : "Trumpet endoscopic suction device 10mm"
  },
  {
    "code" : "71106",
    "display" : "6/0 double arm polene tapered sutures"
  },
  {
    "code" : "71107",
    "display" : "Polydioxanonee monofilament PDS tapered sutures"
  },
  {
    "code" : "71108",
    "display" : "Fascial looped PDS sutures 1/10"
  },
  {
    "code" : "71109",
    "display" : "Plastic Rings Valve or Trocars with Accesories"
  },
  {
    "code" : "7111",
    "display" : "Ibuprofen Suspension 100mg/5mL (100mL)"
  },
  {
    "code" : "71110",
    "display" : "PTFE Vascular Graft"
  },
  {
    "code" : "71111",
    "display" : "Disposable Linear Cutter Spaler 45mm with Accesories"
  },
  {
    "code" : "71112",
    "display" : "Disposable Linear Cutter Spaler 0mm with Accesories"
  },
  {
    "code" : "71113",
    "display" : "CEEA Auto Suture Circular Stapler"
  },
  {
    "code" : "71114",
    "display" : "Single Use Endoscopic Linear Cutter Stapler Shortshaft 70mm"
  },
  {
    "code" : "71115",
    "display" : "Single use Endoscopic Linear Cutter Stapler Shortshaft 160mm"
  },
  {
    "code" : "71116",
    "display" : "Single use Endoscopic Linear Cutter Stapler Shortshaft 260mm"
  },
  {
    "code" : "71117",
    "display" : "Whistle Tip Catheters 26F"
  },
  {
    "code" : "71118",
    "display" : "IDC Bag Long Tube"
  },
  {
    "code" : "71119",
    "display" : "IDC Leg Bags"
  },
  {
    "code" : "71120",
    "display" : "Suture Polydioxanone- 3/0, 70cm, 26mm, 1/2 circle, taper point"
  },
  {
    "code" : "71121",
    "display" : "Suture Polydioxanone- 4/0, 70cm, 26mm, 1/2 circle, taper point"
  },
  {
    "code" : "71122",
    "display" : "Hemo Lock Applicator Medium"
  },
  {
    "code" : "71123",
    "display" : "Hemo Lock Applicator Medium Large"
  },
  {
    "code" : "71124",
    "display" : "Hemo Lock applicator Large"
  },
  {
    "code" : "71125",
    "display" : "Hemo Lock Clips Medium"
  },
  {
    "code" : "71126",
    "display" : "Cannulated Ployaxial Screw 4.0mm length 30mm"
  },
  {
    "code" : "71127",
    "display" : "Cannulated Ployaxial Screw 4.0mm length 35mm"
  },
  {
    "code" : "7118",
    "display" : "Burs Surgery Fissure Straight Cross Cut Tungsten Carbide 018"
  },
  {
    "code" : "7119",
    "display" : "Burs Surgery Fissure Taper Cross Cut Tungsten Carbide 018"
  },
  {
    "code" : "712",
    "display" : "Electrode Chest, Adult 31050522"
  },
  {
    "code" : "7120",
    "display" : "Burs Surgery Round Tungsten Carbide"
  },
  {
    "code" : "7122",
    "display" : "Omeprazole Capsules 20mg"
  },
  {
    "code" : "7123",
    "display" : "Losartan Tablets 25mg"
  },
  {
    "code" : "7124",
    "display" : "Dexamethasone Tablets 2mg"
  },
  {
    "code" : "7125",
    "display" : "Cefaclor Capsules 250mg"
  },
  {
    "code" : "7126",
    "display" : "Butylscopolamine (Hyoscine Butylbromide) Tablets 10mg"
  },
  {
    "code" : "7127",
    "display" : "Econazole Nitrate Cream 1% w/w"
  },
  {
    "code" : "7128",
    "display" : "Calamine Lotion (100mL)"
  },
  {
    "code" : "7129",
    "display" : "Cotton Wool Absorbent 50g"
  },
  {
    "code" : "713",
    "display" : "Electrode Chest, Infant 31118733"
  },
  {
    "code" : "7130",
    "display" : "Bandage Elastic 5cm x 4.5m"
  },
  {
    "code" : "7135",
    "display" : "Microalbumin Kit BS 800"
  },
  {
    "code" : "7136",
    "display" : "BS2000 Cuvettes"
  },
  {
    "code" : "7140",
    "display" : "BS480 Cuvettes"
  },
  {
    "code" : "7141",
    "display" : "BS2000 Lamp"
  },
  {
    "code" : "7142",
    "display" : "MALB Control"
  },
  {
    "code" : "7143",
    "display" : "MALB Calibrator"
  },
  {
    "code" : "715",
    "display" : "Electrode Chest, Neonatal"
  },
  {
    "code" : "7151",
    "display" : "Dexamethasone Eye Drops 0.1%"
  },
  {
    "code" : "7155",
    "display" : "Lamp BS480"
  },
  {
    "code" : "7157",
    "display" : "Filter, BS 2000"
  },
  {
    "code" : "716",
    "display" : "Forcep Dressing 178mm 7\""
  },
  {
    "code" : "7165",
    "display" : "Triamcinolone Injection 10mg/mL (KENACORT)"
  },
  {
    "code" : "717",
    "display" : "Forcep Dressing 5\" Stainless Steel"
  },
  {
    "code" : "7171",
    "display" : "Impression Tray Stainless Steel Perforated Lower Small"
  },
  {
    "code" : "7172",
    "display" : "Titanium 05 Holes X (Cross) Mini Plates"
  },
  {
    "code" : "7173",
    "display" : "Titanium 04 Holes Mini Plates With Bar/Space"
  },
  {
    "code" : "7175",
    "display" : "Titanium Screws, Slotted 2mm x 6mm"
  },
  {
    "code" : "7184",
    "display" : "7559992190 Folate G3 Elecsys Cobas E 100 V2"
  },
  {
    "code" : "7185",
    "display" : "7560001190 Folate G3 CS Elecsys V2"
  },
  {
    "code" : "719",
    "display" : "Guedel Airway, Adult"
  },
  {
    "code" : "720",
    "display" : "Guedel Airway, Paediatric"
  },
  {
    "code" : "723",
    "display" : "Gloves Disposable Examination, Latex, Ambidextrous, Large"
  },
  {
    "code" : "7235",
    "display" : "Adhesive Plaster 5cm x 5m (Sensitive Skin)"
  },
  {
    "code" : "7236",
    "display" : "Dressing Gauze 5cm x 5cm"
  },
  {
    "code" : "7237",
    "display" : "Bandage Elastic 1m"
  },
  {
    "code" : "724",
    "display" : "Gloves Disposable Examination, Latex, Ambidextrous, Medium"
  },
  {
    "code" : "725",
    "display" : "Gloves Disposable Examination, Latex, Ambidextrous, Small"
  },
  {
    "code" : "727",
    "display" : "Gloves Disposable Polythene/Vinyl, Latex-Free and Powder-Free, Large"
  },
  {
    "code" : "729",
    "display" : "Lamp Spirit"
  },
  {
    "code" : "73",
    "display" : "Cloxacillin Injection 500mg"
  },
  {
    "code" : "730",
    "display" : "Laryngoscope Set, Adult"
  },
  {
    "code" : "732",
    "display" : "Laryngoscope Set, Paediatric"
  },
  {
    "code" : "734",
    "display" : "Litmus Paper Book Blue"
  },
  {
    "code" : "7347",
    "display" : "Flucloxacillin Injection 500mg"
  },
  {
    "code" : "736",
    "display" : "Mask, Face Mask, Disposable, General Ward Mask"
  },
  {
    "code" : "737",
    "display" : "Measure Medicine Plastic 30mL"
  },
  {
    "code" : "738",
    "display" : "Mucus Extractor/Tracheal Aspirate w/o Filter with Extra Lid (Uno Plast-Muco-Sa)"
  },
  {
    "code" : "7389",
    "display" : "Bonding Material 10mL"
  },
  {
    "code" : "739",
    "display" : "Needle, Disposable Sterile 19G x 32mm"
  },
  {
    "code" : "7391",
    "display" : "HV51500 (Black Front)"
  },
  {
    "code" : "7392",
    "display" : "LM25000 (Red Front)"
  },
  {
    "code" : "7393",
    "display" : "LHM 29900 (Black Front)"
  },
  {
    "code" : "7394",
    "display" : "LBM 1000 (Red Front)"
  },
  {
    "code" : "7395",
    "display" : "LBH 1000 (Black Front)"
  },
  {
    "code" : "74",
    "display" : "Cisplatin Injection 50mg"
  },
  {
    "code" : "740",
    "display" : "Needle, Disposable Sterile 23G x 32mm"
  },
  {
    "code" : "741",
    "display" : "Needle, Disposable Sterile 25G x 16mm"
  },
  {
    "code" : "7415",
    "display" : "PIMA CD4 Cartridges"
  },
  {
    "code" : "742",
    "display" : "Needle, Disposable Sterile 27G x 16mm"
  },
  {
    "code" : "743",
    "display" : "Needle, Post Mortem 4\""
  },
  {
    "code" : "744",
    "display" : "Needle, Scalp Vein Set 19G x 19mm"
  },
  {
    "code" : "7447",
    "display" : "Filter, Activated Filter 20 inch 5um (Wire Wound/String Wound)"
  },
  {
    "code" : "7449",
    "display" : "Filter, Activated Filter 20 inch 1um"
  },
  {
    "code" : "7455",
    "display" : "Probe Wiper Replacement Kit (Cat. No 05905239)"
  },
  {
    "code" : "746",
    "display" : "Needle, Scalp Vein Set 21G x 19mm"
  },
  {
    "code" : "7460",
    "display" : "Reconstitution Syringe for BCG 2mL"
  },
  {
    "code" : "7468",
    "display" : "RP500 Measurement Cartridge Tests"
  },
  {
    "code" : "7469",
    "display" : "RP500 Wash Waste Cartridge"
  },
  {
    "code" : "7470",
    "display" : "RP500 Automatic QC Cartridge"
  },
  {
    "code" : "7471",
    "display" : "RP500 Printer Paper"
  },
  {
    "code" : "7472",
    "display" : "RP500 Luer/Capillary Sample Port"
  },
  {
    "code" : "7478",
    "display" : "Water For Injection 1000mL"
  },
  {
    "code" : "7479",
    "display" : "Intravenous Immunogloblin (IVIG) 10g"
  },
  {
    "code" : "748",
    "display" : "Needle, Scalp Vein Set 23G x 19mm"
  },
  {
    "code" : "7481",
    "display" : "Risperidone Tablets 1mg"
  },
  {
    "code" : "7496",
    "display" : "PIMA Beads Low & PIMA Beads Normal"
  },
  {
    "code" : "7497",
    "display" : "Multivitamin Tablets (Containing Vitamin A 2500 IU)"
  },
  {
    "code" : "7498",
    "display" : "Multivitamin Syrup (Elixir) 100mL"
  },
  {
    "code" : "75",
    "display" : "Cisplatin Injection 100mg"
  },
  {
    "code" : "750",
    "display" : "Needle, Spinal Barker (Lumbar Punture) 20G x 38mm"
  },
  {
    "code" : "7500",
    "display" : "10500082200 Albumin BS240"
  },
  {
    "code" : "7501",
    "display" : "10500081600 ALP BS240"
  },
  {
    "code" : "7502",
    "display" : "10500084700 Amylase BS240"
  },
  {
    "code" : "7503",
    "display" : "10500081500 AST BS240"
  },
  {
    "code" : "7504",
    "display" : "10500082500 Calcium BS240"
  },
  {
    "code" : "7505",
    "display" : "10500461500 CK BS240"
  },
  {
    "code" : "7506",
    "display" : "10500461600 CK MB BS240"
  },
  {
    "code" : "7507",
    "display" : "10500461400 Creatinine-S BS240"
  },
  {
    "code" : "7508",
    "display" : "10500085100 D.Billi BS240"
  },
  {
    "code" : "7509",
    "display" : "10500084900 Glucose BS240"
  },
  {
    "code" : "7510",
    "display" : "10500933900 HbA1c BS240"
  },
  {
    "code" : "7511",
    "display" : "10500083500 HDL BS240"
  },
  {
    "code" : "7512",
    "display" : "10500081800 LDH BS240"
  },
  {
    "code" : "7513",
    "display" : "10500083400 Mg BS240"
  },
  {
    "code" : "7514",
    "display" : "10500083300 Phos BS240"
  },
  {
    "code" : "7515",
    "display" : "10500085000 T.Billi BS240"
  },
  {
    "code" : "7516",
    "display" : "10500082000 T.Chol BS240"
  },
  {
    "code" : "7517",
    "display" : "10500082100 Trigl BS240"
  },
  {
    "code" : "7518",
    "display" : "10500082300 T.Protein BS240"
  },
  {
    "code" : "7519",
    "display" : "10500084800 Uacid BS240"
  },
  {
    "code" : "752",
    "display" : "Percusor (Hammer Patella) 12\""
  },
  {
    "code" : "7520",
    "display" : "10500082400 Urea BS240"
  },
  {
    "code" : "7521",
    "display" : "04000010100 Cl Electrode BS 240"
  },
  {
    "code" : "7522",
    "display" : "BA34-10-63640 Reference Electrode BS 240"
  },
  {
    "code" : "7523",
    "display" : "BA34-10-63641 K Electrode BS 240"
  },
  {
    "code" : "7524",
    "display" : "BA34-10-63642 Na Electrode BS 240"
  },
  {
    "code" : "7525",
    "display" : "BA34-10-63643 Spacer Electrode BS 240"
  },
  {
    "code" : "7526",
    "display" : "BA34-10-63673 Reagent Module (Cal A, Cal B, Waste) BS 240"
  },
  {
    "code" : "7527",
    "display" : "BA34-10-63671 Urine Diluent 125mL (1pc) BS 240"
  },
  {
    "code" : "7528",
    "display" : "BA34-10-63645 Cleaning Solution Kit (1pc) BS 240"
  },
  {
    "code" : "7529",
    "display" : "10500114400 Multi Sera Calibrator BS240"
  },
  {
    "code" : "753",
    "display" : "Redivac Apparatus Complete 1800 Set"
  },
  {
    "code" : "7530",
    "display" : "10500113200 CK-MB Calibrator BS240"
  },
  {
    "code" : "7531",
    "display" : "10500911700 ClinChem Muli Control (Level 1) BS240"
  },
  {
    "code" : "7532",
    "display" : "10500911800 ClinChem Multi Control (Level 2) BS240"
  },
  {
    "code" : "7533",
    "display" : "10500213800 HbA1c Control P BS240"
  },
  {
    "code" : "7534",
    "display" : "10500214000 HbA1c Control N BS240"
  },
  {
    "code" : "7535",
    "display" : "11503657100 Reaction Cuvette BS240"
  },
  {
    "code" : "7536",
    "display" : "11503846600 Lamp BS240"
  },
  {
    "code" : "754",
    "display" : "Redivac Apparatus Manometer Stopper 1800 (Coupling)"
  },
  {
    "code" : "7541",
    "display" : "Ro Membrane Model 2012"
  },
  {
    "code" : "7542",
    "display" : "Bacterial Filter Element 5 5um"
  },
  {
    "code" : "7543",
    "display" : "Mixed Resin 5L, 1 bag"
  },
  {
    "code" : "7544",
    "display" : "Ro Membrane Model 4021"
  },
  {
    "code" : "7545",
    "display" : "Mixed Resin 57.5cm"
  },
  {
    "code" : "755",
    "display" : "Redivac Bottle No. 1800B"
  },
  {
    "code" : "756",
    "display" : "Redivac Bottle Srew Cap 1800cc"
  },
  {
    "code" : "7570",
    "display" : "Glucagon Kit 1mg"
  },
  {
    "code" : "7571",
    "display" : "Piperacillin 100ug/Tazobactam 10ug"
  },
  {
    "code" : "7573",
    "display" : "Glyceryl Trinitrate (GTN) Tablets 500mcg"
  },
  {
    "code" : "7574",
    "display" : "Glyceryl Trinitrate (GTN) Tablets 300mcg"
  },
  {
    "code" : "7575",
    "display" : "Glyceryl Trinitrate (GTN) Sublingual Spray 400mcg/Dose (Nitrolingual)"
  },
  {
    "code" : "7576",
    "display" : "Glyceryl Trinitrate (GTN) Injection 10mg/10mL"
  },
  {
    "code" : "7577",
    "display" : "Potassium Chloride Syrup 75mg/mL (1 mmol/mL) (500mL)"
  },
  {
    "code" : "758",
    "display" : "Redivac Coupling 1800 KD"
  },
  {
    "code" : "7589",
    "display" : "Histology Specimen Lid and Container 1 Litre"
  },
  {
    "code" : "759",
    "display" : "Redivac Needle Curved for Apparatus"
  },
  {
    "code" : "7591",
    "display" : "Histology Specimen Lid and Container 2 Litre"
  },
  {
    "code" : "7593",
    "display" : "Histology Specimen Lid and Container 4 Litre"
  },
  {
    "code" : "7595",
    "display" : "Histology Specimen Lid and Container 5 Litre"
  },
  {
    "code" : "7597",
    "display" : "Histology Specimen Lid and Container 10 Litre"
  },
  {
    "code" : "7599",
    "display" : "Histology Specimen Lid and Container 20 Litre"
  },
  {
    "code" : "76",
    "display" : "Coal Tar Ointment 100g"
  },
  {
    "code" : "760",
    "display" : "Redivac Shut Off Clamp 1800D"
  },
  {
    "code" : "761",
    "display" : "Redivac Single Rubber Connection 1800kg"
  },
  {
    "code" : "762",
    "display" : "Redivac Straight Needle 1800M"
  },
  {
    "code" : "7629",
    "display" : "Phenoxybenzamine Capsules 10mg"
  },
  {
    "code" : "763",
    "display" : "Redivac Suspension Hook 1800F"
  },
  {
    "code" : "7649",
    "display" : "Staining Bucket Tissue Tek White with Lid Code 4457"
  },
  {
    "code" : "7650",
    "display" : "Staining Bucket Tissue Tek Green with Lid Code 4456"
  },
  {
    "code" : "7654",
    "display" : "Nasal Prong, Paediatric"
  },
  {
    "code" : "7657",
    "display" : "Nasal Prong, Neonate"
  },
  {
    "code" : "766",
    "display" : "Redivac Tubes 1800H"
  },
  {
    "code" : "7661",
    "display" : "Sensi - Disc 6 Place Dispenser"
  },
  {
    "code" : "7667",
    "display" : "Catheter Temporary/Short Haemodialysis, Dual Lumen 12-13.5 Fr 15cm Curved Extens"
  },
  {
    "code" : "7668",
    "display" : "Haemodialysis Blood Line, Adult"
  },
  {
    "code" : "7669",
    "display" : "Bibag (Sodium Bicarbonate for HD)"
  },
  {
    "code" : "7670",
    "display" : "Haemodialysis Solution 5L, Formula K1"
  },
  {
    "code" : "7671",
    "display" : "Haemodialysis Solution 5L, Formula K2"
  },
  {
    "code" : "7672",
    "display" : "Test Strips for Urinalysis (Blood Sugar, pH, Protein)"
  },
  {
    "code" : "768",
    "display" : "Redivac Tubes 1800G Perforated"
  },
  {
    "code" : "7680",
    "display" : "Mask, Non-invasive, Adult"
  },
  {
    "code" : "7681",
    "display" : "Mask, Face Mask, Neonate"
  },
  {
    "code" : "7682",
    "display" : "Mask, Face Mask, Paediatric"
  },
  {
    "code" : "7683",
    "display" : "Mask, Face Mask, Adult"
  },
  {
    "code" : "7684",
    "display" : "Vessel Loop"
  },
  {
    "code" : "7685",
    "display" : "Bladder Irrigation Syringes, 2-way"
  },
  {
    "code" : "7686",
    "display" : "Irrigation Set 2-way"
  },
  {
    "code" : "7687",
    "display" : "Lletz Loop Electrode"
  },
  {
    "code" : "7688",
    "display" : "Needle Point Electrode"
  },
  {
    "code" : "7689",
    "display" : "Electrode (25mm Tip)"
  },
  {
    "code" : "7690",
    "display" : "Electrode (160mm Tip)"
  },
  {
    "code" : "7692",
    "display" : "Endotracheal Tube, Double Lumen s28"
  },
  {
    "code" : "7693",
    "display" : "Endotracheal Tube, Double Lumen s32"
  },
  {
    "code" : "7694",
    "display" : "Endotracheal Tube, Double Lumen s35"
  },
  {
    "code" : "7695",
    "display" : "Endotracheal Tube, Double Lumen s37"
  },
  {
    "code" : "7696",
    "display" : "Endotracheal Tube, Double Lumen s39"
  },
  {
    "code" : "7697",
    "display" : "Endotracheal Tube, Double Lumen s41"
  },
  {
    "code" : "7698",
    "display" : "Mask, Re-breather, Adult"
  },
  {
    "code" : "7699",
    "display" : "Mask, Re-breather, Paediatric"
  },
  {
    "code" : "77",
    "display" : "Codeine Phosphate Tablets 30mg"
  },
  {
    "code" : "770",
    "display" : "Scissors Dressing Blunt/Sharp 7\""
  },
  {
    "code" : "7700",
    "display" : "Mask, Re-breather, Neonatal"
  },
  {
    "code" : "7701",
    "display" : "Oxygen Tubings Size Standard"
  },
  {
    "code" : "7702",
    "display" : "Suction Tube 200cm"
  },
  {
    "code" : "7703",
    "display" : "Guedel Airway, Neonatal, Size 0 - 50mm"
  },
  {
    "code" : "7704",
    "display" : "Guedel Airway, Paediatric, Size 1 - 60mm"
  },
  {
    "code" : "7705",
    "display" : "Guedel Airway, Adult, Size 3 - 80mm"
  },
  {
    "code" : "7706",
    "display" : "Laryngeal Mask Airway, Neonatal"
  },
  {
    "code" : "7707",
    "display" : "Hudsons Mask, Adult"
  },
  {
    "code" : "7708",
    "display" : "Hudsons Mask, Medium"
  },
  {
    "code" : "7709",
    "display" : "Hudsons Mask, Paediatric"
  },
  {
    "code" : "7710",
    "display" : "Hudsons Mask, Neonatal"
  },
  {
    "code" : "7711",
    "display" : "Vancomycin Injection 1g"
  },
  {
    "code" : "7712",
    "display" : "Stimulant Rapid Cure Kit 20 cc"
  },
  {
    "code" : "7713",
    "display" : "Nasogastric Tube 16FG"
  },
  {
    "code" : "7714",
    "display" : "Suction Head, Plain"
  },
  {
    "code" : "7721",
    "display" : "Yankauer Sucker Tubing with Handle"
  },
  {
    "code" : "7725",
    "display" : "AV Fistula Needle G15"
  },
  {
    "code" : "7726",
    "display" : "Haemodialysis Blood Line, Paediatric"
  },
  {
    "code" : "7727",
    "display" : "Dialyzer Paediatric for Machines 40008B & 40008S (FMC Paeds)"
  },
  {
    "code" : "7728",
    "display" : "Dialyzer Paedatric for Machines 40008B & 40008S (FMC FX40)"
  },
  {
    "code" : "7729",
    "display" : "Dialyzer Adult for Machines 40008B & 40008S"
  },
  {
    "code" : "7730",
    "display" : "Filter, Dialyzers Fluid Filter (Diasafe) (for Machines 40008B & 40008S)"
  },
  {
    "code" : "7731",
    "display" : "Haemodialysis Disinfectant (Citrosteril 5L)"
  },
  {
    "code" : "7732",
    "display" : "Ro Water Test Strip - Dialysis Reverse Osmosis Water Test Strips"
  },
  {
    "code" : "774",
    "display" : "Spigot Catheters, Small 10mm"
  },
  {
    "code" : "775",
    "display" : "Spigot Catheters, Medium 13mm"
  },
  {
    "code" : "777",
    "display" : "Spigot Catheters, Large"
  },
  {
    "code" : "7789",
    "display" : "Ivermectin Tablets 3mg"
  },
  {
    "code" : "7790",
    "display" : "Abacavir with Lamivudine and Dolutegravir - Tablets 600mg/300mg/50mg"
  },
  {
    "code" : "7791",
    "display" : "Sunscreen Lotion"
  },
  {
    "code" : "78",
    "display" : "Colchicine Tablets 0.5mg"
  },
  {
    "code" : "7836",
    "display" : "Blade, Lama Miller N0 Premature/Newborn"
  },
  {
    "code" : "784",
    "display" : "Suture, Silk 3/0 75cm, 26mm Rev Cut Half Circle Needle"
  },
  {
    "code" : "7849",
    "display" : "Iodine Crystals 5g"
  },
  {
    "code" : "785",
    "display" : "Suture, Silk 2/0 45cm, 24mm Rev Cut Half Circle Needle"
  },
  {
    "code" : "7850",
    "display" : "Potassium Iodide 10g"
  },
  {
    "code" : "7851",
    "display" : "Speculum Vaginal Duckbill Disposable, Medium"
  },
  {
    "code" : "7852",
    "display" : "Speculum Vaginal Sims Disposable, Medium"
  },
  {
    "code" : "7860",
    "display" : "Speculum Vaginal Duckbill Disposable, Large"
  },
  {
    "code" : "7861",
    "display" : "Speculum Vaginal Sims Disposable, Large"
  },
  {
    "code" : "7862",
    "display" : "Laryngoscope Size 00 - 6cm Long"
  },
  {
    "code" : "7863",
    "display" : "Laryngoscope Size 00 - 7.5cm Long"
  },
  {
    "code" : "7883",
    "display" : "MIC Colistin"
  },
  {
    "code" : "7884",
    "display" : "Vancomycin 256 M.I.C.E Strip"
  },
  {
    "code" : "7887",
    "display" : "Dental Floss Waxed"
  },
  {
    "code" : "7889",
    "display" : "Petroleum/Vaseline Jelly 50g (or 49g)"
  },
  {
    "code" : "7892",
    "display" : "Personal Protective Equipment (PPE)"
  },
  {
    "code" : "79",
    "display" : "Cyclophosphamide Injection 200mg"
  },
  {
    "code" : "7903",
    "display" : "Kidney Biopsy Automated Gun 16G (16cm) Reusable"
  },
  {
    "code" : "7907",
    "display" : "Salbutamol Nebuliser Solution 2.5mg/2.5mL"
  },
  {
    "code" : "7909",
    "display" : "Canal Disinfectant (EDTA)"
  },
  {
    "code" : "791",
    "display" : "Suture, Catgut Chromic 4/0 75cm, 20mm Taper pt Half Circle Needle"
  },
  {
    "code" : "7915",
    "display" : "Sutron Electrosurgical Disposable Ground Pads, Adult"
  },
  {
    "code" : "7916",
    "display" : "Sutron Electrosurgical Disposable Ground Pads, Paediatric"
  },
  {
    "code" : "7917",
    "display" : "Syringe 50mL with Nozzle"
  },
  {
    "code" : "7968",
    "display" : "Liston Amputating Knife 160mm"
  },
  {
    "code" : "7972",
    "display" : "Mirror Handle S/S N0098 Cone Socket"
  },
  {
    "code" : "7974",
    "display" : "Suction Tips S/S, Tonsilar Sucker with Curved Tips"
  },
  {
    "code" : "7975",
    "display" : "Mirror Head S/S Cone Socket Size 3 x 20mm"
  },
  {
    "code" : "7977",
    "display" : "Cavit"
  },
  {
    "code" : "7979",
    "display" : "UNICEF - Sterile Water Diluent for Mixing of Measle/Rubella"
  },
  {
    "code" : "798",
    "display" : "Suture, Catgut Chromic 67cm, 27mm Taper pt Half Circle R/B"
  },
  {
    "code" : "7981",
    "display" : "Normal Immunoglobulin VF 320mg 2mL"
  },
  {
    "code" : "7982",
    "display" : "Normal Immunoglobulin VF 800mg 5mL"
  },
  {
    "code" : "7987",
    "display" : "Unsensitized Tubes"
  },
  {
    "code" : "7988",
    "display" : "Kit Densicheck Plus Standards"
  },
  {
    "code" : "7989",
    "display" : "Sodium Chloride 0.45% 500mL Bag"
  },
  {
    "code" : "7990",
    "display" : "Vitek GP Cards"
  },
  {
    "code" : "7991",
    "display" : "Vitek GN Cards"
  },
  {
    "code" : "7992",
    "display" : "AST - P612 Kit"
  },
  {
    "code" : "7993",
    "display" : "AST - N246 Kit"
  },
  {
    "code" : "7994",
    "display" : "YST ID Card"
  },
  {
    "code" : "7995",
    "display" : "NH ID Card (Neisseria/HI)"
  },
  {
    "code" : "7996",
    "display" : "ANC Card (Anaerobic/Coryneform)"
  },
  {
    "code" : "7997",
    "display" : "Finn Tip 250 Universal (Sterile)"
  },
  {
    "code" : "7998",
    "display" : "Finn Tip 1000 (Sterile)"
  },
  {
    "code" : "8",
    "display" : "Adrenaline (epinephrine) Injection 1mg/mL"
  },
  {
    "code" : "80",
    "display" : "Cyclophosphamide Injection 500mg"
  },
  {
    "code" : "80001",
    "display" : "BD MGIT PANTA"
  },
  {
    "code" : "80002",
    "display" : "BD BBL Calibrator Kit (3 Drawers) for MGIT 960"
  },
  {
    "code" : "80003",
    "display" : "Disinfectant for BSC Surface (TRIGENE)"
  },
  {
    "code" : "80004",
    "display" : "BD MGIT OADC / PANTA Supplementary / Enrichment"
  },
  {
    "code" : "80005",
    "display" : "pH Indicator Sticks, pH 0-14, with Colour Indication"
  },
  {
    "code" : "80006",
    "display" : "Dengue Kits: Panbio Dengue IgM ELIZA 96 Wells Kit"
  },
  {
    "code" : "80007",
    "display" : "Leptospira Kits: Panbio Leptospira IgM ELIZA 96 Wells Kit"
  },
  {
    "code" : "80008",
    "display" : "SNIBE High Density Lipoprotein Cholesterol"
  },
  {
    "code" : "80009",
    "display" : "SNIBE Total Cholesterol"
  },
  {
    "code" : "80010",
    "display" : "SNIBE Triglycerides"
  },
  {
    "code" : "80011",
    "display" : "SNIBE Alanine aminotransferase"
  },
  {
    "code" : "80012",
    "display" : "SNIBE Aspartate aminotransferase"
  },
  {
    "code" : "80013",
    "display" : "SNIBE Alkaline phosphatase"
  },
  {
    "code" : "80014",
    "display" : "SNIBE Total bilirubin"
  },
  {
    "code" : "80015",
    "display" : "SNIBE Direct bilirubin"
  },
  {
    "code" : "80016",
    "display" : "SNIBE Total protein"
  },
  {
    "code" : "80017",
    "display" : "SNIBE Albumin"
  },
  {
    "code" : "80018",
    "display" : "SNIBE Creatinine"
  },
  {
    "code" : "80019",
    "display" : "SNIBE Uric acid"
  },
  {
    "code" : "80020",
    "display" : "SNIBE Urea"
  },
  {
    "code" : "80021",
    "display" : "SNIBE Creatine kinase"
  },
  {
    "code" : "80022",
    "display" : "SNIBE Creatine kinase-MB isozyme"
  },
  {
    "code" : "800224",
    "display" : "TEST Paracetamol Mixture 120mg/5ml (100ml bottle)"
  },
  {
    "code" : "80023",
    "display" : "SNIBE Lactate dehydrogenase"
  },
  {
    "code" : "80024",
    "display" : "SNIBE Glucose"
  },
  {
    "code" : "80025",
    "display" : "SNIBE a-Amylase"
  },
  {
    "code" : "80026",
    "display" : "SNIBE Inorganic Phosphorus"
  },
  {
    "code" : "80027",
    "display" : "SNIBE Calcium"
  },
  {
    "code" : "80028",
    "display" : "SNIBE C-Reaction Protein"
  },
  {
    "code" : "80029",
    "display" : "SNIBE Anti-Streptolysin O"
  },
  {
    "code" : "8003",
    "display" : "Liaison XL Murex HBsAg Quant - REF 310250"
  },
  {
    "code" : "80030",
    "display" : "SNIBE Rheumatoid Factor"
  },
  {
    "code" : "80031",
    "display" : "SNIBE Acid Phosphatase"
  },
  {
    "code" : "80032",
    "display" : "SNIBE Glucose-6-Phosphate Dehydrogenase"
  },
  {
    "code" : "80033",
    "display" : "SNIBE Hemoglobin A1c"
  },
  {
    "code" : "80034",
    "display" : "SNIBE Urine/Cerebrospinal Fluid Protein"
  },
  {
    "code" : "80035",
    "display" : "SNIBE Microalbumin"
  },
  {
    "code" : "80036",
    "display" : "SNIBE Magnesium"
  },
  {
    "code" : "80037",
    "display" : "SNIBE Alkaline wash"
  },
  {
    "code" : "80038",
    "display" : "SNIBE Acidic wash"
  },
  {
    "code" : "80039",
    "display" : "SNIBE Hitergent"
  },
  {
    "code" : "8004",
    "display" : "Liaison XL Murex Anti HBs - REF 311220"
  },
  {
    "code" : "80040",
    "display" : "SNIBE ISE Cleaner"
  },
  {
    "code" : "80041",
    "display" : "SNIBE ISE-REAGENT PACK"
  },
  {
    "code" : "80042",
    "display" : "SNIBE Human Assay Multi-Sera Level 2"
  },
  {
    "code" : "80043",
    "display" : "SNIBE Human Assay Multi-Sera Level 3"
  },
  {
    "code" : "80044",
    "display" : "SNIBE Lipid Control Level 1"
  },
  {
    "code" : "80045",
    "display" : "SNIBE Lipid Control Level 2"
  },
  {
    "code" : "80046",
    "display" : "SNIBE Lipid Control Level 3"
  },
  {
    "code" : "80047",
    "display" : "SNIBE Liquid Cardiac Control Level 1"
  },
  {
    "code" : "80048",
    "display" : "SNIBE Liquid Cardiac Control Level 2"
  },
  {
    "code" : "80049",
    "display" : "SNIBE Liquid Cardiac Control Level 3"
  },
  {
    "code" : "8005",
    "display" : "Liaison XL Murex HCV Ab - REF 310240"
  },
  {
    "code" : "80050",
    "display" : "SNIBE CSF Control Level 2"
  },
  {
    "code" : "80051",
    "display" : "SNIBE CSF Control Level 3"
  },
  {
    "code" : "80052",
    "display" : "SNIBE Randox Specific Protein Control Level 1"
  },
  {
    "code" : "80053",
    "display" : "SNIBE Randox Specific Protein Control Level 2"
  },
  {
    "code" : "80054",
    "display" : "SNIBE Randox Specific Protein Control Level 3"
  },
  {
    "code" : "80055",
    "display" : "SNIBE Liquid Urine Control Level 2"
  },
  {
    "code" : "80056",
    "display" : "SNIBE Liquid Urine Control Level 3"
  },
  {
    "code" : "80057",
    "display" : "SNIBE Clinical Chemistry Calibration Serum Level 2"
  },
  {
    "code" : "80058",
    "display" : "SNIBE Clinical Chemistry Calibration Serum Level 3"
  },
  {
    "code" : "80059",
    "display" : "SNIBE CK-MB Calibrator CK2393"
  },
  {
    "code" : "8006",
    "display" : "Liaison Treponema Screen - REF 310840"
  },
  {
    "code" : "80060",
    "display" : "SNIBE Randox HDL/LDL Cholesterol Calibrator"
  },
  {
    "code" : "80061",
    "display" : "SNIBE Electrode Electrode Set"
  },
  {
    "code" : "80062",
    "display" : "TPUC Control"
  },
  {
    "code" : "80063",
    "display" : "TPUC Reagent and Calibrator"
  },
  {
    "code" : "80064",
    "display" : "Microalbumin (MALB)"
  },
  {
    "code" : "80065",
    "display" : "Microalbumin Reagent and Calibrator"
  },
  {
    "code" : "80066",
    "display" : "XPERT Mtb/Rif Ultra 50-test Kit CE-IVD"
  },
  {
    "code" : "80067",
    "display" : "XPERT HIV Viral Load"
  },
  {
    "code" : "80068",
    "display" : "XPERT HIV QUAL"
  },
  {
    "code" : "80069",
    "display" : "Whatman Inlet 1.0mm"
  },
  {
    "code" : "8007",
    "display" : "Liaison XL HIV Ab/Ag - REF 310260"
  },
  {
    "code" : "80070",
    "display" : "Immuno Wash Buffer"
  },
  {
    "code" : "80071",
    "display" : "TRIS - EDTA Buffer ph 9.0"
  },
  {
    "code" : "80072",
    "display" : "QIAamp DNA Mini Kit (250)"
  },
  {
    "code" : "80073",
    "display" : "Slide Tray Support"
  },
  {
    "code" : "80074",
    "display" : "MacConkey Broth: 500gm"
  },
  {
    "code" : "80075",
    "display" : "Maconkey Broth 500gram"
  },
  {
    "code" : "80076",
    "display" : "Serodia Plate 96 wells reaction plate"
  },
  {
    "code" : "8008",
    "display" : "Liaison H Pylori IgG - REF 318980"
  },
  {
    "code" : "8009",
    "display" : "Liaison ToxiolgG II - REF 310780"
  },
  {
    "code" : "80098",
    "display" : "Lowenstein Jensen slopes with Pyruvate"
  },
  {
    "code" : "80099",
    "display" : "Compass Stainer Container -360ml vol"
  },
  {
    "code" : "8010",
    "display" : "Liaison XL Disposable Tips - REF X0015"
  },
  {
    "code" : "80100",
    "display" : "Total ß Human Chorionic Gonadotropin (CLIA)"
  },
  {
    "code" : "80101",
    "display" : "Total ß HCG Calibrators"
  },
  {
    "code" : "80102",
    "display" : "Reproductive Multi Control (L)"
  },
  {
    "code" : "80103",
    "display" : "Reproductive Multi Control (H)"
  },
  {
    "code" : "80104",
    "display" : "Reaction Cuvette for Chemiluminescence Immunoassay Analyzer"
  },
  {
    "code" : "80105",
    "display" : "Substrate solution"
  },
  {
    "code" : "80106",
    "display" : "Wash buffer"
  },
  {
    "code" : "80107",
    "display" : "CD80"
  },
  {
    "code" : "80108",
    "display" : "Sample Diluent"
  },
  {
    "code" : "80109",
    "display" : "System Wash Solution"
  },
  {
    "code" : "8011",
    "display" : "Liaison XL Cleaning Tool - REF 310995"
  },
  {
    "code" : "80110",
    "display" : "System Detection Solution"
  },
  {
    "code" : "80111",
    "display" : "Aerosol Spray for Aircraft Inspection 100g"
  },
  {
    "code" : "80112",
    "display" : "Cryostat Embedding Medium"
  },
  {
    "code" : "80113",
    "display" : "(Non-Gyn) Thin Prep Microscope slides"
  },
  {
    "code" : "80114",
    "display" : "(Non-Gyn) Thin Prep Filters"
  },
  {
    "code" : "80115",
    "display" : "(Non-Gyn) Preserv Cyst Solution"
  },
  {
    "code" : "80116",
    "display" : "Electrolyte Analyser"
  },
  {
    "code" : "80117",
    "display" : "10X Tris-EDTA Buffer, pH 9.0 40%"
  },
  {
    "code" : "80118",
    "display" : "40X Immuno Wash Buffer"
  },
  {
    "code" : "80119",
    "display" : "Neisseria Meningitidis Antiserum Group A"
  },
  {
    "code" : "8012",
    "display" : "Liaison XL Cuvettes - REF X0016"
  },
  {
    "code" : "80120",
    "display" : "Neisseria Meningitidis Antiserum Group B"
  },
  {
    "code" : "80121",
    "display" : "Neisseria Meningitidis Antiserum Group C"
  },
  {
    "code" : "80122",
    "display" : "Neisseria Meningitidis Antiserum Group W135"
  },
  {
    "code" : "80123",
    "display" : "Reaction Cell"
  },
  {
    "code" : "80124",
    "display" : "Tempered Tips"
  },
  {
    "code" : "80125",
    "display" : "07976836 190 Elecsys FT4 III"
  },
  {
    "code" : "80126",
    "display" : "Reaction Cuvette for Chemistry Analyser BS380/390/400/420/480/490/800/820/880/89"
  },
  {
    "code" : "80127",
    "display" : "Sample Cup Micro 13/16"
  },
  {
    "code" : "80128",
    "display" : "Cryo Box"
  },
  {
    "code" : "80129",
    "display" : "Syringe Reuse Prevention 2mL"
  },
  {
    "code" : "8013",
    "display" : "Liquinox"
  },
  {
    "code" : "80130",
    "display" : "Autodisable Syringe 5mL"
  },
  {
    "code" : "80131",
    "display" : "Coagulase Plasma 25mL"
  },
  {
    "code" : "80132",
    "display" : "Astra Blue 6GLL x 25g"
  },
  {
    "code" : "80133",
    "display" : "Micropipette"
  },
  {
    "code" : "80134",
    "display" : "Tube Set Peristaltic Pump"
  },
  {
    "code" : "80135",
    "display" : "Thin Prep Printer Ribbon GK 420T"
  },
  {
    "code" : "80136",
    "display" : "Thin Prep Xylene Free Sticker"
  },
  {
    "code" : "80137",
    "display" : "Micro Centrifuge Tube 1.5mL Kit"
  },
  {
    "code" : "80138",
    "display" : "Blood Analysis 10736515"
  },
  {
    "code" : "80139",
    "display" : "Pipette Tips - Low Binding"
  },
  {
    "code" : "8014",
    "display" : "Wash/System Liquid Liaison"
  },
  {
    "code" : "80140",
    "display" : "Rapid Syringe Needle Stopper 1mL"
  },
  {
    "code" : "80141",
    "display" : "Pipettes - Graduated Class AS"
  },
  {
    "code" : "80142",
    "display" : "Recording Paper 58mm"
  },
  {
    "code" : "80143",
    "display" : "Disposal Sample Chambers"
  },
  {
    "code" : "80144",
    "display" : "Microtube"
  },
  {
    "code" : "80145",
    "display" : "Citric Acid Anhydrous Powder"
  },
  {
    "code" : "80146",
    "display" : "Nitric Acid 2.5L"
  },
  {
    "code" : "80147",
    "display" : "Methylbenzol Solution 1L"
  },
  {
    "code" : "80148",
    "display" : "GeneXpert Cartridge for SARS-CoV-2"
  },
  {
    "code" : "80149",
    "display" : "Covid Rapid Test Kit"
  },
  {
    "code" : "8015",
    "display" : "Biohazard Bag, Serology"
  },
  {
    "code" : "80150",
    "display" : "Wantai SARS - COV-2Ab ELISA"
  },
  {
    "code" : "80151",
    "display" : "Tri Control Level 1 for Abbott i-stat Alinity"
  },
  {
    "code" : "80152",
    "display" : "Tri Control Level 3 for Abbott i-stat Alinity"
  },
  {
    "code" : "80153",
    "display" : "Printer Paper for Abbott i-stat Alinity"
  },
  {
    "code" : "80154",
    "display" : "Conditioning Cartridge for Abbott i-stat Alinity"
  },
  {
    "code" : "80155",
    "display" : "Thermal Paper for Radiometer ABL90 Flex"
  },
  {
    "code" : "80156",
    "display" : "Inlet Gasket for Radiometer ABL90 Flex"
  },
  {
    "code" : "80157",
    "display" : "Solution Pack for Radiometer ABL90 Flex"
  },
  {
    "code" : "80158",
    "display" : "RAD 944-021 - S7770 Calibration SOL THB 4 AMP for Radimeter"
  },
  {
    "code" : "80159",
    "display" : "Sensor 300t for Radiometer ABL90 Flex"
  },
  {
    "code" : "8016",
    "display" : "Starter Kit - Serology"
  },
  {
    "code" : "80160",
    "display" : "Sensor 100t for Radiometer ABL90 Flex"
  },
  {
    "code" : "80161",
    "display" : "MIC Ceftriaxone"
  },
  {
    "code" : "80162",
    "display" : "MIC Vancomycin"
  },
  {
    "code" : "80163",
    "display" : "MIC Meropenem"
  },
  {
    "code" : "80164",
    "display" : "MIC Piperacillin/Tazobactam"
  },
  {
    "code" : "80165",
    "display" : "Filter Bacteria/Viral"
  },
  {
    "code" : "80166",
    "display" : "Disinfectant RNase Away 475mL (Surface Decontaminant)"
  },
  {
    "code" : "80167",
    "display" : "Disinfectant Spray Viral Clean"
  },
  {
    "code" : "80168",
    "display" : "COVID-19 Rapid Antigen Test Panbio"
  },
  {
    "code" : "80169",
    "display" : "QIA Amp Viral RNA Mini Kit"
  },
  {
    "code" : "8017",
    "display" : "Controls - Serology"
  },
  {
    "code" : "80170",
    "display" : "GeneXpert Check Pack for Genexpert GX IV - 4 Module System for MTB/Rif"
  },
  {
    "code" : "80171",
    "display" : "Kit, Xpress, SARS - COV-2, 10 Tests"
  },
  {
    "code" : "80172",
    "display" : "105-002316-00 MALB CONTROLKIT (CE)"
  },
  {
    "code" : "80173",
    "display" : "105-009-193-00 TPUC KIT (800,CAL) (CE)"
  },
  {
    "code" : "80174",
    "display" : "105-009193-00 TPUC CONTROL KIT (CE)"
  },
  {
    "code" : "80175",
    "display" : "105-004504-00 MALB KIT (800, CE, CONTAIN STD)"
  },
  {
    "code" : "80176",
    "display" : "Chikungunya Kits: SD Chikungunya IgM ELIZA 96 Wells Kit"
  },
  {
    "code" : "80177",
    "display" : "Measuring Cylinder Duran 10mL w/ Spout"
  },
  {
    "code" : "80178",
    "display" : "Measuring Cylinder Duran 100mL w/ Spout"
  },
  {
    "code" : "80179",
    "display" : "CG8+ Cartridge"
  },
  {
    "code" : "80180",
    "display" : "SC90 300/15 BG/LYT/MET/OXI,QC"
  },
  {
    "code" : "80181",
    "display" : "SC90 100/30 BG/LYT/MET/OXI, QC"
  },
  {
    "code" : "80182",
    "display" : "Blood Gas Sampler 1mL"
  },
  {
    "code" : "80183",
    "display" : "TERUMO NEEDLE 25g"
  },
  {
    "code" : "80184",
    "display" : "ABL90 Solution"
  },
  {
    "code" : "80185",
    "display" : "ABL90 Sensor Cassette 600 test"
  },
  {
    "code" : "80186",
    "display" : "TRI-Control Level 3"
  },
  {
    "code" : "80187",
    "display" : "TRI-Control Level 1"
  },
  {
    "code" : "80188",
    "display" : "Microscope Slide Support"
  },
  {
    "code" : "80189",
    "display" : "CG4+ Cartridge"
  },
  {
    "code" : "80190",
    "display" : "Portable Printer Paper"
  },
  {
    "code" : "80191",
    "display" : "tHb Cal Solution"
  },
  {
    "code" : "80192",
    "display" : "Inlet Gasket for ABL90"
  },
  {
    "code" : "80193",
    "display" : "Acetic Acid Solution 80% 20L"
  },
  {
    "code" : "80194",
    "display" : "Ethyl Acetate Solution 1L"
  },
  {
    "code" : "80195",
    "display" : "Glass Mortar 500mL 150x85mm"
  },
  {
    "code" : "80196",
    "display" : "Lincon Mortar and Pestle 150mm diameter"
  },
  {
    "code" : "80197",
    "display" : "Mettler Toledo Balance MS1003tS 1020g x 0.001g"
  },
  {
    "code" : "80198",
    "display" : "Watch Glass Beaker Covers Diameter 100mm"
  },
  {
    "code" : "80199",
    "display" : "Glass Mortar 1000mL 180 x 96mm"
  },
  {
    "code" : "802",
    "display" : "Suture, Nylon Monofilament 4/0 45cm, 19mm Rev Cut 3/8 Circle Needle"
  },
  {
    "code" : "8020",
    "display" : "Oxaliplatin Injection 100mg/20mL"
  },
  {
    "code" : "80200",
    "display" : "Glass Mortar 240mL 120 x 60mm"
  },
  {
    "code" : "80201",
    "display" : "BD MGIT AST Carrier Set (5 Tubes) for SIRE"
  },
  {
    "code" : "80202",
    "display" : "BD MGIT AST Carrier Set (2 Tubes) for PZA"
  },
  {
    "code" : "80203",
    "display" : "HEMOSTAT D-DIMER KIT (2X20 tests)"
  },
  {
    "code" : "80204",
    "display" : "BD Bactec MGIT 960 Calibration Vial"
  },
  {
    "code" : "80205",
    "display" : "HEMOSTAT D-DIMER CONTROL KIT (4 X 1mL)"
  },
  {
    "code" : "80206",
    "display" : "Micro Cuvette"
  },
  {
    "code" : "80207",
    "display" : "HemoStat Fibrinogen 5x2ml/100t"
  },
  {
    "code" : "80208",
    "display" : "HumaClot Cuvette"
  },
  {
    "code" : "80209",
    "display" : "Inlet Gasket with holder"
  },
  {
    "code" : "8021",
    "display" : "Capecitabine Tablets 500mg"
  },
  {
    "code" : "80210",
    "display" : "Haemotology Text Book"
  },
  {
    "code" : "80211",
    "display" : "HemoCue Control Cuvette"
  },
  {
    "code" : "80212",
    "display" : "Sodium Chloride 0.45% 500mL Bottle for Vitek Analyser"
  },
  {
    "code" : "80213",
    "display" : "105-004650-00 ASO/CRP/RF II con. Kit (CE)"
  },
  {
    "code" : "80214",
    "display" : "Casting Plaster"
  },
  {
    "code" : "80215",
    "display" : "Albumin (Cobas)"
  },
  {
    "code" : "80216",
    "display" : "ALP (Cobas)"
  },
  {
    "code" : "80217",
    "display" : "ALTP (Cobas)"
  },
  {
    "code" : "80218",
    "display" : "Amylase (Cobas)"
  },
  {
    "code" : "80219",
    "display" : "ANCA (Cobas)"
  },
  {
    "code" : "8022",
    "display" : "Oral Exam Tray S/S 34cm x 24cm"
  },
  {
    "code" : "80220",
    "display" : "ASOT (Cobas)"
  },
  {
    "code" : "80221",
    "display" : "AST (Cobas)"
  },
  {
    "code" : "80222",
    "display" : "Bicarbonate (Cobas)"
  },
  {
    "code" : "80223",
    "display" : "C reactive Protein (Cobas)"
  },
  {
    "code" : "80224",
    "display" : "Calcium (Cobas)"
  },
  {
    "code" : "80225",
    "display" : "Chloride Cartridge (Cobas)"
  },
  {
    "code" : "80226",
    "display" : "CK (Cobas)"
  },
  {
    "code" : "80227",
    "display" : "Complement C3 (Cobas)"
  },
  {
    "code" : "80228",
    "display" : "Complement C4 (Cobas)"
  },
  {
    "code" : "80229",
    "display" : "Creatinine Jaffe (Cobas)"
  },
  {
    "code" : "8023",
    "display" : "Instrument Tray - S/Steel with Lid - 30cm"
  },
  {
    "code" : "80230",
    "display" : "U/CSF Prot (Cobas)"
  },
  {
    "code" : "80231",
    "display" : "Dbil  (Cobas)"
  },
  {
    "code" : "80232",
    "display" : "GGT (Cobas)"
  },
  {
    "code" : "80233",
    "display" : "Glucose (Cobas)"
  },
  {
    "code" : "80234",
    "display" : "HbA1c (Cobas)"
  },
  {
    "code" : "80235",
    "display" : "HDL (Cobas)"
  },
  {
    "code" : "80236",
    "display" : "Iron (Cobas)"
  },
  {
    "code" : "80237",
    "display" : "Cup-Adapter for STD RACK, W/O Tube_Rotat (Cobas)"
  },
  {
    "code" : "80238",
    "display" : "LDH IFCC (Cobas)"
  },
  {
    "code" : "80239",
    "display" : "Magnesium (Cobas)"
  },
  {
    "code" : "8024",
    "display" : "Rat Tooth Tweezer x 12cm"
  },
  {
    "code" : "80240",
    "display" : "Microalb  (Cobas)"
  },
  {
    "code" : "80241",
    "display" : "Phosphate (Cobas)"
  },
  {
    "code" : "80242",
    "display" : "Potassium Cartridge (Cobas)"
  },
  {
    "code" : "80243",
    "display" : "RHF (Cobas)"
  },
  {
    "code" : "80244",
    "display" : "Sodium Cartridge (Cobas)"
  },
  {
    "code" : "80245",
    "display" : "TIBC (Cobas)"
  },
  {
    "code" : "80246",
    "display" : "TBil (Cobas)"
  },
  {
    "code" : "80247",
    "display" : "Cholesterol (Cobas)"
  },
  {
    "code" : "80248",
    "display" : "TP (Cobas)"
  },
  {
    "code" : "80249",
    "display" : "Tranferrin (Cobas)"
  },
  {
    "code" : "80250",
    "display" : "Trig  (Cobas)"
  },
  {
    "code" : "80251",
    "display" : "Urea (Cobas)"
  },
  {
    "code" : "80252",
    "display" : "Urine Protein (Cobas)"
  },
  {
    "code" : "80253",
    "display" : "Vancomycin (Cobas)"
  },
  {
    "code" : "80254",
    "display" : "Carbamezapine (Cobas)"
  },
  {
    "code" : "80255",
    "display" : "Valporic Acid (Cobas)"
  },
  {
    "code" : "80256",
    "display" : "Phenytoin (Cobas)"
  },
  {
    "code" : "80257",
    "display" : "Gentamycin (Cobas)"
  },
  {
    "code" : "80258",
    "display" : "AFP (Cobas)"
  },
  {
    "code" : "80259",
    "display" : "BHCG (Cobas)"
  },
  {
    "code" : "8026",
    "display" : "High Speed Airotor S/S Tugesten Carbide Bur No.12"
  },
  {
    "code" : "80260",
    "display" : "Ca 125 (Cobas)"
  },
  {
    "code" : "80261",
    "display" : "Ca 19 9 (Cobas)"
  },
  {
    "code" : "80262",
    "display" : "Anti CCP (Cobas)"
  },
  {
    "code" : "80263",
    "display" : "CEA (Cobas)"
  },
  {
    "code" : "80264",
    "display" : "Cortisol (Cobas)"
  },
  {
    "code" : "80265",
    "display" : "Digoxin (Cobas)"
  },
  {
    "code" : "80266",
    "display" : "Estradiol (Cobas)"
  },
  {
    "code" : "80267",
    "display" : "Ferritin (Cobas)"
  },
  {
    "code" : "80268",
    "display" : "Folate (Cobas)"
  },
  {
    "code" : "80269",
    "display" : "FSH (Cobas)"
  },
  {
    "code" : "80270",
    "display" : "LH (Cobas)"
  },
  {
    "code" : "80271",
    "display" : "Parathyroid Hormone (Cobas)"
  },
  {
    "code" : "80272",
    "display" : "Progesterone (Cobas)"
  },
  {
    "code" : "80273",
    "display" : "Prolactin (Cobas)"
  },
  {
    "code" : "80274",
    "display" : "PSA Total (Cobas)"
  },
  {
    "code" : "80275",
    "display" : "T3 (Cobas)"
  },
  {
    "code" : "80276",
    "display" : "T4 (Cobas)"
  },
  {
    "code" : "80277",
    "display" : "Tacrolimus (Cobas)"
  },
  {
    "code" : "80278",
    "display" : "Testosterone (Cobas)"
  },
  {
    "code" : "80279",
    "display" : "Troponin T (Cobas)"
  },
  {
    "code" : "80280",
    "display" : "TSH (Cobas)"
  },
  {
    "code" : "80281",
    "display" : "Vitamin B12 (Cobas)"
  },
  {
    "code" : "80282",
    "display" : "Vitamin D (Cobas)"
  },
  {
    "code" : "80283",
    "display" : "Human Growth Hormone (Cobas)"
  },
  {
    "code" : "80284",
    "display" : "Cleaner (Cobas)"
  },
  {
    "code" : "80285",
    "display" : "washer (Cobas)"
  },
  {
    "code" : "80286",
    "display" : "Diluent (Cobas)"
  },
  {
    "code" : "80287",
    "display" : "Kits (Cobas)"
  },
  {
    "code" : "80288",
    "display" : "Controls (Cobas)"
  },
  {
    "code" : "80289",
    "display" : "Calibrator (Cobas)"
  },
  {
    "code" : "80290",
    "display" : "Qcs (Cobas)"
  },
  {
    "code" : "80291",
    "display" : "Tips (Cobas)"
  },
  {
    "code" : "80292",
    "display" : "TP2, 1050T Cobas C (Green)"
  },
  {
    "code" : "80293",
    "display" : "SCCS, 50ml, Cobas C (Green)"
  },
  {
    "code" : "80294",
    "display" : "CFAS 12 x 3ml"
  },
  {
    "code" : "80295",
    "display" : "ALP2 1100T Cobas C (Green)"
  },
  {
    "code" : "80296",
    "display" : "ALPT 800 T Cobas C (Green)"
  },
  {
    "code" : "80297",
    "display" : "ASTP2, 800T Cobas (Green)"
  },
  {
    "code" : "80298",
    "display" : "CA2 1500T Cobas C (Green)"
  },
  {
    "code" : "80299",
    "display" : "A1CX3 200T Cobas C (Green)"
  },
  {
    "code" : "80300",
    "display" : "RF-11 400T Cobas C (Green)"
  },
  {
    "code" : "80301",
    "display" : "UIBC 100T Cobas C (Green)"
  },
  {
    "code" : "80302",
    "display" : "002-L- 250T Cobas C (Green)"
  },
  {
    "code" : "80303",
    "display" : "TRSF-2 500T Cobas C (Green)"
  },
  {
    "code" : "80304",
    "display" : "Activator for Cobas"
  },
  {
    "code" : "80305",
    "display" : "S12 14500T Cobas C (Green)"
  },
  {
    "code" : "80306",
    "display" : "Start 100T Cobas C (Green)"
  },
  {
    "code" : "80307",
    "display" : "ACD Cobas C (Green)"
  },
  {
    "code" : "80308",
    "display" : "CFAS Lipids 3x1ml"
  },
  {
    "code" : "80309",
    "display" : "CFAS PUC (Cobas)"
  },
  {
    "code" : "8031",
    "display" : "Kidney Dish Stainless Steel, Length 24cm, Width 10cm, Height 5cm"
  },
  {
    "code" : "80310",
    "display" : "Precicontrol Clinchem Multi 2, 20x5ml"
  },
  {
    "code" : "80311",
    "display" : "Precinorm PUC (Cobas)"
  },
  {
    "code" : "80312",
    "display" : "PreciPath PUC (Cobas)"
  },
  {
    "code" : "80313",
    "display" : "NH3/ETH/CO2 Calibrator"
  },
  {
    "code" : "80314",
    "display" : "NH3/ETH/CO2 Control N"
  },
  {
    "code" : "80315",
    "display" : "NH3/ETH/CO2 Control A"
  },
  {
    "code" : "80316",
    "display" : "Precise RF"
  },
  {
    "code" : "80317",
    "display" : "ControlSet RF II"
  },
  {
    "code" : "80318",
    "display" : "CEDIA AB TDM MULTI-CAL PCH"
  },
  {
    "code" : "80319",
    "display" : "Cortisol G2 Elecsys E2G 300"
  },
  {
    "code" : "80320",
    "display" : "PT3 G3 ELECSYS E2G 300 V2"
  },
  {
    "code" : "80321",
    "display" : "FTH GH ELECSYS E2G 300"
  },
  {
    "code" : "80322",
    "display" : "HCG+BETA ELECSYS E2G 300"
  },
  {
    "code" : "80323",
    "display" : "ANTI-CCP ELECSYS E2G 100 V1"
  },
  {
    "code" : "80324",
    "display" : "HCG+BETA C3 ELECSYS V2"
  },
  {
    "code" : "80325",
    "display" : "PROLACTIN G2 CS ELECSYS"
  },
  {
    "code" : "80326",
    "display" : "PRECI-CONTROL TM ELECSYS"
  },
  {
    "code" : "80327",
    "display" : "PRECICONTROL Cardiac G2 Elecsys v4"
  },
  {
    "code" : "80328",
    "display" : "Precicontrol Multimaker (Cobas)"
  },
  {
    "code" : "80329",
    "display" : "Precicontrol ISDs (Cobas)"
  },
  {
    "code" : "80330",
    "display" : "Diluent Multi Assay (Cobas)"
  },
  {
    "code" : "80331",
    "display" : "PYP 950T COBAS C (Green)"
  },
  {
    "code" : "80332",
    "display" : "Deep well dilution strips (Dynex)"
  },
  {
    "code" : "80333",
    "display" : "Reagent tubes, 25 ml (Dynex)"
  },
  {
    "code" : "80334",
    "display" : "Reagent tubes, 15ml (Dynex)"
  },
  {
    "code" : "80335",
    "display" : "Reagent tips (Dynex)"
  },
  {
    "code" : "80336",
    "display" : "Sample tips (Dynex)"
  },
  {
    "code" : "80337",
    "display" : "Control vials with caps (Dynex)"
  },
  {
    "code" : "80338",
    "display" : "Single channel pipette 2 - 20ul - 2"
  },
  {
    "code" : "80339",
    "display" : "Single channel pipette 20– 200ul - 1"
  },
  {
    "code" : "80340",
    "display" : "Single channel pipette 100 – 1000ul – 1"
  },
  {
    "code" : "80341",
    "display" : "Flex Synaptophysin"
  },
  {
    "code" : "80342",
    "display" : "Alb (Cobas)"
  },
  {
    "code" : "80343",
    "display" : "ALP"
  },
  {
    "code" : "80344",
    "display" : "ALTP (Cobas)"
  },
  {
    "code" : "80345",
    "display" : "ALTP2 (c503 only) (Cobas)"
  },
  {
    "code" : "80346",
    "display" : "ASLO (Cobas)"
  },
  {
    "code" : "80347",
    "display" : "ASTP2 (c503 only) (Cobas)"
  },
  {
    "code" : "80348",
    "display" : "CRP4 (Cobas)"
  },
  {
    "code" : "80349",
    "display" : "Dbil (Cobas)"
  },
  {
    "code" : "80350",
    "display" : "Phosphate (Cobas)"
  },
  {
    "code" : "80351",
    "display" : "RF (Cobas)"
  },
  {
    "code" : "80352",
    "display" : "TBil (Cobas)"
  },
  {
    "code" : "80353",
    "display" : "TP (Cobas)"
  },
  {
    "code" : "80354",
    "display" : "U/CSF Prot (Cobas)"
  },
  {
    "code" : "80355",
    "display" : "Uric Acid (Cobas)"
  },
  {
    "code" : "80356",
    "display" : "Transferrin (Cobas)"
  },
  {
    "code" : "80357",
    "display" : "ISE (Cobas)"
  },
  {
    "code" : "80358",
    "display" : "ECO-D (Cobas)"
  },
  {
    "code" : "80359",
    "display" : "NaOH D (Cobas)"
  },
  {
    "code" : "80360",
    "display" : "SMS (Cobas)"
  },
  {
    "code" : "80361",
    "display" : "Cuvettes c503 (Cobas)"
  },
  {
    "code" : "80362",
    "display" : "Cuvettes c303 (Cobas)"
  },
  {
    "code" : "80363",
    "display" : "Halogen Lamp (Cobas)"
  },
  {
    "code" : "80364",
    "display" : "Saline Diluent (Cobas)"
  },
  {
    "code" : "80365",
    "display" : "Activator (cobas)"
  },
  {
    "code" : "80366",
    "display" : "Potassium Cartridge (Cobas)"
  },
  {
    "code" : "80367",
    "display" : "Sodium Cartridge (Cobas)"
  },
  {
    "code" : "80368",
    "display" : "Chloride Cartridge (Cobas)"
  },
  {
    "code" : "80369",
    "display" : "Reference Electrode (Cobas)"
  },
  {
    "code" : "8037",
    "display" : "Blood product, culture media, defibrinated sheep blood, 1000mL"
  },
  {
    "code" : "80370",
    "display" : "ISE Diluent Gen 2 (Cobas)"
  },
  {
    "code" : "80371",
    "display" : "ISE Internal Standard Gen 2 (Cobas)"
  },
  {
    "code" : "80372",
    "display" : "ISE Cleaning Solution/SysClean (Cobas)"
  },
  {
    "code" : "80373",
    "display" : "ISE Reference Electrolyte Solution 2L c503 (Cobas)"
  },
  {
    "code" : "80374",
    "display" : "ISE Reference Electrolyte 500ML  c303 (Cobas)"
  },
  {
    "code" : "80375",
    "display" : "SI Index (Cobas)"
  },
  {
    "code" : "80376",
    "display" : "NaOH-D Basic wash (Detergent 1) (Cobas)"
  },
  {
    "code" : "80377",
    "display" : "Acid Wash Solution (Detergent 2) (Cobas)"
  },
  {
    "code" : "80378",
    "display" : "Antigen excess reagent (Cobas)"
  },
  {
    "code" : "80379",
    "display" : "A1CD (Hemolyzing Reagent) (50 mL) (Cobas)"
  },
  {
    "code" : "8038",
    "display" : "Blood product, culture media, defibrinated sheep blood, 500 mL"
  },
  {
    "code" : "80380",
    "display" : "SCCS (Special Cell Cleaning Solution) (Cobas)"
  },
  {
    "code" : "80381",
    "display" : "Pyridoxal phosphate (950 tests) (Cobas)"
  },
  {
    "code" : "80382",
    "display" : "Deproteinzer (Cobas)"
  },
  {
    "code" : "80383",
    "display" : "Hemolyzing reagent (Cobas)"
  },
  {
    "code" : "80384",
    "display" : "Tube adapters (Cobas)"
  },
  {
    "code" : "80385",
    "display" : "CFAS (Cobas)"
  },
  {
    "code" : "80386",
    "display" : "CFAS Lipids (Cobas)"
  },
  {
    "code" : "80387",
    "display" : "CFAS Protein (Cobas)"
  },
  {
    "code" : "80388",
    "display" : "CFAS PAC (Cobas)"
  },
  {
    "code" : "80389",
    "display" : "CFAS HbA1c (Cobas)"
  },
  {
    "code" : "80390",
    "display" : "ISE Standard Low (Cobas)"
  },
  {
    "code" : "80391",
    "display" : "ISE Standard High (Cobas)"
  },
  {
    "code" : "80392",
    "display" : "PreciControl ClinChem Multi 1 (Cobas)"
  },
  {
    "code" : "80393",
    "display" : "PreciControl ClinChem Multi 2 (Cobas)"
  },
  {
    "code" : "80394",
    "display" : "PreciControl HbA1c norm (Cobas)"
  },
  {
    "code" : "80395",
    "display" : "PreciControl HbA1c path (Cobas)"
  },
  {
    "code" : "80396",
    "display" : "Iron Std (Cobas)"
  },
  {
    "code" : "80397",
    "display" : "Ammonia/Ethanol/CO2 Calibrator (Cobas)"
  },
  {
    "code" : "80398",
    "display" : "Amm Eth CO2 Control N (Cobas)"
  },
  {
    "code" : "80399",
    "display" : "Amm Eth CO2 Control P (Cobas)"
  },
  {
    "code" : "804",
    "display" : "Suture, Nylon Monofilament 1 1m, 40mm Rev Cut 3/8 Circle Needle"
  },
  {
    "code" : "8040",
    "display" : "Liason XL Murex Control HCV Ab"
  },
  {
    "code" : "80400",
    "display" : "Preciset RF (Cobas)"
  },
  {
    "code" : "80401",
    "display" : "RF Control Set (Cobas)"
  },
  {
    "code" : "80402",
    "display" : "Preciset TDM I Calibrators (Cobas)"
  },
  {
    "code" : "80403",
    "display" : "CEDIA AB TDM Multi-Cal (Cobas)"
  },
  {
    "code" : "80404",
    "display" : "TDM Control Set (Cobas)"
  },
  {
    "code" : "80405",
    "display" : "FT3 III (Cobas)"
  },
  {
    "code" : "80406",
    "display" : "FT4 G4 (Cobas)"
  },
  {
    "code" : "80407",
    "display" : "HCG+beta (Cobas)"
  },
  {
    "code" : "80408",
    "display" : "PTH (Cobas)"
  },
  {
    "code" : "80409",
    "display" : "Ferritin CS (Cobas)"
  },
  {
    "code" : "8041",
    "display" : "Liason AL Murex Control HBs Ag Quant"
  },
  {
    "code" : "80410",
    "display" : "FT3 CS (Cobas)"
  },
  {
    "code" : "80411",
    "display" : "FT4 IV CS (Cobas)"
  },
  {
    "code" : "80412",
    "display" : "HCG+beta CS (Cobas)"
  },
  {
    "code" : "80413",
    "display" : "PSA Total CS (Cobas)"
  },
  {
    "code" : "80414",
    "display" : "TSH CS (Cobas)"
  },
  {
    "code" : "80415",
    "display" : "Folate CS (Cobas)"
  },
  {
    "code" : "80416",
    "display" : "Vit B12 CS (Cobas)"
  },
  {
    "code" : "80417",
    "display" : "Troponin T  CS (Cobas)"
  },
  {
    "code" : "80418",
    "display" : "FSH CS (Cobas)"
  },
  {
    "code" : "80419",
    "display" : "PTH CS (Cobas)"
  },
  {
    "code" : "8042",
    "display" : "Liason Control Treponema Screen"
  },
  {
    "code" : "80420",
    "display" : "Estradiol CS (Cobas)"
  },
  {
    "code" : "80421",
    "display" : "Prolactin CS (Cobas)"
  },
  {
    "code" : "80422",
    "display" : "Cortisol CS (Cobas)"
  },
  {
    "code" : "80423",
    "display" : "Progesterone CS (Cobas)"
  },
  {
    "code" : "80424",
    "display" : "Testosterone CS (Cobas)"
  },
  {
    "code" : "80425",
    "display" : "CEA CS (Cobas)"
  },
  {
    "code" : "80426",
    "display" : "AFP II CS (Cobas)"
  },
  {
    "code" : "80427",
    "display" : "CA 19-9 CS (Cobas)"
  },
  {
    "code" : "80428",
    "display" : "CA 125 CS (Cobas)"
  },
  {
    "code" : "80429",
    "display" : "Vit D CS (Cobas)"
  },
  {
    "code" : "8043",
    "display" : "Liason H. pylori IgG Control"
  },
  {
    "code" : "80430",
    "display" : "LH CS (Cobas)"
  },
  {
    "code" : "80431",
    "display" : "Digoxin CS (Cobas)"
  },
  {
    "code" : "80432",
    "display" : "Tacrolimus CS (Cobas)"
  },
  {
    "code" : "80433",
    "display" : "Human Growth Hormone CS (Cobas)"
  },
  {
    "code" : "80434",
    "display" : "PreciControl Univers (Cobas)"
  },
  {
    "code" : "80435",
    "display" : "PreciControl TM Elec (Cobas)"
  },
  {
    "code" : "80436",
    "display" : "PreciControl Troponin (Cobas)"
  },
  {
    "code" : "80437",
    "display" : "PreciControl Varia (Cobas)"
  },
  {
    "code" : "80438",
    "display" : "PreciControl Vitamin D (Cobas)"
  },
  {
    "code" : "80439",
    "display" : "PreciControl Cardiac (Cobas)"
  },
  {
    "code" : "8044",
    "display" : "Liason Anti-HBs Control"
  },
  {
    "code" : "80440",
    "display" : "PreciControl anti CCP (Cobas)"
  },
  {
    "code" : "80441",
    "display" : "PreClean M II (Cobas)"
  },
  {
    "code" : "80442",
    "display" : "CleanCell M (Cobas)"
  },
  {
    "code" : "80443",
    "display" : "ProCell M II (Cobas)"
  },
  {
    "code" : "80444",
    "display" : "Universal Diluent (Cobas)"
  },
  {
    "code" : "80445",
    "display" : "ISD Sample Pretreatment (Cobas)"
  },
  {
    "code" : "80446",
    "display" : "Sys Clean (Cobas)"
  },
  {
    "code" : "80447",
    "display" : "Assay Tip/Cup Elecsy (Cobas)"
  },
  {
    "code" : "80448",
    "display" : "LFC Cup Assembly (Cobas)"
  },
  {
    "code" : "80449",
    "display" : "PW LFC Cup Assembly (Cobas)"
  },
  {
    "code" : "8045",
    "display" : "Tacrolimus Tablets 2mg"
  },
  {
    "code" : "80450",
    "display" : "Reservoir cup assembly (Cobas)"
  },
  {
    "code" : "80451",
    "display" : "Chemistry Reagent Probe (Cobas)"
  },
  {
    "code" : "80452",
    "display" : "chemistry Sample Probe (Cobas)"
  },
  {
    "code" : "80453",
    "display" : "Cobas Mixer (Cobas)"
  },
  {
    "code" : "80454",
    "display" : "Cobas Reagent Probe (Cobas)"
  },
  {
    "code" : "80455",
    "display" : "Cobas Sample Probe (Cobas)"
  },
  {
    "code" : "80456",
    "display" : "ISE Probe (Cobas)"
  },
  {
    "code" : "80457",
    "display" : "Filter DI Jumbo Cartridges (Cobas)"
  },
  {
    "code" : "80458",
    "display" : "Jumbo Housing O Ring (Cobas)"
  },
  {
    "code" : "80459",
    "display" : "Filter 4FC Fibredyne (Cobas)"
  },
  {
    "code" : "8046",
    "display" : "Long Root Elevator Warwick James Left 2.2mm"
  },
  {
    "code" : "80460",
    "display" : "Sartolon Midicap 0.2 micron (Cobas)"
  },
  {
    "code" : "80461",
    "display" : "Midisart PTFE (Cobas)"
  },
  {
    "code" : "80462",
    "display" : "Caps Blue"
  },
  {
    "code" : "80463",
    "display" : "Glass Cuvettes (Field Repairable Unit)"
  },
  {
    "code" : "80464",
    "display" : "HER-2 NIU (breast cancer treatment)"
  },
  {
    "code" : "80465",
    "display" : "TTF - 1 (thyroid transcription Factor 1) (determine pleural/lung cancers are nat"
  },
  {
    "code" : "80466",
    "display" : "GFAP (glial fibrillary acetic protein) (Basic brain tumor marker)"
  },
  {
    "code" : "80467",
    "display" : "Keppa light chain"
  },
  {
    "code" : "80468",
    "display" : "Lemda RTU (help in determining cronality - lymphoma or not)"
  },
  {
    "code" : "80469",
    "display" : "CD117 Antibody"
  },
  {
    "code" : "8047",
    "display" : "Long Root Elevator Warwick James Right 2.2mm"
  },
  {
    "code" : "80470",
    "display" : "PLAP Antibody (Placental Alkaline Phosphatase)"
  },
  {
    "code" : "80471",
    "display" : "CEA Antibody (Carcinoembryonic Antigen)"
  },
  {
    "code" : "80472",
    "display" : "Ki-67 Antibody"
  },
  {
    "code" : "80473",
    "display" : "GFAP Antibody(Glial Fibrillary Acidic Protein)"
  },
  {
    "code" : "80474",
    "display" : "Embedding Metal Mould"
  },
  {
    "code" : "80475",
    "display" : "Cassetes Metal Clips"
  },
  {
    "code" : "80479",
    "display" : "4FC LS Water Filter Box 6 Cartrtiges"
  },
  {
    "code" : "8048",
    "display" : "Long Root Elevator Winter Left"
  },
  {
    "code" : "80480",
    "display" : "ALB2 750T (Cobas)"
  },
  {
    "code" : "80481",
    "display" : "MG2 690T (Cobas)"
  },
  {
    "code" : "80482",
    "display" : "Cartridge K (Cobas)"
  },
  {
    "code" : "80483",
    "display" : "Cartridge NA (Cobas)"
  },
  {
    "code" : "80484",
    "display" : "Cartridge CL (Cobas)"
  },
  {
    "code" : "80485",
    "display" : "BM Paddle (Main Unit) Assy (Cobas)"
  },
  {
    "code" : "80486",
    "display" : "Nozzle S (Main Unit) SP Assy (Cobas)"
  },
  {
    "code" : "80487",
    "display" : "Pipetter R Probe"
  },
  {
    "code" : "80488",
    "display" : "Prostate Specific Antigen PSA 7ml"
  },
  {
    "code" : "80489",
    "display" : "EDTA Capillary Tube 100/pkts"
  },
  {
    "code" : "8049",
    "display" : "Long Root Elevator Winter Right"
  },
  {
    "code" : "80490",
    "display" : "BD MGIT AST Carrier Set (2 set) - Carriers"
  },
  {
    "code" : "80491",
    "display" : "CK-MB REAGENT"
  },
  {
    "code" : "80492",
    "display" : "TPUC Reagent Mindray"
  },
  {
    "code" : "80493",
    "display" : "TPUC QC"
  },
  {
    "code" : "80494",
    "display" : "Microalbumin Rgt Mindray"
  },
  {
    "code" : "80495",
    "display" : "Microalbumin Cont.Mindray"
  },
  {
    "code" : "80496",
    "display" : "BC-6D Control 6 x 4.5ml Tri-pack(2L, 2N, 2H)"
  },
  {
    "code" : "80497",
    "display" : "Thyroid Stimulating Hormone"
  },
  {
    "code" : "80498",
    "display" : "TSH Calibrators"
  },
  {
    "code" : "80499",
    "display" : "Free Thyroxine (CLIA)"
  },
  {
    "code" : "8050",
    "display" : "Short Root Elevator Winter 11Left"
  },
  {
    "code" : "80500",
    "display" : "Free T4 Calibrators"
  },
  {
    "code" : "80501",
    "display" : "Free Triiodothyronine"
  },
  {
    "code" : "80502",
    "display" : "Free T3 Calibrators"
  },
  {
    "code" : "80503",
    "display" : "Thyroid Function Multi Control (L)"
  },
  {
    "code" : "80504",
    "display" : "Thyroid Function Multi Control (H)"
  },
  {
    "code" : "80505",
    "display" : "Cancer Antigen 125"
  },
  {
    "code" : "80506",
    "display" : "CA125 Calibrators"
  },
  {
    "code" : "80507",
    "display" : "Carbohydrate Antigen 19-9"
  },
  {
    "code" : "80508",
    "display" : "CA19-9 Calibrators"
  },
  {
    "code" : "80509",
    "display" : "Total Prostate Specific Antigen"
  },
  {
    "code" : "8051",
    "display" : "Short Root Elevator Winter 11Right"
  },
  {
    "code" : "80510",
    "display" : "Total PSA Calibrators"
  },
  {
    "code" : "80511",
    "display" : "Alpha-fetoprotein (CLIA)"
  },
  {
    "code" : "80512",
    "display" : "AFP Calibrators"
  },
  {
    "code" : "80513",
    "display" : "Ferritin"
  },
  {
    "code" : "80514",
    "display" : "Ferritin Calibrators"
  },
  {
    "code" : "80515",
    "display" : "Carcinoembryonic Antigen  (CLIA)"
  },
  {
    "code" : "80516",
    "display" : "CEA Calibrators"
  },
  {
    "code" : "80517",
    "display" : "Tumor Marker Multi Control(H)"
  },
  {
    "code" : "80518",
    "display" : "Tumor Marker Multi Control(L)"
  },
  {
    "code" : "80519",
    "display" : "Total ß Human Chorionic Gonadotropin (CLIA)"
  },
  {
    "code" : "8052",
    "display" : "Suction Tube 1.5mm Diameter x 180mm"
  },
  {
    "code" : "80520",
    "display" : "Total ß HCG Calibrators"
  },
  {
    "code" : "80521",
    "display" : "Luteinizing Hormone (CLIA)"
  },
  {
    "code" : "80522",
    "display" : "LH Calibrators"
  },
  {
    "code" : "80523",
    "display" : "Follicle Stimulating Hormone (CLIA)"
  },
  {
    "code" : "80524",
    "display" : "FSH Calibrators"
  },
  {
    "code" : "80525",
    "display" : "Estradiol (CLIA)"
  },
  {
    "code" : "80526",
    "display" : "Estradiol Calibrators"
  },
  {
    "code" : "80527",
    "display" : "Progesterone (CLIA)"
  },
  {
    "code" : "80528",
    "display" : "Progesterone Calibrators"
  },
  {
    "code" : "80529",
    "display" : "Testosterone (CLIA)"
  },
  {
    "code" : "8053",
    "display" : "Meyerding Retractor 24cm"
  },
  {
    "code" : "80530",
    "display" : "Testosterone Calibrators"
  },
  {
    "code" : "80531",
    "display" : "Reproductive Multi Control (L)"
  },
  {
    "code" : "80532",
    "display" : "Reproductive Multi Control (H)"
  },
  {
    "code" : "80533",
    "display" : "Cortisol (CLIA)"
  },
  {
    "code" : "80534",
    "display" : "Cortisol Calibrators"
  },
  {
    "code" : "80535",
    "display" : "Immunoassay Multi Control (H)"
  },
  {
    "code" : "80536",
    "display" : "Immunoassay Multi Control (L)"
  },
  {
    "code" : "80537",
    "display" : "Troponin I (CLIA)"
  },
  {
    "code" : "80538",
    "display" : "Troponin I Calibrators"
  },
  {
    "code" : "80539",
    "display" : "Cardiac Marker Multi Control (L)"
  },
  {
    "code" : "8054",
    "display" : "Salbutamol Respirator Solution 0.5% (20mL)"
  },
  {
    "code" : "80540",
    "display" : "Cardiac Marker Multi Control (H)"
  },
  {
    "code" : "80541",
    "display" : "Parathyroid hormone (CLIA)"
  },
  {
    "code" : "80542",
    "display" : "PTH Calibrators"
  },
  {
    "code" : "80543",
    "display" : "Vitamin B12 (CLIA)"
  },
  {
    "code" : "80544",
    "display" : "Vitamin B12 Calibrators"
  },
  {
    "code" : "80545",
    "display" : "Folate (CLIA)"
  },
  {
    "code" : "80546",
    "display" : "Folate Calibrators"
  },
  {
    "code" : "80547",
    "display" : "Metabolic Multi Control (L)"
  },
  {
    "code" : "80548",
    "display" : "Metabolic Multi Control(H)"
  },
  {
    "code" : "80549",
    "display" : "Aldosterone(CLIA)"
  },
  {
    "code" : "80550",
    "display" : "ALD Clibrators"
  },
  {
    "code" : "80551",
    "display" : "Renin(CLIA)"
  },
  {
    "code" : "80552",
    "display" : "Renin Calibrators"
  },
  {
    "code" : "80553",
    "display" : "Hypertension Muti Control(H)"
  },
  {
    "code" : "80554",
    "display" : "Hypertension Muti Control(L)"
  },
  {
    "code" : "80555",
    "display" : "Complement C3"
  },
  {
    "code" : "80556",
    "display" : "Complement C4"
  },
  {
    "code" : "80557",
    "display" : "Iron"
  },
  {
    "code" : "80558",
    "display" : "Ferritin(Chemistry)"
  },
  {
    "code" : "80559",
    "display" : "Transferrin"
  },
  {
    "code" : "80560",
    "display" : "Specific Proteins Calibrator"
  },
  {
    "code" : "80561",
    "display" : "TRF calibrator"
  },
  {
    "code" : "80562",
    "display" : "FER calibrator"
  },
  {
    "code" : "80563",
    "display" : "TRF control"
  },
  {
    "code" : "80564",
    "display" : "Sample Diluent"
  },
  {
    "code" : "80565",
    "display" : "Substrate"
  },
  {
    "code" : "80566",
    "display" : "C-Reactive Protein"
  },
  {
    "code" : "80567",
    "display" : "DS(EN/10L)"
  },
  {
    "code" : "80568",
    "display" : "M-6DR(EN/1LX4)"
  },
  {
    "code" : "80569",
    "display" : "M-6LD(EN/1LX4)"
  },
  {
    "code" : "80570",
    "display" : "M-6LH(EN/1LX4)"
  },
  {
    "code" : "80571",
    "display" : "M-6FR(EN/12mLX4)"
  },
  {
    "code" : "80572",
    "display" : "M-6FD(EN/12mLX4)"
  },
  {
    "code" : "80573",
    "display" : "ESR Solution Reagent (EN/1 LX4)"
  },
  {
    "code" : "80574",
    "display" : "Wash buffer"
  },
  {
    "code" : "80575",
    "display" : "Reaction Cuvette for Chemiluminescence Immunoassay Analyzer"
  },
  {
    "code" : "80576",
    "display" : "Reagent Dropper, India Ink - 0.5 mL Liquid Dropper Ampoule"
  },
  {
    "code" : "80577",
    "display" : "Plastic Embedding Cassettes"
  },
  {
    "code" : "806",
    "display" : "Syringe Insulin (Luer-Lock) 1mL"
  },
  {
    "code" : "8064",
    "display" : "Calretinin 7mL"
  },
  {
    "code" : "8069",
    "display" : "Hemocue HB201 Microcuvettes"
  },
  {
    "code" : "8077",
    "display" : "Shoe Covers"
  },
  {
    "code" : "8084",
    "display" : "Mask, Particulate Respirator"
  },
  {
    "code" : "809",
    "display" : "Syringe Disposable 3mL"
  },
  {
    "code" : "8095",
    "display" : "Alcohol Based Hand Gel 350mL Bottle"
  },
  {
    "code" : "81",
    "display" : "Cyclophosphamide Injection 1g"
  },
  {
    "code" : "810",
    "display" : "Syringe Disposable 5mL"
  },
  {
    "code" : "8108",
    "display" : "Face Shield, Disposable"
  },
  {
    "code" : "811",
    "display" : "Syringe Disposable 10mL"
  },
  {
    "code" : "812",
    "display" : "Syringe Disposable 20mL"
  },
  {
    "code" : "8132",
    "display" : "Flucloxacillin Injection 2g"
  },
  {
    "code" : "8133",
    "display" : "PCO2 Electrode BK800"
  },
  {
    "code" : "8134",
    "display" : "PO2 Electrode BK800"
  },
  {
    "code" : "8135",
    "display" : "TH Electrode BK800"
  },
  {
    "code" : "8136",
    "display" : "Reference Electrode BK800"
  },
  {
    "code" : "8137",
    "display" : "pH Electrode BK800"
  },
  {
    "code" : "8138",
    "display" : "HCT Electrode BK800"
  },
  {
    "code" : "8139",
    "display" : "K Electrode BK800"
  },
  {
    "code" : "8140",
    "display" : "Na Electrode BK800"
  },
  {
    "code" : "8141",
    "display" : "Cl Electrode BK800"
  },
  {
    "code" : "8142",
    "display" : "Ca Electrode BK800"
  },
  {
    "code" : "8143",
    "display" : "Ion Electrode Sealing Ring BK800"
  },
  {
    "code" : "8144",
    "display" : "PCO2 Electrode Sealing Ring BK800"
  },
  {
    "code" : "8145",
    "display" : "Needle for Blockage Elimination BK800"
  },
  {
    "code" : "8146",
    "display" : "Auxiliary Pump Tube for Blood Gas BK800"
  },
  {
    "code" : "8147",
    "display" : "Tektronix Tube 2.5 x 0.8mm x 30mm BK800"
  },
  {
    "code" : "8148",
    "display" : "Tektronix Tube 2.74 x 1.02mm x 20mm BK800"
  },
  {
    "code" : "8149",
    "display" : "Printer Paper 50 x 80mm BK800"
  },
  {
    "code" : "815",
    "display" : "Tablet Counter (TRIANGLE)"
  },
  {
    "code" : "8150",
    "display" : "Hexagon Tool BK800"
  },
  {
    "code" : "8151",
    "display" : "Wipe Block BK800"
  },
  {
    "code" : "8152",
    "display" : "Shutdown Cleaning Box BK800"
  },
  {
    "code" : "8153",
    "display" : "Resistive Touch 0.5 x 150mm - BK800"
  },
  {
    "code" : "8154",
    "display" : "Maintenance Electrode A BK800"
  },
  {
    "code" : "8155",
    "display" : "Maintenance Electrode B BK800"
  },
  {
    "code" : "8156",
    "display" : "O Ring 2.6mm x 1.9mm BK800"
  },
  {
    "code" : "8157",
    "display" : "Fuse BK800"
  },
  {
    "code" : "8158",
    "display" : "Quality Control (H:1mL x 10) (M:1mL x 10) (L:1mL x 10) BK800"
  },
  {
    "code" : "8159",
    "display" : "Blood Gas Reagent Pack (Pack of 300 Tests, with 30 Days Validity) BK800"
  },
  {
    "code" : "8160",
    "display" : "Refill Solution for ISE Electrodes (K/Na/Cl/Ca/pH, 0.8mL x 5 Pieces) - BK800"
  },
  {
    "code" : "8161",
    "display" : "Refill Solution for Ref Electrode 20mL x 1 piece - BK800"
  },
  {
    "code" : "8162",
    "display" : "Refill Solution for pO2 Electrode - BK800"
  },
  {
    "code" : "8163",
    "display" : "Refill Solution for pCO2 - BK800"
  },
  {
    "code" : "8164",
    "display" : "De-Proteinizer for BG & EA, Enzyme 50mL x5 Pieces, Dilution 0.6mLx5 Pieces BK800"
  },
  {
    "code" : "8167",
    "display" : "Dressing, Film, Transparent with Pad - 9cm x 20cm"
  },
  {
    "code" : "8168",
    "display" : "Endotracheal Tube Plaster"
  },
  {
    "code" : "8169",
    "display" : "Breast Pump"
  },
  {
    "code" : "817",
    "display" : "Tape Autoclave Indicator 25mm"
  },
  {
    "code" : "8170",
    "display" : "Breast Feeding Bottle for Breast Pump"
  },
  {
    "code" : "8171",
    "display" : "Nasopharyngeal Airway Tube 2mm, Neonate, Soft Flexible"
  },
  {
    "code" : "8172",
    "display" : "Nasopharyngeal Airway Tube 3mm, Paediatric"
  },
  {
    "code" : "8173",
    "display" : "Nasopharyngeal Airway Tube 4mm, Paediatric"
  },
  {
    "code" : "8174",
    "display" : "Nasopharyngeal Airway Tube 5mm, Paediatric"
  },
  {
    "code" : "8175",
    "display" : "Nasopharyngeal Airway Tube 6mm, Adult"
  },
  {
    "code" : "8176",
    "display" : "Nasopharyngeal Airway Tube 7mm, Adult"
  },
  {
    "code" : "8177",
    "display" : "Nasopharyngeal Airway Tube 8mm, Adult"
  },
  {
    "code" : "8178",
    "display" : "Nasopharyngeal Airway Tube 9mm, Adult"
  },
  {
    "code" : "8179",
    "display" : "Endotracheal Tube, Double Lumen s26"
  },
  {
    "code" : "818",
    "display" : "Tape Masking Autoclave 25mm"
  },
  {
    "code" : "8180",
    "display" : "Endotracheal Tube, Neonatal Size 2.5, Cuffed X-ray Detect, Oral Rae, Vocal Guide"
  },
  {
    "code" : "8181",
    "display" : "Endotracheal Tube, Neonatal Size 3, Cuffed X-ray Detect, Oral Rae, Vocal Guide"
  },
  {
    "code" : "8182",
    "display" : "Endotracheal Tube, Neonatal Size 3.5, Cuffed X-ray Detect, Oral Rae, Vocal Guide"
  },
  {
    "code" : "8183",
    "display" : "Heater Wire"
  },
  {
    "code" : "8184",
    "display" : "Needle, Scalp Vein Set 24G x 19mm"
  },
  {
    "code" : "8185",
    "display" : "Needle, Scalp Vein Set 25G x 19mm"
  },
  {
    "code" : "8188",
    "display" : "Nasopharyngeal Flocked Swabs"
  },
  {
    "code" : "8193",
    "display" : "Infant Barium Enema Kits"
  },
  {
    "code" : "8195",
    "display" : "Ultrasound Probe Disinfectant/Cleansing Solution 250mL"
  },
  {
    "code" : "8196",
    "display" : "X-ray Sticker CT Label Size: 35cm x 5cm - Orange"
  },
  {
    "code" : "8198",
    "display" : "Slow Speed Round Burs No.23 S/Steel Tungsten Carbide"
  },
  {
    "code" : "8199",
    "display" : "Burs Air Rotor for Cavity Prep, TC High Speed Size 010"
  },
  {
    "code" : "82",
    "display" : "Cyclophosphamide Tablets 50mg"
  },
  {
    "code" : "8200",
    "display" : "High Speed Cutting Diamond Tapered Round End, Coarse Length 2.1cm No.016"
  },
  {
    "code" : "8201",
    "display" : "High Speed Cutting Diamond Tapered Round End, Fine Length 2.1cm No.016"
  },
  {
    "code" : "8202",
    "display" : "High Speed Cutting Diamond Tapered Round End, Coarse Length 2.1cm No.018"
  },
  {
    "code" : "8203",
    "display" : "High Speed Cutting Diamond Tapered Round End, Super Coarse L-2.1cm No.020"
  },
  {
    "code" : "8204",
    "display" : "High Speed Fine Diamond Finishing Burs No.012 Pear Shaped"
  },
  {
    "code" : "8205",
    "display" : "High Speed Fine Diamond Finishing Burs No.012 Football Shape"
  },
  {
    "code" : "8207",
    "display" : "Burs Fissure Acrylic"
  },
  {
    "code" : "8208",
    "display" : "Burs Diamond Surgery Round Cross Cut No.018 Length 51mm"
  },
  {
    "code" : "8209",
    "display" : "Burs Surgery Burs Round Tungsten Carbide No.018 Length 51mm"
  },
  {
    "code" : "821",
    "display" : "Test Tube Pyrex 16mm x 15cm"
  },
  {
    "code" : "8214",
    "display" : "Pantoprazole Injection 40mg"
  },
  {
    "code" : "8215",
    "display" : "Cyproterone Tablets 100mg"
  },
  {
    "code" : "8218",
    "display" : "Dialyzer Hiflux 5L"
  },
  {
    "code" : "8219",
    "display" : "Dialyzer Medium 5L"
  },
  {
    "code" : "822",
    "display" : "Thermometer Digital"
  },
  {
    "code" : "8221",
    "display" : "Dialyzer Paediatric 5L"
  },
  {
    "code" : "8222",
    "display" : "Filter, Carbon Filter 10 inch 10um"
  },
  {
    "code" : "8224",
    "display" : "Dressing Pack, Disposable, Sterile"
  },
  {
    "code" : "8231",
    "display" : "Ceftriaxone Injection 500mg"
  },
  {
    "code" : "8234",
    "display" : "HIV Confirmatory Test 1 (UNIGOLD)"
  },
  {
    "code" : "8235",
    "display" : "HIV Confirmatory Test 1 (INSTI)"
  },
  {
    "code" : "8237",
    "display" : "Straight Elevator Chisel Coupland No.3"
  },
  {
    "code" : "824",
    "display" : "Tourniquet Adult"
  },
  {
    "code" : "8251",
    "display" : "AV Fistula Needle G17"
  },
  {
    "code" : "8252",
    "display" : "Hemo Double Lumen Catheter Set 14.5"
  },
  {
    "code" : "8253",
    "display" : "Dialyzer Paediatric FX40 for Machines 40008B & 40008S"
  },
  {
    "code" : "8254",
    "display" : "Peritoneal Dialysis Catheter 15F x 42cm (Straight)"
  },
  {
    "code" : "8255",
    "display" : "Peritoneal Dialysis Catheter 15F x 57.5cm (Coiled)"
  },
  {
    "code" : "8256",
    "display" : "Short Term Catheter 9F x 15cm"
  },
  {
    "code" : "8257",
    "display" : "Urine Reagent Test Strips"
  },
  {
    "code" : "8258",
    "display" : "Electrode, Non-stick 165mm"
  },
  {
    "code" : "8259",
    "display" : "Electrode, Non-stick 170mm"
  },
  {
    "code" : "8265",
    "display" : "Rocuronium Injection 100mg/10mL"
  },
  {
    "code" : "8305",
    "display" : "Slow Speed Round Burs No.18 S/Steel Tungsten Carbide"
  },
  {
    "code" : "8306",
    "display" : "Slow Speed Round Endo Burs No.16 S/Steel Tungsten Carbide"
  },
  {
    "code" : "8307",
    "display" : "High Speed Airotor S/S Tugesten Carbide Bur No.16"
  },
  {
    "code" : "8308",
    "display" : "High Speed Cutting Diamond Tapered Round End, Fine Length 2.1cm No.012"
  },
  {
    "code" : "8309",
    "display" : "High Speed Cutting Diamond Tapered Round End, Super Burs No.023"
  },
  {
    "code" : "8310",
    "display" : "High Speed Fine Diamond Finishing Burs No.12"
  },
  {
    "code" : "8311",
    "display" : "High Speed Fine Diamond Finishing Burs No.16 Tapered Shape"
  },
  {
    "code" : "8312",
    "display" : "High Speed Fine Diamond Finishing Burs No.12 Flame Shape"
  },
  {
    "code" : "8314",
    "display" : "High Speed Fine Diamond Finishing Burs No.23 Football Shape"
  },
  {
    "code" : "8315",
    "display" : "High Speed Fine Diamond Finishing Burs No.18 Egg Shape"
  },
  {
    "code" : "8316",
    "display" : "High Speed Fine Diamond Cutting Burs No.12 Cylindrical Shape"
  },
  {
    "code" : "8317",
    "display" : "Burs Tapered Acrylic (Bx of 5)"
  },
  {
    "code" : "834",
    "display" : "Tube Suction Yankas"
  },
  {
    "code" : "8343",
    "display" : "Endo Reamers Size 10 x 28mm"
  },
  {
    "code" : "8344",
    "display" : "Endodontic Spreader D11"
  },
  {
    "code" : "8345",
    "display" : "Endodontic Spreader D11T"
  },
  {
    "code" : "8347",
    "display" : "Draws Sheets Disposable"
  },
  {
    "code" : "836",
    "display" : "Tube Levin D/Ryles (Duodenal Catheter/Feeding Tube) 6FG Infant X-ray Detectable"
  },
  {
    "code" : "8361",
    "display" : "Pillow Case Disposable"
  },
  {
    "code" : "8362",
    "display" : "Bed Sheet Disposable"
  },
  {
    "code" : "8363",
    "display" : "Bibag for Fresenius 5008s (Sodium Bicarbonate for HD)"
  },
  {
    "code" : "8364",
    "display" : "Short Term Double Lumen 11.5FR (Vascath)"
  },
  {
    "code" : "8365",
    "display" : "Dressing Pad"
  },
  {
    "code" : "837",
    "display" : "Tube Levin D/Ryles (Duodenal Catheter/Feeding Tube) 8FG Infant X-ray Detectable"
  },
  {
    "code" : "8375",
    "display" : "Azithromycin Injection 500mg"
  },
  {
    "code" : "8379",
    "display" : "S/S Channel Retractor - Obwesesser 167cm"
  },
  {
    "code" : "838",
    "display" : "Tube Levin D/Ryles (Duodenal Catheter/Feeding Tube) 10FG Infant X-ray Detectable"
  },
  {
    "code" : "8380",
    "display" : "Harrington Sweetheart Retractor For Oral Surgery"
  },
  {
    "code" : "8383",
    "display" : "Aseculap Bowdler - Henry Retractor For Oral Surgery"
  },
  {
    "code" : "8384",
    "display" : "Sunction Tips - S/S Toncilar Sucker with Curved Tip 24cm Length for Oral Surgery"
  },
  {
    "code" : "8385",
    "display" : "Scalpel Blade Handle S/S 13cm"
  },
  {
    "code" : "8386",
    "display" : "Cleft Palate Mouth Gag Set For Oral Surgery"
  },
  {
    "code" : "8387",
    "display" : "Instrument Tray - S/S Without Lid - Length 32cm, Width 27cm, Height 5cm"
  },
  {
    "code" : "8388",
    "display" : "Malleable Check Retractor - S/S Wide, Length 18cm"
  },
  {
    "code" : "8389",
    "display" : "Malleable Check Retractor - S/S Narrow, Length 18cm"
  },
  {
    "code" : "8399",
    "display" : "Cotton Wool Absorbent 250g"
  },
  {
    "code" : "840",
    "display" : "Tube Kehrs Drainage (T-Tube) 10FG"
  },
  {
    "code" : "8400",
    "display" : "Cotton Wool Absorbent 200g"
  },
  {
    "code" : "8407",
    "display" : "Dressing Pad, 9cm x 12.7cm"
  },
  {
    "code" : "8408",
    "display" : "Dressing Pad, 10cm x 20cm"
  },
  {
    "code" : "8409",
    "display" : "Dressing Pad, 20cm x 20cm"
  },
  {
    "code" : "842",
    "display" : "Tube Kehrs Drainage (T-Tube) 12FG"
  },
  {
    "code" : "843",
    "display" : "Tube Kehrs Drainage (T-Tube) 14FG"
  },
  {
    "code" : "844",
    "display" : "Nasogastric Tube 8FG X-ray Detectable, Closed End"
  },
  {
    "code" : "8440",
    "display" : "Cot Mattress with Vinyl Cover 65 x 50cm"
  },
  {
    "code" : "8441",
    "display" : "Cot Mattress with Vinyl Cover 132 x 71cm"
  },
  {
    "code" : "8442",
    "display" : "Nitrile Gloves XL"
  },
  {
    "code" : "8459",
    "display" : "Gutta Percha Point Size Fine"
  },
  {
    "code" : "846",
    "display" : "Feeding Tube 10FG X-ray Detectable"
  },
  {
    "code" : "8460",
    "display" : "Paper Points Size Fine"
  },
  {
    "code" : "8461",
    "display" : "Rubber Dam Powder-Free Latex"
  },
  {
    "code" : "847",
    "display" : "Nasogastric Tube 12FG, X-ray Detectable"
  },
  {
    "code" : "8476",
    "display" : "Gauze Swab, Plain, Absorbent Cotton - 5cm x 5cm (8ply)"
  },
  {
    "code" : "8478",
    "display" : "Gauze Swab, Plain Absorbent Cotton - 7.5cm x 7.5cm (8ply)"
  },
  {
    "code" : "848",
    "display" : "Nasogastric Tube 14FG, X-ray Detectable"
  },
  {
    "code" : "8480",
    "display" : "Gauze Swab, Plain Absorbent Cotton - 10cm x 10cm (8ply)"
  },
  {
    "code" : "8484",
    "display" : "Elevator Dental Extraction Coupland Chiesel #3"
  },
  {
    "code" : "8485",
    "display" : "Elevator Root Convex Tip"
  },
  {
    "code" : "8486",
    "display" : "Elevator Luxation 3mm #46"
  },
  {
    "code" : "8487",
    "display" : "Bone File S/Steel Double Ended 16cm Length"
  },
  {
    "code" : "849",
    "display" : "Tube Levin D/Ryles (Duodenal Catheter/Feeding Tube) 16FG"
  },
  {
    "code" : "85",
    "display" : "Dapsone Tablets 50mg"
  },
  {
    "code" : "8512",
    "display" : "Composite L/C Kit - Complete Kit"
  },
  {
    "code" : "8514",
    "display" : "Paracetamol Injection 10mg/mL, 100mL"
  },
  {
    "code" : "8515",
    "display" : "Lamivudine/Zidovudine Dispersible Tablets 30mg/60mg"
  },
  {
    "code" : "852",
    "display" : "Nasogastric Tube 18FG"
  },
  {
    "code" : "8524",
    "display" : "Epoetin Beta Injection 5000 IU/0.3mL"
  },
  {
    "code" : "853",
    "display" : "Nasogastric Tube 20FG"
  },
  {
    "code" : "856",
    "display" : "Tubing Sheeting Drainage Corrugated 250 x 30mm Radio-opaque"
  },
  {
    "code" : "8579",
    "display" : "Tray Solid Waste (E2010)"
  },
  {
    "code" : "8580",
    "display" : "Caps Yellow"
  },
  {
    "code" : "8582",
    "display" : "HemoStat aPTT-EL (6 x 4mL)"
  },
  {
    "code" : "8587",
    "display" : "HemoStat Control Plasma Normal (6 x 1mL)"
  },
  {
    "code" : "8588",
    "display" : "HemoStat Control Plasma Abnormal (6 x 1mL)"
  },
  {
    "code" : "8589",
    "display" : "HemoStat Thromboplastin-SI (6 x 10mL)"
  },
  {
    "code" : "8591",
    "display" : "HumaClot Pro Cuvette Ring"
  },
  {
    "code" : "8593",
    "display" : "HumaClot Pro Wash Solution (5 x 15mL)"
  },
  {
    "code" : "8595",
    "display" : "HemoStat Calibrator (4 x 1mL)"
  },
  {
    "code" : "86",
    "display" : "Dapsone Tablets 100mg"
  },
  {
    "code" : "862",
    "display" : "Valley Lab Reusable Hands with Pencil"
  },
  {
    "code" : "8623",
    "display" : "Airvo Nasal Cannula Optiflow Junior OPT 316, Infant"
  },
  {
    "code" : "8626",
    "display" : "Airvo Nasal Cannula Optiflow Junior OPT 318, Paediatric"
  },
  {
    "code" : "8627",
    "display" : "Airvo Nasal Cannula Optiflow OPT 946, Large"
  },
  {
    "code" : "8628",
    "display" : "Airvo Nasal Cannula Optiflow OPT 942, Small"
  },
  {
    "code" : "8629",
    "display" : "Airvo Nasal Cannula Optiflow Junior OPT 314, Neonatal"
  },
  {
    "code" : "8630",
    "display" : "Airvo Nasal Cannula Optiflow OPT 944, Medium"
  },
  {
    "code" : "8631",
    "display" : "Airvo Tube and Chamber Kit"
  },
  {
    "code" : "864",
    "display" : "Valley Lab Reusable Paediatric 7510-25 (Diathermy Pads)"
  },
  {
    "code" : "8640",
    "display" : "Dextrose 5% Injection 100mL Bag"
  },
  {
    "code" : "8681",
    "display" : "Tracheostomy Tube, Cuffless Fenestrated (CFN) Size 3 - Shiley Brand"
  },
  {
    "code" : "8683",
    "display" : "Compatibility Tags"
  },
  {
    "code" : "8684",
    "display" : "A POS Stickers"
  },
  {
    "code" : "8685",
    "display" : "B POS Stickers"
  },
  {
    "code" : "8686",
    "display" : "AB POS Stickers"
  },
  {
    "code" : "8687",
    "display" : "O POS Stickers"
  },
  {
    "code" : "8688",
    "display" : "A NEG Stickers"
  },
  {
    "code" : "8689",
    "display" : "B NEG Stickers"
  },
  {
    "code" : "8690",
    "display" : "AB NEG Stickers"
  },
  {
    "code" : "8691",
    "display" : "O NEG Stickers"
  },
  {
    "code" : "8692",
    "display" : "Platelet Concentrate Stickers"
  },
  {
    "code" : "8693",
    "display" : "Fresh Frozen Plasma Stickers"
  },
  {
    "code" : "8694",
    "display" : "Cryoprecipitate Stickers"
  },
  {
    "code" : "8695",
    "display" : "Immediate Transfusion Stickers"
  },
  {
    "code" : "87",
    "display" : "Deferoxamine (Desferrioxamine) Injection 500mg/5mL"
  },
  {
    "code" : "874",
    "display" : "Wick for Spirit Lamp"
  },
  {
    "code" : "88",
    "display" : "Dexamethasone Tablets 500mcg"
  },
  {
    "code" : "881",
    "display" : "Hartmanns (Lactated Ringers) Solution Injection 1000mL Bag"
  },
  {
    "code" : "886",
    "display" : "Umbilical Cord Clamp Sterile (5cm Length of Serrated Teeth)"
  },
  {
    "code" : "888",
    "display" : "Blood Lancets, Autoinjectable, Retractable Safety Lancets"
  },
  {
    "code" : "89",
    "display" : "Dexamethasone Injection 4mg/mL (1mL)"
  },
  {
    "code" : "894",
    "display" : "Endotracheal Tube, Neonatal Size 2.5, Uncuffed X-ray Detectable"
  },
  {
    "code" : "895",
    "display" : "Endotracheal Tube, Neonatal Size 3, Uncuffed X-ray Detectable"
  },
  {
    "code" : "896",
    "display" : "Endotracheal Tube, Neonatal Size 3.5, Uncuffed X-ray Detectable, Vocal Guide"
  },
  {
    "code" : "898",
    "display" : "Gloves Surgical Sterile Latex Size 7 1/2 (Pair)"
  },
  {
    "code" : "899",
    "display" : "Gloves Surgical Sterile Latex Size 7 (Pair)"
  },
  {
    "code" : "90",
    "display" : "Diazepam Tablets 5mg"
  },
  {
    "code" : "900",
    "display" : "Y Type Peritoneal Dialysis Set"
  },
  {
    "code" : "90001",
    "display" : "Ledermix Cement"
  },
  {
    "code" : "90002",
    "display" : "Occlusal X-Ray Films"
  },
  {
    "code" : "90003",
    "display" : "Bitewing X-Ray Holders"
  },
  {
    "code" : "90004",
    "display" : "Acrylic Burs - Barrel S hape - Regular Cut 1060860 - 88A"
  },
  {
    "code" : "90005",
    "display" : "Acrylic Burs - Cone - 1009194 - 82T"
  },
  {
    "code" : "90006",
    "display" : "Acrylic Burs - Egg 1003349 - 52C"
  },
  {
    "code" : "90007",
    "display" : "Acrylic Burs - Taper - 1009680 - 84T"
  },
  {
    "code" : "90008",
    "display" : "Acrylic Burs - Flame - 1006856 - 61A"
  },
  {
    "code" : "90009",
    "display" : "Acrylic Burs - Flame - 1067866 - 51A"
  },
  {
    "code" : "90010",
    "display" : "Acrylic Burs - Pear - 1002154 - 53A"
  },
  {
    "code" : "90011",
    "display" : "Acrylic Burs - Taper Fissure - 1008571 - 31P"
  },
  {
    "code" : "90012",
    "display" : "Acrylic Burs - Super Coarse - Diameter 070 Length 14.7"
  },
  {
    "code" : "90013",
    "display" : "Acrylic Burs - Coarse Plain Cut - Diameter 060 Length 14.7"
  },
  {
    "code" : "90014",
    "display" : "Acrylic Burs - Fine Cross Cut - Diameter - 023 Length - 11.5"
  },
  {
    "code" : "90015",
    "display" : "Clear Acrylic powder cold cure (Ortho) 500grams"
  },
  {
    "code" : "90016",
    "display" : "Preformed Wax Bite Rims Pkts"
  },
  {
    "code" : "90017",
    "display" : "Finishing Strips - Metal (Dental)"
  },
  {
    "code" : "90018",
    "display" : "Finger Spreader L21mm No. 6"
  },
  {
    "code" : "90019",
    "display" : "Disposable Saliva Ejector"
  },
  {
    "code" : "90020",
    "display" : "K Files #15"
  },
  {
    "code" : "90021",
    "display" : "K Files #20"
  },
  {
    "code" : "90022",
    "display" : "K Files #25"
  },
  {
    "code" : "90023",
    "display" : "K Files #30"
  },
  {
    "code" : "90024",
    "display" : "K Files #40"
  },
  {
    "code" : "90025",
    "display" : "NO.579 Rubber Dam Frame"
  },
  {
    "code" : "90026",
    "display" : "Key Arbor Bands Coarse 3/4/100"
  },
  {
    "code" : "90027",
    "display" : "WHW Cold Cure Rapid Repair Powder 454G"
  },
  {
    "code" : "90028",
    "display" : "Semi-Quantitative Test Strips QuantofFx Peroxide 25"
  },
  {
    "code" : "90029",
    "display" : "Paedodontic Forceps  # 6"
  },
  {
    "code" : "90030",
    "display" : "Wire Cutter S/S WU 19 Weingart Utility"
  },
  {
    "code" : "90031",
    "display" : "SHM-BDS-HAEMO F2-C BASIC DRESSING PACK-HAEMO F2-C"
  },
  {
    "code" : "90032",
    "display" : "Elevator # 44 Straight"
  },
  {
    "code" : "90033",
    "display" : "Elevator Crier Long Blade Right"
  },
  {
    "code" : "90034",
    "display" : "Elevator Crier Long Blade Left"
  },
  {
    "code" : "90035",
    "display" : "MISC-ELEVATOR APICAL 80 CD"
  },
  {
    "code" : "90036",
    "display" : "MISC-ELEVATOR CRYER #25"
  },
  {
    "code" : "90037",
    "display" : "MISC-ELEVATOR CRYER #26"
  },
  {
    "code" : "90038",
    "display" : "MISC-LUXZTOR CURVED 3MM"
  },
  {
    "code" : "90039",
    "display" : "MISC-DECIDOUS UPPER FORCEP 76S"
  },
  {
    "code" : "90040",
    "display" : "DECIDOUS LOWER FORCEP #74N"
  },
  {
    "code" : "90041",
    "display" : "MISC-EAGLE BEAK FORCEP UPPER LEFT"
  },
  {
    "code" : "90042",
    "display" : "MISC-EAGLE BEAK LOWER FORCEP UNIVERSAL"
  },
  {
    "code" : "90043",
    "display" : "MISC-EXTRACTION FORCEP #5 1 A"
  },
  {
    "code" : "90044",
    "display" : "MISC-TWEEZER-S/S COLLEGE PLAIN STANDARD"
  },
  {
    "code" : "90045",
    "display" : "MISC-TWEEZER S/S ADSON"
  },
  {
    "code" : "90046",
    "display" : "MISC-TWEEZER S/S PLAIN LOCKING"
  },
  {
    "code" : "90047",
    "display" : "MISC-PROBE S/S 54 DOUBLE ENDED"
  },
  {
    "code" : "90048",
    "display" : "MISC-MEASURING PROBE CPITN C/COLOUR COATED"
  },
  {
    "code" : "90049",
    "display" : "MISC-BONE CURRETTE-S/S DOUBLE ENDED LUCAS 88"
  },
  {
    "code" : "90050",
    "display" : "MISC-BONE CURRETTE size 85"
  },
  {
    "code" : "90051",
    "display" : "MISC-DENTAL YELLOW STONE HYDROCAL YELLOW STONE 25KG"
  },
  {
    "code" : "90052",
    "display" : "MISC-EAGLE BEAK FORCEP UPPER RIGHT"
  },
  {
    "code" : "90053",
    "display" : "Acrylic Teeth - Uppoer Interior - Mould 49 Shade 1 M1"
  },
  {
    "code" : "90053A",
    "display" : "Acrylic Teeth - Uppoer Interior - Mould 49 Shade 2 M1"
  },
  {
    "code" : "90054",
    "display" : "Acrylic Teeth - Uppoer Interior - Mould 50 Shade 1 M1"
  },
  {
    "code" : "90054A",
    "display" : "Acrylic Teeth - Uppoer Interior - Mould 50 Shade 2 M1"
  },
  {
    "code" : "90055",
    "display" : "Acrylic Teeth - Upper Anterior M 43 2M1"
  },
  {
    "code" : "90055A",
    "display" : "Acrylic Teeth - Uppoer Interior - Mould 43 Shade 2 M1"
  },
  {
    "code" : "90056",
    "display" : "Acrylic Teeth - Lower Interior - Mould 40 Shade 1 M1"
  },
  {
    "code" : "90056A",
    "display" : "Acrylic Teeth - Lower Interior - Mould 40 Shade 2 M1"
  },
  {
    "code" : "90057",
    "display" : "Acrylic Teeth - Lower Interior - Mould 37 Shade 1 M1"
  },
  {
    "code" : "90057A",
    "display" : "Acrylic Teeth - Lower Interior - Mould 37 Shade 2 M1"
  },
  {
    "code" : "90058",
    "display" : "Acrylic Teeth - Lower Interior - Mould 33 Shade 1 M1"
  },
  {
    "code" : "90059",
    "display" : "CAT#785/11L Root Elevator winter Left"
  },
  {
    "code" : "90060",
    "display" : "CAT#785/11R Root Elevator winter right"
  },
  {
    "code" : "90061",
    "display" : "Langenbeck Retractor"
  },
  {
    "code" : "90062",
    "display" : "GIC capsules self cure shade A3.5"
  },
  {
    "code" : "90063",
    "display" : "Formatray powder self cure"
  },
  {
    "code" : "90065",
    "display" : "Reamers Endo 28mm No. 15"
  },
  {
    "code" : "90066",
    "display" : "Reamers Endo 28mm No. 30"
  },
  {
    "code" : "90067",
    "display" : "High Speed Cutting Tapered Cross Cut LN # 117"
  },
  {
    "code" : "90068",
    "display" : "Reamers Endo 25mm No. 90"
  },
  {
    "code" : "90069",
    "display" : "Diamond Bur TC Round coarse - 018"
  },
  {
    "code" : "90070",
    "display" : "Diamond Bur TC Round end - 018"
  },
  {
    "code" : "90071",
    "display" : "Absorbable Haemostatic Gelatin Sponge 10mmx15mmx10mm"
  },
  {
    "code" : "90072",
    "display" : "Straight Handpiece Surgical Bur Fissure Flat 31/04"
  },
  {
    "code" : "90073",
    "display" : "Straight Handpiece Surgical Bur FootBall"
  },
  {
    "code" : "90074",
    "display" : "Acrylic Teeth LP 2MI 29"
  },
  {
    "code" : "90075",
    "display" : "Acrylic Teeth LP 2MI 31"
  },
  {
    "code" : "90076",
    "display" : "Acrylic Teeth LP 2MI 33"
  },
  {
    "code" : "90077",
    "display" : "Acrylic Teeth LA 2MI 37"
  },
  {
    "code" : "90078",
    "display" : "Acrylic Teeth LA 1MI 37"
  },
  {
    "code" : "90079",
    "display" : "Acrylic Teeth LA 1MI 40"
  },
  {
    "code" : "90080",
    "display" : "Acrylic Teeth LA 2MI 33"
  },
  {
    "code" : "90081",
    "display" : "Acrylic Teeth UP 2MI 29"
  },
  {
    "code" : "90082",
    "display" : "Acrylic Teeth UP 2MI 31"
  },
  {
    "code" : "90083",
    "display" : "Acrylic Teeth UP 2MI 33"
  },
  {
    "code" : "90084",
    "display" : "Acrylic Teeth UA 2MI 46"
  },
  {
    "code" : "90085",
    "display" : "Acrylic Teeth UP 1MI 29"
  },
  {
    "code" : "90086",
    "display" : "Acrylic Teeth UP 1MI 31"
  },
  {
    "code" : "90087",
    "display" : "Acrylic Teeth UP 1MI 33"
  },
  {
    "code" : "90088",
    "display" : "Acrylic Teeth UA 2MI 43"
  },
  {
    "code" : "90089",
    "display" : "Acrylic Teeth UA 1MI 43"
  },
  {
    "code" : "90090",
    "display" : "Acrylic Teeth UA 2M1 49"
  },
  {
    "code" : "90091",
    "display" : "Acrylic Teeth UA 2M1 49"
  },
  {
    "code" : "90092",
    "display" : "Acrylic Teeth UA 2M1 50"
  },
  {
    "code" : "90093",
    "display" : "Acrylic Teeth UA 1M1 50"
  },
  {
    "code" : "90094",
    "display" : "Acrylic Teeth UA 1M1 46"
  },
  {
    "code" : "90095",
    "display" : "Acrylic Teeth UA 2MI T46"
  },
  {
    "code" : "90096",
    "display" : "Acrylic Teeth UA 1MI T46"
  },
  {
    "code" : "90097",
    "display" : "Hawe Finishing/Polishing Strips (1.9mm/3.0mm)"
  },
  {
    "code" : "90098",
    "display" : "Hawe Finishing/Polishing Strips (1.9mm/3.9mm) course"
  },
  {
    "code" : "90099",
    "display" : "Finish/Polish Strips (1.9mm/3.9mm) Fine"
  },
  {
    "code" : "90100",
    "display" : "Root Canal"
  },
  {
    "code" : "90101",
    "display" : "Elevator Root Lower Straight"
  },
  {
    "code" : "90102",
    "display" : "Elevator dental apical #26"
  },
  {
    "code" : "90103",
    "display" : "Rongeur 14cm"
  },
  {
    "code" : "90104",
    "display" : "ELEVATOR   APICAL #27"
  },
  {
    "code" : "90105",
    "display" : "ELEVATOR APICAL #28"
  },
  {
    "code" : "90106",
    "display" : "ELEVATOR APICAL 81CD"
  },
  {
    "code" : "90107",
    "display" : "ELEVATOR LUXATION 5MM"
  },
  {
    "code" : "90108",
    "display" : "Pointed Football Diamond Bur"
  },
  {
    "code" : "90109",
    "display" : "Small Round Surgical Bur"
  },
  {
    "code" : "90110",
    "display" : "Rounds burs - 10pos wave dentsal carbide straight handpiece"
  },
  {
    "code" : "90111",
    "display" : "Acrylic Burs (carbide burs) Tungsten - Waldent premium Acrylic trimming Bur H6"
  },
  {
    "code" : "90112",
    "display" : "Flat Fissure Burs - SBT Carbide bur straight flat fissure long sraight HP"
  },
  {
    "code" : "90113",
    "display" : "Expansion screws"
  },
  {
    "code" : "90114",
    "display" : "1/2 Round Wire"
  },
  {
    "code" : "90115",
    "display" : "Coil benders bird beak pliers"
  },
  {
    "code" : "90116",
    "display" : "Adam pliers orthodontics"
  },
  {
    "code" : "90117",
    "display" : "three prong orthodontic wires"
  },
  {
    "code" : "90118",
    "display" : "Lingual bar pliers"
  },
  {
    "code" : "90119",
    "display" : "I Bars"
  },
  {
    "code" : "90120",
    "display" : "Ball Retainer Clasps"
  },
  {
    "code" : "90121",
    "display" : "Pliers bird beak for heavier wire bending - 13.05cm"
  },
  {
    "code" : "90122",
    "display" : "Sikicone polishing burs"
  },
  {
    "code" : "90123",
    "display" : "Dentarum spray bottle for powder/liquid"
  },
  {
    "code" : "90124",
    "display" : "Pneumatic air chiesel"
  },
  {
    "code" : "90125",
    "display" : "Light cure machine dental tray curing machne"
  },
  {
    "code" : "90126",
    "display" : "Light cure material cavex"
  },
  {
    "code" : "90127",
    "display" : "C-Silicone lab putty"
  },
  {
    "code" : "90128",
    "display" : "C-Silicone catalyst-indurent gel activator 60ml"
  },
  {
    "code" : "90129",
    "display" : "Tooth clored acrylic vita shade cold cure acrylic resin powder/liquid"
  },
  {
    "code" : "90130",
    "display" : "Orthodontic powder-orthocryl dentarum polymethymethacylate 1000g"
  },
  {
    "code" : "90131",
    "display" : "Orth Liquid-dentarum orthocryl liquid methammeethyacrylate liquid monoer"
  },
  {
    "code" : "90132",
    "display" : "Polyvinylsilicine Light/Medium (PVS0 Impression material element light body VPS"
  },
  {
    "code" : "90134",
    "display" : "root elevator warwick james 2.2 Left"
  },
  {
    "code" : "90135",
    "display" : "Extraction Forcep 1 upper"
  },
  {
    "code" : "90150",
    "display" : "Elevator Apical 79CD"
  },
  {
    "code" : "90151",
    "display" : "Root elevator winter 12 Right (Short T)"
  },
  {
    "code" : "90152",
    "display" : "Root elevator Winter 12 Left (Short T)"
  },
  {
    "code" : "90153",
    "display" : "Pointed Football Diamond bur"
  },
  {
    "code" : "90154",
    "display" : "small round surgical bur"
  },
  {
    "code" : "90155",
    "display" : "Wire Hard #8"
  },
  {
    "code" : "90156",
    "display" : "Wire Hard #9"
  },
  {
    "code" : "90157",
    "display" : "Archbars Child s/s"
  },
  {
    "code" : "90158",
    "display" : "Alpha Bond"
  },
  {
    "code" : "90159",
    "display" : "Cryer elevator 44 small"
  },
  {
    "code" : "90160",
    "display" : "Acrylic Carbide Burs (Kit)"
  },
  {
    "code" : "90161",
    "display" : "Apexo 301 Elevator (Straight)"
  },
  {
    "code" : "90162",
    "display" : "Forcep 10S  (serrated)"
  },
  {
    "code" : "90173",
    "display" : "Scaler Tips 30K"
  },
  {
    "code" : "90174",
    "display" : "Scaler Tips 25K"
  },
  {
    "code" : "90175",
    "display" : "Lab Coats Long Sleeve Small"
  },
  {
    "code" : "90176",
    "display" : "Lab Coats Long SleeveMedium"
  },
  {
    "code" : "90177",
    "display" : "Lab Coats Long Sleeve  Large"
  },
  {
    "code" : "90178",
    "display" : "Lab Coats Long Sleeve XL"
  },
  {
    "code" : "90179",
    "display" : "Lab Coats Long Sleeve size 2XL"
  },
  {
    "code" : "90180",
    "display" : "Doctors Jacket Short Sleeve Small"
  },
  {
    "code" : "90181",
    "display" : "Doctors JacketShort Sleeve size Medium"
  },
  {
    "code" : "90182",
    "display" : "Doctors Jacket Short Sleeve size Large"
  },
  {
    "code" : "90183",
    "display" : "Doctors Jacket Short Sleeve size XL"
  },
  {
    "code" : "90184",
    "display" : "Doctors Jacket Short Sleeve size 2XL"
  },
  {
    "code" : "90185",
    "display" : "Contra Angle with Motor (4Holes)"
  },
  {
    "code" : "90186",
    "display" : "Straight Handpiece with Motor (4 Holes)"
  },
  {
    "code" : "90187",
    "display" : "Polishing Bar"
  },
  {
    "code" : "90188",
    "display" : "Handpiece Fast (4Holes)"
  },
  {
    "code" : "90189",
    "display" : "Agar Dental"
  },
  {
    "code" : "90190",
    "display" : "Hydro Flask"
  },
  {
    "code" : "90191",
    "display" : "Ortho Dispensers"
  },
  {
    "code" : "90192",
    "display" : "Dental Alginate, Colour Change Fast Set Powder (~500g Bag)"
  },
  {
    "code" : "90193",
    "display" : "Chlorhexidine (Mouthwash) 0.20%/(100) (EXTEMPORANEOUS)"
  },
  {
    "code" : "90196",
    "display" : "Felt Cones"
  },
  {
    "code" : "90197",
    "display" : "Burs Carbide Tapered Fissure Cross-Cutting"
  },
  {
    "code" : "90198",
    "display" : "Endodontic Stopper, Silicone"
  },
  {
    "code" : "90199",
    "display" : "Niti Shank Stainless Steel"
  },
  {
    "code" : "902",
    "display" : "Gloves Surgical Sterile Latex Size 8 1/2 (Pair)"
  },
  {
    "code" : "90200",
    "display" : "Gutta Percha Point No.60"
  },
  {
    "code" : "90201",
    "display" : "Finger Spreader 25mm No. 1"
  },
  {
    "code" : "90202",
    "display" : "Straight Handpiece Surgery Burs 1/023"
  },
  {
    "code" : "90203",
    "display" : "Rubber Dam U-Shaped 10 x 13cm"
  },
  {
    "code" : "90204",
    "display" : "Dental magnifying loupe with 4 lenses led light"
  },
  {
    "code" : "90205",
    "display" : "Hi Line XS Rosen Burr I D6.0mm"
  },
  {
    "code" : "90206",
    "display" : "Hi Line Rosen burr II H 6.0mm"
  },
  {
    "code" : "90207",
    "display" : "Hi Line XS Rosen Burr II D4.00mm"
  },
  {
    "code" : "90208",
    "display" : "Neuro Cutter 3.1mm (Hi Line XS) (GE 553R)"
  },
  {
    "code" : "90209",
    "display" : "Hi Line XS Disp Rosen Burr III D6.0mm (GE609SU)"
  },
  {
    "code" : "90210",
    "display" : "Hi Line XS Disp Rosen Burr III D1.8mm (GE603SU)"
  },
  {
    "code" : "90211",
    "display" : "Manipler AZ-35W Skinstapler (783100)"
  },
  {
    "code" : "90212",
    "display" : "Amalgam Capsules 3 Spill"
  },
  {
    "code" : "90213",
    "display" : "Fluoride Oral Rinse Bottle"
  },
  {
    "code" : "90214",
    "display" : "Short Root Elevator  Winter 12L"
  },
  {
    "code" : "90215",
    "display" : "Short Root Elevator  Winter 12R"
  },
  {
    "code" : "90216",
    "display" : "Knock Down Wheel 3x3x8"
  },
  {
    "code" : "90217",
    "display" : "Slow Hand Piece with Motor (4 Holes)"
  },
  {
    "code" : "90218",
    "display" : "Reamers L25. NO.80"
  },
  {
    "code" : "90219",
    "display" : "Etchant Liquid (37% Phosphoric Acid) 7mL / 1805"
  },
  {
    "code" : "90220",
    "display" : "Hourigan Periosteal #23 serrated"
  },
  {
    "code" : "90221",
    "display" : "Absorbent paper points size #55"
  },
  {
    "code" : "90222",
    "display" : "Diamond Egg Fine(HS) 018"
  },
  {
    "code" : "90223",
    "display" : "Acrylic Teeth - Lower Posterior 2m2 29"
  },
  {
    "code" : "90224",
    "display" : "Acrylic Teeth - Lower Posterior 2m2 31"
  },
  {
    "code" : "90225",
    "display" : "Acrylic Teeth - Lower Posterior 2m2 33"
  },
  {
    "code" : "90226",
    "display" : "Cold Cure Powder for Orthondontic"
  },
  {
    "code" : "90227",
    "display" : "Fox Plane Dental"
  },
  {
    "code" : "90228",
    "display" : "Hydraulic Press"
  },
  {
    "code" : "90229",
    "display" : "Polyvinyl Siloxane (PVS) Putty"
  },
  {
    "code" : "90230",
    "display" : "Co-pack periodontal dressing hard nand fast setting"
  },
  {
    "code" : "90231",
    "display" : "Hydro Flask"
  },
  {
    "code" : "90232",
    "display" : "Diamond bur egg oclussal fine (012)"
  },
  {
    "code" : "90233",
    "display" : "Dnigman mouthgag complete"
  },
  {
    "code" : "90234",
    "display" : "Splint material, thermoplastic splinting material - sheet 1/8 x 18\" x 24\""
  },
  {
    "code" : "90235",
    "display" : "Prosthetic suspension sleeve, gel, below the knee - size small"
  },
  {
    "code" : "90236",
    "display" : "Prosthetic suspension sleeve, gel, below the knee - size medium"
  },
  {
    "code" : "90237",
    "display" : "Prosthetic suspension sleeve, gel, below the knee - size large"
  },
  {
    "code" : "90238",
    "display" : "Prosthesis stump sock, size small"
  },
  {
    "code" : "90239",
    "display" : "Prosthesis stump sock, size medium"
  },
  {
    "code" : "90240",
    "display" : "Prosthesis stump sock, size large"
  },
  {
    "code" : "90241",
    "display" : "Crutch accessories, rubber tip, 22mm"
  },
  {
    "code" : "90242",
    "display" : "Prosthetic knee joint, above knee - 4 bar mechanical knee joint  (Adult)"
  },
  {
    "code" : "90243",
    "display" : "Tape, Hypoallergenic Microporous Adhesive Tape -12.7cm x 9m"
  },
  {
    "code" : "90244",
    "display" : "Dressing, Antimicrobial Dressings, Silver Coated - 10cm x 10cm"
  },
  {
    "code" : "90245",
    "display" : "Dressing, Antimicrobial Dressings, Silver Coated - 7cm x 7cm"
  },
  {
    "code" : "90246",
    "display" : "Dressing, Film, Transparent - 20cm x 10cm"
  },
  {
    "code" : "90247",
    "display" : "Dressing, Film, Transparent - 10cm x 10cm"
  },
  {
    "code" : "90248",
    "display" : "Dressing, Antimicrobial Dressings, Securement Dressing for PICC/CVC with CHG"
  },
  {
    "code" : "90249",
    "display" : "Dressing, Antimicrobial Dressings, Securement Dressing for IV with CHG"
  },
  {
    "code" : "90250",
    "display" : "Dressing, Alginate Dressing - 10cm x 10cm"
  },
  {
    "code" : "90251",
    "display" : "Dressing, Alginate Dressing - 10cm x 10cm"
  },
  {
    "code" : "90252",
    "display" : "Dressing, Paraffin Gauze (Tulle) - Roll"
  },
  {
    "code" : "90253",
    "display" : "Dressing, Paraffin Gauze (Tulle) - 10 cm x 10 cm"
  },
  {
    "code" : "90254",
    "display" : "Dressing, Paraffin Gauze (Tulle) - 10 cm x 20 cm"
  },
  {
    "code" : "90255",
    "display" : "Dressing, Composite 15.5cm X 8.5cm"
  },
  {
    "code" : "90256",
    "display" : "Dressing, Composite 10cm x 10cm"
  },
  {
    "code" : "90257",
    "display" : "Tape, Adhesive Non-Woven Fabric Tape - 2.5cm x 10m"
  },
  {
    "code" : "90258",
    "display" : "Tape, Adhesive Non-Woven Fabric Tape - 5cm x 10m"
  },
  {
    "code" : "90259",
    "display" : "Tape, Adhesive Non-Woven Fabric Tape - 10cm x 10m"
  },
  {
    "code" : "90260",
    "display" : "Wound Closure Strips, Adhesive Butterfly Wound Closure Strips"
  },
  {
    "code" : "90261",
    "display" : "Wound Closure Strips, Reinforced Strips - 3mm"
  },
  {
    "code" : "90262",
    "display" : "Wound Closure Strips, Reinforced Strips - 6mm"
  },
  {
    "code" : "90263",
    "display" : "Wound Closure Strips, Adhesive- 12mm x 100mm"
  },
  {
    "code" : "90264",
    "display" : "Dressing, Non-Woven Island Dressing - 4cm x 4cm"
  },
  {
    "code" : "90265",
    "display" : "Dressing, Non-Woven Island Dressing - 6cm x 6cm"
  },
  {
    "code" : "90266",
    "display" : "Dressing, Non-Woven Island Dressing - 8cm x 10cm"
  },
  {
    "code" : "90267",
    "display" : "Dressing Tape, Adhesive Non-Woven Fabric Tape - Roll"
  },
  {
    "code" : "90268",
    "display" : "Dressing Tape, Latex-Free Adhesive Tape - Roll"
  },
  {
    "code" : "90269",
    "display" : "Compression Hosiery, Compression Socks - 2 layers size L (Pair)"
  },
  {
    "code" : "90270",
    "display" : "Compression Hosiery, Compression Socks - 2 layers size XL (Pair)"
  },
  {
    "code" : "90271",
    "display" : "Compression Hosiery, Compression Socks - 2 layers size XXL (Pair)"
  },
  {
    "code" : "90272",
    "display" : "Casting, Fiberglass Splinting System - 10cm width Roll"
  },
  {
    "code" : "90273",
    "display" : "Casting, Fiberglass Splinting System - 5cm width Roll"
  },
  {
    "code" : "90276",
    "display" : "Operating Room Light, Portable"
  },
  {
    "code" : "90277",
    "display" : "Operating Room Light, Ceiling Mounted"
  },
  {
    "code" : "90278",
    "display" : "Darunavir with Ritonavir - Tab 800mg with 100mg ritonavir"
  },
  {
    "code" : "90279",
    "display" : "Tenofovir Disoproxil with Lamivudine - tab 300mg with 300mg lamivudine"
  },
  {
    "code" : "90280",
    "display" : "Dolutegravir - Dispersible Tab 10mg"
  },
  {
    "code" : "90281",
    "display" : "Lamivudine with tenofovir and efavirenz - tab 300mg/300mg/400mg"
  },
  {
    "code" : "90282",
    "display" : "Light cure trays for Prosthetic use"
  },
  {
    "code" : "90283",
    "display" : "Upper Anterior Teeth - 2M1 - T50"
  },
  {
    "code" : "90284",
    "display" : "Acrylic Teeth UA 1MI 46"
  },
  {
    "code" : "90285",
    "display" : "Acrylic Teeth LA 1MI 37"
  },
  {
    "code" : "90286",
    "display" : "Upper Anterior Teeth - 2M1 - T49"
  },
  {
    "code" : "90287",
    "display" : "Odontocem"
  },
  {
    "code" : "90288",
    "display" : "Perform Inkotherm 85 invkovac system Acrylic Resin Liquid"
  },
  {
    "code" : "90289",
    "display" : "Cold Cure Denture Base Material Probase Liquid"
  },
  {
    "code" : "90290",
    "display" : "Orthoplast cold curing Orthodontic Acrylic Resin Liquid"
  },
  {
    "code" : "90291",
    "display" : "Willis Cage for Dental Bite"
  },
  {
    "code" : "90292",
    "display" : "Suck Down Machine"
  },
  {
    "code" : "90293",
    "display" : "Triplex Syringe"
  },
  {
    "code" : "903",
    "display" : "Syringe Disposable 50mL"
  },
  {
    "code" : "904",
    "display" : "Gloves Surgical Sterile Latex Size 8 (Pair)"
  },
  {
    "code" : "905",
    "display" : "Handle for Surgical Blades BP No.3"
  },
  {
    "code" : "907",
    "display" : "Handle for Surgical Blades BP No.4"
  },
  {
    "code" : "91",
    "display" : "Diazepam Injection 10mg/2mL"
  },
  {
    "code" : "910",
    "display" : "Catheter Suction Sterile PVC 5FG Fingertip Control"
  },
  {
    "code" : "911",
    "display" : "Catheter Suction Sterile PVC 6FG Fingertip Control"
  },
  {
    "code" : "912",
    "display" : "Catheter Suction Sterile PVC 8FG Fingertip Control"
  },
  {
    "code" : "915",
    "display" : "Suture, Nylon Monofilament 2 45cm, 77mm Rev Cut Three Eight"
  },
  {
    "code" : "921",
    "display" : "Suture, Nylon Monofilament 2/0 75cm, 39mm Rev Cut Three Eight"
  },
  {
    "code" : "922",
    "display" : "Glycine Injection 1.5% 3000mL Bag"
  },
  {
    "code" : "925",
    "display" : "Suture, Nylon Monofilament 3/0 45cm, 24mm Rev Cut Three Eight"
  },
  {
    "code" : "927",
    "display" : "Suture, Nylon Monofilament 3/0 75cm, 39mm Rev Cut Three Eight"
  },
  {
    "code" : "93",
    "display" : "Digoxin Elixir 50mcg/mL"
  },
  {
    "code" : "933",
    "display" : "Suture, Nylon Monofilament 6/0 45cm, 12mm Rev Cut Three Eight"
  },
  {
    "code" : "937",
    "display" : "Suture, Nylon Monofilament 10/0 15cm, 5.5mm Lancet pt Modifile"
  },
  {
    "code" : "94",
    "display" : "Digoxin Tablets 62.5mcg"
  },
  {
    "code" : "948",
    "display" : "Catheter Umbilical 4fg"
  },
  {
    "code" : "95",
    "display" : "Digoxin Tablets 250mcg"
  },
  {
    "code" : "950",
    "display" : "Blood Administration Set 20 Drops/mL with Filter, Length 180cm with Swivel Lock"
  },
  {
    "code" : "954",
    "display" : "Lilly Cups 30mL with Lid"
  },
  {
    "code" : "96",
    "display" : "Digoxin Injection 500mcg/2mL"
  },
  {
    "code" : "961",
    "display" : "IV Solution Giving Set (Plain) 20 Drops/mL, Latex-Free, Sterile EO Non-Pyrogenic"
  },
  {
    "code" : "964",
    "display" : "IV Giving Set, Adult 20 Drops/mL Luer Lock, 150mL Chamber"
  },
  {
    "code" : "965",
    "display" : "Suture, Glyconate Monofilament 3/0 67cm, 26mm Rev Cut Half"
  },
  {
    "code" : "966",
    "display" : "Spatula Wooden"
  },
  {
    "code" : "968",
    "display" : "Suture, Polyglycolate Monofilament 4/0 67cm, 26mm Rev Cut Half"
  },
  {
    "code" : "97",
    "display" : "Droperidol Injection 5mg/2mL"
  },
  {
    "code" : "970",
    "display" : "Suture, Polyglycolate Monofilament 5/0 67cm, 20mm Rev Cut Half"
  },
  {
    "code" : "973",
    "display" : "Suture, Polyglycolic Acid Coated 1 70cm, 27mm Taper pt Half Circle"
  },
  {
    "code" : "975",
    "display" : "Suture, Polyglycolic Acid Coated 1 90cm, 37mm Taper pt Half Circle"
  },
  {
    "code" : "976",
    "display" : "Suture, Polyglycolic Acid Coated 1 90cm, 40mm Taper pt Half Circle"
  },
  {
    "code" : "978",
    "display" : "Suture, Polyglycolic Acid Coated 0 90cm, 37mm Taper pt Half Circle"
  },
  {
    "code" : "979",
    "display" : "Newsprint Sheets"
  },
  {
    "code" : "983",
    "display" : "Suture, Polyglycolic Acid Coated 2/0 1.35m without Needle"
  },
  {
    "code" : "984",
    "display" : "Thermal Paper K65HM-CE"
  },
  {
    "code" : "985",
    "display" : "Suture, Polyglycolic Acid Coated 2/0 75cm (Undyed) 26mm Tape"
  },
  {
    "code" : "987",
    "display" : "Foetal Monitor Chart Paper (Corometrics 145-4483BA0 Americ)"
  },
  {
    "code" : "989",
    "display" : "Endotracheal Tube Size 6.5, Cuffed Hi Vol/Low Press X-ray Detectable, Normal"
  },
  {
    "code" : "99",
    "display" : "Dobutamine Injection 250mg/20mL"
  },
  {
    "code" : "990",
    "display" : "Suture, Polyglycolic Acid Coated 3/0 67cm 24mm Reverse Cut Three"
  },
  {
    "code" : "991",
    "display" : "Endotracheal Tube Size 7, Cuffed Hi Vol/Low Press X-ray Detectable, Normal"
  },
  {
    "code" : "992",
    "display" : "Endotracheal Tube Size 7.5, Cuffed Hi Vol/Low Press X-ray Detectable, Normal"
  },
  {
    "code" : "993",
    "display" : "Endotracheal Tube Size 8, Cuffed Hi Vol/Low Press X-ray Detectable, Normal"
  },
  {
    "code" : "995",
    "display" : "Suture, Polyglycolic Acid Coated 3/0 75cm 26mm Taper pt Half Circle"
  },
  {
    "code" : "997",
    "display" : "Needle, Disposable Sterile 21G x 40mm"
  },
  {
    "code" : "999",
    "display" : "Pessary Ring, Small 50mm"
  },
  {
    "code" : "EXTEMP-064",
    "display" : "Sodium Hypochlorite 6%"
  },
  {
    "code" : "EXTEMP-065",
    "display" : "Sodium Hypochlorite (Milton) 1%"
  },
  {
    "code" : "EXTEMP-067",
    "display" : "Sodium Chloride 0.9% for dressing"
  },
  {
    "code" : "EXTEMP-068",
    "display" : "SVM 70% (EXTEMPORANEOUS)"
  },
  {
    "code" : "EXTEMP-071",
    "display" : "Propranolol Suspension 1mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "EXTEMP-072",
    "display" : "Phenobarbital (Phenobarbitone) Suspension 6mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "EXTEMP-073",
    "display" : "Enalapril Suspension 5mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "EXTEMP-074",
    "display" : "Lamivudine/Zidovudine Suspension (90mg/2.5mL) (EXTEMPORANEOUS)"
  },
  {
    "code" : "EXTEMP-075",
    "display" : "SVM 70% (Colorless) 4L"
  },
  {
    "code" : "EXTEMP-076",
    "display" : "Omeprazole Suspension 10mg/ml (EXTEMPORANEOUS)"
  },
  {
    "code" : "EXTEMP-077",
    "display" : "Metoprolol Suspension 10mg/mL (EXTEMPORANEOUS)"
  },
  {
    "code" : "EXTEMP-078",
    "display" : "Compuond Hydroxybenzoate Solution (Diluted)"
  },
  {
    "code" : "NS00001",
    "display" : "Bulb for Graduated Pipette"
  },
  {
    "code" : "NS00002",
    "display" : "Capillary tubes (2ul)"
  },
  {
    "code" : "NS00003",
    "display" : "Clips to hold TLC plate in TLC spray box"
  },
  {
    "code" : "NS00004",
    "display" : "Filter paper"
  },
  {
    "code" : "NS00005",
    "display" : "Glass Rod"
  },
  {
    "code" : "NS00006",
    "display" : "Graduated Pipette 10ml"
  },
  {
    "code" : "NS00007",
    "display" : "Graduated Pipette 10ml"
  },
  {
    "code" : "NS00008",
    "display" : "Graduated Pipette 1ml"
  },
  {
    "code" : "NS00009",
    "display" : "Graduated Pipette 25ml"
  },
  {
    "code" : "NS00010",
    "display" : "Graduated Pipette 5ml"
  },
  {
    "code" : "NS00011",
    "display" : "Gullotine"
  },
  {
    "code" : "NS00012",
    "display" : "Hair dryer (with cool air & heat)"
  },
  {
    "code" : "NS00013",
    "display" : "Metal spatula"
  },
  {
    "code" : "NS00014",
    "display" : "Safety Glass"
  },
  {
    "code" : "NS00015",
    "display" : "Safety Gloves"
  },
  {
    "code" : "NS00016",
    "display" : "Spray bottle plastic"
  },
  {
    "code" : "NS00017",
    "display" : "TLC plates -silica gel 60 TLC plate"
  },
  {
    "code" : "NS00018",
    "display" : "TLC spray box"
  },
  {
    "code" : "NS00019",
    "display" : "TLC Tank (Large)"
  },
  {
    "code" : "NS00020",
    "display" : "TLC Tank (Small)"
  },
  {
    "code" : "NS00021",
    "display" : "Volumetric flask 100ml"
  },
  {
    "code" : "NS00022",
    "display" : "Volumetric flask 10ml"
  },
  {
    "code" : "NS00023",
    "display" : "Volumetric flask 20ml"
  },
  {
    "code" : "NS00024",
    "display" : "Volumetric flask 25ml"
  },
  {
    "code" : "NS00025",
    "display" : "Volumetric flask 50ml"
  },
  {
    "code" : "NS00026",
    "display" : "Weighing paper"
  },
  {
    "code" : "NS00027",
    "display" : "Mobile measuring mat for babies and toddlers."
  },
  {
    "code" : "NS00028",
    "display" : "Body Composition Analyser"
  },
  {
    "code" : "NS00029",
    "display" : "Ergonomic circumference measuring tape with extra Waist-To-Hip-Ratio calculator"
  },
  {
    "code" : "NS00030",
    "display" : "Heavy duty Backpack"
  },
  {
    "code" : "NS00031",
    "display" : "Backpack"
  },
  {
    "code" : "NS00032",
    "display" : "Infant MUAC"
  },
  {
    "code" : "NS00033",
    "display" : "Adult MUAC"
  },
  {
    "code" : "NS00034",
    "display" : "Skinfold Caliper"
  },
  {
    "code" : "NS00035",
    "display" : "HemoCue Hb 301 System Kit"
  },
  {
    "code" : "NS00036",
    "display" : "Microcuvettes for Hemocue"
  },
  {
    "code" : "NS00037",
    "display" : "Hemocue Analyser cleaner"
  },
  {
    "code" : "NS00038",
    "display" : "Sharps Container"
  },
  {
    "code" : "NS00039",
    "display" : "Measuring food scale"
  },
  {
    "code" : "NS00040",
    "display" : "Measuring cups and spoons"
  },
  {
    "code" : "NS00041",
    "display" : "Acetic acid 96%"
  },
  {
    "code" : "NS00042",
    "display" : "Ammonia solution 25%"
  },
  {
    "code" : "NS00043",
    "display" : "Ammonium Hydroxide solution"
  },
  {
    "code" : "NS00044",
    "display" : "Diethylene glycol"
  },
  {
    "code" : "NS00045",
    "display" : "Distilled Water"
  },
  {
    "code" : "NS00046",
    "display" : "Ethyl acetate"
  },
  {
    "code" : "NS00047",
    "display" : "Ethylene glycol"
  },
  {
    "code" : "NS00048",
    "display" : "Magnesium Chloride"
  },
  {
    "code" : "NS00049",
    "display" : "Potassium Permanganate"
  },
  {
    "code" : "NS00050",
    "display" : "Sodium Carbonate"
  },
  {
    "code" : "NS00051",
    "display" : "Sodium chloride 500g"
  },
  {
    "code" : "NS00052",
    "display" : "Sodium Hydroxide"
  },
  {
    "code" : "NS00053",
    "display" : "Sulfuric acid 95-97%"
  },
  {
    "code" : "NS00054",
    "display" : "Toluene"
  },
  {
    "code" : "NS00055",
    "display" : "Beaker 100ml"
  },
  {
    "code" : "NS00056",
    "display" : "Beaker 250ml"
  },
  {
    "code" : "NS00057",
    "display" : "Beaker 25ml"
  },
  {
    "code" : "NS00058",
    "display" : "Benchkote (or similar, to protect box)"
  },
  {
    "code" : "NS00059",
    "display" : "Waiting Chair"
  },
  {
    "code" : "SP123456",
    "display" : "SP Paracetamal 100mg"
  },
  {
    "code" : "SPTest1",
    "display" : "SPtest1_Drug1"
  },
  {
    "code" : "TEMP-01",
    "display" : "SOFT INJECTION"
  },
  {
    "code" : "TEMP-06",
    "display" : "Kit Replacement Head Case"
  },
  {
    "code" : "TEMP-10",
    "display" : "Bioline HIV Syphilis Duo"
  },
  {
    "code" : "TEMP-11",
    "display" : "Alere EDTA Capillary tubes"
  },
  {
    "code" : "TEMP-194",
    "display" : "HI LINE XS DISP PIN POINT CUT II D1.0 (GE521SU)"
  },
  {
    "code" : "TEMP-228",
    "display" : "Bed Side Screen"
  },
  {
    "code" : "TEMP-229",
    "display" : "Blanket Body Warming"
  },
  {
    "code" : "TEMP-234",
    "display" : "Cloth Tape 50mm x 25m Green"
  },
  {
    "code" : "TEMP-261",
    "display" : "Gumboots Size 10"
  },
  {
    "code" : "TEMP-262",
    "display" : "Gumboots Size 11"
  },
  {
    "code" : "TEMP-263",
    "display" : "Gumboots Size 12"
  },
  {
    "code" : "TEMP-264",
    "display" : "Gumboots Size 13"
  },
  {
    "code" : "TEMP-265",
    "display" : "Gumboots Size 8"
  },
  {
    "code" : "TEMP-266",
    "display" : "Gumboots Size 9"
  },
  {
    "code" : "TEMP-270",
    "display" : "Head Protection Gear"
  },
  {
    "code" : "TEMP-273",
    "display" : "Medigine 10"
  },
  {
    "code" : "TEMP-274",
    "display" : "Medigine 20"
  },
  {
    "code" : "TEMP-275",
    "display" : "Mop Bucket"
  },
  {
    "code" : "TEMP-276",
    "display" : "Mop Handle"
  },
  {
    "code" : "TEMP-277",
    "display" : "Mop Head"
  },
  {
    "code" : "TEMP-278",
    "display" : "Notice Board Moveable"
  },
  {
    "code" : "TEMP-279",
    "display" : "Paddle Bin"
  },
  {
    "code" : "TEMP-281",
    "display" : "Pants Size 44"
  },
  {
    "code" : "TEMP-282",
    "display" : "Pants Size 46"
  },
  {
    "code" : "TEMP-283",
    "display" : "Pants Size 48"
  },
  {
    "code" : "TEMP-285",
    "display" : "Pillow"
  },
  {
    "code" : "TEMP-287",
    "display" : "Rain Coat Small"
  },
  {
    "code" : "TEMP-288",
    "display" : "Rain Coat Large"
  },
  {
    "code" : "TEMP-289",
    "display" : "Rain Coat Medium"
  },
  {
    "code" : "TEMP-290",
    "display" : "Rain Coat XL"
  },
  {
    "code" : "TEMP-291",
    "display" : "Rain Coat 2XL"
  },
  {
    "code" : "TEMP-292",
    "display" : "Safety Helmet"
  },
  {
    "code" : "TEMP-293",
    "display" : "Waste Bin Schaefer with Wheel, Green 120L"
  },
  {
    "code" : "TEMP-294",
    "display" : "Scrub Jacket XL"
  },
  {
    "code" : "TEMP-295",
    "display" : "Scrub Jacket Small"
  },
  {
    "code" : "TEMP-296",
    "display" : "Scrub Top 2XL"
  },
  {
    "code" : "TEMP-297",
    "display" : "Scrub Top 3XL"
  },
  {
    "code" : "TEMP-298",
    "display" : "Scrub Top 4XL"
  },
  {
    "code" : "TEMP-299",
    "display" : "Scrub Top XL"
  },
  {
    "code" : "TEMP-300",
    "display" : "Scrubbing Brush"
  },
  {
    "code" : "TEMP-301",
    "display" : "Sharps Container, 17L"
  },
  {
    "code" : "TEMP-303",
    "display" : "Stretcher"
  },
  {
    "code" : "TEMP-308",
    "display" : "Tent 6-Person"
  },
  {
    "code" : "TEMP-309",
    "display" : "Thermal Gun"
  },
  {
    "code" : "TEMP-310",
    "display" : "Thermal Gun Battery"
  },
  {
    "code" : "TEMP-312",
    "display" : "Towel Dispenser"
  },
  {
    "code" : "TEMP-315",
    "display" : "Umbrella"
  },
  {
    "code" : "TEMP-317",
    "display" : "Windscreen with Accessories"
  },
  {
    "code" : "TEMP-318",
    "display" : "Table Wooden"
  },
  {
    "code" : "TEMP-336",
    "display" : "HUMID-VENT 2S"
  },
  {
    "code" : "TEMP-337",
    "display" : "HUMID-VENT FILTER"
  },
  {
    "code" : "TEMP-338",
    "display" : "HUMID-VENT FILTER PEDI"
  },
  {
    "code" : "TEMP-339",
    "display" : "HUMID-VENT"
  },
  {
    "code" : "TEMP-340",
    "display" : "HUMID-VENT 1"
  },
  {
    "code" : "TEMP-341",
    "display" : "AIR LIFE FILTER"
  },
  {
    "code" : "TEMP-344",
    "display" : "SILICONE TRAYS 60CMX40X5CM"
  },
  {
    "code" : "TEMP-374",
    "display" : "Encove 703 Radio MP3 and Recorder"
  },
  {
    "code" : "TEMP-375",
    "display" : "Hand Sanitizer Stand"
  },
  {
    "code" : "TEMP-382",
    "display" : "Tent 72m"
  },
  {
    "code" : "TEMP-383",
    "display" : "Tent 42m"
  },
  {
    "code" : "TEMP-385",
    "display" : "Tent 48m"
  },
  {
    "code" : "TEMP-386",
    "display" : "Ice Box"
  },
  {
    "code" : "TEMP-387",
    "display" : "Reflector S"
  },
  {
    "code" : "TEMP-388",
    "display" : "Reflector M"
  },
  {
    "code" : "TEMP-389",
    "display" : "Reflector L"
  },
  {
    "code" : "TEMP-390",
    "display" : "Reflector XL"
  },
  {
    "code" : "TEMP-391",
    "display" : "Reflector 2XL"
  },
  {
    "code" : "TEMP-392",
    "display" : "Bathroom Scale"
  },
  {
    "code" : "TEMP-437",
    "display" : "ULTRA-LOW TEMPERATURE FREEZER (-30 DEG C)"
  },
  {
    "code" : "TEMP-438",
    "display" : "ULTRA-LOW TEMPERATURE FREEZER (-80 DEG C)"
  },
  {
    "code" : "TEMP-441",
    "display" : "Hand Gel 50ml"
  },
  {
    "code" : "TEMP-464",
    "display" : "USB flash drive for backups"
  },
  {
    "code" : "TEMP-489",
    "display" : "JACKET L"
  },
  {
    "code" : "TEMP-490",
    "display" : "JACKET XL"
  },
  {
    "code" : "TEMP-491",
    "display" : "JACKET M"
  },
  {
    "code" : "TEMP-492",
    "display" : "JACKET 2XL"
  },
  {
    "code" : "TEMP-493",
    "display" : "JACKET 3XL"
  },
  {
    "code" : "TEMP-494",
    "display" : "JACKET 4XL"
  },
  {
    "code" : "TEMP-495",
    "display" : "VESTIBULE SHELTER"
  },
  {
    "code" : "TEMP-506",
    "display" : "PORTABLE AIR CONDITION"
  },
  {
    "code" : "TEMP-507",
    "display" : "PLUTONE A25MM"
  },
  {
    "code" : "TEMP-508",
    "display" : "PRO NON PERCOLATING HOSE"
  },
  {
    "code" : "TEMP-509",
    "display" : "LEAD WIRE"
  },
  {
    "code" : "TEMP-510",
    "display" : "GREY HOSE FOR TANK_43MT"
  },
  {
    "code" : "TEMP-511",
    "display" : "SINK"
  },
  {
    "code" : "TEMP-512",
    "display" : "Military Bed Stretcher"
  },
  {
    "code" : "TEMP-513",
    "display" : "Water Bladder 5,000ltrs"
  },
  {
    "code" : "TEMP-514",
    "display" : "Hose & Nob (Nossel and metre)"
  },
  {
    "code" : "TEMP-515",
    "display" : "Hose & Fitting (Container)"
  },
  {
    "code" : "TEMP-516",
    "display" : "Fitting & Parts (Container)"
  },
  {
    "code" : "TEMP-517",
    "display" : "Air-Conditioning Outlet Hose"
  },
  {
    "code" : "TEMP-518",
    "display" : "Portable Sink (Blue)"
  },
  {
    "code" : "TEMP-519",
    "display" : "Pipe Fittings (parts)"
  },
  {
    "code" : "TEMP-520",
    "display" : "Hose Fittings (parts)"
  },
  {
    "code" : "TEMP-521",
    "display" : "Hercules Polyrope 12mm"
  },
  {
    "code" : "TEMP-522",
    "display" : "Pressure Washer (Water Blaster)"
  },
  {
    "code" : "TEMP-523",
    "display" : "Pants Size 42"
  },
  {
    "code" : "TEMP-524",
    "display" : "Pants Size 40"
  },
  {
    "code" : "TEMP-525",
    "display" : "Pants Size 20"
  },
  {
    "code" : "TEMP-526",
    "display" : "Pants Size 24"
  },
  {
    "code" : "TEMP-527",
    "display" : "Pants Size 22"
  },
  {
    "code" : "TEMP-528",
    "display" : "Pants Size 26"
  },
  {
    "code" : "TEMP-529",
    "display" : "Pants Size 30"
  },
  {
    "code" : "TEMP-530",
    "display" : "Pants Size 32"
  },
  {
    "code" : "TEMP-531",
    "display" : "Pants Size 34"
  },
  {
    "code" : "TEMP-532",
    "display" : "Pants Size 36"
  },
  {
    "code" : "TEMP-533",
    "display" : "Pants Size 12"
  },
  {
    "code" : "TEMP-534",
    "display" : "Pants Size 14"
  },
  {
    "code" : "TEMP-535",
    "display" : "Pants Size 16"
  },
  {
    "code" : "TEMP-536",
    "display" : "Pants Size 18"
  },
  {
    "code" : "TEMP-537",
    "display" : "Spades Assorted"
  },
  {
    "code" : "TEMP-538",
    "display" : "Fork"
  },
  {
    "code" : "TEMP-539",
    "display" : "Axe with Wooden Handle"
  },
  {
    "code" : "TEMP-540",
    "display" : "Emergency Backpacks"
  },
  {
    "code" : "TEMP-541",
    "display" : "Aquifer 360 waterpump pressure (sets)"
  },
  {
    "code" : "TEMP-542",
    "display" : "Hose Kit 20\" (sets)"
  },
  {
    "code" : "TEMP-543",
    "display" : "Lifestraw Filter"
  },
  {
    "code" : "TEMP-544",
    "display" : "Air-Conditioning hot air outlet hose"
  },
  {
    "code" : "TEMP-545",
    "display" : "Water Checker (Chemical Bio)"
  },
  {
    "code" : "TEMP-546",
    "display" : "Shower Water Pump"
  },
  {
    "code" : "TEMP-547",
    "display" : "Matrix Water Filter - Grey"
  },
  {
    "code" : "TEMP-548",
    "display" : "Hydronix Water Tech - White"
  },
  {
    "code" : "TEMP-549",
    "display" : "Generator Water Pump"
  },
  {
    "code" : "TEMP-550",
    "display" : "Equate (Fresh & Clean soap)"
  },
  {
    "code" : "TEMP-551",
    "display" : "Hydronix Sediment Depth Filter 45\""
  },
  {
    "code" : "TEMP-552",
    "display" : "Matrix Green Water Filtration Innovation"
  },
  {
    "code" : "TEMP-553",
    "display" : "Hose with Whale Joint"
  },
  {
    "code" : "TEMP-554",
    "display" : "Hose with 5 valve meter"
  },
  {
    "code" : "TEMP-555",
    "display" : "Pro-Fire Hose"
  },
  {
    "code" : "TEMP-556",
    "display" : "Sink with stand (Blue Cont)"
  },
  {
    "code" : "TEMP-557",
    "display" : "Blue Hose Pipe"
  },
  {
    "code" : "TEMP-652",
    "display" : "HAND SOAP 25L"
  },
  {
    "code" : "TEMP-653",
    "display" : "HAND SOAP 20L"
  },
  {
    "code" : "TEMP-654",
    "display" : "HAND SOAP 10L"
  },
  {
    "code" : "TEMP-662",
    "display" : "DENTAL CHAIR UNIT COMPLETE"
  },
  {
    "code" : "TEMP-664",
    "display" : "POP UP TENT"
  },
  {
    "code" : "TEMP-691",
    "display" : "HAND SOAP 5L"
  },
  {
    "code" : "TEMP-733",
    "display" : "Hand Sanitizers - 125mL"
  },
  {
    "code" : "TEMP-766",
    "display" : "Lopinavir and Ritonavir Oral Pellets 40mg/10mg"
  },
  {
    "code" : "TEMP-769",
    "display" : "Polyfusion Vented Set (IV Fluid Infuson set with airvent)"
  },
  {
    "code" : "TEMP-782",
    "display" : "Bortezomib Injection 3.5mg"
  },
  {
    "code" : "TEMP-783",
    "display" : "Lenalidomide Capsules 25mg"
  },
  {
    "code" : "TEMP-793",
    "display" : "Dangerous Drugs (DD) Form 1 (HE 414) Book"
  },
  {
    "code" : "TEMP-794",
    "display" : "Requisition for Dangerous Drugs (DD) Form 2 (HE984A) Book"
  },
  {
    "code" : "TEMP-795",
    "display" : "Dangerous Drugs (DD) Form 5 (HE 904) Book"
  },
  {
    "code" : "TEMP-796",
    "display" : "Dispensary Order (HE 402) Book"
  },
  {
    "code" : "TEMP-797",
    "display" : "Metoprolol Injection 5mg/ml"
  },
  {
    "code" : "TEMP-807",
    "display" : "Shaving Gear"
  },
  {
    "code" : "TEMP-809",
    "display" : "Oral Rehydration Salt Sachet (DONATED)"
  },
  {
    "code" : "TEMP-811",
    "display" : "Sildenafil Citrate 50mg"
  },
  {
    "code" : "TEMP-812",
    "display" : "Chlorhexidine Gluconate Solution 20% (200mL)"
  },
  {
    "code" : "TEMP-814",
    "display" : "Multivitamin (Containing Vitamin A 800 I.U)"
  },
  {
    "code" : "TEMP-815",
    "display" : "Womens Prenatal Multiple Micronutrient Supplement"
  },
  {
    "code" : "TEMP-823",
    "display" : "Oseltamivir Phosphate Elixir 6mg/ml"
  },
  {
    "code" : "TEMP-824",
    "display" : "Pantoprazole 40mg/Domperidone 10mg"
  },
  {
    "code" : "TEMP-825",
    "display" : "Salbutomol Sulfate, Bromhexine Hydrochloride, Guaifenesin & Menthol Syrup 100ml"
  },
  {
    "code" : "TEMP-830",
    "display" : "Sildenafil Citrate Tablets 100mg"
  },
  {
    "code" : "TEMP-833",
    "display" : "Olanzapine 5mg"
  },
  {
    "code" : "TEMP-835",
    "display" : "Terbinafine Hydrochloride Cream 1%w/w 15g"
  },
  {
    "code" : "Test1020",
    "display" : "testdrugname"
  },
  {
    "code" : "Test10202",
    "display" : "testdrugname1"
  },
  {
    "code" : "Test102023",
    "display" : "testdrugname1"
  },
  {
    "code" : "Test1020235",
    "display" : "testdrugname11"
  },
  {
    "code" : "Test1020275",
    "display" : "testdrugname551"
  },
  {
    "code" : "Test1045",
    "display" : "testdrugname4551"
  },
  {
    "code" : "Testing10345",
    "display" : "test_ppcemol"
  },
  {
    "code" : "Testing1045",
    "display" : "test_drugname4551"
  },
  {
    "code" : "VERF 10",
    "display" : "CARESCAPE R860 INSPIRATORY"
  },
  {
    "code" : "VERF 11",
    "display" : "SAFETY GUARD (FILTER GE)"
  },
  {
    "code" : "VERF 12",
    "display" : "ADHESIVE BANDAGE SPRAY"
  },
  {
    "code" : "VERF 13",
    "display" : "SUTURE 1 90CM HR37 (C0068553N1)"
  },
  {
    "code" : "VERF 14",
    "display" : "SUTURE 50CM 2.0 DS76 (C0932650)"
  },
  {
    "code" : "VERF 15",
    "display" : "LATEX EXAMINATION GLOVES (SMALL)"
  },
  {
    "code" : "VERF 16",
    "display" : "RADIO PAQUE STRUNG COTTON BALLS SIZE 1"
  },
  {
    "code" : "VERF 17",
    "display" : "RADIO PAQUE STRUNG COTTON BALLS SIZE 1/2"
  },
  {
    "code" : "VERF 18",
    "display" : "GADOTERIC ACID 5ML"
  },
  {
    "code" : "VERF 19",
    "display" : "HMEF Child Straight Filter"
  },
  {
    "code" : "VERF 20",
    "display" : "Adult HEPA Hydrophobic bacteria filter"
  },
  {
    "code" : "VERF 21",
    "display" : "Pro Adult T piece 22mm"
  },
  {
    "code" : "VERF 22",
    "display" : "Patient Tube, Hytrel Reusable"
  },
  {
    "code" : "VERF 23",
    "display" : "Adult bacterial Viral HME Filter"
  },
  {
    "code" : "VERF 24",
    "display" : "Parallel 1-6m (63) Ciricuit Piece"
  },
  {
    "code" : "VERF 25",
    "display" : "Patient Circuit Kit / Adult (Reusable)"
  },
  {
    "code" : "VERF 26",
    "display" : "Adult bacterial Viral HME Filter"
  },
  {
    "code" : "VERF 27",
    "display" : "Intracheal Pressure Sensor"
  },
  {
    "code" : "VERF 28",
    "display" : "COLD BOX (795 x 550 x 580mm)"
  },
  {
    "code" : "VERF 29",
    "display" : "COLD BOX (80 x 57x 52cm)"
  },
  {
    "code" : "VERF 30",
    "display" : "FREEZER FREE VACCINE CARRIER"
  },
  {
    "code" : "VERF 31",
    "display" : "WATER PACK 6LTR (580x435x500mm)"
  },
  {
    "code" : "VERF 32",
    "display" : "WATER PACK 4LTR (565 x 510 x 430mm)"
  },
  {
    "code" : "VERF 33",
    "display" : "WATE PACK 4LTR (540 x 280 x 315mm)"
  },
  {
    "code" : "VERF 37",
    "display" : "DEFIB BATTERY SMPS"
  },
  {
    "code" : "VERF 38",
    "display" : "Halogen Lamp"
  },
  {
    "code" : "VERF 39",
    "display" : "Power Supply Board"
  },
  {
    "code" : "VERF 40",
    "display" : "X-Cont Board"
  },
  {
    "code" : "VERF 41",
    "display" : "Inverter Unit Board"
  },
  {
    "code" : "VERF 43",
    "display" : "Electric Magnet"
  },
  {
    "code" : "VERF 44",
    "display" : "Power Convertor Board"
  },
  {
    "code" : "VERF 45",
    "display" : "POLE-IP-SLICEBOX ASSEMBLY (CHEST STAND)"
  },
  {
    "code" : "VERF 46",
    "display" : "VALVE ASSY NO. 144 (XN1000)"
  },
  {
    "code" : "VERF 47",
    "display" : "Relief Valve 247L (XN1000)"
  },
  {
    "code" : "VERF 48",
    "display" : "Switch Assy (XN1000)"
  },
  {
    "code" : "VERF 5",
    "display" : "REUSABLE HYTREL TUBING"
  },
  {
    "code" : "VERF 7",
    "display" : "GAS SAMLING LINE"
  },
  {
    "code" : "VERF 8",
    "display" : "PRO PEDIATRIC T PIECE 15MM"
  },
  {
    "code" : "VERF 9",
    "display" : "AEROGEN PRO FILTER CAP"
  }]
}

```
