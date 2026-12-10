# Fiji Yavusa CodeSystem - Draft Fiji Core Implementation Guide v0.9.4

## CodeSystem: Fiji Yavusa CodeSystem 

This Code system is referenced in the definition of the following value sets:

* [Fiji Yavusa Value Set](ValueSet-fiji-yavusa.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "fiji-yavusa",
  "url" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-yavusa",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.16.11"
  }],
  "version" : "0.9.4",
  "name" : "FijiYavusaCS",
  "title" : "Fiji Yavusa CodeSystem",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-10T22:40:37+00:00",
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
  "description" : "A code system representing Yavusa for use in healthcare information exchange.\n\nCodes and display names below are derived from authoritative Fiji administrative dataset in 'Reference Data For FHIR IG.xlsx' workbook (see Docs).",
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
  "count" : 2188,
  "concept" : [{
    "code" : "9",
    "display" : "(AKUILAU)"
  },
  {
    "code" : "10",
    "display" : "(ALATINA)"
  },
  {
    "code" : "1468",
    "display" : "(BURENITU)"
  },
  {
    "code" : "1469",
    "display" : "(KETENAMASI)"
  },
  {
    "code" : "11",
    "display" : "(YAV.BATIRI)"
  },
  {
    "code" : "57",
    "display" : "(YAV.BATIRI)"
  },
  {
    "code" : "63",
    "display" : "(YAV.BATIRI)"
  },
  {
    "code" : "1599",
    "display" : "(YAV.BOLABOLA)"
  },
  {
    "code" : "1613",
    "display" : "(YAV.BOLABOLA)"
  },
  {
    "code" : "227",
    "display" : "(YAV.BOTILULUVUKA)"
  },
  {
    "code" : "243",
    "display" : "(YAV.BOTILUVUKA)"
  },
  {
    "code" : "1500",
    "display" : "(YAV.BURENITU)"
  },
  {
    "code" : "1509",
    "display" : "(YAV.BURENITU)"
  },
  {
    "code" : "1462",
    "display" : "(YAV.BURETU)"
  },
  {
    "code" : "12",
    "display" : "(YAV.CAWA)"
  },
  {
    "code" : "228",
    "display" : "(YAV.CAWANISA)"
  },
  {
    "code" : "121",
    "display" : "(YAV.CONUA)"
  },
  {
    "code" : "253",
    "display" : "(YAV.CONUA)"
  },
  {
    "code" : "1504",
    "display" : "(YAV.DAVUTUKIA)"
  },
  {
    "code" : "150",
    "display" : "(YAV.DRUSAU)"
  },
  {
    "code" : "1510",
    "display" : "(YAV.EKUBU)"
  },
  {
    "code" : "1592",
    "display" : "(YAV.GONEBATI)"
  },
  {
    "code" : "1424",
    "display" : "(YAV.KALUKALU)"
  },
  {
    "code" : "1385",
    "display" : "(YAV.KEASUNA)"
  },
  {
    "code" : "259",
    "display" : "(YAV.KETENASAU)"
  },
  {
    "code" : "270",
    "display" : "(YAV.KETENASAU)"
  },
  {
    "code" : "177",
    "display" : "(YAV.KETENATUKANI)"
  },
  {
    "code" : "13",
    "display" : "(YAV.KETENAVU)"
  },
  {
    "code" : "1480",
    "display" : "(YAV.KETENAVUNIVALU)"
  },
  {
    "code" : "39",
    "display" : "(YAV.KORO)"
  },
  {
    "code" : "58",
    "display" : "(YAV.KOROLEVU)"
  },
  {
    "code" : "1370",
    "display" : "(YAV.KORONIKULA)"
  },
  {
    "code" : "1498",
    "display" : "(YAV.KORONIKULA)"
  },
  {
    "code" : "1386",
    "display" : "(YAV.KOROSEWA)"
  },
  {
    "code" : "1576",
    "display" : "(YAV.LEIMATA)"
  },
  {
    "code" : "1582",
    "display" : "(YAV.LEIMATA)"
  },
  {
    "code" : "1587",
    "display" : "(YAV.LEIMATA)"
  },
  {
    "code" : "1588",
    "display" : "(YAV.LEIMATA)"
  },
  {
    "code" : "1589",
    "display" : "(YAV.LEIMATA)"
  },
  {
    "code" : "1590",
    "display" : "(YAV.LEIMATA)"
  },
  {
    "code" : "1593",
    "display" : "(YAV.LEIMATA)"
  },
  {
    "code" : "1594",
    "display" : "(YAV.LEIMATA)"
  },
  {
    "code" : "285",
    "display" : "(YAV.LEINATABUA)"
  },
  {
    "code" : "288",
    "display" : "(YAV.LEINATABUA)"
  },
  {
    "code" : "1470",
    "display" : "(YAV.LEWEIKOROMANI)"
  },
  {
    "code" : "130",
    "display" : "(YAV.LEWEILOLO)"
  },
  {
    "code" : "1488",
    "display" : "(YAV.LEWEILOLO)"
  },
  {
    "code" : "133",
    "display" : "(YAV.LEWEINAKURASIGA)"
  },
  {
    "code" : "1485",
    "display" : "(YAV.LEWEINAVIVASA)"
  },
  {
    "code" : "1463",
    "display" : "(YAV.LEWEINUKU)"
  },
  {
    "code" : "122",
    "display" : "(YAV.LEWEITOKO)"
  },
  {
    "code" : "1476",
    "display" : "(YAV.LEWEIVARAGA)"
  },
  {
    "code" : "244",
    "display" : "(YAV.LEWEIVULANI)"
  },
  {
    "code" : "1489",
    "display" : "(YAV.LEWEIWAI)"
  },
  {
    "code" : "33",
    "display" : "(YAV.LOA)"
  },
  {
    "code" : "229",
    "display" : "(YAV.LOMOLOMO)"
  },
  {
    "code" : "260",
    "display" : "(YAV.LOMOLOMO)"
  },
  {
    "code" : "1619",
    "display" : "(YAV.LOUVATU)"
  },
  {
    "code" : "1511",
    "display" : "(YAV.MADUDU)"
  },
  {
    "code" : "1442",
    "display" : "(YAV.MATATINI)"
  },
  {
    "code" : "1600",
    "display" : "(YAV.MAVUA)"
  },
  {
    "code" : "1606",
    "display" : "(YAV.MAVUA)"
  },
  {
    "code" : "279",
    "display" : "(YAV.NABATI)"
  },
  {
    "code" : "286",
    "display" : "(YAV.NABATI)"
  },
  {
    "code" : "298",
    "display" : "(YAV.NABATI)"
  },
  {
    "code" : "1505",
    "display" : "(YAV.NABOKA)"
  },
  {
    "code" : "1393",
    "display" : "(YAV.NACOKAWA)"
  },
  {
    "code" : "1401",
    "display" : "(YAV.NACOKAWA)"
  },
  {
    "code" : "1501",
    "display" : "(YAV.NACOKAWA)"
  },
  {
    "code" : "1601",
    "display" : "(YAV.NACOKAWA)"
  },
  {
    "code" : "1605",
    "display" : "(YAV.NACOVA)"
  },
  {
    "code" : "1502",
    "display" : "(YAV.NACULAVA)"
  },
  {
    "code" : "1512",
    "display" : "(YAV.NACULAVA)"
  },
  {
    "code" : "1513",
    "display" : "(YAV.NADRUKUBOTO)"
  },
  {
    "code" : "1",
    "display" : "(YAV.NADUA)"
  },
  {
    "code" : "271",
    "display" : "(YAV.NADUA)"
  },
  {
    "code" : "29",
    "display" : "(YAV.NADUA)"
  },
  {
    "code" : "1602",
    "display" : "(YAV.NAKUBULEVU)"
  },
  {
    "code" : "1604",
    "display" : "(YAV.NAKUBULEVU)"
  },
  {
    "code" : "2",
    "display" : "(YAV.NAKUSARAU)"
  },
  {
    "code" : "24",
    "display" : "(YAV.NAKUSARAU)"
  },
  {
    "code" : "245",
    "display" : "(YAV.NAKUSARAU)"
  },
  {
    "code" : "34",
    "display" : "(YAV.NAKUSARAU)"
  },
  {
    "code" : "43",
    "display" : "(YAV.NAKUSARAU)"
  },
  {
    "code" : "49",
    "display" : "(YAV.NAKUSARAU)"
  },
  {
    "code" : "64",
    "display" : "(YAV.NAKUSARAU)"
  },
  {
    "code" : "44",
    "display" : "(YAV.NALOTO)"
  },
  {
    "code" : "3",
    "display" : "(YAV.NAMACUKU"
  },
  {
    "code" : "59",
    "display" : "(YAV.NAMACUKU)"
  },
  {
    "code" : "72",
    "display" : "(YAV.NAMACUKU)"
  },
  {
    "code" : "233",
    "display" : "(YAV.NANUKU)"
  },
  {
    "code" : "1583",
    "display" : "(YAV.NAREBA)"
  },
  {
    "code" : "1507",
    "display" : "(YAV.NASAGASAGA)"
  },
  {
    "code" : "1387",
    "display" : "(YAV.NASAU)"
  },
  {
    "code" : "1389",
    "display" : "(YAV.NASAU)"
  },
  {
    "code" : "267",
    "display" : "(YAV.NASAU)"
  },
  {
    "code" : "272",
    "display" : "(YAV.NASOLO)"
  },
  {
    "code" : "30",
    "display" : "(YAV.NASOLO)"
  },
  {
    "code" : "234",
    "display" : "(YAV.NAVATULEVU)"
  },
  {
    "code" : "254",
    "display" : "(YAV.NAVATULEVU)"
  },
  {
    "code" : "14",
    "display" : "(YAV.NAVOLI)"
  },
  {
    "code" : "27",
    "display" : "(YAV.NAVOLI)"
  },
  {
    "code" : "37",
    "display" : "(YAV.NAVOLI)"
  },
  {
    "code" : "4",
    "display" : "(YAV.NAVOLI)"
  },
  {
    "code" : "60",
    "display" : "(YAV.NAVOLI)"
  },
  {
    "code" : "289",
    "display" : "(YAV.NAVUKE)"
  },
  {
    "code" : "1443",
    "display" : "(YAV.NAVUNUMA)"
  },
  {
    "code" : "230",
    "display" : "(YAV.NE)"
  },
  {
    "code" : "240",
    "display" : "(YAV.NE)"
  },
  {
    "code" : "246",
    "display" : "(YAV.NE)"
  },
  {
    "code" : "283",
    "display" : "(YAV.NE)"
  },
  {
    "code" : "91",
    "display" : "(YAV.NE)"
  },
  {
    "code" : "1536",
    "display" : "(YAV.NOI BORO)"
  },
  {
    "code" : "1537",
    "display" : "(YAV.NOI BORO)"
  },
  {
    "code" : "1418",
    "display" : "(YAV.NOI CABE)"
  },
  {
    "code" : "1440",
    "display" : "(YAV.NOI CABE)"
  },
  {
    "code" : "1382",
    "display" : "(YAV.NOI KUATA)"
  },
  {
    "code" : "1519",
    "display" : "(YAV.NOI KUATA)"
  },
  {
    "code" : "1520",
    "display" : "(YAV.NOI KUATA)"
  },
  {
    "code" : "1532",
    "display" : "(YAV.NOI LOVO)"
  },
  {
    "code" : "247",
    "display" : "(YAV.NOI NAIQORO)"
  },
  {
    "code" : "1539",
    "display" : "(YAV.NOI NATUALEKA)"
  },
  {
    "code" : "1405",
    "display" : "(YAV.NOI TOGA)"
  },
  {
    "code" : "1409",
    "display" : "(YAV.NOI TOGA)"
  },
  {
    "code" : "1496",
    "display" : "(YAV.NOI TOGA)"
  },
  {
    "code" : "1419",
    "display" : "(YAV.NOI VUSU)"
  },
  {
    "code" : "1491",
    "display" : "(YAV.NOI WERELEVU)"
  },
  {
    "code" : "1377",
    "display" : "(YAV.NOIEMALU)"
  },
  {
    "code" : "255",
    "display" : "(YAV.NOIMAROU)"
  },
  {
    "code" : "1568",
    "display" : "(YAV.RUWAILEVU"
  },
  {
    "code" : "256",
    "display" : "(YAV.SABUTOYATOYA)"
  },
  {
    "code" : "280",
    "display" : "(YAV.SABUTOYATOYA)"
  },
  {
    "code" : "15",
    "display" : "(YAV.SAQELE)"
  },
  {
    "code" : "257",
    "display" : "(YAV.SARU)"
  },
  {
    "code" : "1571",
    "display" : "(YAV.SAUNI)"
  },
  {
    "code" : "142",
    "display" : "(YAV.SENIBUA)"
  },
  {
    "code" : "235",
    "display" : "(YAV.SENIBUA)"
  },
  {
    "code" : "248",
    "display" : "(YAV.SENIBUA)"
  },
  {
    "code" : "1521",
    "display" : "(YAV.SENIUCI)"
  },
  {
    "code" : "1525",
    "display" : "(YAV.SENIUCI)"
  },
  {
    "code" : "123",
    "display" : "(YAV.SUELEVU)"
  },
  {
    "code" : "35",
    "display" : "(YAV.SUELEVU)"
  },
  {
    "code" : "50",
    "display" : "(YAV.SUWELEVU)"
  },
  {
    "code" : "5",
    "display" : "(YAV.TABANIVONO)"
  },
  {
    "code" : "51",
    "display" : "(YAV.TABANIVONO)"
  },
  {
    "code" : "273",
    "display" : "(YAV.TACINI)"
  },
  {
    "code" : "52",
    "display" : "(YAV.TAUBERE)"
  },
  {
    "code" : "16",
    "display" : "(YAV.TIO)"
  },
  {
    "code" : "25",
    "display" : "(YAV.TIO)"
  },
  {
    "code" : "31",
    "display" : "(YAV.TIO)"
  },
  {
    "code" : "40",
    "display" : "(YAV.TIO)"
  },
  {
    "code" : "65",
    "display" : "(YAV.TOVATOVA)"
  },
  {
    "code" : "1614",
    "display" : "(YAV.TUBEINOQI)"
  },
  {
    "code" : "1617",
    "display" : "(YAV.TUBEINOQI)"
  },
  {
    "code" : "1620",
    "display" : "(YAV.TUBEINOQI)"
  },
  {
    "code" : "231",
    "display" : "(YAV.TUBUBERE)"
  },
  {
    "code" : "36",
    "display" : "(YAV.TUKANI)"
  },
  {
    "code" : "41",
    "display" : "(YAV.TUKANI)"
  },
  {
    "code" : "45",
    "display" : "(YAV.TUKANI)"
  },
  {
    "code" : "53",
    "display" : "(YAV.TUKANI)"
  },
  {
    "code" : "6",
    "display" : "(YAV.TUKANI)"
  },
  {
    "code" : "264",
    "display" : "(YAV.TUNULOA)"
  },
  {
    "code" : "1448",
    "display" : "(YAV.UA)"
  },
  {
    "code" : "292",
    "display" : "(YAV.UA)"
  },
  {
    "code" : "295",
    "display" : "(YAV.UA)"
  },
  {
    "code" : "261",
    "display" : "(YAV.VANUAKULA)"
  },
  {
    "code" : "265",
    "display" : "(YAV.VANUAKULA)"
  },
  {
    "code" : "1457",
    "display" : "(YAV.VATUVUEVUE)"
  },
  {
    "code" : "109",
    "display" : "(YAV.VISI)"
  },
  {
    "code" : "268",
    "display" : "(YAV.VIYAGONIVALU)"
  },
  {
    "code" : "1420",
    "display" : "(YAV.WAI)"
  },
  {
    "code" : "46",
    "display" : "(YAV.WAKALOU)"
  },
  {
    "code" : "134",
    "display" : "(YAV.YAKUILAU)"
  },
  {
    "code" : "249",
    "display" : "(YAV.YAKUILAU)"
  },
  {
    "code" : "274",
    "display" : "(YAV.YAKUILAU)"
  },
  {
    "code" : "54",
    "display" : "(YAV.YAKUILAU)"
  },
  {
    "code" : "47",
    "display" : "(YAV.YASAVUTINA)"
  },
  {
    "code" : "55",
    "display" : "(YAV.YAVUSA BALAVU)"
  },
  {
    "code" : "17",
    "display" : "(YAV.YAVUSABALAVU)"
  },
  {
    "code" : "281",
    "display" : "(YAV.YAVUSABALAVU)"
  },
  {
    "code" : "786",
    "display" : "ATAPU-U"
  },
  {
    "code" : "1125",
    "display" : "BALEBALE"
  },
  {
    "code" : "438",
    "display" : "BANAU"
  },
  {
    "code" : "1333",
    "display" : "BATIBUKUTUA"
  },
  {
    "code" : "1339",
    "display" : "BATIBUKUTUA"
  },
  {
    "code" : "1343",
    "display" : "BATIBUKUTUA"
  },
  {
    "code" : "1976",
    "display" : "BATIKI"
  },
  {
    "code" : "1979",
    "display" : "BATIKI"
  },
  {
    "code" : "1991",
    "display" : "BATIKI"
  },
  {
    "code" : "737",
    "display" : "BATIKIVANUA"
  },
  {
    "code" : "1011",
    "display" : "BATIRI"
  },
  {
    "code" : "651",
    "display" : "BATIRI"
  },
  {
    "code" : "1914",
    "display" : "BATIVUDI"
  },
  {
    "code" : "2130",
    "display" : "BAU"
  },
  {
    "code" : "2165",
    "display" : "BAU"
  },
  {
    "code" : "1214",
    "display" : "BAULEVUIRARA"
  },
  {
    "code" : "188",
    "display" : "BELAGA"
  },
  {
    "code" : "190",
    "display" : "BELAGA"
  },
  {
    "code" : "146",
    "display" : "BEMANU"
  },
  {
    "code" : "1522",
    "display" : "BIAVALA"
  },
  {
    "code" : "187",
    "display" : "BILA"
  },
  {
    "code" : "195",
    "display" : "BILA"
  },
  {
    "code" : "197",
    "display" : "BILA"
  },
  {
    "code" : "1828",
    "display" : "BILUYAGONIKURO"
  },
  {
    "code" : "1438",
    "display" : "BOLABOLA"
  },
  {
    "code" : "1446",
    "display" : "BOLABOLA"
  },
  {
    "code" : "156",
    "display" : "BOLABOLA"
  },
  {
    "code" : "1621",
    "display" : "BOLABOLA"
  },
  {
    "code" : "467",
    "display" : "BOLAWAQA"
  },
  {
    "code" : "471",
    "display" : "BOLAWAQA"
  },
  {
    "code" : "478",
    "display" : "BOLAWAQA"
  },
  {
    "code" : "480",
    "display" : "BOLAWAQA"
  },
  {
    "code" : "492",
    "display" : "BOLAWAQA"
  },
  {
    "code" : "497",
    "display" : "BOLAWAQA"
  },
  {
    "code" : "499",
    "display" : "BOLAWAQA"
  },
  {
    "code" : "114",
    "display" : "BOTILUVUKA"
  },
  {
    "code" : "677",
    "display" : "BOUTALEVU"
  },
  {
    "code" : "1546",
    "display" : "BOUWAQA"
  },
  {
    "code" : "300",
    "display" : "BOUWAQA"
  },
  {
    "code" : "305",
    "display" : "BOUWAQA"
  },
  {
    "code" : "1655",
    "display" : "BUA"
  },
  {
    "code" : "345",
    "display" : "BUA"
  },
  {
    "code" : "354",
    "display" : "BUA"
  },
  {
    "code" : "1135",
    "display" : "BUCA"
  },
  {
    "code" : "1138",
    "display" : "BUCA"
  },
  {
    "code" : "852",
    "display" : "BUCA"
  },
  {
    "code" : "995",
    "display" : "BUCABUCA"
  },
  {
    "code" : "1040",
    "display" : "BUCAISAU"
  },
  {
    "code" : "1052",
    "display" : "BUCAISAU"
  },
  {
    "code" : "1053",
    "display" : "BUCAISAU"
  },
  {
    "code" : "266",
    "display" : "BUKUYA"
  },
  {
    "code" : "74",
    "display" : "BUKUYA"
  },
  {
    "code" : "2070",
    "display" : "BURE"
  },
  {
    "code" : "924",
    "display" : "BURE"
  },
  {
    "code" : "1873",
    "display" : "BUREBASAGA"
  },
  {
    "code" : "684",
    "display" : "BUREGADRO"
  },
  {
    "code" : "938",
    "display" : "BUREI(NAWAIKAMA)"
  },
  {
    "code" : "945",
    "display" : "BUREI(SAWAIEKE)"
  },
  {
    "code" : "2006",
    "display" : "BUREKALOU"
  },
  {
    "code" : "1896",
    "display" : "BUREKONOCO"
  },
  {
    "code" : "1900",
    "display" : "BUREKONOCO"
  },
  {
    "code" : "1905",
    "display" : "BUREKONOCO"
  },
  {
    "code" : "1656",
    "display" : "BURELEVU"
  },
  {
    "code" : "1712",
    "display" : "BURELEVU"
  },
  {
    "code" : "1713",
    "display" : "BURELEVU"
  },
  {
    "code" : "1716",
    "display" : "BURELEVU"
  },
  {
    "code" : "1717",
    "display" : "BURELEVU"
  },
  {
    "code" : "939",
    "display" : "BURELEVU(LASAKAU)"
  },
  {
    "code" : "2172",
    "display" : "BUREMACI (BURENITU)"
  },
  {
    "code" : "2169",
    "display" : "BURENACI (BURENITU)"
  },
  {
    "code" : "2060",
    "display" : "BURENIGADRO"
  },
  {
    "code" : "1014",
    "display" : "BURENITU"
  },
  {
    "code" : "1310",
    "display" : "BURENITU"
  },
  {
    "code" : "1368",
    "display" : "BURENITU"
  },
  {
    "code" : "1371",
    "display" : "BURENITU"
  },
  {
    "code" : "1551",
    "display" : "BURENITU"
  },
  {
    "code" : "1642",
    "display" : "BURENITU"
  },
  {
    "code" : "1662",
    "display" : "BURENITU"
  },
  {
    "code" : "1760",
    "display" : "BURENITU"
  },
  {
    "code" : "1769",
    "display" : "BURENITU"
  },
  {
    "code" : "1834",
    "display" : "BURENITU"
  },
  {
    "code" : "1835",
    "display" : "BURENITU"
  },
  {
    "code" : "1837",
    "display" : "BURENITU"
  },
  {
    "code" : "352",
    "display" : "BURENITU"
  },
  {
    "code" : "357",
    "display" : "BURENITU"
  },
  {
    "code" : "358",
    "display" : "BURENITU"
  },
  {
    "code" : "360",
    "display" : "BURENITU"
  },
  {
    "code" : "362",
    "display" : "BURENITU"
  },
  {
    "code" : "363",
    "display" : "BURENITU"
  },
  {
    "code" : "379",
    "display" : "BURENITU"
  },
  {
    "code" : "1967",
    "display" : "BURENITU(NABOUTINI)"
  },
  {
    "code" : "1968",
    "display" : "BURENITU(NABUKELEVU)"
  },
  {
    "code" : "1962",
    "display" : "BURENITU(NAVAU)"
  },
  {
    "code" : "1963",
    "display" : "BURENITU(NAVAU)"
  },
  {
    "code" : "1965",
    "display" : "BURENITU(NAVAU)"
  },
  {
    "code" : "1201",
    "display" : "BURENITU(YATUNAWAINOVO)"
  },
  {
    "code" : "1870",
    "display" : "BURENIVALU"
  },
  {
    "code" : "1871",
    "display" : "BURENIVALU"
  },
  {
    "code" : "1877",
    "display" : "BURENIVALU"
  },
  {
    "code" : "1878",
    "display" : "BURENIVALU"
  },
  {
    "code" : "1884",
    "display" : "BURENIVALU"
  },
  {
    "code" : "2045",
    "display" : "BURENIVALU"
  },
  {
    "code" : "1889",
    "display" : "BURENIWAU"
  },
  {
    "code" : "1300",
    "display" : "BURERUA"
  },
  {
    "code" : "2037",
    "display" : "BURETU"
  },
  {
    "code" : "2050",
    "display" : "BURETU"
  },
  {
    "code" : "2104",
    "display" : "BURETU"
  },
  {
    "code" : "2154",
    "display" : "BUREVULI"
  },
  {
    "code" : "1311",
    "display" : "BUREWATU"
  },
  {
    "code" : "777",
    "display" : "BUTO"
  },
  {
    "code" : "612",
    "display" : "CABEU"
  },
  {
    "code" : "613",
    "display" : "CABEU"
  },
  {
    "code" : "714",
    "display" : "CAGILIWALIWA"
  },
  {
    "code" : "716",
    "display" : "CAGILIWALIWA"
  },
  {
    "code" : "434",
    "display" : "CAKAUDROVE"
  },
  {
    "code" : "439",
    "display" : "CAKAUDROVE"
  },
  {
    "code" : "1636",
    "display" : "CAKOVA"
  },
  {
    "code" : "2018",
    "display" : "CAKOVA"
  },
  {
    "code" : "1899",
    "display" : "CALIA"
  },
  {
    "code" : "1908",
    "display" : "CALIA"
  },
  {
    "code" : "1206",
    "display" : "CALIA(NAITASIRI)"
  },
  {
    "code" : "1216",
    "display" : "CALIA(NAITASIRI)"
  },
  {
    "code" : "1002",
    "display" : "CAUMATALEVU"
  },
  {
    "code" : "1004",
    "display" : "CAUMATALEVU"
  },
  {
    "code" : "1015",
    "display" : "CAUMATALEVU"
  },
  {
    "code" : "1016",
    "display" : "CAUMATALEVU"
  },
  {
    "code" : "1030",
    "display" : "CAUMATALEVU"
  },
  {
    "code" : "1112",
    "display" : "CAUMATALEVU"
  },
  {
    "code" : "998",
    "display" : "CAUMATALEVU"
  },
  {
    "code" : "990",
    "display" : "CAWALAILAI"
  },
  {
    "code" : "994",
    "display" : "CAWALEVU"
  },
  {
    "code" : "198",
    "display" : "CAWANISA"
  },
  {
    "code" : "206",
    "display" : "CAWANISA"
  },
  {
    "code" : "208",
    "display" : "CAWANISA"
  },
  {
    "code" : "210",
    "display" : "CAWANISA"
  },
  {
    "code" : "236",
    "display" : "CAWANISA"
  },
  {
    "code" : "1109",
    "display" : "CAWARO"
  },
  {
    "code" : "992",
    "display" : "CIBACIBA"
  },
  {
    "code" : "2115",
    "display" : "COLOINASAU"
  },
  {
    "code" : "278",
    "display" : "CONUA"
  },
  {
    "code" : "282",
    "display" : "CONUA"
  },
  {
    "code" : "284",
    "display" : "CONUA"
  },
  {
    "code" : "299",
    "display" : "CONUA"
  },
  {
    "code" : "507",
    "display" : "CUKU"
  },
  {
    "code" : "509",
    "display" : "CUKU"
  },
  {
    "code" : "510",
    "display" : "CUKU"
  },
  {
    "code" : "512",
    "display" : "CUKU"
  },
  {
    "code" : "514",
    "display" : "CUKU"
  },
  {
    "code" : "515",
    "display" : "CUKU"
  },
  {
    "code" : "517",
    "display" : "CUKU"
  },
  {
    "code" : "1009",
    "display" : "CUQUMA"
  },
  {
    "code" : "736",
    "display" : "DAGAI"
  },
  {
    "code" : "1066",
    "display" : "DAKU"
  },
  {
    "code" : "1685",
    "display" : "DAKUDA"
  },
  {
    "code" : "1686",
    "display" : "DAKUDA"
  },
  {
    "code" : "1687",
    "display" : "DAKUDA"
  },
  {
    "code" : "1697",
    "display" : "DAKUDA"
  },
  {
    "code" : "1701",
    "display" : "DAKUDA"
  },
  {
    "code" : "1704",
    "display" : "DAKUDA"
  },
  {
    "code" : "822",
    "display" : "DAKUIMATUKU"
  },
  {
    "code" : "825",
    "display" : "DAKUIMATUKU"
  },
  {
    "code" : "1223",
    "display" : "DAKUINABARAMAI"
  },
  {
    "code" : "1330",
    "display" : "DAKUNIBURE"
  },
  {
    "code" : "1147",
    "display" : "DAKUNIVALE"
  },
  {
    "code" : "346",
    "display" : "DALOMO"
  },
  {
    "code" : "1730",
    "display" : "DAMA"
  },
  {
    "code" : "1735",
    "display" : "DAMA"
  },
  {
    "code" : "375",
    "display" : "DAMA"
  },
  {
    "code" : "381",
    "display" : "DAMA"
  },
  {
    "code" : "1885",
    "display" : "DANUDANU"
  },
  {
    "code" : "1897",
    "display" : "DANUDANU"
  },
  {
    "code" : "2148",
    "display" : "DANUWA"
  },
  {
    "code" : "2177",
    "display" : "DANUWA"
  },
  {
    "code" : "1736",
    "display" : "DAUNAVATU"
  },
  {
    "code" : "1739",
    "display" : "DAUNAVATU"
  },
  {
    "code" : "2024",
    "display" : "DAUNINAKELO"
  },
  {
    "code" : "2026",
    "display" : "DAUNINAKELO"
  },
  {
    "code" : "104",
    "display" : "DAURUA"
  },
  {
    "code" : "1779",
    "display" : "DAUSIGA"
  },
  {
    "code" : "1785",
    "display" : "DAUSIGA"
  },
  {
    "code" : "1788",
    "display" : "DAUSIGA"
  },
  {
    "code" : "1984",
    "display" : "DAVETALEVU"
  },
  {
    "code" : "2106",
    "display" : "DAVIKO"
  },
  {
    "code" : "2132",
    "display" : "DAVIKO"
  },
  {
    "code" : "370",
    "display" : "DAVIKO"
  },
  {
    "code" : "1410",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1416",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1421",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1423",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1425",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1435",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1439",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1441",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1444",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1445",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1447",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1622",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1623",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "1624",
    "display" : "DAVUTUKIA"
  },
  {
    "code" : "410",
    "display" : "DAWACUMU"
  },
  {
    "code" : "411",
    "display" : "DAWACUMU"
  },
  {
    "code" : "399",
    "display" : "DAWADIGO"
  },
  {
    "code" : "1187",
    "display" : "DAWASAMU"
  },
  {
    "code" : "2076",
    "display" : "DAWASAMU"
  },
  {
    "code" : "472",
    "display" : "DAWATO"
  },
  {
    "code" : "486",
    "display" : "DAWATO"
  },
  {
    "code" : "498",
    "display" : "DAWATO"
  },
  {
    "code" : "1304",
    "display" : "DELAI"
  },
  {
    "code" : "2016",
    "display" : "DELAI"
  },
  {
    "code" : "2074",
    "display" : "DELAI"
  },
  {
    "code" : "764",
    "display" : "DELAIKADAVU"
  },
  {
    "code" : "780",
    "display" : "DELAIKOROLEVU"
  },
  {
    "code" : "793",
    "display" : "DELAIMAKOTU"
  },
  {
    "code" : "794",
    "display" : "DELAIMAKOTU"
  },
  {
    "code" : "919",
    "display" : "DELANIVANUA"
  },
  {
    "code" : "2087",
    "display" : "DERE"
  },
  {
    "code" : "2090",
    "display" : "DERE"
  },
  {
    "code" : "2096",
    "display" : "DERE"
  },
  {
    "code" : "1943",
    "display" : "DEUBA"
  },
  {
    "code" : "1946",
    "display" : "DEUBA"
  },
  {
    "code" : "493",
    "display" : "DEVO"
  },
  {
    "code" : "792",
    "display" : "DEVOBALAVU"
  },
  {
    "code" : "1748",
    "display" : "DEWALA"
  },
  {
    "code" : "1754",
    "display" : "DEWALA"
  },
  {
    "code" : "1757",
    "display" : "DEWALA"
  },
  {
    "code" : "518",
    "display" : "DEWALA"
  },
  {
    "code" : "520",
    "display" : "DEWALA"
  },
  {
    "code" : "523",
    "display" : "DEWALA"
  },
  {
    "code" : "618",
    "display" : "DEWALA"
  },
  {
    "code" : "125",
    "display" : "DIGILO"
  },
  {
    "code" : "899",
    "display" : "DIGILO"
  },
  {
    "code" : "901",
    "display" : "DIGILO"
  },
  {
    "code" : "659",
    "display" : "DOGORU"
  },
  {
    "code" : "801",
    "display" : "DOI"
  },
  {
    "code" : "1110",
    "display" : "DOKNAISUVA"
  },
  {
    "code" : "1111",
    "display" : "DOKNAISUVA"
  },
  {
    "code" : "1113",
    "display" : "DOKNAISUVA"
  },
  {
    "code" : "1114",
    "display" : "DOKNAISUVA"
  },
  {
    "code" : "1702",
    "display" : "DONUMAIBULU"
  },
  {
    "code" : "359",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "382",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "627",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "631",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "632",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "635",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "639",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "650",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "1365",
    "display" : "DRANO"
  },
  {
    "code" : "1780",
    "display" : "DRANU"
  },
  {
    "code" : "1944",
    "display" : "DRAVUNI"
  },
  {
    "code" : "1945",
    "display" : "DRAVUNI"
  },
  {
    "code" : "1947",
    "display" : "DRAVUNI"
  },
  {
    "code" : "668",
    "display" : "DRAWA"
  },
  {
    "code" : "789",
    "display" : "DREKEIVUCI"
  },
  {
    "code" : "1176",
    "display" : "DREKENIWAI"
  },
  {
    "code" : "1184",
    "display" : "DREKENIWAI"
  },
  {
    "code" : "1162",
    "display" : "DREKETI"
  },
  {
    "code" : "376",
    "display" : "DRITI"
  },
  {
    "code" : "2186",
    "display" : "DROLA"
  },
  {
    "code" : "2187",
    "display" : "DROLA"
  },
  {
    "code" : "308",
    "display" : "DROLA"
  },
  {
    "code" : "310",
    "display" : "DROLA"
  },
  {
    "code" : "311",
    "display" : "DROLA"
  },
  {
    "code" : "312",
    "display" : "DROLA"
  },
  {
    "code" : "313",
    "display" : "DROLA"
  },
  {
    "code" : "316",
    "display" : "DROLA"
  },
  {
    "code" : "1237",
    "display" : "DRUKUYA"
  },
  {
    "code" : "1562",
    "display" : "DRUSAU"
  },
  {
    "code" : "1374",
    "display" : "DUKUSUNA"
  },
  {
    "code" : "126",
    "display" : "EKUBU"
  },
  {
    "code" : "1508",
    "display" : "EKUBU"
  },
  {
    "code" : "1547",
    "display" : "EKUBU"
  },
  {
    "code" : "1573",
    "display" : "EMALU"
  },
  {
    "code" : "1580",
    "display" : "EMALU"
  },
  {
    "code" : "356",
    "display" : "GALOA"
  },
  {
    "code" : "904",
    "display" : "GAVO"
  },
  {
    "code" : "739",
    "display" : "KABARIKI"
  },
  {
    "code" : "2107",
    "display" : "KABATIA"
  },
  {
    "code" : "989",
    "display" : "KADE"
  },
  {
    "code" : "894",
    "display" : "KAI DELAI"
  },
  {
    "code" : "895",
    "display" : "KAI DELAI"
  },
  {
    "code" : "931",
    "display" : "KAI KASIKASI"
  },
  {
    "code" : "932",
    "display" : "KAI KASIKASI"
  },
  {
    "code" : "925",
    "display" : "KAI KOROI"
  },
  {
    "code" : "2185",
    "display" : "kai levuka"
  },
  {
    "code" : "138",
    "display" : "KAI LOA"
  },
  {
    "code" : "921",
    "display" : "KAI MOTURIKI"
  },
  {
    "code" : "917",
    "display" : "KAI NAKORO"
  },
  {
    "code" : "897",
    "display" : "KAI NAROCAKE"
  },
  {
    "code" : "870",
    "display" : "KAI TOGA"
  },
  {
    "code" : "232",
    "display" : "KAI VUDA"
  },
  {
    "code" : "565",
    "display" : "KAMA"
  },
  {
    "code" : "427",
    "display" : "KANACEA"
  },
  {
    "code" : "705",
    "display" : "KAVALA"
  },
  {
    "code" : "1061",
    "display" : "KAVEWA"
  },
  {
    "code" : "1081",
    "display" : "KAVEWA"
  },
  {
    "code" : "1577",
    "display" : "KAVIDI"
  },
  {
    "code" : "1585",
    "display" : "KAVIDI"
  },
  {
    "code" : "1586",
    "display" : "KAVIDI"
  },
  {
    "code" : "1591",
    "display" : "KAVIDI"
  },
  {
    "code" : "856",
    "display" : "KAVIKA"
  },
  {
    "code" : "355",
    "display" : "KAVULA"
  },
  {
    "code" : "1436",
    "display" : "KEASUGANAQALI"
  },
  {
    "code" : "1625",
    "display" : "KEASUGANAQALI"
  },
  {
    "code" : "1515",
    "display" : "KEASUNA"
  },
  {
    "code" : "1064",
    "display" : "KEDEKEDE"
  },
  {
    "code" : "1071",
    "display" : "KEDEKEDE"
  },
  {
    "code" : "1076",
    "display" : "KEDEKEDE"
  },
  {
    "code" : "1077",
    "display" : "KEDEKEDE"
  },
  {
    "code" : "886",
    "display" : "KELA"
  },
  {
    "code" : "1291",
    "display" : "KELIA(NASEI)"
  },
  {
    "code" : "763",
    "display" : "KESE"
  },
  {
    "code" : "532",
    "display" : "KETEI"
  },
  {
    "code" : "818",
    "display" : "KETEI"
  },
  {
    "code" : "831",
    "display" : "KETEILOMA"
  },
  {
    "code" : "317",
    "display" : "KETEKETE"
  },
  {
    "code" : "100",
    "display" : "KETENAMASI"
  },
  {
    "code" : "101",
    "display" : "KETENAMASI"
  },
  {
    "code" : "1471",
    "display" : "KETENAMASI"
  },
  {
    "code" : "1477",
    "display" : "KETENAMASI"
  },
  {
    "code" : "1503",
    "display" : "KETENAMASI"
  },
  {
    "code" : "95",
    "display" : "KETENAMASI"
  },
  {
    "code" : "1608",
    "display" : "KETENATUKANI"
  },
  {
    "code" : "1615",
    "display" : "KETENATUKANI"
  },
  {
    "code" : "1380",
    "display" : "KETENAVUNIVALU"
  },
  {
    "code" : "1464",
    "display" : "KETENAVUNIVALU"
  },
  {
    "code" : "56",
    "display" : "KETENAVUNIVALU"
  },
  {
    "code" : "1566",
    "display" : "KEYASI"
  },
  {
    "code" : "1569",
    "display" : "KEYASI"
  },
  {
    "code" : "997",
    "display" : "KIA"
  },
  {
    "code" : "999",
    "display" : "KIA"
  },
  {
    "code" : "795",
    "display" : "KOMO"
  },
  {
    "code" : "192",
    "display" : "KORO"
  },
  {
    "code" : "221",
    "display" : "KORO"
  },
  {
    "code" : "320",
    "display" : "KORO"
  },
  {
    "code" : "321",
    "display" : "KORO"
  },
  {
    "code" : "664",
    "display" : "KORO"
  },
  {
    "code" : "596",
    "display" : "KOROALAU"
  },
  {
    "code" : "597",
    "display" : "KOROALAU"
  },
  {
    "code" : "603",
    "display" : "KOROALAU"
  },
  {
    "code" : "605",
    "display" : "KOROALAU"
  },
  {
    "code" : "606",
    "display" : "KOROALAU"
  },
  {
    "code" : "608",
    "display" : "KOROALAU"
  },
  {
    "code" : "157",
    "display" : "KOROBA"
  },
  {
    "code" : "429",
    "display" : "KOROCAU"
  },
  {
    "code" : "431",
    "display" : "KOROCAU"
  },
  {
    "code" : "432",
    "display" : "KOROCAU"
  },
  {
    "code" : "435",
    "display" : "KOROCAU"
  },
  {
    "code" : "1893",
    "display" : "KOROIBICI"
  },
  {
    "code" : "1151",
    "display" : "KOROIDRANO"
  },
  {
    "code" : "725",
    "display" : "KOROIVABEA"
  },
  {
    "code" : "734",
    "display" : "KOROIVABEA"
  },
  {
    "code" : "1483",
    "display" : "KOROIVAGADRA"
  },
  {
    "code" : "1492",
    "display" : "KOROIVAGADRA"
  },
  {
    "code" : "1099",
    "display" : "KOROIVOCO"
  },
  {
    "code" : "508",
    "display" : "KOROIVOCO"
  },
  {
    "code" : "511",
    "display" : "KOROIVOCO"
  },
  {
    "code" : "513",
    "display" : "KOROIVOCO"
  },
  {
    "code" : "516",
    "display" : "KOROIVOCO"
  },
  {
    "code" : "152",
    "display" : "KOROLEVU"
  },
  {
    "code" : "1679",
    "display" : "KOROLEVU"
  },
  {
    "code" : "1683",
    "display" : "KOROLEVU"
  },
  {
    "code" : "1765",
    "display" : "KOROLEVU"
  },
  {
    "code" : "545",
    "display" : "KOROLEVU"
  },
  {
    "code" : "548",
    "display" : "KOROLEVU"
  },
  {
    "code" : "550",
    "display" : "KOROLEVU"
  },
  {
    "code" : "551",
    "display" : "KOROLEVU"
  },
  {
    "code" : "553",
    "display" : "KOROLEVU"
  },
  {
    "code" : "556",
    "display" : "KOROLEVU"
  },
  {
    "code" : "557",
    "display" : "KOROLEVU"
  },
  {
    "code" : "560",
    "display" : "KOROLEVU"
  },
  {
    "code" : "809",
    "display" : "KOROLEVU"
  },
  {
    "code" : "1814",
    "display" : "KOROLEVU(DUGUDUGUTINAWAI)"
  },
  {
    "code" : "485",
    "display" : "KOROLOLO"
  },
  {
    "code" : "350",
    "display" : "KOROMA"
  },
  {
    "code" : "652",
    "display" : "KORONI"
  },
  {
    "code" : "1971",
    "display" : "KORONIKALOU"
  },
  {
    "code" : "1378",
    "display" : "KORONIKULA"
  },
  {
    "code" : "761",
    "display" : "KORONITABUA"
  },
  {
    "code" : "110",
    "display" : "KORONIU"
  },
  {
    "code" : "1188",
    "display" : "KOROQELE"
  },
  {
    "code" : "1865",
    "display" : "KOROSOVAULEVU"
  },
  {
    "code" : "971",
    "display" : "KOROTIKI"
  },
  {
    "code" : "1129",
    "display" : "KOROTUBU"
  },
  {
    "code" : "1130",
    "display" : "KOROTUBU"
  },
  {
    "code" : "1133",
    "display" : "KOROTUBU"
  },
  {
    "code" : "1140",
    "display" : "KOROTUBU"
  },
  {
    "code" : "1142",
    "display" : "KOROTUBU"
  },
  {
    "code" : "450",
    "display" : "KOROVATU"
  },
  {
    "code" : "451",
    "display" : "KOROVATU"
  },
  {
    "code" : "151",
    "display" : "KOROVAU"
  },
  {
    "code" : "83",
    "display" : "KOROWAIWAI"
  },
  {
    "code" : "946",
    "display" : "KOVIKO"
  },
  {
    "code" : "386",
    "display" : "KUBULAU"
  },
  {
    "code" : "1969",
    "display" : "KUBUNA"
  },
  {
    "code" : "865",
    "display" : "KUBUNA"
  },
  {
    "code" : "868",
    "display" : "KUBUNA"
  },
  {
    "code" : "1411",
    "display" : "KUBUNICERE"
  },
  {
    "code" : "1413",
    "display" : "KUBUNICERE"
  },
  {
    "code" : "1426",
    "display" : "KUBUNICERE"
  },
  {
    "code" : "1437",
    "display" : "KUBUNICERE"
  },
  {
    "code" : "1923",
    "display" : "KULU"
  },
  {
    "code" : "1044",
    "display" : "LABASA"
  },
  {
    "code" : "1059",
    "display" : "LABASA"
  },
  {
    "code" : "1819",
    "display" : "LAGI"
  },
  {
    "code" : "1824",
    "display" : "LAGI"
  },
  {
    "code" : "1820",
    "display" : "LAGI ULUILAGI"
  },
  {
    "code" : "1836",
    "display" : "LAITOA"
  },
  {
    "code" : "1864",
    "display" : "LAITOA"
  },
  {
    "code" : "1117",
    "display" : "LAKEBA"
  },
  {
    "code" : "785",
    "display" : "LAKEBA"
  },
  {
    "code" : "959",
    "display" : "LASAKAU"
  },
  {
    "code" : "965",
    "display" : "LASAKAU"
  },
  {
    "code" : "329",
    "display" : "LAUVATU"
  },
  {
    "code" : "333",
    "display" : "LAUVATU"
  },
  {
    "code" : "449",
    "display" : "LAVENA"
  },
  {
    "code" : "1540",
    "display" : "LAWA(SOLEVU)"
  },
  {
    "code" : "1545",
    "display" : "LAWA(YARO)"
  },
  {
    "code" : "102",
    "display" : "LEINATABUA"
  },
  {
    "code" : "461",
    "display" : "LEKUTU"
  },
  {
    "code" : "574",
    "display" : "LEKUTULEVU"
  },
  {
    "code" : "579",
    "display" : "LEKUTULEVU"
  },
  {
    "code" : "585",
    "display" : "LEKUTULEVU"
  },
  {
    "code" : "587",
    "display" : "LEKUTULEVU"
  },
  {
    "code" : "591",
    "display" : "LEKUTULEVU"
  },
  {
    "code" : "696",
    "display" : "LENISAU"
  },
  {
    "code" : "744",
    "display" : "LENISAU"
  },
  {
    "code" : "1926",
    "display" : "LEVUKA"
  },
  {
    "code" : "387",
    "display" : "LEVUKA"
  },
  {
    "code" : "396",
    "display" : "LEVUKA"
  },
  {
    "code" : "740",
    "display" : "LEVUKA"
  },
  {
    "code" : "742",
    "display" : "LEVUKA"
  },
  {
    "code" : "823",
    "display" : "LEVUKAIDAKU"
  },
  {
    "code" : "934",
    "display" : "LEVUKAIGAU"
  },
  {
    "code" : "2029",
    "display" : "LEVUKAITAI"
  },
  {
    "code" : "1994",
    "display" : "LEVUKANA"
  },
  {
    "code" : "891",
    "display" : "LEVUKANAILOMA"
  },
  {
    "code" : "290",
    "display" : "LEWEIDRASA"
  },
  {
    "code" : "1472",
    "display" : "LEWEIESIGA"
  },
  {
    "code" : "103",
    "display" : "LEWEIKORO"
  },
  {
    "code" : "105",
    "display" : "LEWEIKORO"
  },
  {
    "code" : "111",
    "display" : "LEWEIKORO"
  },
  {
    "code" : "287",
    "display" : "LEWEIKORO"
  },
  {
    "code" : "1482",
    "display" : "LEWEIKOROMANI"
  },
  {
    "code" : "1484",
    "display" : "LEWEIKOROMANI"
  },
  {
    "code" : "1490",
    "display" : "LEWEILOMO"
  },
  {
    "code" : "1542",
    "display" : "LEWEIMOTU"
  },
  {
    "code" : "1478",
    "display" : "LEWEINAKURASIGA"
  },
  {
    "code" : "143",
    "display" : "LEWEINAQALI"
  },
  {
    "code" : "1465",
    "display" : "LEWEINASONI"
  },
  {
    "code" : "1453",
    "display" : "LEWEINAVIVASA"
  },
  {
    "code" : "1458",
    "display" : "LEWEINAVIVASA"
  },
  {
    "code" : "1450",
    "display" : "LEWEINUKU"
  },
  {
    "code" : "1459",
    "display" : "LEWEINUKU"
  },
  {
    "code" : "1466",
    "display" : "LEWEIQERE"
  },
  {
    "code" : "1451",
    "display" : "LEWEISAVU"
  },
  {
    "code" : "1454",
    "display" : "LEWEISAVU"
  },
  {
    "code" : "1486",
    "display" : "LEWEISAVU"
  },
  {
    "code" : "1473",
    "display" : "LEWEITAQALULU"
  },
  {
    "code" : "1560",
    "display" : "LEWEITOKO"
  },
  {
    "code" : "1493",
    "display" : "LEWEIVARAGA"
  },
  {
    "code" : "318",
    "display" : "LEWEIVAWA"
  },
  {
    "code" : "323",
    "display" : "LEWEIVAWA"
  },
  {
    "code" : "1460",
    "display" : "LEWEIVUCINI"
  },
  {
    "code" : "131",
    "display" : "LEWEIVULANI"
  },
  {
    "code" : "140",
    "display" : "LEWEIVULANI"
  },
  {
    "code" : "1494",
    "display" : "LEWEIVUNANIU"
  },
  {
    "code" : "293",
    "display" : "LEWEIWAVUWAVU"
  },
  {
    "code" : "1010",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "790",
    "display" : "LIKU"
  },
  {
    "code" : "1534",
    "display" : "LIKULOLO"
  },
  {
    "code" : "542",
    "display" : "LOA"
  },
  {
    "code" : "552",
    "display" : "LOA"
  },
  {
    "code" : "559",
    "display" : "LOA"
  },
  {
    "code" : "564",
    "display" : "LOA"
  },
  {
    "code" : "2017",
    "display" : "LOBAU"
  },
  {
    "code" : "912",
    "display" : "LOBAU"
  },
  {
    "code" : "706",
    "display" : "LOLOLO"
  },
  {
    "code" : "717",
    "display" : "LOLOLO"
  },
  {
    "code" : "720",
    "display" : "LOLOLO"
  },
  {
    "code" : "722",
    "display" : "LOLOLO"
  },
  {
    "code" : "726",
    "display" : "LOLOLO"
  },
  {
    "code" : "707",
    "display" : "LOLOLO(LAVIDI)"
  },
  {
    "code" : "721",
    "display" : "LOLOLO(NAIVALIVALI)"
  },
  {
    "code" : "718",
    "display" : "LOLOLO(NAKORONAWA)"
  },
  {
    "code" : "723",
    "display" : "LOLOLO(NAKORONAWA)"
  },
  {
    "code" : "727",
    "display" : "LOLOLO(VACALEA)"
  },
  {
    "code" : "1177",
    "display" : "LOMA"
  },
  {
    "code" : "1241",
    "display" : "LOMA"
  },
  {
    "code" : "1245",
    "display" : "LOMA"
  },
  {
    "code" : "765",
    "display" : "LOMAIJIOMA"
  },
  {
    "code" : "1302",
    "display" : "LOMAIVUNA"
  },
  {
    "code" : "1306",
    "display" : "LOMAIVUNA"
  },
  {
    "code" : "741",
    "display" : "LOMAJI"
  },
  {
    "code" : "824",
    "display" : "LOMAJI"
  },
  {
    "code" : "1548",
    "display" : "LOMANIKAYA"
  },
  {
    "code" : "710",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "781",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "810",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "330",
    "display" : "LOMATI"
  },
  {
    "code" : "1646",
    "display" : "LOMOLILEVU"
  },
  {
    "code" : "237",
    "display" : "LOMOLOMO"
  },
  {
    "code" : "987",
    "display" : "LOTO"
  },
  {
    "code" : "1369",
    "display" : "LOUVATU"
  },
  {
    "code" : "1372",
    "display" : "LOUVATU"
  },
  {
    "code" : "1375",
    "display" : "LOUVATU"
  },
  {
    "code" : "1379",
    "display" : "LOUVATU"
  },
  {
    "code" : "1388",
    "display" : "LOUVATU"
  },
  {
    "code" : "1391",
    "display" : "LOUVATU"
  },
  {
    "code" : "1467",
    "display" : "LOUVATU"
  },
  {
    "code" : "1499",
    "display" : "LOUVATU"
  },
  {
    "code" : "1514",
    "display" : "LOUVATU"
  },
  {
    "code" : "1523",
    "display" : "LOUVATU"
  },
  {
    "code" : "1037",
    "display" : "LOVELOVE"
  },
  {
    "code" : "905",
    "display" : "LOVONI"
  },
  {
    "code" : "906",
    "display" : "LOVONI"
  },
  {
    "code" : "936",
    "display" : "LOVU"
  },
  {
    "code" : "1168",
    "display" : "LUTU"
  },
  {
    "code" : "1170",
    "display" : "LUTU"
  },
  {
    "code" : "1023",
    "display" : "LUTUKINA"
  },
  {
    "code" : "319",
    "display" : "LUVUKA"
  },
  {
    "code" : "424",
    "display" : "MABUCO"
  },
  {
    "code" : "426",
    "display" : "MABUCO"
  },
  {
    "code" : "441",
    "display" : "MABUCO"
  },
  {
    "code" : "807",
    "display" : "MABULA"
  },
  {
    "code" : "2091",
    "display" : "MACOI"
  },
  {
    "code" : "2102",
    "display" : "MACOI"
  },
  {
    "code" : "2108",
    "display" : "MACOI"
  },
  {
    "code" : "2111",
    "display" : "MACOI"
  },
  {
    "code" : "2112",
    "display" : "MACOI"
  },
  {
    "code" : "2113",
    "display" : "MACOI"
  },
  {
    "code" : "843",
    "display" : "MALAKA"
  },
  {
    "code" : "1633",
    "display" : "MALAKE"
  },
  {
    "code" : "1631",
    "display" : "MALI"
  },
  {
    "code" : "1632",
    "display" : "MALI (WACAKENA)"
  },
  {
    "code" : "833",
    "display" : "MALOKU"
  },
  {
    "code" : "768",
    "display" : "MANUKALOU"
  },
  {
    "code" : "872",
    "display" : "MANUKU"
  },
  {
    "code" : "839",
    "display" : "MANUKUI"
  },
  {
    "code" : "961",
    "display" : "MANUKUICAKE"
  },
  {
    "code" : "979",
    "display" : "MANUKUICAKE"
  },
  {
    "code" : "2061",
    "display" : "MARAKI"
  },
  {
    "code" : "1680",
    "display" : "MATAIKARA"
  },
  {
    "code" : "1158",
    "display" : "MATAILOBAU"
  },
  {
    "code" : "2019",
    "display" : "MATAINIYAVU"
  },
  {
    "code" : "1970",
    "display" : "MATAISAU(VUKU)"
  },
  {
    "code" : "1095",
    "display" : "MATANA"
  },
  {
    "code" : "922",
    "display" : "MATANAIREVU"
  },
  {
    "code" : "1980",
    "display" : "MATANIBULU"
  },
  {
    "code" : "841",
    "display" : "MATANICAGI"
  },
  {
    "code" : "1882",
    "display" : "MATANIKORO"
  },
  {
    "code" : "1907",
    "display" : "MATANIKORO"
  },
  {
    "code" : "1199",
    "display" : "MATANIKOROVATU"
  },
  {
    "code" : "1213",
    "display" : "MATANIKUTU"
  },
  {
    "code" : "977",
    "display" : "MATANIMUDU"
  },
  {
    "code" : "2036",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "1155",
    "display" : "MATANIWAI"
  },
  {
    "code" : "947",
    "display" : "MATANIWAI"
  },
  {
    "code" : "78",
    "display" : "MATAONO"
  },
  {
    "code" : "79",
    "display" : "MATAONO"
  },
  {
    "code" : "80",
    "display" : "MATAONO"
  },
  {
    "code" : "1681",
    "display" : "MATARAVUA"
  },
  {
    "code" : "1698",
    "display" : "MATARUA"
  },
  {
    "code" : "1038",
    "display" : "MATASAWA"
  },
  {
    "code" : "1745",
    "display" : "MATASO"
  },
  {
    "code" : "1749",
    "display" : "MATASO"
  },
  {
    "code" : "1752",
    "display" : "MATASO"
  },
  {
    "code" : "1556",
    "display" : "MATATINI"
  },
  {
    "code" : "1381",
    "display" : "MATAVIAVIA"
  },
  {
    "code" : "1390",
    "display" : "MATAVIAVIA"
  },
  {
    "code" : "683",
    "display" : "MATAVURA"
  },
  {
    "code" : "1164",
    "display" : "MATI"
  },
  {
    "code" : "1083",
    "display" : "MATIAVAI"
  },
  {
    "code" : "803",
    "display" : "MATOKANA"
  },
  {
    "code" : "377",
    "display" : "MATOVO"
  },
  {
    "code" : "2014",
    "display" : "MAUMI"
  },
  {
    "code" : "791",
    "display" : "MAUMI"
  },
  {
    "code" : "406",
    "display" : "MAURUURU"
  },
  {
    "code" : "1825",
    "display" : "MAWA"
  },
  {
    "code" : "880",
    "display" : "MOKOTU"
  },
  {
    "code" : "1246",
    "display" : "MOLIMAKETE"
  },
  {
    "code" : "1578",
    "display" : "MOTA"
  },
  {
    "code" : "1581",
    "display" : "MOTA"
  },
  {
    "code" : "2183",
    "display" : "MOTA"
  },
  {
    "code" : "1067",
    "display" : "MOUTA"
  },
  {
    "code" : "888",
    "display" : "MUA"
  },
  {
    "code" : "821",
    "display" : "MUAICAKOLAU"
  },
  {
    "code" : "1298",
    "display" : "MUAISOLIA"
  },
  {
    "code" : "848",
    "display" : "MUAMUA"
  },
  {
    "code" : "2063",
    "display" : "MUANA"
  },
  {
    "code" : "802",
    "display" : "MUANACULA"
  },
  {
    "code" : "1045",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "385",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "400",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "914",
    "display" : "MUANAICOLO"
  },
  {
    "code" : "1028",
    "display" : "MUANAIRA"
  },
  {
    "code" : "814",
    "display" : "MUANAIRA"
  },
  {
    "code" : "783",
    "display" : "MUANAKAULI"
  },
  {
    "code" : "784",
    "display" : "MUANAKAULI"
  },
  {
    "code" : "1033",
    "display" : "MUANICULA"
  },
  {
    "code" : "640",
    "display" : "MUANIVATU"
  },
  {
    "code" : "643",
    "display" : "MUANIVATU"
  },
  {
    "code" : "645",
    "display" : "MUANIVATU"
  },
  {
    "code" : "849",
    "display" : "MUNIA"
  },
  {
    "code" : "2020",
    "display" : "NABAI"
  },
  {
    "code" : "262",
    "display" : "NABAKAI"
  },
  {
    "code" : "275",
    "display" : "NABAKAI"
  },
  {
    "code" : "1243",
    "display" : "NABAMA"
  },
  {
    "code" : "2093",
    "display" : "NABATI"
  },
  {
    "code" : "1561",
    "display" : "NABAU"
  },
  {
    "code" : "1724",
    "display" : "NABAVATU"
  },
  {
    "code" : "1727",
    "display" : "NABAVATU"
  },
  {
    "code" : "1307",
    "display" : "NABEI"
  },
  {
    "code" : "1005",
    "display" : "NABEKAVU"
  },
  {
    "code" : "1165",
    "display" : "NABENA"
  },
  {
    "code" : "2174",
    "display" : "NABENA"
  },
  {
    "code" : "1406",
    "display" : "NABILI"
  },
  {
    "code" : "1394",
    "display" : "NABOKA"
  },
  {
    "code" : "1408",
    "display" : "NABOKA"
  },
  {
    "code" : "1260",
    "display" : "NABORO"
  },
  {
    "code" : "1265",
    "display" : "NABORO"
  },
  {
    "code" : "1266",
    "display" : "NABORO"
  },
  {
    "code" : "1267",
    "display" : "NABORO"
  },
  {
    "code" : "1672",
    "display" : "NABOTINI"
  },
  {
    "code" : "1673",
    "display" : "NABOTINI"
  },
  {
    "code" : "1974",
    "display" : "NABOU"
  },
  {
    "code" : "778",
    "display" : "NABOU"
  },
  {
    "code" : "1000",
    "display" : "NABOUONO"
  },
  {
    "code" : "1781",
    "display" : "NABOUTINI"
  },
  {
    "code" : "1796",
    "display" : "NABOUTINI"
  },
  {
    "code" : "2067",
    "display" : "NABOUTINI"
  },
  {
    "code" : "689",
    "display" : "NABOUTINI"
  },
  {
    "code" : "1597",
    "display" : "NABUA"
  },
  {
    "code" : "1607",
    "display" : "NABUA"
  },
  {
    "code" : "1981",
    "display" : "NABUA"
  },
  {
    "code" : "1159",
    "display" : "NABUBUCO"
  },
  {
    "code" : "1282",
    "display" : "NABUBUCO"
  },
  {
    "code" : "1283",
    "display" : "NABUBUCO"
  },
  {
    "code" : "1284",
    "display" : "NABUBUCO"
  },
  {
    "code" : "1285",
    "display" : "NABUBUCO"
  },
  {
    "code" : "1289",
    "display" : "NABUBUCO"
  },
  {
    "code" : "301",
    "display" : "NABUKAMA"
  },
  {
    "code" : "1096",
    "display" : "NABUKANI"
  },
  {
    "code" : "2033",
    "display" : "NABUKANI"
  },
  {
    "code" : "1334",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "1341",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "1342",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "414",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "415",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "422",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "423",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "881",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "1325",
    "display" : "NABUKEBUKE(KAI NAVITILEVU)"
  },
  {
    "code" : "1344",
    "display" : "NABUKEBUKE(LASELASE)"
  },
  {
    "code" : "1345",
    "display" : "NABUKEBUKE(LASELASE)(KAI NABORO)"
  },
  {
    "code" : "1340",
    "display" : "NABUKEBUKE(NABUKAVESI)"
  },
  {
    "code" : "1323",
    "display" : "NABUKEBUKE(NAILILILI)"
  },
  {
    "code" : "1338",
    "display" : "NABUKEBUKE(NAKAVU)"
  },
  {
    "code" : "1321",
    "display" : "NABUKEBUKE(NAMOSI)"
  },
  {
    "code" : "1322",
    "display" : "NABUKEBUKE(NAMOSI)(KAI VANUACA)"
  },
  {
    "code" : "1346",
    "display" : "NABUKEBUKE(NAMUAMUA)"
  },
  {
    "code" : "1347",
    "display" : "NABUKEBUKE(NAMUAMUA)(KAI NABORO)"
  },
  {
    "code" : "1353",
    "display" : "NABUKEBUKE(NAMUAMUA)(KAI NABORO)"
  },
  {
    "code" : "1354",
    "display" : "NABUKEBUKE(NAMUAMUA)(KAI NAKURUKURUVAKATINA)"
  },
  {
    "code" : "1326",
    "display" : "NABUKEBUKE(NAVUNIBAU)"
  },
  {
    "code" : "1327",
    "display" : "NABUKEBUKE(NAVUNIBAU)(KAI NABORO)"
  },
  {
    "code" : "1328",
    "display" : "NABUKEBUKE(NAVUNIBAU)(KAI NAVITILEVU)"
  },
  {
    "code" : "1329",
    "display" : "NABUKEBUKE(NAVUNIBAU)(KAI SOLOIRA)"
  },
  {
    "code" : "1348",
    "display" : "NABUKEBUKE(NAVUNIKABI)"
  },
  {
    "code" : "1349",
    "display" : "NABUKEBUKE(NAVUNIKABI)(KAI NAKOROWAIWAI)"
  },
  {
    "code" : "1350",
    "display" : "NABUKEBUKE(NAVUNIKABI)(KAI NASOROIWACA)"
  },
  {
    "code" : "1351",
    "display" : "NABUKEBUKE(NAVUNIKABI)(KAI NAVATUSILA)"
  },
  {
    "code" : "1352",
    "display" : "NABUKEBUKE(NAVUNIKABI)(KAI SOLOIRA)"
  },
  {
    "code" : "1335",
    "display" : "NABUKEBUKE(NAVUNISOCO)"
  },
  {
    "code" : "1337",
    "display" : "NABUKEBUKE(NAVUNISOCO)"
  },
  {
    "code" : "1355",
    "display" : "NABUKEBUKE(SALIADRAU)"
  },
  {
    "code" : "1356",
    "display" : "NABUKEBUKE(SALIADRAU)(KAI BUREYAKI)"
  },
  {
    "code" : "1357",
    "display" : "NABUKEBUKE(SALIADRAU)(KAI NAKURUKURUVAKATINI)"
  },
  {
    "code" : "1358",
    "display" : "NABUKEBUKE(SALIADRAU)(KAI NASILIMI)"
  },
  {
    "code" : "1359",
    "display" : "NABUKEBUKE(SALIADRAU)(KAI NAVUGAYAGO)"
  },
  {
    "code" : "1360",
    "display" : "NABUKEBUKE(SALIADRAU)(KAI SOLOIRA)"
  },
  {
    "code" : "1331",
    "display" : "NABUKEBUKE(TUBANASAVU)"
  },
  {
    "code" : "1261",
    "display" : "NABUKELEVU"
  },
  {
    "code" : "743",
    "display" : "NABUKELEVU"
  },
  {
    "code" : "1332",
    "display" : "NABULEBUKE(TUBANASAVU)(KAI NABORO)"
  },
  {
    "code" : "2086",
    "display" : "NABULEBULEWA"
  },
  {
    "code" : "2099",
    "display" : "NABULEBULEWA"
  },
  {
    "code" : "1909",
    "display" : "NABULI"
  },
  {
    "code" : "96",
    "display" : "NABULU"
  },
  {
    "code" : "1022",
    "display" : "NABUNA"
  },
  {
    "code" : "378",
    "display" : "NABUNA"
  },
  {
    "code" : "991",
    "display" : "NABUNA"
  },
  {
    "code" : "1397",
    "display" : "NABURE"
  },
  {
    "code" : "926",
    "display" : "NABURENI"
  },
  {
    "code" : "2083",
    "display" : "NABUTO"
  },
  {
    "code" : "412",
    "display" : "NABUTUBUTU"
  },
  {
    "code" : "1320",
    "display" : "NACAQARU"
  },
  {
    "code" : "135",
    "display" : "NACAQARU"
  },
  {
    "code" : "2184",
    "display" : "NACAQARU"
  },
  {
    "code" : "1286",
    "display" : "NACAVODO"
  },
  {
    "code" : "1290",
    "display" : "NACEBA"
  },
  {
    "code" : "2046",
    "display" : "NACERUKU"
  },
  {
    "code" : "2051",
    "display" : "NACERUKU"
  },
  {
    "code" : "1998",
    "display" : "NACOBUA"
  },
  {
    "code" : "2003",
    "display" : "NACOBUA"
  },
  {
    "code" : "2005",
    "display" : "NACOBUA"
  },
  {
    "code" : "1517",
    "display" : "NACOKAWA"
  },
  {
    "code" : "1518",
    "display" : "NACOKAWA"
  },
  {
    "code" : "1524",
    "display" : "NACOKAWA"
  },
  {
    "code" : "1526",
    "display" : "NACOKAWA"
  },
  {
    "code" : "1867",
    "display" : "NACOKONI"
  },
  {
    "code" : "685",
    "display" : "NACOLASE"
  },
  {
    "code" : "679",
    "display" : "NACOLASE(TOLUGA)"
  },
  {
    "code" : "1858",
    "display" : "NACOLO"
  },
  {
    "code" : "1846",
    "display" : "NACOLO(MUA)"
  },
  {
    "code" : "1859",
    "display" : "NACOLO(VAIKITU)"
  },
  {
    "code" : "923",
    "display" : "NACOTUBE"
  },
  {
    "code" : "1682",
    "display" : "NACOVU"
  },
  {
    "code" : "2139",
    "display" : "NACOVU"
  },
  {
    "code" : "1308",
    "display" : "NACOWALIVA"
  },
  {
    "code" : "1034",
    "display" : "NACULA"
  },
  {
    "code" : "1046",
    "display" : "NACULA"
  },
  {
    "code" : "1412",
    "display" : "NACULAVA"
  },
  {
    "code" : "1414",
    "display" : "NACULAVA"
  },
  {
    "code" : "1422",
    "display" : "NACULAVA"
  },
  {
    "code" : "956",
    "display" : "NACURUKAU"
  },
  {
    "code" : "1931",
    "display" : "NACURUMOCE(TUBARUA)"
  },
  {
    "code" : "1929",
    "display" : "NACURUMOCE(VAGA)"
  },
  {
    "code" : "2178",
    "display" : "NADAKUA"
  },
  {
    "code" : "1221",
    "display" : "NADAKUNI"
  },
  {
    "code" : "1236",
    "display" : "NADANUYA"
  },
  {
    "code" : "1244",
    "display" : "NADANUYA"
  },
  {
    "code" : "1292",
    "display" : "NADANUYA"
  },
  {
    "code" : "1233",
    "display" : "NADANUYA(NASIROTU)"
  },
  {
    "code" : "425",
    "display" : "NADARAGA"
  },
  {
    "code" : "436",
    "display" : "NADARAGA"
  },
  {
    "code" : "1250",
    "display" : "NADARAVAKAWALU"
  },
  {
    "code" : "1253",
    "display" : "NADARAVAKAWALU"
  },
  {
    "code" : "1256",
    "display" : "NADARAVAKAWALU"
  },
  {
    "code" : "1259",
    "display" : "NADARAVAKAWALU"
  },
  {
    "code" : "1675",
    "display" : "NADARO"
  },
  {
    "code" : "845",
    "display" : "NADAVE"
  },
  {
    "code" : "948",
    "display" : "NADAWA"
  },
  {
    "code" : "1699",
    "display" : "NADENAIVALU"
  },
  {
    "code" : "2068",
    "display" : "NADEREIVALU"
  },
  {
    "code" : "2071",
    "display" : "NADEREIVALU"
  },
  {
    "code" : "2118",
    "display" : "NADEREIVALU"
  },
  {
    "code" : "373",
    "display" : "NADI"
  },
  {
    "code" : "388",
    "display" : "NADI"
  },
  {
    "code" : "389",
    "display" : "NADI"
  },
  {
    "code" : "417",
    "display" : "NADI"
  },
  {
    "code" : "418",
    "display" : "NADI"
  },
  {
    "code" : "421",
    "display" : "NADI"
  },
  {
    "code" : "1090",
    "display" : "NADOGO"
  },
  {
    "code" : "470",
    "display" : "NADOGO"
  },
  {
    "code" : "473",
    "display" : "NADOGO"
  },
  {
    "code" : "481",
    "display" : "NADOGO"
  },
  {
    "code" : "487",
    "display" : "NADOGO"
  },
  {
    "code" : "489",
    "display" : "NADOGO"
  },
  {
    "code" : "193",
    "display" : "NADOKANA"
  },
  {
    "code" : "194",
    "display" : "NADOKANA"
  },
  {
    "code" : "1224",
    "display" : "NADOLOI"
  },
  {
    "code" : "1247",
    "display" : "NADOLOI"
  },
  {
    "code" : "2052",
    "display" : "NADOMIA"
  },
  {
    "code" : "189",
    "display" : "NADRAKUMA"
  },
  {
    "code" : "191",
    "display" : "NADRAKUMA"
  },
  {
    "code" : "1933",
    "display" : "NADRUKU"
  },
  {
    "code" : "1497",
    "display" : "NADRUKUBOTO"
  },
  {
    "code" : "1383",
    "display" : "NADRUMAI"
  },
  {
    "code" : "314",
    "display" : "NADUA"
  },
  {
    "code" : "315",
    "display" : "NADUA"
  },
  {
    "code" : "38",
    "display" : "NADUA"
  },
  {
    "code" : "2151",
    "display" : "NADUADUA (DELAIVATULEVU)"
  },
  {
    "code" : "2152",
    "display" : "NADUADUA (VATUVALE)"
  },
  {
    "code" : "1218",
    "display" : "NADUANUKU"
  },
  {
    "code" : "2053",
    "display" : "NADUKU"
  },
  {
    "code" : "1003",
    "display" : "NADURI"
  },
  {
    "code" : "669",
    "display" : "NADURI"
  },
  {
    "code" : "1100",
    "display" : "NADURU"
  },
  {
    "code" : "1101",
    "display" : "NADURU"
  },
  {
    "code" : "1103",
    "display" : "NADURU"
  },
  {
    "code" : "1106",
    "display" : "NADURU"
  },
  {
    "code" : "1107",
    "display" : "NADURU"
  },
  {
    "code" : "1930",
    "display" : "NADURUVESI"
  },
  {
    "code" : "2021",
    "display" : "NAGARORUA"
  },
  {
    "code" : "2078",
    "display" : "NAGILOGILO"
  },
  {
    "code" : "2158",
    "display" : "NAGILOGILO"
  },
  {
    "code" : "1189",
    "display" : "NAGOLE"
  },
  {
    "code" : "1209",
    "display" : "NAGOLE"
  },
  {
    "code" : "984",
    "display" : "NAGUSU"
  },
  {
    "code" : "687",
    "display" : "NAIBATI"
  },
  {
    "code" : "2047",
    "display" : "NAIBATISULI"
  },
  {
    "code" : "2004",
    "display" : "NAIBILI"
  },
  {
    "code" : "2088",
    "display" : "NAICULA"
  },
  {
    "code" : "2097",
    "display" : "NAICULA"
  },
  {
    "code" : "2114",
    "display" : "NAIGANI"
  },
  {
    "code" : "875",
    "display" : "NAIGANI"
  },
  {
    "code" : "2100",
    "display" : "NAIKASAKASA"
  },
  {
    "code" : "954",
    "display" : "NAIKASAKASA"
  },
  {
    "code" : "1992",
    "display" : "NAIKAWAGA"
  },
  {
    "code" : "2007",
    "display" : "NAILAGOLABA"
  },
  {
    "code" : "2009",
    "display" : "NAILAGOLABA"
  },
  {
    "code" : "2012",
    "display" : "NAILAGOLABA"
  },
  {
    "code" : "1879",
    "display" : "NAILARUBE"
  },
  {
    "code" : "132",
    "display" : "NAILAVUTU"
  },
  {
    "code" : "141",
    "display" : "NAILAVUTU"
  },
  {
    "code" : "2153",
    "display" : "NAILEGA"
  },
  {
    "code" : "466",
    "display" : "NAILOU"
  },
  {
    "code" : "482",
    "display" : "NAILOU"
  },
  {
    "code" : "2023",
    "display" : "NAIMALAVAU"
  },
  {
    "code" : "776",
    "display" : "NAIOTITU"
  },
  {
    "code" : "1707",
    "display" : "NAIOVA"
  },
  {
    "code" : "1863",
    "display" : "NAIOVA"
  },
  {
    "code" : "892",
    "display" : "NAIRAGAVESI"
  },
  {
    "code" : "1166",
    "display" : "NAIRAI"
  },
  {
    "code" : "1640",
    "display" : "NAIRARA"
  },
  {
    "code" : "654",
    "display" : "NAISAMUWAGA"
  },
  {
    "code" : "462",
    "display" : "NAISAQAI"
  },
  {
    "code" : "1119",
    "display" : "NAISAUWAGA"
  },
  {
    "code" : "1710",
    "display" : "NAISOGOBULI"
  },
  {
    "code" : "769",
    "display" : "NAISOGOCEVA"
  },
  {
    "code" : "698",
    "display" : "NAISOGOIKA"
  },
  {
    "code" : "702",
    "display" : "NAISOGOIKA"
  },
  {
    "code" : "1657",
    "display" : "NAISOGOLIKU"
  },
  {
    "code" : "1658",
    "display" : "NAISOGOLIKU (NAVALELAWA)"
  },
  {
    "code" : "1881",
    "display" : "NAISOGOVASA"
  },
  {
    "code" : "2155",
    "display" : "NAITASIRI (BOLE)"
  },
  {
    "code" : "2156",
    "display" : "NAITASIRI (NABURENICAGI)"
  },
  {
    "code" : "1220",
    "display" : "NAITAVUNI"
  },
  {
    "code" : "1222",
    "display" : "NAITAVUNI"
  },
  {
    "code" : "1232",
    "display" : "NAITAVUNI"
  },
  {
    "code" : "697",
    "display" : "NAITENA"
  },
  {
    "code" : "1995",
    "display" : "NAIVAKACAU"
  },
  {
    "code" : "1999",
    "display" : "NAIVAKACAU"
  },
  {
    "code" : "1996",
    "display" : "NAIVAKACAU(NAISAUSAU)"
  },
  {
    "code" : "2000",
    "display" : "NAIVAKACAU(NAKABUTA)"
  },
  {
    "code" : "2001",
    "display" : "NAIVAKACAU(NAQELEDAMU)"
  },
  {
    "code" : "2147",
    "display" : "NAIVAKACERE"
  },
  {
    "code" : "2137",
    "display" : "NAIVAKALAU"
  },
  {
    "code" : "1313",
    "display" : "NAIVAKATALEWAI"
  },
  {
    "code" : "672",
    "display" : "NAIVALIVALI"
  },
  {
    "code" : "674",
    "display" : "NAIVALIVALI"
  },
  {
    "code" : "773",
    "display" : "NAIVIBATI"
  },
  {
    "code" : "779",
    "display" : "NAIVIBATI"
  },
  {
    "code" : "816",
    "display" : "NAIVIDAMU"
  },
  {
    "code" : "949",
    "display" : "NAIVIDAMU"
  },
  {
    "code" : "952",
    "display" : "NAIVIDAMU"
  },
  {
    "code" : "2056",
    "display" : "NAIVIRIVOSA"
  },
  {
    "code" : "1210",
    "display" : "NAIVISERE"
  },
  {
    "code" : "694",
    "display" : "NAIVITAQANI"
  },
  {
    "code" : "2179",
    "display" : "NAIVUANI"
  },
  {
    "code" : "2054",
    "display" : "NAIWAU"
  },
  {
    "code" : "1174",
    "display" : "NAKAIDRAU"
  },
  {
    "code" : "1180",
    "display" : "NAKAIDRAU"
  },
  {
    "code" : "2055",
    "display" : "NAKAKASARA"
  },
  {
    "code" : "537",
    "display" : "NAKAMA"
  },
  {
    "code" : "1869",
    "display" : "NAKAMAKAMA"
  },
  {
    "code" : "724",
    "display" : "NAKAMAKAMA"
  },
  {
    "code" : "1495",
    "display" : "NAKARIA"
  },
  {
    "code" : "1315",
    "display" : "NAKARUKURUKU"
  },
  {
    "code" : "1731",
    "display" : "NAKASE"
  },
  {
    "code" : "1842",
    "display" : "NAKASEGA"
  },
  {
    "code" : "1782",
    "display" : "NAKASIMAI"
  },
  {
    "code" : "1797",
    "display" : "NAKASIMAI"
  },
  {
    "code" : "1319",
    "display" : "NAKATUBAIWALU"
  },
  {
    "code" : "1693",
    "display" : "NAKATUTU"
  },
  {
    "code" : "712",
    "display" : "NAKAUGASELE"
  },
  {
    "code" : "713",
    "display" : "NAKAUGASELE"
  },
  {
    "code" : "993",
    "display" : "NAKAUKILAGI"
  },
  {
    "code" : "2028",
    "display" : "NAKAULEVU"
  },
  {
    "code" : "1886",
    "display" : "NAKAURAKI"
  },
  {
    "code" : "366",
    "display" : "NAKAVAKEYA"
  },
  {
    "code" : "2022",
    "display" : "NAKELO"
  },
  {
    "code" : "2027",
    "display" : "NAKELO"
  },
  {
    "code" : "2041",
    "display" : "NAKELO"
  },
  {
    "code" : "937",
    "display" : "NAKOBUNA"
  },
  {
    "code" : "980",
    "display" : "NAKODU"
  },
  {
    "code" : "1207",
    "display" : "NAKORO"
  },
  {
    "code" : "1262",
    "display" : "NAKORO"
  },
  {
    "code" : "797",
    "display" : "NAKORO"
  },
  {
    "code" : "957",
    "display" : "NAKORO"
  },
  {
    "code" : "1178",
    "display" : "NAKORODUADUA"
  },
  {
    "code" : "1786",
    "display" : "NAKOROIGETI"
  },
  {
    "code" : "755",
    "display" : "NAKOROIJIOMA"
  },
  {
    "code" : "1829",
    "display" : "NAKOROIKELI"
  },
  {
    "code" : "759",
    "display" : "NAKOROISOSO"
  },
  {
    "code" : "766",
    "display" : "NAKOROISOSO"
  },
  {
    "code" : "767",
    "display" : "NAKOROISOSO"
  },
  {
    "code" : "771",
    "display" : "NAKOROISOSO"
  },
  {
    "code" : "772",
    "display" : "NAKOROISOSO"
  },
  {
    "code" : "699",
    "display" : "NAKOROLAMALAMA"
  },
  {
    "code" : "1890",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "1986",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "708",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "719",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "1815",
    "display" : "NAKOROLEVU(LEWA)"
  },
  {
    "code" : "1838",
    "display" : "NAKOROMATUA"
  },
  {
    "code" : "1056",
    "display" : "NAKOROQARA"
  },
  {
    "code" : "1688",
    "display" : "NAKOROQELE"
  },
  {
    "code" : "1630",
    "display" : "NAKOROSAGO"
  },
  {
    "code" : "663",
    "display" : "NAKOROSAKA"
  },
  {
    "code" : "1750",
    "display" : "NAKOROTABU"
  },
  {
    "code" : "1755",
    "display" : "NAKOROTABU"
  },
  {
    "code" : "1758",
    "display" : "NAKOROTABU"
  },
  {
    "code" : "1759",
    "display" : "NAKOROTABU"
  },
  {
    "code" : "896",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "1732",
    "display" : "NAKOROVIA"
  },
  {
    "code" : "1068",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "1268",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "1366",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "817",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "832",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "1160",
    "display" : "NAKOROWAQA"
  },
  {
    "code" : "1407",
    "display" : "NAKOYO"
  },
  {
    "code" : "1777",
    "display" : "NAKUAILAVA"
  },
  {
    "code" : "1799",
    "display" : "NAKUAILAVA"
  },
  {
    "code" : "1805",
    "display" : "NAKUAILAVA"
  },
  {
    "code" : "1403",
    "display" : "NAKUBULEVU"
  },
  {
    "code" : "1647",
    "display" : "NAKUBUTI"
  },
  {
    "code" : "1036",
    "display" : "NAKUKA"
  },
  {
    "code" : "2125",
    "display" : "NAKUKUCOKO"
  },
  {
    "code" : "2127",
    "display" : "NAKUKUCOKO"
  },
  {
    "code" : "2133",
    "display" : "NAKUKUCOKO"
  },
  {
    "code" : "884",
    "display" : "NAKUMINI"
  },
  {
    "code" : "890",
    "display" : "NAKUMINI"
  },
  {
    "code" : "1293",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "1916",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "1272",
    "display" : "NAKURUKURUVAKATINI(TOMUNA)"
  },
  {
    "code" : "1275",
    "display" : "NAKURUKURUVAKATINI(TOMUNA)"
  },
  {
    "code" : "1278",
    "display" : "NAKURUKURUVAKATINI(TOMUNA)"
  },
  {
    "code" : "1270",
    "display" : "NAKURUKURUVAKATINI(VATUKUBU)"
  },
  {
    "code" : "1273",
    "display" : "NAKURUKURUVAKATINI(VATUKUBU)"
  },
  {
    "code" : "1279",
    "display" : "NAKURUKURUVAKATINI(VATUKUBU)"
  },
  {
    "code" : "1367",
    "display" : "NAKURUKURUVAKATIUNI(NAITAUBALE)"
  },
  {
    "code" : "18",
    "display" : "NAKUSARAU"
  },
  {
    "code" : "73",
    "display" : "NAKUSARAU"
  },
  {
    "code" : "1074",
    "display" : "NALAGI"
  },
  {
    "code" : "1398",
    "display" : "NALAGI"
  },
  {
    "code" : "703",
    "display" : "NALAKE"
  },
  {
    "code" : "655",
    "display" : "NALASE"
  },
  {
    "code" : "1663",
    "display" : "NALAUBU"
  },
  {
    "code" : "693",
    "display" : "NALAVANI"
  },
  {
    "code" : "688",
    "display" : "NALECA"
  },
  {
    "code" : "2048",
    "display" : "NALECAVA"
  },
  {
    "code" : "1988",
    "display" : "NALEWADINA"
  },
  {
    "code" : "1271",
    "display" : "NALEYA (BURELEVU)"
  },
  {
    "code" : "1280",
    "display" : "NALEYA (BURELEVU)"
  },
  {
    "code" : "1281",
    "display" : "NALEYA (BURELEVU)"
  },
  {
    "code" : "1538",
    "display" : "NALIMOULEVU"
  },
  {
    "code" : "1192",
    "display" : "NALIWA"
  },
  {
    "code" : "1821",
    "display" : "NALIWANI"
  },
  {
    "code" : "1830",
    "display" : "NALIWANI"
  },
  {
    "code" : "1831",
    "display" : "NALIWANI"
  },
  {
    "code" : "1841",
    "display" : "NALIWANI"
  },
  {
    "code" : "1479",
    "display" : "NALOLO"
  },
  {
    "code" : "401",
    "display" : "NALOMATE"
  },
  {
    "code" : "407",
    "display" : "NALOMATE"
  },
  {
    "code" : "1474",
    "display" : "NALOTAWA"
  },
  {
    "code" : "2159",
    "display" : "NALOTO"
  },
  {
    "code" : "2160",
    "display" : "NALOTO"
  },
  {
    "code" : "2161",
    "display" : "NALOTO"
  },
  {
    "code" : "2163",
    "display" : "NALOTO"
  },
  {
    "code" : "1156",
    "display" : "NALOVIA"
  },
  {
    "code" : "882",
    "display" : "NALULU"
  },
  {
    "code" : "2034",
    "display" : "NALUNA"
  },
  {
    "code" : "1131",
    "display" : "NALUTU"
  },
  {
    "code" : "1136",
    "display" : "NALUTU"
  },
  {
    "code" : "1653",
    "display" : "NAMACUKU"
  },
  {
    "code" : "19",
    "display" : "NAMACUKU"
  },
  {
    "code" : "23",
    "display" : "NAMACUKU"
  },
  {
    "code" : "28",
    "display" : "NAMACUKU"
  },
  {
    "code" : "48",
    "display" : "NAMACUKU"
  },
  {
    "code" : "62",
    "display" : "NAMACUKU"
  },
  {
    "code" : "66",
    "display" : "NAMACUKU"
  },
  {
    "code" : "90",
    "display" : "NAMACUKU"
  },
  {
    "code" : "84",
    "display" : "NAMALO"
  },
  {
    "code" : "1006",
    "display" : "NAMAMA"
  },
  {
    "code" : "1008",
    "display" : "NAMAMA"
  },
  {
    "code" : "2044",
    "display" : "NAMARA"
  },
  {
    "code" : "851",
    "display" : "NAMASI"
  },
  {
    "code" : "1684",
    "display" : "NAMASIA"
  },
  {
    "code" : "1795",
    "display" : "NAMATAGAI"
  },
  {
    "code" : "1800",
    "display" : "NAMATAGAI"
  },
  {
    "code" : "1555",
    "display" : "NAMATAKU"
  },
  {
    "code" : "1557",
    "display" : "NAMATAKU"
  },
  {
    "code" : "1563",
    "display" : "NAMATAKU"
  },
  {
    "code" : "1567",
    "display" : "NAMATAKU"
  },
  {
    "code" : "342",
    "display" : "NAMATOKA"
  },
  {
    "code" : "343",
    "display" : "NAMATOKA"
  },
  {
    "code" : "344",
    "display" : "NAMATOKA"
  },
  {
    "code" : "474",
    "display" : "NAMEDRO"
  },
  {
    "code" : "479",
    "display" : "NAMEDRO"
  },
  {
    "code" : "491",
    "display" : "NAMEDRO"
  },
  {
    "code" : "968",
    "display" : "NAMEKETI"
  },
  {
    "code" : "2162",
    "display" : "NAMOA"
  },
  {
    "code" : "753",
    "display" : "NAMOCE"
  },
  {
    "code" : "1001",
    "display" : "NAMOLI"
  },
  {
    "code" : "1720",
    "display" : "NAMOLIBALE"
  },
  {
    "code" : "1721",
    "display" : "NAMOLIBALE"
  },
  {
    "code" : "1725",
    "display" : "NAMOLIBALE"
  },
  {
    "code" : "1728",
    "display" : "NAMOLIBALE"
  },
  {
    "code" : "1733",
    "display" : "NAMOLIBALE"
  },
  {
    "code" : "1172",
    "display" : "NAMOTO"
  },
  {
    "code" : "1173",
    "display" : "NAMOTO"
  },
  {
    "code" : "1181",
    "display" : "NAMOTO"
  },
  {
    "code" : "1182",
    "display" : "NAMOTO"
  },
  {
    "code" : "2175",
    "display" : "NAMOTO"
  },
  {
    "code" : "1634",
    "display" : "NAMOTUTU"
  },
  {
    "code" : "1637",
    "display" : "NAMOTUTU"
  },
  {
    "code" : "1651",
    "display" : "NAMOTUTU (NAICUVACUVA)"
  },
  {
    "code" : "680",
    "display" : "NAMUANA"
  },
  {
    "code" : "1118",
    "display" : "NAMUKA"
  },
  {
    "code" : "1392",
    "display" : "NAMUKA"
  },
  {
    "code" : "798",
    "display" : "NAMUKA"
  },
  {
    "code" : "770",
    "display" : "NAMULOMULO"
  },
  {
    "code" : "665",
    "display" : "NAMUNAWAI"
  },
  {
    "code" : "1225",
    "display" : "NANUKU"
  },
  {
    "code" : "163",
    "display" : "NANUKU"
  },
  {
    "code" : "1674",
    "display" : "NANUQALOTO(EXTINCT)"
  },
  {
    "code" : "1887",
    "display" : "NAOCODOGO"
  },
  {
    "code" : "1058",
    "display" : "NAODAMU"
  },
  {
    "code" : "962",
    "display" : "NAOLUTU"
  },
  {
    "code" : "2069",
    "display" : "NAOVINI"
  },
  {
    "code" : "1226",
    "display" : "NAQALI"
  },
  {
    "code" : "178",
    "display" : "NAQALITALA"
  },
  {
    "code" : "749",
    "display" : "NAQALOTU"
  },
  {
    "code" : "1316",
    "display" : "NAQARANIKAI"
  },
  {
    "code" : "483",
    "display" : "NAQARAVUTU"
  },
  {
    "code" : "2042",
    "display" : "NAQAU"
  },
  {
    "code" : "2098",
    "display" : "NAQELE"
  },
  {
    "code" : "2171",
    "display" : "NAQELEBA"
  },
  {
    "code" : "2176",
    "display" : "NAQELEBA"
  },
  {
    "code" : "1714",
    "display" : "NAQELEDAMU"
  },
  {
    "code" : "1715",
    "display" : "NAQELEDAMU"
  },
  {
    "code" : "1718",
    "display" : "NAQELEDAMU"
  },
  {
    "code" : "454",
    "display" : "NAQELELEVU"
  },
  {
    "code" : "106",
    "display" : "NAQELEUSA"
  },
  {
    "code" : "1689",
    "display" : "NAQELEVU"
  },
  {
    "code" : "1839",
    "display" : "NAQENIGANIVATU"
  },
  {
    "code" : "1843",
    "display" : "NAQENIGANIVATU"
  },
  {
    "code" : "1845",
    "display" : "NAQENIGANIVATU"
  },
  {
    "code" : "756",
    "display" : "NAQERE"
  },
  {
    "code" : "701",
    "display" : "NAQOLOTINI"
  },
  {
    "code" : "32",
    "display" : "NARAI"
  },
  {
    "code" : "164",
    "display" : "NARAIRAIYAGA"
  },
  {
    "code" : "918",
    "display" : "NARAMASI"
  },
  {
    "code" : "1904",
    "display" : "NAROCAKE"
  },
  {
    "code" : "820",
    "display" : "NAROCAKE"
  },
  {
    "code" : "1850",
    "display" : "NAROKO"
  },
  {
    "code" : "1856",
    "display" : "NAROKO"
  },
  {
    "code" : "75",
    "display" : "NAROYASI"
  },
  {
    "code" : "77",
    "display" : "NAROYASI"
  },
  {
    "code" : "81",
    "display" : "NAROYASI"
  },
  {
    "code" : "85",
    "display" : "NAROYASI"
  },
  {
    "code" : "86",
    "display" : "NAROYASI"
  },
  {
    "code" : "89",
    "display" : "NAROYASI"
  },
  {
    "code" : "380",
    "display" : "NARUWAI"
  },
  {
    "code" : "1175",
    "display" : "NASALIA"
  },
  {
    "code" : "294",
    "display" : "NASARA"
  },
  {
    "code" : "1376",
    "display" : "NASATOGO"
  },
  {
    "code" : "159",
    "display" : "NASAU"
  },
  {
    "code" : "1705",
    "display" : "NASAU"
  },
  {
    "code" : "1706",
    "display" : "NASAU"
  },
  {
    "code" : "1741",
    "display" : "NASAU"
  },
  {
    "code" : "2116",
    "display" : "NASAU"
  },
  {
    "code" : "2120",
    "display" : "NASAU"
  },
  {
    "code" : "2123",
    "display" : "NASAU"
  },
  {
    "code" : "2128",
    "display" : "NASAU"
  },
  {
    "code" : "835",
    "display" : "NASAU"
  },
  {
    "code" : "883",
    "display" : "NASAU"
  },
  {
    "code" : "985",
    "display" : "NASAU"
  },
  {
    "code" : "988",
    "display" : "NASAU"
  },
  {
    "code" : "2039",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "902",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "903",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "139",
    "display" : "NASAUNIVALU"
  },
  {
    "code" : "1552",
    "display" : "NASAUNIVALU"
  },
  {
    "code" : "1807",
    "display" : "NASAUSAUWAI"
  },
  {
    "code" : "1808",
    "display" : "NASAUSAUWAI"
  },
  {
    "code" : "1809",
    "display" : "NASAUSAUWAI"
  },
  {
    "code" : "1810",
    "display" : "NASAUSAUWAI"
  },
  {
    "code" : "1811",
    "display" : "NASAUSAUWAI"
  },
  {
    "code" : "1812",
    "display" : "NASAUSAUWAI"
  },
  {
    "code" : "1813",
    "display" : "NASAUSAUWAI"
  },
  {
    "code" : "2057",
    "display" : "NASAUTABU"
  },
  {
    "code" : "2180",
    "display" : "NASAUTOKA"
  },
  {
    "code" : "2170",
    "display" : "NASAUTOKA (BURENITU)"
  },
  {
    "code" : "2173",
    "display" : "NASAUTOKA (DELAI)"
  },
  {
    "code" : "1104",
    "display" : "NASAUVOU"
  },
  {
    "code" : "1105",
    "display" : "NASAUVOU"
  },
  {
    "code" : "521",
    "display" : "NASAVUSAVU"
  },
  {
    "code" : "526",
    "display" : "NASAVUSAVU"
  },
  {
    "code" : "1922",
    "display" : "NASAWASAWANA"
  },
  {
    "code" : "1528",
    "display" : "NASAWENE"
  },
  {
    "code" : "1137",
    "display" : "NASEALEVU"
  },
  {
    "code" : "1742",
    "display" : "NASEKASEKA"
  },
  {
    "code" : "2049",
    "display" : "NASEUVOU"
  },
  {
    "code" : "782",
    "display" : "NASEUVOU"
  },
  {
    "code" : "158",
    "display" : "NASEVARAVARA"
  },
  {
    "code" : "1670",
    "display" : "NASIGAIMATA"
  },
  {
    "code" : "1627",
    "display" : "NASIKAWA"
  },
  {
    "code" : "1628",
    "display" : "NASIKAWA"
  },
  {
    "code" : "1629",
    "display" : "NASIKAWA"
  },
  {
    "code" : "621",
    "display" : "NASIKOWAI"
  },
  {
    "code" : "1251",
    "display" : "NASILIMA"
  },
  {
    "code" : "1254",
    "display" : "NASILIMA"
  },
  {
    "code" : "1676",
    "display" : "NASILIMAI"
  },
  {
    "code" : "837",
    "display" : "NASOKI"
  },
  {
    "code" : "595",
    "display" : "NASOLEYA"
  },
  {
    "code" : "598",
    "display" : "NASOLEYA"
  },
  {
    "code" : "604",
    "display" : "NASOLEYA"
  },
  {
    "code" : "1230",
    "display" : "NASOLO"
  },
  {
    "code" : "1231",
    "display" : "NASOLO"
  },
  {
    "code" : "20",
    "display" : "NASOLO"
  },
  {
    "code" : "1783",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "1787",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "1789",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "1790",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "1287",
    "display" : "NASOQO"
  },
  {
    "code" : "973",
    "display" : "NASOQO"
  },
  {
    "code" : "1951",
    "display" : "NASOROIWACA"
  },
  {
    "code" : "1955",
    "display" : "NASOROIWACA"
  },
  {
    "code" : "1957",
    "display" : "NASOROIWACA"
  },
  {
    "code" : "1958",
    "display" : "NASOROIWACA"
  },
  {
    "code" : "1959",
    "display" : "NASOROIWACA"
  },
  {
    "code" : "1964",
    "display" : "NASOROIWACA"
  },
  {
    "code" : "614",
    "display" : "NASOROWA"
  },
  {
    "code" : "1120",
    "display" : "NASOVIVI"
  },
  {
    "code" : "444",
    "display" : "NASOVU"
  },
  {
    "code" : "445",
    "display" : "NASOVU"
  },
  {
    "code" : "446",
    "display" : "NASOVU"
  },
  {
    "code" : "453",
    "display" : "NASOVU"
  },
  {
    "code" : "455",
    "display" : "NASOVU"
  },
  {
    "code" : "460",
    "display" : "NASOVU"
  },
  {
    "code" : "463",
    "display" : "NASOVU"
  },
  {
    "code" : "390",
    "display" : "NASUVA"
  },
  {
    "code" : "392",
    "display" : "NASUVA"
  },
  {
    "code" : "397",
    "display" : "NASUVA"
  },
  {
    "code" : "442",
    "display" : "NASUVA"
  },
  {
    "code" : "1196",
    "display" : "NATABUIVALU"
  },
  {
    "code" : "2011",
    "display" : "NATAKALA"
  },
  {
    "code" : "866",
    "display" : "NATAULOA"
  },
  {
    "code" : "1816",
    "display" : "NATAUYA"
  },
  {
    "code" : "1817",
    "display" : "NATAUYA"
  },
  {
    "code" : "1818",
    "display" : "NATAUYA"
  },
  {
    "code" : "161",
    "display" : "NATAVACAKE"
  },
  {
    "code" : "1618",
    "display" : "NATAVAYA"
  },
  {
    "code" : "1303",
    "display" : "NATAVEA"
  },
  {
    "code" : "2062",
    "display" : "NATAVEYA"
  },
  {
    "code" : "754",
    "display" : "NATAWALEVU"
  },
  {
    "code" : "1317",
    "display" : "NATERUMAI"
  },
  {
    "code" : "1902",
    "display" : "NATERUMAI"
  },
  {
    "code" : "338",
    "display" : "NATIA"
  },
  {
    "code" : "940",
    "display" : "NATIALE"
  },
  {
    "code" : "1638",
    "display" : "NATILIVA"
  },
  {
    "code" : "1041",
    "display" : "NATOA"
  },
  {
    "code" : "644",
    "display" : "NATOAIKA"
  },
  {
    "code" : "646",
    "display" : "NATOAIKA"
  },
  {
    "code" : "2064",
    "display" : "NATOGADRAVU"
  },
  {
    "code" : "827",
    "display" : "NATOKALAU"
  },
  {
    "code" : "828",
    "display" : "NATOKALAU"
  },
  {
    "code" : "1641",
    "display" : "NATOKEA"
  },
  {
    "code" : "1643",
    "display" : "NATOKEA"
  },
  {
    "code" : "1084",
    "display" : "NATOLATIBITIBI"
  },
  {
    "code" : "402",
    "display" : "NATOMATE"
  },
  {
    "code" : "660",
    "display" : "NATOVATU"
  },
  {
    "code" : "302",
    "display" : "NATUBASA"
  },
  {
    "code" : "730",
    "display" : "NATURU"
  },
  {
    "code" : "2189",
    "display" : "Naturuku"
  },
  {
    "code" : "853",
    "display" : "NATURUKU"
  },
  {
    "code" : "2058",
    "display" : "NATURUTURUKULA"
  },
  {
    "code" : "728",
    "display" : "NATUSARA(BULIYA)"
  },
  {
    "code" : "729",
    "display" : "NATUSARA(DRAVUNI)"
  },
  {
    "code" : "136",
    "display" : "NATUTALE"
  },
  {
    "code" : "675",
    "display" : "NATUVULOKA"
  },
  {
    "code" : "1021",
    "display" : "NAUA"
  },
  {
    "code" : "1121",
    "display" : "NAUA"
  },
  {
    "code" : "760",
    "display" : "NAUAUA"
  },
  {
    "code" : "353",
    "display" : "NAUAVA"
  },
  {
    "code" : "365",
    "display" : "NAUAVA"
  },
  {
    "code" : "1770",
    "display" : "NAULANA"
  },
  {
    "code" : "662",
    "display" : "NAULANA"
  },
  {
    "code" : "671",
    "display" : "NAULANA"
  },
  {
    "code" : "983",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "1918",
    "display" : "NAULUVATU"
  },
  {
    "code" : "811",
    "display" : "NAULUVATU"
  },
  {
    "code" : "819",
    "display" : "NAULUVATU"
  },
  {
    "code" : "1972",
    "display" : "NAUTODUA"
  },
  {
    "code" : "1983",
    "display" : "NAUTODUA"
  },
  {
    "code" : "477",
    "display" : "NAUTOSOLO"
  },
  {
    "code" : "506",
    "display" : "NAUTOSOLO"
  },
  {
    "code" : "2135",
    "display" : "NAUTU"
  },
  {
    "code" : "747",
    "display" : "NAUTU"
  },
  {
    "code" : "972",
    "display" : "NAUTU"
  },
  {
    "code" : "107",
    "display" : "NAVADAMU"
  },
  {
    "code" : "543",
    "display" : "NAVADRA"
  },
  {
    "code" : "554",
    "display" : "NAVADRA"
  },
  {
    "code" : "561",
    "display" : "NAVADRA"
  },
  {
    "code" : "656",
    "display" : "NAVAKA"
  },
  {
    "code" : "1007",
    "display" : "NAVAKALAMA"
  },
  {
    "code" : "367",
    "display" : "NAVAKASIGA"
  },
  {
    "code" : "1868",
    "display" : "NAVAKASOBUOKA"
  },
  {
    "code" : "1917",
    "display" : "NAVAKAVU"
  },
  {
    "code" : "1921",
    "display" : "NAVAKAVU"
  },
  {
    "code" : "566",
    "display" : "NAVAKI"
  },
  {
    "code" : "570",
    "display" : "NAVAKI"
  },
  {
    "code" : "2167",
    "display" : "NAVALAVUQA"
  },
  {
    "code" : "1771",
    "display" : "NAVASIA"
  },
  {
    "code" : "1740",
    "display" : "NAVATU"
  },
  {
    "code" : "1743",
    "display" : "NAVATU"
  },
  {
    "code" : "391",
    "display" : "NAVATU"
  },
  {
    "code" : "393",
    "display" : "NAVATU"
  },
  {
    "code" : "419",
    "display" : "NAVATU"
  },
  {
    "code" : "544",
    "display" : "NAVATU"
  },
  {
    "code" : "546",
    "display" : "NAVATU"
  },
  {
    "code" : "558",
    "display" : "NAVATU"
  },
  {
    "code" : "562",
    "display" : "NAVATU"
  },
  {
    "code" : "563",
    "display" : "NAVATU"
  },
  {
    "code" : "1649",
    "display" : "NAVATU (NAVALELAWA)"
  },
  {
    "code" : "1652",
    "display" : "NAVATU (NAVALELAWA)"
  },
  {
    "code" : "1650",
    "display" : "NAVATU (NIUYABABA)"
  },
  {
    "code" : "637",
    "display" : "NAVATUKAWA"
  },
  {
    "code" : "647",
    "display" : "NAVATUKAWA"
  },
  {
    "code" : "113",
    "display" : "NAVATULEVU"
  },
  {
    "code" : "116",
    "display" : "NAVATULEVU"
  },
  {
    "code" : "241",
    "display" : "NAVATULEVU"
  },
  {
    "code" : "529",
    "display" : "NAVATUMA"
  },
  {
    "code" : "533",
    "display" : "NAVATUMA"
  },
  {
    "code" : "1763",
    "display" : "NAVATUSA"
  },
  {
    "code" : "1768",
    "display" : "NAVATUSA"
  },
  {
    "code" : "1776",
    "display" : "NAVATUSA"
  },
  {
    "code" : "1596",
    "display" : "NAVATUSILA"
  },
  {
    "code" : "1833",
    "display" : "NAVATUVOKA"
  },
  {
    "code" : "1722",
    "display" : "NAVAUTABA"
  },
  {
    "code" : "186",
    "display" : "NAVAUVAU"
  },
  {
    "code" : "1989",
    "display" : "NAVEISERE"
  },
  {
    "code" : "619",
    "display" : "NAVESI"
  },
  {
    "code" : "628",
    "display" : "NAVESI"
  },
  {
    "code" : "629",
    "display" : "NAVESI"
  },
  {
    "code" : "634",
    "display" : "NAVESI"
  },
  {
    "code" : "641",
    "display" : "NAVESI"
  },
  {
    "code" : "648",
    "display" : "NAVESI"
  },
  {
    "code" : "465",
    "display" : "NAVESIBASAGA"
  },
  {
    "code" : "1085",
    "display" : "NAVIRI"
  },
  {
    "code" : "1186",
    "display" : "NAVIRITU"
  },
  {
    "code" : "775",
    "display" : "NAVIROBA"
  },
  {
    "code" : "2059",
    "display" : "NAVIROUROU"
  },
  {
    "code" : "1852",
    "display" : "NAVISAMA"
  },
  {
    "code" : "325",
    "display" : "NAVITI"
  },
  {
    "code" : "1171",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "1240",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "1249",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "1252",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "1257",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "1258",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "1690",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "1772",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "2134",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "1853",
    "display" : "NAVITINI(MACAVANI)"
  },
  {
    "code" : "2013",
    "display" : "NAVITOMI"
  },
  {
    "code" : "127",
    "display" : "NAVO"
  },
  {
    "code" : "1895",
    "display" : "NAVOKAI"
  },
  {
    "code" : "1644",
    "display" : "NAVOLAU (NAMOTUTU)"
  },
  {
    "code" : "1913",
    "display" : "NAVOVULA"
  },
  {
    "code" : "1116",
    "display" : "NAVUA"
  },
  {
    "code" : "1314",
    "display" : "NAVUAKECE"
  },
  {
    "code" : "1318",
    "display" : "NAVUAKECE"
  },
  {
    "code" : "1574",
    "display" : "NAVUAKORO"
  },
  {
    "code" : "1575",
    "display" : "NAVUAKORO"
  },
  {
    "code" : "1579",
    "display" : "NAVUAKORO"
  },
  {
    "code" : "874",
    "display" : "NAVUANIMOLI"
  },
  {
    "code" : "1798",
    "display" : "NAVUANISAQIWA"
  },
  {
    "code" : "1635",
    "display" : "NAVUAVUA"
  },
  {
    "code" : "1185",
    "display" : "NAVUCU"
  },
  {
    "code" : "1849",
    "display" : "NAVUDRAU"
  },
  {
    "code" : "1860",
    "display" : "NAVUDRAU"
  },
  {
    "code" : "1336",
    "display" : "NAVUGAYAGO"
  },
  {
    "code" : "907",
    "display" : "NAVUIVULA"
  },
  {
    "code" : "160",
    "display" : "NAVUKE"
  },
  {
    "code" : "1255",
    "display" : "NAVUNIASI"
  },
  {
    "code" : "1235",
    "display" : "NAVUNIDRALA"
  },
  {
    "code" : "1169",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "2075",
    "display" : "NAVUNISEA"
  },
  {
    "code" : "2080",
    "display" : "NAVUNISEA"
  },
  {
    "code" : "2081",
    "display" : "NAVUNISEA"
  },
  {
    "code" : "1263",
    "display" : "NAVUNITIVI"
  },
  {
    "code" : "2149",
    "display" : "NAVUNIUTO"
  },
  {
    "code" : "1611",
    "display" : "NAVUNUMA"
  },
  {
    "code" : "1152",
    "display" : "NAVURATAU"
  },
  {
    "code" : "1153",
    "display" : "NAVURATAU"
  },
  {
    "code" : "1154",
    "display" : "NAVURATAU"
  },
  {
    "code" : "941",
    "display" : "NAVURE"
  },
  {
    "code" : "950",
    "display" : "NAVURE"
  },
  {
    "code" : "1708",
    "display" : "NAVUSAKA"
  },
  {
    "code" : "715",
    "display" : "NAVUSALEVU"
  },
  {
    "code" : "860",
    "display" : "NAVUSAQA"
  },
  {
    "code" : "1595",
    "display" : "NAVUTA"
  },
  {
    "code" : "928",
    "display" : "NAVUTIVANUA"
  },
  {
    "code" : "933",
    "display" : "NAVUTIWAI"
  },
  {
    "code" : "942",
    "display" : "NAVUTOKA"
  },
  {
    "code" : "1288",
    "display" : "NAVUTOSARA"
  },
  {
    "code" : "1086",
    "display" : "NAVUTU"
  },
  {
    "code" : "1746",
    "display" : "NAVUTU"
  },
  {
    "code" : "1747",
    "display" : "NAVUTU"
  },
  {
    "code" : "1751",
    "display" : "NAVUTU"
  },
  {
    "code" : "1753",
    "display" : "NAVUTU"
  },
  {
    "code" : "1756",
    "display" : "NAVUTU"
  },
  {
    "code" : "1024",
    "display" : "NAVUTUREREGA"
  },
  {
    "code" : "1197",
    "display" : "NAWADAMU"
  },
  {
    "code" : "2117",
    "display" : "NAWAIBUTA"
  },
  {
    "code" : "2121",
    "display" : "NAWAIBUTA"
  },
  {
    "code" : "2124",
    "display" : "NAWAIBUTA"
  },
  {
    "code" : "2131",
    "display" : "NAWAIBUTA"
  },
  {
    "code" : "1200",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "1211",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "1215",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "1778",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "1792",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "1801",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "1803",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "1987",
    "display" : "NAWAINOVO"
  },
  {
    "code" : "666",
    "display" : "NAWAIRUKU"
  },
  {
    "code" : "661",
    "display" : "NAWAISA"
  },
  {
    "code" : "147",
    "display" : "NAWAKA"
  },
  {
    "code" : "2015",
    "display" : "NAWAKURA"
  },
  {
    "code" : "7",
    "display" : "NAWALOLO"
  },
  {
    "code" : "1667",
    "display" : "NAWAQA"
  },
  {
    "code" : "1227",
    "display" : "NAWAQAIVEDE"
  },
  {
    "code" : "1851",
    "display" : "NAWAQAVESI(VAIDOKO)"
  },
  {
    "code" : "1857",
    "display" : "NAWAQAVESI(VAIDOKO)"
  },
  {
    "code" : "171",
    "display" : "NAWAQESARA"
  },
  {
    "code" : "1193",
    "display" : "NAWARAI"
  },
  {
    "code" : "996",
    "display" : "NAWAVE"
  },
  {
    "code" : "1700",
    "display" : "NAWAYAGA"
  },
  {
    "code" : "539",
    "display" : "NAWENI"
  },
  {
    "code" : "540",
    "display" : "NAWENI"
  },
  {
    "code" : "82",
    "display" : "NAYABE"
  },
  {
    "code" : "1985",
    "display" : "NAYAUMUNU"
  },
  {
    "code" : "394",
    "display" : "NAYAVAYAVASE"
  },
  {
    "code" : "1204",
    "display" : "NAYAVUMATA"
  },
  {
    "code" : "1919",
    "display" : "NAYAVUMATA"
  },
  {
    "code" : "291",
    "display" : "NE"
  },
  {
    "code" : "1054",
    "display" : "NIKA"
  },
  {
    "code" : "774",
    "display" : "NIUBUTO"
  },
  {
    "code" : "1737",
    "display" : "NIWAU"
  },
  {
    "code" : "1898",
    "display" : "NOCO"
  },
  {
    "code" : "182",
    "display" : "NOI BORO"
  },
  {
    "code" : "184",
    "display" : "NOI BORO"
  },
  {
    "code" : "1932",
    "display" : "NOI KOROLEVU"
  },
  {
    "code" : "1934",
    "display" : "NOI KOROLEVU"
  },
  {
    "code" : "1936",
    "display" : "NOI KOROLEVU"
  },
  {
    "code" : "1937",
    "display" : "NOI KOROLEVU"
  },
  {
    "code" : "1938",
    "display" : "NOI KOROLEVU"
  },
  {
    "code" : "1942",
    "display" : "NOI KOROLEVU"
  },
  {
    "code" : "1948",
    "display" : "NOI KOROLEVU(VUNIBAU)"
  },
  {
    "code" : "153",
    "display" : "NOI KOROTOGO"
  },
  {
    "code" : "1452",
    "display" : "NOI LAU"
  },
  {
    "code" : "1455",
    "display" : "NOI LAU"
  },
  {
    "code" : "1506",
    "display" : "NOI MADUDU"
  },
  {
    "code" : "1449",
    "display" : "NOI MAROU"
  },
  {
    "code" : "1609",
    "display" : "NOI NABUA"
  },
  {
    "code" : "1610",
    "display" : "NOI NABUA"
  },
  {
    "code" : "1612",
    "display" : "NOI NABUA"
  },
  {
    "code" : "1935",
    "display" : "NOI NACULAVA"
  },
  {
    "code" : "119",
    "display" : "NOI NAIQORO"
  },
  {
    "code" : "120",
    "display" : "NOI NAIQORO"
  },
  {
    "code" : "1535",
    "display" : "NOI NAROGI"
  },
  {
    "code" : "1533",
    "display" : "NOI NASESEVIA"
  },
  {
    "code" : "185",
    "display" : "NOI NATUALEKA"
  },
  {
    "code" : "128",
    "display" : "NOI TAKUCI"
  },
  {
    "code" : "1395",
    "display" : "NOI TOGA"
  },
  {
    "code" : "1396",
    "display" : "NOI TOGA"
  },
  {
    "code" : "1402",
    "display" : "NOI TOGA"
  },
  {
    "code" : "1404",
    "display" : "NOI TOGA"
  },
  {
    "code" : "1481",
    "display" : "NOI TORUKU"
  },
  {
    "code" : "1415",
    "display" : "NOI TUBAI"
  },
  {
    "code" : "1417",
    "display" : "NOI TUBAI"
  },
  {
    "code" : "1427",
    "display" : "NOI TUBAI"
  },
  {
    "code" : "1428",
    "display" : "NOI TUBAI"
  },
  {
    "code" : "168",
    "display" : "NOI TUBAI"
  },
  {
    "code" : "1949",
    "display" : "NOI TUBAI"
  },
  {
    "code" : "1953",
    "display" : "NOI TUBAI"
  },
  {
    "code" : "172",
    "display" : "NOI VATUMA"
  },
  {
    "code" : "183",
    "display" : "NOI VATUMA"
  },
  {
    "code" : "148",
    "display" : "NOI VUNATOTO"
  },
  {
    "code" : "1564",
    "display" : "NOI WAI"
  },
  {
    "code" : "1399",
    "display" : "NOI WEREDRUGA"
  },
  {
    "code" : "1400",
    "display" : "NOI WEREDRUGA"
  },
  {
    "code" : "129",
    "display" : "NOI YARO"
  },
  {
    "code" : "1529",
    "display" : "NOI YASAWA"
  },
  {
    "code" : "174",
    "display" : "NOI YASAWA"
  },
  {
    "code" : "1572",
    "display" : "NOIKORO"
  },
  {
    "code" : "1276",
    "display" : "NOIMALO"
  },
  {
    "code" : "1277",
    "display" : "NOIMALO"
  },
  {
    "code" : "1891",
    "display" : "NOKONOKO"
  },
  {
    "code" : "1065",
    "display" : "NUBU"
  },
  {
    "code" : "1072",
    "display" : "NUBU"
  },
  {
    "code" : "1127",
    "display" : "NUBU"
  },
  {
    "code" : "1516",
    "display" : "NUBU"
  },
  {
    "code" : "199",
    "display" : "NUBU"
  },
  {
    "code" : "200",
    "display" : "NUBU"
  },
  {
    "code" : "201",
    "display" : "NUBU"
  },
  {
    "code" : "202",
    "display" : "NUBU"
  },
  {
    "code" : "203",
    "display" : "NUBU"
  },
  {
    "code" : "204",
    "display" : "NUBU"
  },
  {
    "code" : "205",
    "display" : "NUBU"
  },
  {
    "code" : "207",
    "display" : "NUBU"
  },
  {
    "code" : "209",
    "display" : "NUBU"
  },
  {
    "code" : "211",
    "display" : "NUBU"
  },
  {
    "code" : "212",
    "display" : "NUBU"
  },
  {
    "code" : "213",
    "display" : "NUBU"
  },
  {
    "code" : "214",
    "display" : "NUBU"
  },
  {
    "code" : "215",
    "display" : "NUBU"
  },
  {
    "code" : "796",
    "display" : "NUBURAVI"
  },
  {
    "code" : "1228",
    "display" : "NUBUTOLU"
  },
  {
    "code" : "1373",
    "display" : "NUKU"
  },
  {
    "code" : "2065",
    "display" : "NUKU"
  },
  {
    "code" : "1013",
    "display" : "NUKUBATI"
  },
  {
    "code" : "599",
    "display" : "NUKUBOLU"
  },
  {
    "code" : "600",
    "display" : "NUKUBOLU"
  },
  {
    "code" : "601",
    "display" : "NUKUBOLU"
  },
  {
    "code" : "602",
    "display" : "NUKUBOLU"
  },
  {
    "code" : "607",
    "display" : "NUKUBOLU"
  },
  {
    "code" : "408",
    "display" : "NUKUDAMU"
  },
  {
    "code" : "799",
    "display" : "NUKULEKA"
  },
  {
    "code" : "555",
    "display" : "NUKULOA"
  },
  {
    "code" : "673",
    "display" : "NUKUNAWA"
  },
  {
    "code" : "676",
    "display" : "NUKUNAWA"
  },
  {
    "code" : "686",
    "display" : "NUKUNAWA(WELA)"
  },
  {
    "code" : "1874",
    "display" : "NUKUTABUA"
  },
  {
    "code" : "1941",
    "display" : "NUKUTABUA"
  },
  {
    "code" : "1549",
    "display" : "NUKUVURA"
  },
  {
    "code" : "1550",
    "display" : "NUKUVURA"
  },
  {
    "code" : "1553",
    "display" : "NUKUVURA"
  },
  {
    "code" : "1554",
    "display" : "NUKUVURA"
  },
  {
    "code" : "1565",
    "display" : "NUKUVURA"
  },
  {
    "code" : "1570",
    "display" : "NUKUVURA"
  },
  {
    "code" : "815",
    "display" : "OGEA"
  },
  {
    "code" : "861",
    "display" : "ONEATA"
  },
  {
    "code" : "804",
    "display" : "ONOLEVU"
  },
  {
    "code" : "530",
    "display" : "ONOVA"
  },
  {
    "code" : "534",
    "display" : "ONOVA"
  },
  {
    "code" : "1239",
    "display" : "OVALAU"
  },
  {
    "code" : "1305",
    "display" : "OVALAU"
  },
  {
    "code" : "854",
    "display" : "QALA"
  },
  {
    "code" : "745",
    "display" : "QALI-I-RA"
  },
  {
    "code" : "2105",
    "display" : "QALIBURE"
  },
  {
    "code" : "829",
    "display" : "QALIKARUA"
  },
  {
    "code" : "864",
    "display" : "QALILEVU"
  },
  {
    "code" : "869",
    "display" : "QALILEVU"
  },
  {
    "code" : "974",
    "display" : "QALILEVU"
  },
  {
    "code" : "863",
    "display" : "QALISAU"
  },
  {
    "code" : "871",
    "display" : "QALISAU"
  },
  {
    "code" : "911",
    "display" : "QALISAU"
  },
  {
    "code" : "522",
    "display" : "QALITU"
  },
  {
    "code" : "524",
    "display" : "QALITU"
  },
  {
    "code" : "528",
    "display" : "QALITU"
  },
  {
    "code" : "844",
    "display" : "QALITU"
  },
  {
    "code" : "862",
    "display" : "QALITU"
  },
  {
    "code" : "966",
    "display" : "QALITU"
  },
  {
    "code" : "975",
    "display" : "QALITU"
  },
  {
    "code" : "981",
    "display" : "QALITU"
  },
  {
    "code" : "970",
    "display" : "QALITUIGAU"
  },
  {
    "code" : "1977",
    "display" : "QALIVAKABAU(NAKOROIVAU)"
  },
  {
    "code" : "1978",
    "display" : "QALIVAKABAU(NAMUKA)"
  },
  {
    "code" : "885",
    "display" : "QALIVAKALOI"
  },
  {
    "code" : "887",
    "display" : "QALIVAKALOI"
  },
  {
    "code" : "1764",
    "display" : "QAQA"
  },
  {
    "code" : "1047",
    "display" : "QAQARAVU"
  },
  {
    "code" : "1057",
    "display" : "QAQARAVU"
  },
  {
    "code" : "960",
    "display" : "QARANI"
  },
  {
    "code" : "459",
    "display" : "QARANIYAKU"
  },
  {
    "code" : "1035",
    "display" : "QAWA"
  },
  {
    "code" : "1055",
    "display" : "QAWA"
  },
  {
    "code" : "2168",
    "display" : "QELEMA"
  },
  {
    "code" : "1122",
    "display" : "QELEWARA"
  },
  {
    "code" : "1123",
    "display" : "QELEWARA"
  },
  {
    "code" : "1659",
    "display" : "QILAQILA"
  },
  {
    "code" : "1660",
    "display" : "QILAQILA (VUNITOGOLOA)"
  },
  {
    "code" : "1042",
    "display" : "QOIBAU"
  },
  {
    "code" : "1134",
    "display" : "QOQOBOU"
  },
  {
    "code" : "339",
    "display" : "RA"
  },
  {
    "code" : "340",
    "display" : "RA"
  },
  {
    "code" : "341",
    "display" : "RA"
  },
  {
    "code" : "173",
    "display" : "RAIWAQA"
  },
  {
    "code" : "180",
    "display" : "RAIWAQA"
  },
  {
    "code" : "681",
    "display" : "RAKIRAKI"
  },
  {
    "code" : "1194",
    "display" : "RARA"
  },
  {
    "code" : "1645",
    "display" : "RARA"
  },
  {
    "code" : "2164",
    "display" : "RARA"
  },
  {
    "code" : "2166",
    "display" : "RARA"
  },
  {
    "code" : "2181",
    "display" : "RARA"
  },
  {
    "code" : "306",
    "display" : "RARA"
  },
  {
    "code" : "165",
    "display" : "RARAWAQA"
  },
  {
    "code" : "908",
    "display" : "RATURAGA"
  },
  {
    "code" : "750",
    "display" : "RAUNI"
  },
  {
    "code" : "586",
    "display" : "RAVINIVATU"
  },
  {
    "code" : "1012",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "1924",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "348",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "368",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "371",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "374",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "733",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "830",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "691",
    "display" : "RAVITAKI"
  },
  {
    "code" : "2002",
    "display" : "RAVUNIVUGALEI"
  },
  {
    "code" : "1738",
    "display" : "REWAISAVU"
  },
  {
    "code" : "1559",
    "display" : "REWASALI"
  },
  {
    "code" : "2043",
    "display" : "ROKISI"
  },
  {
    "code" : "1212",
    "display" : "ROKOTUITAI"
  },
  {
    "code" : "963",
    "display" : "ROKOWIRI"
  },
  {
    "code" : "1626",
    "display" : "RUAILEVU"
  },
  {
    "code" : "181",
    "display" : "RUKURUKU"
  },
  {
    "code" : "1997",
    "display" : "RUKURUKU"
  },
  {
    "code" : "347",
    "display" : "RUKURUKU"
  },
  {
    "code" : "349",
    "display" : "RUKURUKU"
  },
  {
    "code" : "364",
    "display" : "RUKURUKU"
  },
  {
    "code" : "250",
    "display" : "SABUTOYATOYA"
  },
  {
    "code" : "328",
    "display" : "SABUTOYATOYA"
  },
  {
    "code" : "21",
    "display" : "SAGUNU"
  },
  {
    "code" : "1668",
    "display" : "SALA"
  },
  {
    "code" : "1723",
    "display" : "SALADINA"
  },
  {
    "code" : "1726",
    "display" : "SALADINA"
  },
  {
    "code" : "1729",
    "display" : "SALADINA"
  },
  {
    "code" : "2129",
    "display" : "SALATU"
  },
  {
    "code" : "915",
    "display" : "SALATU"
  },
  {
    "code" : "840",
    "display" : "SALIA"
  },
  {
    "code" : "1363",
    "display" : "SANASANA"
  },
  {
    "code" : "1364",
    "display" : "SANASANA(KAI BATIWAI)"
  },
  {
    "code" : "494",
    "display" : "SAQANI"
  },
  {
    "code" : "269",
    "display" : "SAQELE"
  },
  {
    "code" : "166",
    "display" : "SARAVA"
  },
  {
    "code" : "8",
    "display" : "SARAVA"
  },
  {
    "code" : "1132",
    "display" : "SASA"
  },
  {
    "code" : "1139",
    "display" : "SASA"
  },
  {
    "code" : "1141",
    "display" : "SASA"
  },
  {
    "code" : "1761",
    "display" : "SAU"
  },
  {
    "code" : "1766",
    "display" : "SAU"
  },
  {
    "code" : "1775",
    "display" : "SAU"
  },
  {
    "code" : "144",
    "display" : "SAUMATA"
  },
  {
    "code" : "145",
    "display" : "SAUMATA"
  },
  {
    "code" : "1094",
    "display" : "SAUNIDUNA"
  },
  {
    "code" : "1584",
    "display" : "SAUNOKONOKO"
  },
  {
    "code" : "1677",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "958",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "969",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "137",
    "display" : "SAUVANA"
  },
  {
    "code" : "1128",
    "display" : "SAVU"
  },
  {
    "code" : "1861",
    "display" : "SAVU"
  },
  {
    "code" : "1296",
    "display" : "SAVULA"
  },
  {
    "code" : "1078",
    "display" : "SAVURITI"
  },
  {
    "code" : "2040",
    "display" : "SAWA"
  },
  {
    "code" : "951",
    "display" : "SAWAIEKE"
  },
  {
    "code" : "1087",
    "display" : "SAWANA"
  },
  {
    "code" : "898",
    "display" : "SAWANIIKA"
  },
  {
    "code" : "2094",
    "display" : "SAWATINI"
  },
  {
    "code" : "1925",
    "display" : "SAWAU"
  },
  {
    "code" : "1927",
    "display" : "SAWAU(VAGADRA)"
  },
  {
    "code" : "1950",
    "display" : "SAYAKE"
  },
  {
    "code" : "1952",
    "display" : "SAYAKE"
  },
  {
    "code" : "1956",
    "display" : "SAYAKE"
  },
  {
    "code" : "1960",
    "display" : "SAYAKE"
  },
  {
    "code" : "1143",
    "display" : "SEAQAQA"
  },
  {
    "code" : "1146",
    "display" : "SEAQAQA"
  },
  {
    "code" : "653",
    "display" : "SEAQAQA"
  },
  {
    "code" : "149",
    "display" : "SENIBUA"
  },
  {
    "code" : "846",
    "display" : "SENIMOLI"
  },
  {
    "code" : "1294",
    "display" : "SESE"
  },
  {
    "code" : "369",
    "display" : "SESE"
  },
  {
    "code" : "1190",
    "display" : "SIKO"
  },
  {
    "code" : "1161",
    "display" : "SIKO (TT. 120 - 123)"
  },
  {
    "code" : "1167",
    "display" : "SIKO(VUNIDUBA)"
  },
  {
    "code" : "117",
    "display" : "SILA"
  },
  {
    "code" : "1062",
    "display" : "SOGOBIYAU"
  },
  {
    "code" : "1080",
    "display" : "SOGOBIYAU"
  },
  {
    "code" : "615",
    "display" : "SOKENA"
  },
  {
    "code" : "857",
    "display" : "SOKENIVATU"
  },
  {
    "code" : "430",
    "display" : "SOKULA(LOVONIVONU)"
  },
  {
    "code" : "413",
    "display" : "SOLEVU"
  },
  {
    "code" : "416",
    "display" : "SOLEVU"
  },
  {
    "code" : "420",
    "display" : "SOLEVU"
  },
  {
    "code" : "1219",
    "display" : "SOLIA"
  },
  {
    "code" : "1242",
    "display" : "SOLOIRA"
  },
  {
    "code" : "1248",
    "display" : "SOLOIRA"
  },
  {
    "code" : "1229",
    "display" : "SOLOIRA(NADAKUNI)"
  },
  {
    "code" : "1234",
    "display" : "SOLOIRA(NATODRE)"
  },
  {
    "code" : "1238",
    "display" : "SOLOIRA(NUBUKALUKA)"
  },
  {
    "code" : "527",
    "display" : "SOLOVETINI"
  },
  {
    "code" : "531",
    "display" : "SOLOVETINI"
  },
  {
    "code" : "630",
    "display" : "SOLOVEUNEUNE"
  },
  {
    "code" : "1124",
    "display" : "SOLOWARU"
  },
  {
    "code" : "324",
    "display" : "SOMOSOMO"
  },
  {
    "code" : "428",
    "display" : "SOMOSOMO"
  },
  {
    "code" : "437",
    "display" : "SOMOSOMO"
  },
  {
    "code" : "567",
    "display" : "SOVATABUA"
  },
  {
    "code" : "569",
    "display" : "SOVATABUA"
  },
  {
    "code" : "573",
    "display" : "SOVATABUA"
  },
  {
    "code" : "322",
    "display" : "SUELEVU"
  },
  {
    "code" : "700",
    "display" : "SUESUE"
  },
  {
    "code" : "1157",
    "display" : "SUVA"
  },
  {
    "code" : "1744",
    "display" : "SUVA"
  },
  {
    "code" : "395",
    "display" : "SUWETABU"
  },
  {
    "code" : "1274",
    "display" : "TABAIVUNAQUMU"
  },
  {
    "code" : "1456",
    "display" : "TABANIVONO"
  },
  {
    "code" : "1461",
    "display" : "TABANIVONO"
  },
  {
    "code" : "61",
    "display" : "TABANIVONO"
  },
  {
    "code" : "1075",
    "display" : "TABARAKI"
  },
  {
    "code" : "1091",
    "display" : "TABARAKI"
  },
  {
    "code" : "1269",
    "display" : "TABARIKI"
  },
  {
    "code" : "1361",
    "display" : "TABARIKI"
  },
  {
    "code" : "1973",
    "display" : "TABUKASIVI"
  },
  {
    "code" : "806",
    "display" : "TABUTOGA"
  },
  {
    "code" : "1906",
    "display" : "TACI"
  },
  {
    "code" : "2082",
    "display" : "TACI"
  },
  {
    "code" : "1883",
    "display" : "TACILEVU"
  },
  {
    "code" : "2119",
    "display" : "TACILEVU"
  },
  {
    "code" : "351",
    "display" : "TACILEVU"
  },
  {
    "code" : "541",
    "display" : "TACILEVU"
  },
  {
    "code" : "967",
    "display" : "TACILEVU"
  },
  {
    "code" : "1475",
    "display" : "TACINI"
  },
  {
    "code" : "1719",
    "display" : "TAI"
  },
  {
    "code" : "1734",
    "display" : "TAI"
  },
  {
    "code" : "2085",
    "display" : "TAI"
  },
  {
    "code" : "2089",
    "display" : "TAI"
  },
  {
    "code" : "2145",
    "display" : "TAI"
  },
  {
    "code" : "2144",
    "display" : "TAIVUGALEI"
  },
  {
    "code" : "2146",
    "display" : "TAIVUGALEI"
  },
  {
    "code" : "1975",
    "display" : "TAKALAIKIUVA"
  },
  {
    "code" : "167",
    "display" : "TALATALA"
  },
  {
    "code" : "746",
    "display" : "TALAULIA"
  },
  {
    "code" : "1145",
    "display" : "TAMONIBUCA"
  },
  {
    "code" : "1148",
    "display" : "TAMONIBUCA"
  },
  {
    "code" : "1149",
    "display" : "TAMONIBUCA"
  },
  {
    "code" : "303",
    "display" : "TAMUSUA"
  },
  {
    "code" : "304",
    "display" : "TAMUSUA"
  },
  {
    "code" : "398",
    "display" : "TANIDAMU"
  },
  {
    "code" : "403",
    "display" : "TANIDAMU"
  },
  {
    "code" : "787",
    "display" : "TARUKUA"
  },
  {
    "code" : "1541",
    "display" : "TAUBERE"
  },
  {
    "code" : "97",
    "display" : "TAUBERE"
  },
  {
    "code" : "1847",
    "display" : "TAUVAU"
  },
  {
    "code" : "1019",
    "display" : "TAVA"
  },
  {
    "code" : "1530",
    "display" : "TAVARUA"
  },
  {
    "code" : "1616",
    "display" : "TAVARUA"
  },
  {
    "code" : "170",
    "display" : "TAVARUA"
  },
  {
    "code" : "175",
    "display" : "TAVARUA"
  },
  {
    "code" : "179",
    "display" : "TAVARUA"
  },
  {
    "code" : "361",
    "display" : "TAVEYA"
  },
  {
    "code" : "384",
    "display" : "TAVEYA"
  },
  {
    "code" : "440",
    "display" : "TAVUKI"
  },
  {
    "code" : "751",
    "display" : "TAWAVA"
  },
  {
    "code" : "468",
    "display" : "TEITEICIVA"
  },
  {
    "code" : "490",
    "display" : "TEITEICIVA"
  },
  {
    "code" : "501",
    "display" : "TEITEICIVA"
  },
  {
    "code" : "503",
    "display" : "TEITEICIVA"
  },
  {
    "code" : "878",
    "display" : "TELAU"
  },
  {
    "code" : "1048",
    "display" : "TIKINAIKAWA"
  },
  {
    "code" : "1664",
    "display" : "TIKOIVATU"
  },
  {
    "code" : "1666",
    "display" : "TIKOIVATU"
  },
  {
    "code" : "1669",
    "display" : "TIKOIVATU"
  },
  {
    "code" : "1767",
    "display" : "TIKOIVATU"
  },
  {
    "code" : "1773",
    "display" : "TIKOIVATU"
  },
  {
    "code" : "731",
    "display" : "TILIVA"
  },
  {
    "code" : "732",
    "display" : "TILIVA"
  },
  {
    "code" : "22",
    "display" : "TIO"
  },
  {
    "code" : "68",
    "display" : "TIO"
  },
  {
    "code" : "69",
    "display" : "TIO(YAV.BATIRI)"
  },
  {
    "code" : "70",
    "display" : "TIO(YAV.NAKUSARAU)"
  },
  {
    "code" : "71",
    "display" : "TIO(YAV.NAVOLI)"
  },
  {
    "code" : "709",
    "display" : "TIRISAMUTA"
  },
  {
    "code" : "858",
    "display" : "To be Found"
  },
  {
    "code" : "1854",
    "display" : "TOGA"
  },
  {
    "code" : "1990",
    "display" : "TOGA"
  },
  {
    "code" : "1993",
    "display" : "TOGA"
  },
  {
    "code" : "1709",
    "display" : "TOGAVERE"
  },
  {
    "code" : "1678",
    "display" : "TOGAVEREIWAI"
  },
  {
    "code" : "1784",
    "display" : "TOKAIMALO"
  },
  {
    "code" : "1804",
    "display" : "TOKAIMALO"
  },
  {
    "code" : "1822",
    "display" : "TOKINEKE"
  },
  {
    "code" : "1826",
    "display" : "TOKINEKE"
  },
  {
    "code" : "1827",
    "display" : "TOKINEKE"
  },
  {
    "code" : "1832",
    "display" : "TOKINEKE"
  },
  {
    "code" : "1966",
    "display" : "TOLUGA"
  },
  {
    "code" : "893",
    "display" : "TOMUNA"
  },
  {
    "code" : "1205",
    "display" : "TORANASAU"
  },
  {
    "code" : "876",
    "display" : "TORANIBAU"
  },
  {
    "code" : "879",
    "display" : "TORANIBAUINAKARAWA"
  },
  {
    "code" : "2079",
    "display" : "TOVA"
  },
  {
    "code" : "383",
    "display" : "TOVA"
  },
  {
    "code" : "658",
    "display" : "TUAREWA"
  },
  {
    "code" : "1049",
    "display" : "TUATUA"
  },
  {
    "code" : "711",
    "display" : "TUATUA"
  },
  {
    "code" : "943",
    "display" : "TUATUA"
  },
  {
    "code" : "1598",
    "display" : "TUBEINOQI"
  },
  {
    "code" : "1603",
    "display" : "TUBEINOQI"
  },
  {
    "code" : "1384",
    "display" : "TUBEITAREWA"
  },
  {
    "code" : "238",
    "display" : "TUBUBERE"
  },
  {
    "code" : "251",
    "display" : "TUBUBERE"
  },
  {
    "code" : "239",
    "display" : "TUBUBERE(OF LOMOLOMO)"
  },
  {
    "code" : "252",
    "display" : "TUBUBERE(OF VISEISEI)"
  },
  {
    "code" : "667",
    "display" : "TUBULEVU"
  },
  {
    "code" : "2095",
    "display" : "TUIKORO"
  },
  {
    "code" : "2092",
    "display" : "TUINAWAINOVO"
  },
  {
    "code" : "115",
    "display" : "TUKANI"
  },
  {
    "code" : "26",
    "display" : "TUKANI"
  },
  {
    "code" : "67",
    "display" : "TUKANI"
  },
  {
    "code" : "2030",
    "display" : "TUMAVIA"
  },
  {
    "code" : "1982",
    "display" : "TUNIDAU"
  },
  {
    "code" : "263",
    "display" : "TUNULOA"
  },
  {
    "code" : "276",
    "display" : "TUNULOA"
  },
  {
    "code" : "488",
    "display" : "TUNULOA"
  },
  {
    "code" : "505",
    "display" : "TUNULOA"
  },
  {
    "code" : "834",
    "display" : "TURAGALEVU"
  },
  {
    "code" : "836",
    "display" : "TURAGALEVU"
  },
  {
    "code" : "976",
    "display" : "TURAGALEWENA"
  },
  {
    "code" : "124",
    "display" : "UA"
  },
  {
    "code" : "930",
    "display" : "ULUIBAU"
  },
  {
    "code" : "1823",
    "display" : "ULUILAGI"
  },
  {
    "code" : "1017",
    "display" : "ULUITOGA"
  },
  {
    "code" : "1018",
    "display" : "ULUITOGA"
  },
  {
    "code" : "1020",
    "display" : "ULUITOGA"
  },
  {
    "code" : "735",
    "display" : "ULUNIKORO"
  },
  {
    "code" : "638",
    "display" : "URATA"
  },
  {
    "code" : "935",
    "display" : "URATA"
  },
  {
    "code" : "757",
    "display" : "VADRAIVAKARURU"
  },
  {
    "code" : "758",
    "display" : "VADRAIVAKARURU(KADAVU)"
  },
  {
    "code" : "762",
    "display" : "VADRAIVAKARURU(NUKU)"
  },
  {
    "code" : "1069",
    "display" : "VADRAMATA"
  },
  {
    "code" : "1079",
    "display" : "VADRAMATA"
  },
  {
    "code" : "1082",
    "display" : "VADRAMATA"
  },
  {
    "code" : "633",
    "display" : "VADRANI"
  },
  {
    "code" : "636",
    "display" : "VADRANI"
  },
  {
    "code" : "642",
    "display" : "VADRANI"
  },
  {
    "code" : "649",
    "display" : "VADRANI"
  },
  {
    "code" : "953",
    "display" : "VADRAVADRA"
  },
  {
    "code" : "889",
    "display" : "VAGADACI"
  },
  {
    "code" : "1928",
    "display" : "VAGADRA"
  },
  {
    "code" : "2025",
    "display" : "VAKALI"
  },
  {
    "code" : "2031",
    "display" : "VAKALI"
  },
  {
    "code" : "1872",
    "display" : "VALELAWA"
  },
  {
    "code" : "738",
    "display" : "VALESASA"
  },
  {
    "code" : "1362",
    "display" : "VALUVUKA(NOIVALUVUKA)"
  },
  {
    "code" : "1264",
    "display" : "VANUACA"
  },
  {
    "code" : "1324",
    "display" : "VANUACA"
  },
  {
    "code" : "196",
    "display" : "VANUAKULA"
  },
  {
    "code" : "277",
    "display" : "VANUAKULA"
  },
  {
    "code" : "309",
    "display" : "VANUAKULA"
  },
  {
    "code" : "859",
    "display" : "VANUANAWA"
  },
  {
    "code" : "609",
    "display" : "VANUATABU"
  },
  {
    "code" : "622",
    "display" : "VANUATABU"
  },
  {
    "code" : "1297",
    "display" : "VANUAVATU"
  },
  {
    "code" : "1558",
    "display" : "VASUIKORO"
  },
  {
    "code" : "805",
    "display" : "VATOA"
  },
  {
    "code" : "1665",
    "display" : "VATU"
  },
  {
    "code" : "2084",
    "display" : "VATUCOU"
  },
  {
    "code" : "670",
    "display" : "VATUCUCU"
  },
  {
    "code" : "1848",
    "display" : "VATUDAMU(MACAVANI)"
  },
  {
    "code" : "1888",
    "display" : "VATUROKO"
  },
  {
    "code" : "575",
    "display" : "VATUROVA"
  },
  {
    "code" : "576",
    "display" : "VATUROVA"
  },
  {
    "code" : "577",
    "display" : "VATUROVA"
  },
  {
    "code" : "578",
    "display" : "VATUROVA"
  },
  {
    "code" : "581",
    "display" : "VATUROVA"
  },
  {
    "code" : "582",
    "display" : "VATUROVA"
  },
  {
    "code" : "589",
    "display" : "VATUROVA"
  },
  {
    "code" : "590",
    "display" : "VATUROVA"
  },
  {
    "code" : "592",
    "display" : "VATUROVA"
  },
  {
    "code" : "594",
    "display" : "VATUROVA"
  },
  {
    "code" : "1691",
    "display" : "VATURUA"
  },
  {
    "code" : "1692",
    "display" : "VATURUA"
  },
  {
    "code" : "1694",
    "display" : "VATURUA"
  },
  {
    "code" : "1696",
    "display" : "VATURUA"
  },
  {
    "code" : "2032",
    "display" : "VATURUA"
  },
  {
    "code" : "1487",
    "display" : "VATUVUEVUE"
  },
  {
    "code" : "1920",
    "display" : "VATUWAQA"
  },
  {
    "code" : "838",
    "display" : "VAUA"
  },
  {
    "code" : "944",
    "display" : "VAVANUA"
  },
  {
    "code" : "1301",
    "display" : "VERATA"
  },
  {
    "code" : "1309",
    "display" : "VERATA(VIRIA)"
  },
  {
    "code" : "1031",
    "display" : "VESI"
  },
  {
    "code" : "448",
    "display" : "VIDAWA"
  },
  {
    "code" : "456",
    "display" : "VIDAWA"
  },
  {
    "code" : "258",
    "display" : "VIDILO"
  },
  {
    "code" : "964",
    "display" : "VIONE"
  },
  {
    "code" : "1126",
    "display" : "VISOQO"
  },
  {
    "code" : "692",
    "display" : "VITA"
  },
  {
    "code" : "1102",
    "display" : "VITINA"
  },
  {
    "code" : "1108",
    "display" : "VITINA"
  },
  {
    "code" : "1198",
    "display" : "VIWA"
  },
  {
    "code" : "242",
    "display" : "VIYAGOISAUKOVA"
  },
  {
    "code" : "92",
    "display" : "VIYAGONIVALU"
  },
  {
    "code" : "94",
    "display" : "VIYAGONIVALU"
  },
  {
    "code" : "98",
    "display" : "VIYAGONIVALU"
  },
  {
    "code" : "1144",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "1150",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "404",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "2077",
    "display" : "VONI"
  },
  {
    "code" : "1793",
    "display" : "VORA"
  },
  {
    "code" : "1806",
    "display" : "VORA"
  },
  {
    "code" : "1029",
    "display" : "VOROVORO"
  },
  {
    "code" : "1032",
    "display" : "VOROVORO"
  },
  {
    "code" : "2008",
    "display" : "VUANIDILO"
  },
  {
    "code" : "800",
    "display" : "VUANIGIGIA"
  },
  {
    "code" : "855",
    "display" : "VUANIIVI"
  },
  {
    "code" : "447",
    "display" : "VUANIMABA"
  },
  {
    "code" : "1025",
    "display" : "VUANIMASEI"
  },
  {
    "code" : "1026",
    "display" : "VUANIMASEI"
  },
  {
    "code" : "568",
    "display" : "VUANISAIKI"
  },
  {
    "code" : "572",
    "display" : "VUANISAIKI"
  },
  {
    "code" : "2142",
    "display" : "VUANISAQIWA"
  },
  {
    "code" : "1892",
    "display" : "VUCI"
  },
  {
    "code" : "1894",
    "display" : "VUCI"
  },
  {
    "code" : "1073",
    "display" : "VUGALEI"
  },
  {
    "code" : "2136",
    "display" : "VUGALEI"
  },
  {
    "code" : "2140",
    "display" : "VUGALEI"
  },
  {
    "code" : "2141",
    "display" : "VUGALEI (SAVU)"
  },
  {
    "code" : "2143",
    "display" : "VUGALEI (VISA)"
  },
  {
    "code" : "1202",
    "display" : "VUGALEI(BOTIA)"
  },
  {
    "code" : "1203",
    "display" : "VUGALEI(BOTIA)"
  },
  {
    "code" : "1208",
    "display" : "VUGALEI(BOTIA)"
  },
  {
    "code" : "813",
    "display" : "VULAGA"
  },
  {
    "code" : "1880",
    "display" : "VULAGI"
  },
  {
    "code" : "433",
    "display" : "VUNA"
  },
  {
    "code" : "1527",
    "display" : "VUNABAKA"
  },
  {
    "code" : "326",
    "display" : "VUNABUEVU"
  },
  {
    "code" : "331",
    "display" : "VUNABUEVU"
  },
  {
    "code" : "334",
    "display" : "VUNABUEVU"
  },
  {
    "code" : "336",
    "display" : "VUNABUEVU"
  },
  {
    "code" : "76",
    "display" : "VUNADAKUA"
  },
  {
    "code" : "87",
    "display" : "VUNADAKUA"
  },
  {
    "code" : "154",
    "display" : "VUNATAQA"
  },
  {
    "code" : "547",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "549",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "469",
    "display" : "VUNIDRUGU"
  },
  {
    "code" : "484",
    "display" : "VUNIDRUGU"
  },
  {
    "code" : "496",
    "display" : "VUNIDRUGU"
  },
  {
    "code" : "500",
    "display" : "VUNIDRUGU"
  },
  {
    "code" : "502",
    "display" : "VUNIDRUGU"
  },
  {
    "code" : "2010",
    "display" : "VUNIIVI"
  },
  {
    "code" : "927",
    "display" : "VUNIIVISERE"
  },
  {
    "code" : "1299",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "1217",
    "display" : "VUNINIUMATARUA"
  },
  {
    "code" : "1901",
    "display" : "VUNINIUMATARUA"
  },
  {
    "code" : "909",
    "display" : "VUNINIUSAWA"
  },
  {
    "code" : "1915",
    "display" : "VUNINOKONOKO"
  },
  {
    "code" : "1195",
    "display" : "VUNIQELE"
  },
  {
    "code" : "678",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "682",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "2109",
    "display" : "VUNIVALU(VERATA)"
  },
  {
    "code" : "1903",
    "display" : "VUNIVATU"
  },
  {
    "code" : "475",
    "display" : "VUNIVATU"
  },
  {
    "code" : "495",
    "display" : "VUNIVATU"
  },
  {
    "code" : "504",
    "display" : "VUNIVATU"
  },
  {
    "code" : "704",
    "display" : "VUNIVETAU"
  },
  {
    "code" : "1115",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "1043",
    "display" : "VUNIWAI"
  },
  {
    "code" : "1910",
    "display" : "VUNIYAVU"
  },
  {
    "code" : "1876",
    "display" : "VUSANAMU"
  },
  {
    "code" : "867",
    "display" : "VUSARADAVE"
  },
  {
    "code" : "2138",
    "display" : "VUSARATORA"
  },
  {
    "code" : "1939",
    "display" : "VUSARATU"
  },
  {
    "code" : "1940",
    "display" : "VUSARATU"
  },
  {
    "code" : "571",
    "display" : "VUSARATU"
  },
  {
    "code" : "588",
    "display" : "VUSARATU"
  },
  {
    "code" : "842",
    "display" : "VUSAWAITUI"
  },
  {
    "code" : "920",
    "display" : "VUSONITOKULA"
  },
  {
    "code" : "1163",
    "display" : "VUSOVUSO"
  },
  {
    "code" : "1191",
    "display" : "VUSOVUSO"
  },
  {
    "code" : "1954",
    "display" : "VUSU"
  },
  {
    "code" : "1961",
    "display" : "VUSU"
  },
  {
    "code" : "1432",
    "display" : "VUSU (NAMATAKULA)"
  },
  {
    "code" : "1429",
    "display" : "VUSU(BIYAUSEVU)"
  },
  {
    "code" : "1430",
    "display" : "VUSU(BIYAUSEVU)"
  },
  {
    "code" : "1431",
    "display" : "VUSU(BIYAUSEVU)"
  },
  {
    "code" : "1433",
    "display" : "VUSU(KOMAVE)"
  },
  {
    "code" : "1434",
    "display" : "VUSU(VUNAMARAVU)"
  },
  {
    "code" : "2157",
    "display" : "VUTO"
  },
  {
    "code" : "2035",
    "display" : "VUTUVO"
  },
  {
    "code" : "873",
    "display" : "VUVU"
  },
  {
    "code" : "877",
    "display" : "VUVUERA"
  },
  {
    "code" : "372",
    "display" : "VUYA"
  },
  {
    "code" : "93",
    "display" : "WABU"
  },
  {
    "code" : "99",
    "display" : "WABU"
  },
  {
    "code" : "1840",
    "display" : "WACAKENA"
  },
  {
    "code" : "1844",
    "display" : "WACAKENA"
  },
  {
    "code" : "1862",
    "display" : "WACAKENA"
  },
  {
    "code" : "1866",
    "display" : "WACAKENA"
  },
  {
    "code" : "580",
    "display" : "WACAWACA"
  },
  {
    "code" : "583",
    "display" : "WACAWACA"
  },
  {
    "code" : "584",
    "display" : "WACAWACA"
  },
  {
    "code" : "593",
    "display" : "WACAWACA"
  },
  {
    "code" : "1695",
    "display" : "WAI"
  },
  {
    "code" : "1703",
    "display" : "WAI"
  },
  {
    "code" : "1711",
    "display" : "WAI"
  },
  {
    "code" : "913",
    "display" : "WAIDAU"
  },
  {
    "code" : "2122",
    "display" : "WAIDINA"
  },
  {
    "code" : "2126",
    "display" : "WAIDINA"
  },
  {
    "code" : "690",
    "display" : "WAIKATAKATA"
  },
  {
    "code" : "1791",
    "display" : "WAILADA"
  },
  {
    "code" : "1794",
    "display" : "WAILADA"
  },
  {
    "code" : "1802",
    "display" : "WAILADA"
  },
  {
    "code" : "1097",
    "display" : "WAILEVU"
  },
  {
    "code" : "1183",
    "display" : "WAILEVU"
  },
  {
    "code" : "1639",
    "display" : "WAILEVU"
  },
  {
    "code" : "1661",
    "display" : "WAILEVU"
  },
  {
    "code" : "1671",
    "display" : "WAILEVU"
  },
  {
    "code" : "1762",
    "display" : "WAILEVU"
  },
  {
    "code" : "2182",
    "display" : "WAILEVU"
  },
  {
    "code" : "695",
    "display" : "WAILEVU"
  },
  {
    "code" : "900",
    "display" : "WAILEVU"
  },
  {
    "code" : "978",
    "display" : "WAILEVU"
  },
  {
    "code" : "982",
    "display" : "WAILEVU"
  },
  {
    "code" : "1912",
    "display" : "WAILUMU"
  },
  {
    "code" : "1179",
    "display" : "WAIMARO"
  },
  {
    "code" : "1295",
    "display" : "WAIMARO"
  },
  {
    "code" : "1312",
    "display" : "WAIMARO"
  },
  {
    "code" : "2066",
    "display" : "WAIMARO"
  },
  {
    "code" : "2072",
    "display" : "WAIMARO"
  },
  {
    "code" : "910",
    "display" : "WAIMAROU"
  },
  {
    "code" : "916",
    "display" : "WAIMAROU"
  },
  {
    "code" : "1911",
    "display" : "WAINASUE"
  },
  {
    "code" : "476",
    "display" : "WAINI"
  },
  {
    "code" : "464",
    "display" : "WAINIBU(QILO)"
  },
  {
    "code" : "452",
    "display" : "WAINIKELI"
  },
  {
    "code" : "457",
    "display" : "WAINIKELI"
  },
  {
    "code" : "458",
    "display" : "WAINIKELI"
  },
  {
    "code" : "1060",
    "display" : "WAINIKORO"
  },
  {
    "code" : "1063",
    "display" : "WAINIKORO"
  },
  {
    "code" : "1070",
    "display" : "WAINIKORO"
  },
  {
    "code" : "2073",
    "display" : "WAINIVESI"
  },
  {
    "code" : "405",
    "display" : "WAINUNU"
  },
  {
    "code" : "409",
    "display" : "WAINUNU"
  },
  {
    "code" : "2150",
    "display" : "WAINUQA"
  },
  {
    "code" : "616",
    "display" : "WAIRIKIBUCA"
  },
  {
    "code" : "620",
    "display" : "WAIRIKIBUCA"
  },
  {
    "code" : "623",
    "display" : "WAIRIKIBUCA"
  },
  {
    "code" : "626",
    "display" : "WAIRIKIBUCA"
  },
  {
    "code" : "611",
    "display" : "WAIRIKICAKE"
  },
  {
    "code" : "617",
    "display" : "WAIRIKICAKE"
  },
  {
    "code" : "624",
    "display" : "WAIRIKICAKE"
  },
  {
    "code" : "610",
    "display" : "WAIRIKIQISI"
  },
  {
    "code" : "625",
    "display" : "WAIRIKIQISI"
  },
  {
    "code" : "535",
    "display" : "WAIRUKU"
  },
  {
    "code" : "788",
    "display" : "WAITABU"
  },
  {
    "code" : "1648",
    "display" : "WAKALOU"
  },
  {
    "code" : "1654",
    "display" : "WAKALOU"
  },
  {
    "code" : "2038",
    "display" : "WAKANIU"
  },
  {
    "code" : "808",
    "display" : "WALAKEWA"
  },
  {
    "code" : "812",
    "display" : "WALAKEWA"
  },
  {
    "code" : "1088",
    "display" : "WALANA"
  },
  {
    "code" : "88",
    "display" : "WAQALI"
  },
  {
    "code" : "296",
    "display" : "WARUTA"
  },
  {
    "code" : "1050",
    "display" : "WASAVULU"
  },
  {
    "code" : "1098",
    "display" : "WASAVULU"
  },
  {
    "code" : "1039",
    "display" : "WASAVULU(SOMUNAIRA)"
  },
  {
    "code" : "1051",
    "display" : "WASAVULU(SOMUNAIRA)"
  },
  {
    "code" : "1089",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "1092",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "1774",
    "display" : "WENI"
  },
  {
    "code" : "1531",
    "display" : "WERELEVU"
  },
  {
    "code" : "176",
    "display" : "WERELEVU"
  },
  {
    "code" : "986",
    "display" : "WERELEVU"
  },
  {
    "code" : "443",
    "display" : "YACATA"
  },
  {
    "code" : "955",
    "display" : "YADUA"
  },
  {
    "code" : "752",
    "display" : "YAKITA"
  },
  {
    "code" : "118",
    "display" : "YAKUILAU(NABATI)"
  },
  {
    "code" : "162",
    "display" : "YALATINA"
  },
  {
    "code" : "169",
    "display" : "YALATINA"
  },
  {
    "code" : "216",
    "display" : "YALATINA"
  },
  {
    "code" : "217",
    "display" : "YALATINA"
  },
  {
    "code" : "218",
    "display" : "YALATINA"
  },
  {
    "code" : "219",
    "display" : "YALATINA"
  },
  {
    "code" : "220",
    "display" : "YALATINA"
  },
  {
    "code" : "222",
    "display" : "YALATINA"
  },
  {
    "code" : "223",
    "display" : "YALATINA"
  },
  {
    "code" : "224",
    "display" : "YALATINA"
  },
  {
    "code" : "225",
    "display" : "YALATINA"
  },
  {
    "code" : "226",
    "display" : "YALATINA"
  },
  {
    "code" : "657",
    "display" : "YANAWAI"
  },
  {
    "code" : "1543",
    "display" : "YANUYA"
  },
  {
    "code" : "1544",
    "display" : "YANUYA"
  },
  {
    "code" : "929",
    "display" : "YARAYARANA"
  },
  {
    "code" : "847",
    "display" : "YARO"
  },
  {
    "code" : "519",
    "display" : "YAROI"
  },
  {
    "code" : "525",
    "display" : "YAROI"
  },
  {
    "code" : "536",
    "display" : "YAROI"
  },
  {
    "code" : "538",
    "display" : "YAROI"
  },
  {
    "code" : "826",
    "display" : "YAROI"
  },
  {
    "code" : "297",
    "display" : "YARUTA"
  },
  {
    "code" : "2101",
    "display" : "YASA"
  },
  {
    "code" : "307",
    "display" : "YASAWA"
  },
  {
    "code" : "2103",
    "display" : "YATUSAWA"
  },
  {
    "code" : "2110",
    "display" : "YATUSAWA"
  },
  {
    "code" : "1027",
    "display" : "YAUCA"
  },
  {
    "code" : "1093",
    "display" : "YAUDIGI"
  },
  {
    "code" : "327",
    "display" : "YAUKUVE"
  },
  {
    "code" : "332",
    "display" : "YAUKUVE"
  },
  {
    "code" : "335",
    "display" : "YAUKUVE"
  },
  {
    "code" : "337",
    "display" : "YAUKUVE"
  },
  {
    "code" : "155",
    "display" : "YAUMALI"
  },
  {
    "code" : "1855",
    "display" : "YAVULEVU"
  },
  {
    "code" : "42",
    "display" : "YAVUSABALAVU"
  },
  {
    "code" : "108",
    "display" : "YAVUSATINA"
  },
  {
    "code" : "112",
    "display" : "YAVUSATINA"
  },
  {
    "code" : "1875",
    "display" : "YAVUSAVASU"
  },
  {
    "code" : "850",
    "display" : "YAVUSAVUETI"
  },
  {
    "code" : "748",
    "display" : "YAWE"
  }]
}

```
