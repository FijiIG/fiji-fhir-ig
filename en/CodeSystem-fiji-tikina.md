# Fiji Tikina CodeSystem - Draft Fiji Core Implementation Guide v0.9.4

## CodeSystem: Fiji Tikina CodeSystem 

This Code system is referenced in the definition of the following value sets:

* [Fiji Tikina Value Set](ValueSet-fiji-tikina.md)
* [Fiji Yasana Value Set](ValueSet-fiji-yasana.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "fiji-tikina",
  "url" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-tikina",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.16.8"
  }],
  "version" : "0.9.4",
  "name" : "FijiTikinaCS",
  "title" : "Fiji Tikina CodeSystem",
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
  "description" : "A code system representing Tikina for use in healthcare information exchange.\n\nCodes and display names below are derived from authoritative Fiji administrative dataset in 'Reference Data For FHIR IG.xlsx' workbook (see Docs).",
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
  "count" : 195,
  "concept" : [{
    "code" : "80",
    "display" : "Batiki"
  },
  {
    "code" : "29",
    "display" : "Batiwai"
  },
  {
    "code" : "35",
    "display" : "Bau"
  },
  {
    "code" : "155",
    "display" : "Bemana"
  },
  {
    "code" : "99",
    "display" : "Bua"
  },
  {
    "code" : "135",
    "display" : "Bulu"
  },
  {
    "code" : "22",
    "display" : "Burebasaga"
  },
  {
    "code" : "36",
    "display" : "Bureitu"
  },
  {
    "code" : "176",
    "display" : "Bureivanua"
  },
  {
    "code" : "177",
    "display" : "Bureiwai"
  },
  {
    "code" : "81",
    "display" : "Bureta"
  },
  {
    "code" : "108",
    "display" : "Cakaudrove"
  },
  {
    "code" : "82",
    "display" : "Cawa"
  },
  {
    "code" : "66",
    "display" : "Cicia"
  },
  {
    "code" : "123",
    "display" : "Cikobia"
  },
  {
    "code" : "156",
    "display" : "Conua"
  },
  {
    "code" : "157",
    "display" : "Cuvu"
  },
  {
    "code" : "100",
    "display" : "Dama"
  },
  {
    "code" : "37",
    "display" : "Dawasamu"
  },
  {
    "code" : "30",
    "display" : "Deuba"
  },
  {
    "code" : "124",
    "display" : "Dogotuki"
  },
  {
    "code" : "38",
    "display" : "Dravo"
  },
  {
    "code" : "125",
    "display" : "Dreketi(Macuata)"
  },
  {
    "code" : "23",
    "display" : "Dreketi(Rewa)"
  },
  {
    "code" : "92",
    "display" : "Itumuta"
  },
  {
    "code" : "93",
    "display" : "Juju"
  },
  {
    "code" : "67",
    "display" : "Kabara"
  },
  {
    "code" : "178",
    "display" : "Kavula"
  },
  {
    "code" : "31",
    "display" : "Komave(Nadroga)"
  },
  {
    "code" : "158",
    "display" : "Komave(Nadroga/Navosa)"
  },
  {
    "code" : "32",
    "display" : "Komave(Serua)"
  },
  {
    "code" : "159",
    "display" : "Koroinasau"
  },
  {
    "code" : "109",
    "display" : "Korolau"
  },
  {
    "code" : "160",
    "display" : "Korolevuiwai"
  },
  {
    "code" : "101",
    "display" : "Kubulau"
  },
  {
    "code" : "126",
    "display" : "Labasa"
  },
  {
    "code" : "68",
    "display" : "Lakeba"
  },
  {
    "code" : "110",
    "display" : "Laucala"
  },
  {
    "code" : "179",
    "display" : "Lawaki"
  },
  {
    "code" : "102",
    "display" : "Lekutu"
  },
  {
    "code" : "83",
    "display" : "Levuka"
  },
  {
    "code" : "69",
    "display" : "Lomaloma"
  },
  {
    "code" : "24",
    "display" : "Lomanikoro"
  },
  {
    "code" : "84",
    "display" : "Lovoni"
  },
  {
    "code" : "1",
    "display" : "Lutu"
  },
  {
    "code" : "127",
    "display" : "Macuata"
  },
  {
    "code" : "136",
    "display" : "Magodro"
  },
  {
    "code" : "94",
    "display" : "Malahaha"
  },
  {
    "code" : "128",
    "display" : "Mali"
  },
  {
    "code" : "161",
    "display" : "Malomalo"
  },
  {
    "code" : "2",
    "display" : "Matailobau"
  },
  {
    "code" : "180",
    "display" : "Mataso"
  },
  {
    "code" : "70",
    "display" : "Matuku"
  },
  {
    "code" : "162",
    "display" : "Mavua"
  },
  {
    "code" : "72",
    "display" : "Moala"
  },
  {
    "code" : "71",
    "display" : "Moce"
  },
  {
    "code" : "163",
    "display" : "Momi"
  },
  {
    "code" : "85",
    "display" : "Moturiki"
  },
  {
    "code" : "95",
    "display" : "Motusa"
  },
  {
    "code" : "3",
    "display" : "Muaira"
  },
  {
    "code" : "73",
    "display" : "Mualevu"
  },
  {
    "code" : "86",
    "display" : "Mudu"
  },
  {
    "code" : "181",
    "display" : "Nababa"
  },
  {
    "code" : "4",
    "display" : "Nabaitavo"
  },
  {
    "code" : "57",
    "display" : "Nabukelevu"
  },
  {
    "code" : "58",
    "display" : "Naceva"
  },
  {
    "code" : "137",
    "display" : "Nacula"
  },
  {
    "code" : "5",
    "display" : "Nadaravakawalu"
  },
  {
    "code" : "138",
    "display" : "Nadi(Ba)"
  },
  {
    "code" : "103",
    "display" : "Nadi(Bua)"
  },
  {
    "code" : "129",
    "display" : "Nadogo"
  },
  {
    "code" : "164",
    "display" : "Nadrau"
  },
  {
    "code" : "6",
    "display" : "Nagonenicolo"
  },
  {
    "code" : "139",
    "display" : "Nailaga"
  },
  {
    "code" : "195",
    "display" : "Naileva"
  },
  {
    "code" : "87",
    "display" : "Nairai"
  },
  {
    "code" : "7",
    "display" : "Naitasiri"
  },
  {
    "code" : "59",
    "display" : "Nakasaleka"
  },
  {
    "code" : "39",
    "display" : "Nakelo"
  },
  {
    "code" : "183",
    "display" : "Nakorotubu"
  },
  {
    "code" : "182",
    "display" : "Nakuailava"
  },
  {
    "code" : "184",
    "display" : "Nalaba"
  },
  {
    "code" : "185",
    "display" : "Nalawa"
  },
  {
    "code" : "140",
    "display" : "Nalotawa"
  },
  {
    "code" : "40",
    "display" : "Naloto(Tailevu)"
  },
  {
    "code" : "41",
    "display" : "Namalata"
  },
  {
    "code" : "43",
    "display" : "Namara"
  },
  {
    "code" : "44",
    "display" : "Namata"
  },
  {
    "code" : "165",
    "display" : "Namataku"
  },
  {
    "code" : "45",
    "display" : "Namena"
  },
  {
    "code" : "17",
    "display" : "Namosi"
  },
  {
    "code" : "130",
    "display" : "Namuka"
  },
  {
    "code" : "166",
    "display" : "Naqalimare"
  },
  {
    "code" : "18",
    "display" : "Naqarawai"
  },
  {
    "code" : "186",
    "display" : "Naroko"
  },
  {
    "code" : "187",
    "display" : "Nasau"
  },
  {
    "code" : "46",
    "display" : "Nasautoka"
  },
  {
    "code" : "167",
    "display" : "Nasikawa"
  },
  {
    "code" : "88",
    "display" : "Nasinu"
  },
  {
    "code" : "111",
    "display" : "Natewa"
  },
  {
    "code" : "42",
    "display" : "Nausori"
  },
  {
    "code" : "104",
    "display" : "Navakasiga"
  },
  {
    "code" : "168",
    "display" : "Navatusila"
  },
  {
    "code" : "141",
    "display" : "Naviti"
  },
  {
    "code" : "188",
    "display" : "Navitilevu"
  },
  {
    "code" : "189",
    "display" : "Navolau"
  },
  {
    "code" : "8",
    "display" : "Navuakece"
  },
  {
    "code" : "89",
    "display" : "Navukailagi"
  },
  {
    "code" : "9",
    "display" : "Nawaidina"
  },
  {
    "code" : "142",
    "display" : "Nawaka"
  },
  {
    "code" : "112",
    "display" : "Naweni"
  },
  {
    "code" : "74",
    "display" : "Nayau"
  },
  {
    "code" : "47",
    "display" : "Nayavu"
  },
  {
    "code" : "96",
    "display" : "Noatau"
  },
  {
    "code" : "25",
    "display" : "Noco"
  },
  {
    "code" : "169",
    "display" : "Noikoro"
  },
  {
    "code" : "10",
    "display" : "Noimalu"
  },
  {
    "code" : "170",
    "display" : "Nokonoko"
  },
  {
    "code" : "33",
    "display" : "Nuku(Serua)"
  },
  {
    "code" : "48",
    "display" : "Nuku(Tailevu)"
  },
  {
    "code" : "97",
    "display" : "Oinafa"
  },
  {
    "code" : "75",
    "display" : "Oneata"
  },
  {
    "code" : "60",
    "display" : "Ono(Kadavu)"
  },
  {
    "code" : "76",
    "display" : "Ono(Lau)"
  },
  {
    "code" : "98",
    "display" : "Pepejei"
  },
  {
    "code" : "143",
    "display" : "Qaliyalatina"
  },
  {
    "code" : "190",
    "display" : "Rakiraki"
  },
  {
    "code" : "11",
    "display" : "Rara"
  },
  {
    "code" : "191",
    "display" : "Raviravi"
  },
  {
    "code" : "61",
    "display" : "Ravitaki"
  },
  {
    "code" : "144",
    "display" : "Rukuruku"
  },
  {
    "code" : "145",
    "display" : "Sabeto"
  },
  {
    "code" : "192",
    "display" : "Saivou"
  },
  {
    "code" : "62",
    "display" : "Sanima"
  },
  {
    "code" : "113",
    "display" : "Saqani"
  },
  {
    "code" : "131",
    "display" : "Sasa"
  },
  {
    "code" : "146",
    "display" : "Savatu"
  },
  {
    "code" : "114",
    "display" : "Savusavu"
  },
  {
    "code" : "90",
    "display" : "Sawaieke"
  },
  {
    "code" : "49",
    "display" : "Sawakasa"
  },
  {
    "code" : "132",
    "display" : "Seaqaqa"
  },
  {
    "code" : "34",
    "display" : "Serua"
  },
  {
    "code" : "171",
    "display" : "Sigatoka"
  },
  {
    "code" : "147",
    "display" : "Sikituru"
  },
  {
    "code" : "105",
    "display" : "Solevu"
  },
  {
    "code" : "12",
    "display" : "Soloira"
  },
  {
    "code" : "26",
    "display" : "Suva"
  },
  {
    "code" : "50",
    "display" : "Tai"
  },
  {
    "code" : "51",
    "display" : "Taivugalei"
  },
  {
    "code" : "148",
    "display" : "Tavua(Ba)"
  },
  {
    "code" : "193",
    "display" : "Tavua(Ra)"
  },
  {
    "code" : "63",
    "display" : "Tavuki"
  },
  {
    "code" : "115",
    "display" : "Tawake"
  },
  {
    "code" : "27",
    "display" : "Toga"
  },
  {
    "code" : "194",
    "display" : "Tokaimalo"
  },
  {
    "code" : "52",
    "display" : "Tokatoka"
  },
  {
    "code" : "77",
    "display" : "Totoya"
  },
  {
    "code" : "78",
    "display" : "Totoya(Vanuavatu)"
  },
  {
    "code" : "116",
    "display" : "Tunuloa"
  },
  {
    "code" : "172",
    "display" : "Tuva"
  },
  {
    "code" : "133",
    "display" : "Udu"
  },
  {
    "code" : "91",
    "display" : "Vanuaso"
  },
  {
    "code" : "173",
    "display" : "Vatulele"
  },
  {
    "code" : "121",
    "display" : "Vaturova"
  },
  {
    "code" : "149",
    "display" : "Vaturu"
  },
  {
    "code" : "20",
    "display" : "Veinuqa"
  },
  {
    "code" : "19",
    "display" : "Veivatuloa"
  },
  {
    "code" : "53",
    "display" : "Verata"
  },
  {
    "code" : "13",
    "display" : "Viria"
  },
  {
    "code" : "150",
    "display" : "Vitogo"
  },
  {
    "code" : "151",
    "display" : "Viwa"
  },
  {
    "code" : "152",
    "display" : "Vuda"
  },
  {
    "code" : "54",
    "display" : "Vugalei"
  },
  {
    "code" : "79",
    "display" : "Vulaga"
  },
  {
    "code" : "122",
    "display" : "Vuna(Cakaudrove)"
  },
  {
    "code" : "14",
    "display" : "Vuna(Naitasiri)"
  },
  {
    "code" : "28",
    "display" : "Vutia"
  },
  {
    "code" : "106",
    "display" : "Vuya"
  },
  {
    "code" : "174",
    "display" : "Wai"
  },
  {
    "code" : "175",
    "display" : "Waicoka"
  },
  {
    "code" : "117",
    "display" : "Wailevu East"
  },
  {
    "code" : "118",
    "display" : "Wailevu West"
  },
  {
    "code" : "134",
    "display" : "Wailevu(Macuata)"
  },
  {
    "code" : "55",
    "display" : "Wailevu(Tailevu)"
  },
  {
    "code" : "15",
    "display" : "Waima"
  },
  {
    "code" : "56",
    "display" : "Wainibuka(Nailega)"
  },
  {
    "code" : "119",
    "display" : "Wainikeli"
  },
  {
    "code" : "21",
    "display" : "Wainikoroiluva"
  },
  {
    "code" : "16",
    "display" : "Wainimala(Nabobuco)"
  },
  {
    "code" : "107",
    "display" : "Wainunu"
  },
  {
    "code" : "120",
    "display" : "Wairiki"
  },
  {
    "code" : "153",
    "display" : "Waya"
  },
  {
    "code" : "64",
    "display" : "Yale"
  },
  {
    "code" : "154",
    "display" : "Yasawa"
  },
  {
    "code" : "65",
    "display" : "Yawe"
  }]
}

```
