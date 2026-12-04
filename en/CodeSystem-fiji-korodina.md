# Fiji Korodina CodeSystem - Draft Fiji Core Implementation Guide v0.9.4

## CodeSystem: Fiji Korodina CodeSystem 

This Code system is referenced in the definition of the following value sets:

* [Fiji Korodina Value Set](ValueSet-fiji-korodina.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "fiji-korodina",
  "url" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-korodina",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.16.2"
  }],
  "version" : "0.9.4",
  "name" : "FijiKorodinaCS",
  "title" : "Fiji Korodina CodeSystem",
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
  "description" : "A code system representing Korodina for use in healthcare information exchange.\n\nCodes and display names below are derived from authoritative Fiji administrative dataset in 'Reference Data For FHIR IG.xlsx' workbook (see Docs).",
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
  "count" : 1289,
  "concept" : [{
    "code" : "598",
    "display" : "(kiobo)Nasasaivua"
  },
  {
    "code" : "1018",
    "display" : "Abaca"
  },
  {
    "code" : "660",
    "display" : "Bagata(Korolau)"
  },
  {
    "code" : "726",
    "display" : "Bagata(Savusavu)"
  },
  {
    "code" : "405",
    "display" : "Baidamudamu"
  },
  {
    "code" : "1153",
    "display" : "Balekinaga(Bureivanua)"
  },
  {
    "code" : "1197",
    "display" : "Balekinaga(Nakuailava)"
  },
  {
    "code" : "1054",
    "display" : "Balenabelo"
  },
  {
    "code" : "1284",
    "display" : "Balesere"
  },
  {
    "code" : "907",
    "display" : "Balevuto"
  },
  {
    "code" : "613",
    "display" : "Banikea"
  },
  {
    "code" : "1246",
    "display" : "Barotu(Navitilevu)"
  },
  {
    "code" : "1268",
    "display" : "Barotu(Saivou)"
  },
  {
    "code" : "955",
    "display" : "Batimoli(Qaliyalatina)"
  },
  {
    "code" : "995",
    "display" : "Batimoli(Tavua)"
  },
  {
    "code" : "828",
    "display" : "Batinikana"
  },
  {
    "code" : "1066",
    "display" : "Batiri(Malomalo)"
  },
  {
    "code" : "760",
    "display" : "Batiri(Wailevu West)"
  },
  {
    "code" : "208",
    "display" : "Bau"
  },
  {
    "code" : "198",
    "display" : "Beqa"
  },
  {
    "code" : "723",
    "display" : "Bia"
  },
  {
    "code" : "711",
    "display" : "Biaugunu"
  },
  {
    "code" : "1048",
    "display" : "Biyausevu"
  },
  {
    "code" : "476",
    "display" : "Boitaci"
  },
  {
    "code" : "11",
    "display" : "Botenaulu(Muaira)"
  },
  {
    "code" : "26",
    "display" : "Botenaulu(Nadaravakawalu)"
  },
  {
    "code" : "1138",
    "display" : "Bouwaqa"
  },
  {
    "code" : "581",
    "display" : "Bua(Bua)"
  },
  {
    "code" : "845",
    "display" : "Bua(Macuata)"
  },
  {
    "code" : "688",
    "display" : "Buca(Natewa)"
  },
  {
    "code" : "751",
    "display" : "Buca(Wailevu East)"
  },
  {
    "code" : "668",
    "display" : "Bucalevu(Korolau)"
  },
  {
    "code" : "1195",
    "display" : "Bucalevu(Nakuailava)"
  },
  {
    "code" : "1234",
    "display" : "Buka"
  },
  {
    "code" : "899",
    "display" : "Bukuya"
  },
  {
    "code" : "385",
    "display" : "Buliya"
  },
  {
    "code" : "138",
    "display" : "Burebasaga"
  },
  {
    "code" : "1156",
    "display" : "Bureibau"
  },
  {
    "code" : "225",
    "display" : "Bureitu"
  },
  {
    "code" : "1217",
    "display" : "Burelevu(Nalaba)"
  },
  {
    "code" : "263",
    "display" : "Burelevu(Namalata)"
  },
  {
    "code" : "285",
    "display" : "Burelevu(Namena)"
  },
  {
    "code" : "1201",
    "display" : "Bureloa"
  },
  {
    "code" : "1202",
    "display" : "Bureloa (Dama)"
  },
  {
    "code" : "1226",
    "display" : "Burenitu(Nalawa)"
  },
  {
    "code" : "288",
    "display" : "Burenitu(Nasautoka)"
  },
  {
    "code" : "1287",
    "display" : "Busa"
  },
  {
    "code" : "1051",
    "display" : "Cabe"
  },
  {
    "code" : "471",
    "display" : "Cakova"
  },
  {
    "code" : "218",
    "display" : "Cautata"
  },
  {
    "code" : "632",
    "display" : "Cavaga"
  },
  {
    "code" : "885",
    "display" : "Cawaro"
  },
  {
    "code" : "404",
    "display" : "Cevai"
  },
  {
    "code" : "477",
    "display" : "Cikobia"
  },
  {
    "code" : "643",
    "display" : "Cogea"
  },
  {
    "code" : "106",
    "display" : "Coloisuva"
  },
  {
    "code" : "822",
    "display" : "Cove"
  },
  {
    "code" : "666",
    "display" : "Culaga"
  },
  {
    "code" : "204",
    "display" : "Culanuku"
  },
  {
    "code" : "690",
    "display" : "Culayaganilaca"
  },
  {
    "code" : "1043",
    "display" : "Cuvu"
  },
  {
    "code" : "228",
    "display" : "Daku(Bureitu)"
  },
  {
    "code" : "839",
    "display" : "Daku(Macuata)"
  },
  {
    "code" : "458",
    "display" : "Daku(Matuku)"
  },
  {
    "code" : "541",
    "display" : "Daku(Moturiki)"
  },
  {
    "code" : "360",
    "display" : "Daku(Naceva)"
  },
  {
    "code" : "485",
    "display" : "Dakuiloa"
  },
  {
    "code" : "300",
    "display" : "Dakuinuku"
  },
  {
    "code" : "334",
    "display" : "Dakuivuna"
  },
  {
    "code" : "448",
    "display" : "Dakulomaloma"
  },
  {
    "code" : "653",
    "display" : "Dakuniba"
  },
  {
    "code" : "553",
    "display" : "Dalice"
  },
  {
    "code" : "475",
    "display" : "Daliconi"
  },
  {
    "code" : "582",
    "display" : "Dalomo(Bua)"
  },
  {
    "code" : "1029",
    "display" : "Dalomo(Yasawa)"
  },
  {
    "code" : "584",
    "display" : "Dama(Bua)"
  },
  {
    "code" : "592",
    "display" : "Dama(Dama)"
  },
  {
    "code" : "346",
    "display" : "Daqai"
  },
  {
    "code" : "640",
    "display" : "Daria"
  },
  {
    "code" : "1203",
    "display" : "Dausiga"
  },
  {
    "code" : "1204",
    "display" : "Dausiga (Tobu)"
  },
  {
    "code" : "341",
    "display" : "Daviqele"
  },
  {
    "code" : "685",
    "display" : "Dawa(Natewa)"
  },
  {
    "code" : "801",
    "display" : "Dawa(Vaturova)"
  },
  {
    "code" : "764",
    "display" : "Dawara"
  },
  {
    "code" : "1167",
    "display" : "Dealiyadua"
  },
  {
    "code" : "57",
    "display" : "Deladamanu"
  },
  {
    "code" : "71",
    "display" : "Delailasakau"
  },
  {
    "code" : "8",
    "display" : "Delaitoga"
  },
  {
    "code" : "1163",
    "display" : "Delaiyadu"
  },
  {
    "code" : "1161",
    "display" : "Delaiyadua"
  },
  {
    "code" : "231",
    "display" : "Delakado"
  },
  {
    "code" : "591",
    "display" : "Denimanu"
  },
  {
    "code" : "190",
    "display" : "Deuba"
  },
  {
    "code" : "69",
    "display" : "Devoira"
  },
  {
    "code" : "674",
    "display" : "Diodio"
  },
  {
    "code" : "488",
    "display" : "Doi"
  },
  {
    "code" : "788",
    "display" : "Domokavu"
  },
  {
    "code" : "155",
    "display" : "Dorokavu"
  },
  {
    "code" : "906",
    "display" : "Draiba(Magodro)"
  },
  {
    "code" : "563",
    "display" : "Draiba(Nasinu)"
  },
  {
    "code" : "1088",
    "display" : "Draiba(Nmataku)"
  },
  {
    "code" : "185",
    "display" : "Drakula"
  },
  {
    "code" : "729",
    "display" : "Drano"
  },
  {
    "code" : "1110",
    "display" : "Draubuta(Noikoro)"
  },
  {
    "code" : "311",
    "display" : "Draubuta(Tokatoka)"
  },
  {
    "code" : "1210",
    "display" : "Drauleka"
  },
  {
    "code" : "1186",
    "display" : "Draunaleka(Nababa)"
  },
  {
    "code" : "1198",
    "display" : "Draunaleka(Nakuailava)"
  },
  {
    "code" : "923",
    "display" : "Drautubu"
  },
  {
    "code" : "237",
    "display" : "Dravo"
  },
  {
    "code" : "384",
    "display" : "Dravuni(Ono)"
  },
  {
    "code" : "302",
    "display" : "Dravuni(Tai)"
  },
  {
    "code" : "357",
    "display" : "Dravuwalu(Naceva)"
  },
  {
    "code" : "497",
    "display" : "Dravuwalu(Totoya)"
  },
  {
    "code" : "149",
    "display" : "Drekena"
  },
  {
    "code" : "821",
    "display" : "Dreketi(Labasa)"
  },
  {
    "code" : "673",
    "display" : "Dreketi(Laucala)"
  },
  {
    "code" : "1189",
    "display" : "Dreketi(Nababa)"
  },
  {
    "code" : "747",
    "display" : "Dreketi(Wailevu East)"
  },
  {
    "code" : "230",
    "display" : "Driti"
  },
  {
    "code" : "221",
    "display" : "Dromuna"
  },
  {
    "code" : "693",
    "display" : "Dromuninuku"
  },
  {
    "code" : "872",
    "display" : "Druadrua"
  },
  {
    "code" : "393",
    "display" : "Drue"
  },
  {
    "code" : "1136",
    "display" : "Ekubu"
  },
  {
    "code" : "1134",
    "display" : "Emuri"
  },
  {
    "code" : "1087",
    "display" : "Ereqe"
  },
  {
    "code" : "183",
    "display" : "Galoa(Batiwai)"
  },
  {
    "code" : "615",
    "display" : "Galoa(Lekutu)"
  },
  {
    "code" : "411",
    "display" : "Galoa(Tavuki)"
  },
  {
    "code" : "736",
    "display" : "Gasauva"
  },
  {
    "code" : "413",
    "display" : "Gasele"
  },
  {
    "code" : "871",
    "display" : "Gevo"
  },
  {
    "code" : "942",
    "display" : "Gunu"
  },
  {
    "code" : "361",
    "display" : "Jioma"
  },
  {
    "code" : "492",
    "display" : "Kabara"
  },
  {
    "code" : "347",
    "display" : "Kabariki"
  },
  {
    "code" : "363",
    "display" : "Kadavu"
  },
  {
    "code" : "519",
    "display" : "Kade"
  },
  {
    "code" : "49",
    "display" : "Kalabu"
  },
  {
    "code" : "172",
    "display" : "Kalokolevu"
  },
  {
    "code" : "805",
    "display" : "Kanacea"
  },
  {
    "code" : "741",
    "display" : "Kanakana"
  },
  {
    "code" : "744",
    "display" : "Karoko"
  },
  {
    "code" : "52",
    "display" : "Kasavu"
  },
  {
    "code" : "373",
    "display" : "Kavala"
  },
  {
    "code" : "858",
    "display" : "Kavewa"
  },
  {
    "code" : "614",
    "display" : "Kavula(Lekutu)"
  },
  {
    "code" : "626",
    "display" : "Kavula(Navakasiga)"
  },
  {
    "code" : "1081",
    "display" : "Keiasi"
  },
  {
    "code" : "936",
    "display" : "Kese"
  },
  {
    "code" : "495",
    "display" : "Ketei"
  },
  {
    "code" : "467",
    "display" : "Keteira"
  },
  {
    "code" : "841",
    "display" : "Kia"
  },
  {
    "code" : "599",
    "display" : "Kiobo"
  },
  {
    "code" : "223",
    "display" : "Kiuva"
  },
  {
    "code" : "224",
    "display" : "Kiuvaira"
  },
  {
    "code" : "680",
    "display" : "Kocoma"
  },
  {
    "code" : "191",
    "display" : "Komave(Komave(Nadroga))"
  },
  {
    "code" : "1049",
    "display" : "Komave(Komave(Nadroga/Navosa))"
  },
  {
    "code" : "194",
    "display" : "Komave(Komave(Serua))"
  },
  {
    "code" : "433",
    "display" : "Komo"
  },
  {
    "code" : "973",
    "display" : "Koro"
  },
  {
    "code" : "951",
    "display" : "Koroboya"
  },
  {
    "code" : "1208",
    "display" : "Korodalawa"
  },
  {
    "code" : "1215",
    "display" : "Korodalawe (Saioko)"
  },
  {
    "code" : "964",
    "display" : "Koroiaca"
  },
  {
    "code" : "177",
    "display" : "Koroibici"
  },
  {
    "code" : "590",
    "display" : "Koroinasolo"
  },
  {
    "code" : "1102",
    "display" : "Korolevu"
  },
  {
    "code" : "787",
    "display" : "Koronatoga"
  },
  {
    "code" : "1091",
    "display" : "Koronisagana"
  },
  {
    "code" : "927",
    "display" : "Koroqaqa"
  },
  {
    "code" : "669",
    "display" : "Korotasere(Korolau)"
  },
  {
    "code" : "786",
    "display" : "Korotasere(Vaturova)"
  },
  {
    "code" : "728",
    "display" : "Korotawake"
  },
  {
    "code" : "1036",
    "display" : "Korotoga"
  },
  {
    "code" : "462",
    "display" : "Korotolu"
  },
  {
    "code" : "207",
    "display" : "Korovisilou"
  },
  {
    "code" : "1173",
    "display" : "Korovou(Lawaki)"
  },
  {
    "code" : "1176",
    "display" : "Korovou(Mataso)"
  },
  {
    "code" : "1098",
    "display" : "Korovou(Nasikawa)"
  },
  {
    "code" : "990",
    "display" : "Korovou(Tavua)"
  },
  {
    "code" : "773",
    "display" : "Korovou(Wainikeli)"
  },
  {
    "code" : "419",
    "display" : "Korovou(Yawe)"
  },
  {
    "code" : "987",
    "display" : "Korovuto"
  },
  {
    "code" : "608",
    "display" : "Kubulau"
  },
  {
    "code" : "1140",
    "display" : "Kubuna"
  },
  {
    "code" : "321",
    "display" : "Kumi"
  },
  {
    "code" : "1200",
    "display" : "Laba (Dama)"
  },
  {
    "code" : "808",
    "display" : "Lagi"
  },
  {
    "code" : "869",
    "display" : "Lakeba(Namuka)"
  },
  {
    "code" : "699",
    "display" : "Lakeba(Saqani)"
  },
  {
    "code" : "173",
    "display" : "Lami"
  },
  {
    "code" : "648",
    "display" : "Lamini"
  },
  {
    "code" : "580",
    "display" : "Lamiti"
  },
  {
    "code" : "209",
    "display" : "Lasakau"
  },
  {
    "code" : "1130",
    "display" : "Laselase(Sigatoka)"
  },
  {
    "code" : "134",
    "display" : "Laselase(Wainikoroiluva)"
  },
  {
    "code" : "39",
    "display" : "Laselevu"
  },
  {
    "code" : "1185",
    "display" : "Lau(Nababa)"
  },
  {
    "code" : "1103",
    "display" : "Lau(Noikoro)"
  },
  {
    "code" : "768",
    "display" : "Laucala"
  },
  {
    "code" : "354",
    "display" : "Lauwaki"
  },
  {
    "code" : "776",
    "display" : "Lavena"
  },
  {
    "code" : "369",
    "display" : "Lavidi"
  },
  {
    "code" : "348",
    "display" : "Lavuka"
  },
  {
    "code" : "1114",
    "display" : "Lawai"
  },
  {
    "code" : "1171",
    "display" : "Lawaki(Lawaki)"
  },
  {
    "code" : "554",
    "display" : "Lawaki(Nairai)"
  },
  {
    "code" : "374",
    "display" : "Lawaki(Nakasaleka)"
  },
  {
    "code" : "1019",
    "display" : "Lawaki(Vuda)"
  },
  {
    "code" : "577",
    "display" : "Lekanai"
  },
  {
    "code" : "796",
    "display" : "Lekutulevu"
  },
  {
    "code" : "800",
    "display" : "Lemumu"
  },
  {
    "code" : "435",
    "display" : "Levuka(Lakeba)"
  },
  {
    "code" : "522",
    "display" : "Levuka(Levuka)"
  },
  {
    "code" : "151",
    "display" : "Levuka(Lomanikoro)"
  },
  {
    "code" : "575",
    "display" : "Levuka(Sawaieke)"
  },
  {
    "code" : "414",
    "display" : "Levuka(Yale)"
  },
  {
    "code" : "456",
    "display" : "Levukaidaku"
  },
  {
    "code" : "446",
    "display" : "Levukana"
  },
  {
    "code" : "983",
    "display" : "Lewa"
  },
  {
    "code" : "838",
    "display" : "Ligau"
  },
  {
    "code" : "851",
    "display" : "Ligaulevu"
  },
  {
    "code" : "483",
    "display" : "Liku"
  },
  {
    "code" : "654",
    "display" : "Loa"
  },
  {
    "code" : "124",
    "display" : "Lobau"
  },
  {
    "code" : "301",
    "display" : "Lodoni"
  },
  {
    "code" : "279",
    "display" : "Logani"
  },
  {
    "code" : "179",
    "display" : "Lokia"
  },
  {
    "code" : "425",
    "display" : "Lomaji(Cicia)"
  },
  {
    "code" : "431",
    "display" : "Lomaji(Kabara)"
  },
  {
    "code" : "460",
    "display" : "Lomaji(Matuku)"
  },
  {
    "code" : "491",
    "display" : "Lomaji(Totoya)"
  },
  {
    "code" : "444",
    "display" : "Lomaloma"
  },
  {
    "code" : "1137",
    "display" : "Lomanikaya"
  },
  {
    "code" : "437",
    "display" : "Lomanikoro(Lakeba)"
  },
  {
    "code" : "156",
    "display" : "Lomanikoro(Lomanikoro)"
  },
  {
    "code" : "376",
    "display" : "Lomanikoro(Nakasaleka)"
  },
  {
    "code" : "312",
    "display" : "Lomanisau"
  },
  {
    "code" : "344",
    "display" : "Lomati"
  },
  {
    "code" : "1139",
    "display" : "Lomawai"
  },
  {
    "code" : "1016",
    "display" : "Lomolomo"
  },
  {
    "code" : "823",
    "display" : "Love"
  },
  {
    "code" : "524",
    "display" : "Lovoni"
  },
  {
    "code" : "649",
    "display" : "Lovonivonu"
  },
  {
    "code" : "571",
    "display" : "Lovu"
  },
  {
    "code" : "2",
    "display" : "Lutu(Lutu)"
  },
  {
    "code" : "10",
    "display" : "Lutu(Muaira)"
  },
  {
    "code" : "38",
    "display" : "Lutu(Nagonenicolo)"
  },
  {
    "code" : "284",
    "display" : "Luvunavuaka"
  },
  {
    "code" : "424",
    "display" : "Mabula"
  },
  {
    "code" : "831",
    "display" : "Macuata - i - wai"
  },
  {
    "code" : "197",
    "display" : "Mainadiro"
  },
  {
    "code" : "457",
    "display" : "Makadru"
  },
  {
    "code" : "408",
    "display" : "Malabe(Tavuki)"
  },
  {
    "code" : "332",
    "display" : "Malabe(Wailevu)"
  },
  {
    "code" : "479",
    "display" : "Malaka"
  },
  {
    "code" : "911",
    "display" : "Malakati"
  },
  {
    "code" : "706",
    "display" : "Malake(Saqani)"
  },
  {
    "code" : "798",
    "display" : "Malake(Vaturova)"
  },
  {
    "code" : "859",
    "display" : "Malaqeo"
  },
  {
    "code" : "579",
    "display" : "Malawai"
  },
  {
    "code" : "1042",
    "display" : "Malevu(Conua)"
  },
  {
    "code" : "940",
    "display" : "Malevu(Naviti)"
  },
  {
    "code" : "468",
    "display" : "Maloku"
  },
  {
    "code" : "1061",
    "display" : "Malomalo"
  },
  {
    "code" : "338",
    "display" : "Manu"
  },
  {
    "code" : "508",
    "display" : "Manuku"
  },
  {
    "code" : "939",
    "display" : "Marou"
  },
  {
    "code" : "258",
    "display" : "Matacaucau"
  },
  {
    "code" : "915",
    "display" : "Matacawalevu"
  },
  {
    "code" : "783",
    "display" : "Matacolo"
  },
  {
    "code" : "262",
    "display" : "Matacula"
  },
  {
    "code" : "853",
    "display" : "Matailabasa"
  },
  {
    "code" : "9",
    "display" : "Matailobau"
  },
  {
    "code" : "1151",
    "display" : "Matainananu(Bureivanua)"
  },
  {
    "code" : "1160",
    "display" : "Matainananu(Bureiwai)"
  },
  {
    "code" : "1166",
    "display" : "Matainananu(Kavula)"
  },
  {
    "code" : "25",
    "display" : "Matainasau"
  },
  {
    "code" : "227",
    "display" : "Matainoco"
  },
  {
    "code" : "273",
    "display" : "Matamaivere"
  },
  {
    "code" : "12",
    "display" : "Matanasau"
  },
  {
    "code" : "165",
    "display" : "Matanimoli"
  },
  {
    "code" : "825",
    "display" : "Mataniwai"
  },
  {
    "code" : "389",
    "display" : "Matanuku"
  },
  {
    "code" : "375",
    "display" : "Matasawalevu"
  },
  {
    "code" : "397",
    "display" : "Mataso"
  },
  {
    "code" : "1172",
    "display" : "Matawailevu(Lawaki)"
  },
  {
    "code" : "14",
    "display" : "Matawailevu(Muaira)"
  },
  {
    "code" : "1212",
    "display" : "Matawailevu(Nakorotubu)"
  },
  {
    "code" : "1223",
    "display" : "Matawailevu(Nalawa)"
  },
  {
    "code" : "1244",
    "display" : "Matawailevu(Navitilevu)"
  },
  {
    "code" : "81",
    "display" : "Matawailevu(Noimalu)"
  },
  {
    "code" : "487",
    "display" : "Matokana"
  },
  {
    "code" : "1214",
    "display" : "Matuku"
  },
  {
    "code" : "128",
    "display" : "Mau"
  },
  {
    "code" : "170",
    "display" : "Mauaivoso"
  },
  {
    "code" : "241",
    "display" : "Maumi"
  },
  {
    "code" : "474",
    "display" : "Mavana"
  },
  {
    "code" : "1070",
    "display" : "Mavua"
  },
  {
    "code" : "988",
    "display" : "Moala"
  },
  {
    "code" : "240",
    "display" : "Mokani"
  },
  {
    "code" : "390",
    "display" : "Mokoisa"
  },
  {
    "code" : "633",
    "display" : "Mokolei"
  },
  {
    "code" : "266",
    "display" : "Molituga"
  },
  {
    "code" : "1071",
    "display" : "Momi"
  },
  {
    "code" : "1108",
    "display" : "Motokana"
  },
  {
    "code" : "98",
    "display" : "Motonoko"
  },
  {
    "code" : "857",
    "display" : "Mouta"
  },
  {
    "code" : "505",
    "display" : "Mua"
  },
  {
    "code" : "181",
    "display" : "Mua-i-ra"
  },
  {
    "code" : "464",
    "display" : "Muaikacuni"
  },
  {
    "code" : "349",
    "display" : "Muainuku"
  },
  {
    "code" : "46",
    "display" : "Muaira(Nagonenicolo)"
  },
  {
    "code" : "938",
    "display" : "Muaira(Naviti)"
  },
  {
    "code" : "473",
    "display" : "Mualevu"
  },
  {
    "code" : "480",
    "display" : "Muamua"
  },
  {
    "code" : "850",
    "display" : "Muana - i - ra"
  },
  {
    "code" : "246",
    "display" : "Muana(Nakelo)"
  },
  {
    "code" : "178",
    "display" : "Muana(Toga)"
  },
  {
    "code" : "739",
    "display" : "Muana(Tunuloa)"
  },
  {
    "code" : "180",
    "display" : "Muana-i-cake"
  },
  {
    "code" : "501",
    "display" : "Muanaicake"
  },
  {
    "code" : "502",
    "display" : "Muanaira"
  },
  {
    "code" : "391",
    "display" : "Muani"
  },
  {
    "code" : "359",
    "display" : "Muanisolo"
  },
  {
    "code" : "544",
    "display" : "Mudu"
  },
  {
    "code" : "452",
    "display" : "Murimuri(Yaroi)"
  },
  {
    "code" : "725",
    "display" : "Nabaci(Savusavu)"
  },
  {
    "code" : "758",
    "display" : "Nabaci(Wailevu East)"
  },
  {
    "code" : "17",
    "display" : "Nabaitavo"
  },
  {
    "code" : "87",
    "display" : "Nabaitavu"
  },
  {
    "code" : "1221",
    "display" : "Nabalabala(Nalaba)"
  },
  {
    "code" : "1275",
    "display" : "Nabalabala(Tokaimalo)"
  },
  {
    "code" : "784",
    "display" : "Nabalebale"
  },
  {
    "code" : "1286",
    "display" : "Nabaqa (Naqelecibi)"
  },
  {
    "code" : "516",
    "display" : "Nabasovi"
  },
  {
    "code" : "1178",
    "display" : "Nabau(Mataso)"
  },
  {
    "code" : "1209",
    "display" : "Nabau(Nakorotubu)"
  },
  {
    "code" : "1135",
    "display" : "Nabau(Tuva)"
  },
  {
    "code" : "813",
    "display" : "Nabavatu"
  },
  {
    "code" : "45",
    "display" : "Nabawaqa(Nagonenicolo)"
  },
  {
    "code" : "979",
    "display" : "Nabawaqa(Savatu)"
  },
  {
    "code" : "114",
    "display" : "Nabawaqa(Wainimala)"
  },
  {
    "code" : "7",
    "display" : "Nabena"
  },
  {
    "code" : "1072",
    "display" : "Nabila"
  },
  {
    "code" : "812",
    "display" : "Nabiti"
  },
  {
    "code" : "310",
    "display" : "Nabitu"
  },
  {
    "code" : "229",
    "display" : "Nabouciwa"
  },
  {
    "code" : "846",
    "display" : "Nabouono"
  },
  {
    "code" : "188",
    "display" : "Naboutini(Batiwai)"
  },
  {
    "code" : "192",
    "display" : "Naboutini(Komave)"
  },
  {
    "code" : "683",
    "display" : "Naboutini(Natewa)"
  },
  {
    "code" : "966",
    "display" : "Naboutini(Sabeto)"
  },
  {
    "code" : "707",
    "display" : "Naboutini(Saqani)"
  },
  {
    "code" : "289",
    "display" : "Nabouva"
  },
  {
    "code" : "620",
    "display" : "Nabouwalu(Nadi)"
  },
  {
    "code" : "380",
    "display" : "Nabouwalu(Ono)"
  },
  {
    "code" : "636",
    "display" : "Nabouwalu(Vuya)"
  },
  {
    "code" : "152",
    "display" : "Nabua"
  },
  {
    "code" : "866",
    "display" : "Nabubu"
  },
  {
    "code" : "158",
    "display" : "Nabudrau"
  },
  {
    "code" : "836",
    "display" : "Nabukadogo"
  },
  {
    "code" : "1162",
    "display" : "Nabukadra"
  },
  {
    "code" : "65",
    "display" : "Nabukaluka"
  },
  {
    "code" : "1030",
    "display" : "Nabukama"
  },
  {
    "code" : "125",
    "display" : "Nabukavesi"
  },
  {
    "code" : "1256",
    "display" : "Nabuke"
  },
  {
    "code" : "193",
    "display" : "Nabukelevu"
  },
  {
    "code" : "342",
    "display" : "Nabukelevuira"
  },
  {
    "code" : "142",
    "display" : "Nabuli"
  },
  {
    "code" : "340",
    "display" : "Nabulini"
  },
  {
    "code" : "520",
    "display" : "Nabuna(Cawa)"
  },
  {
    "code" : "993",
    "display" : "Nabuna(Tavua)"
  },
  {
    "code" : "281",
    "display" : "Naburenivalu"
  },
  {
    "code" : "44",
    "display" : "Nabutalevu"
  },
  {
    "code" : "1097",
    "display" : "Nabutolu"
  },
  {
    "code" : "1076",
    "display" : "Nabuyalevu"
  },
  {
    "code" : "551",
    "display" : "Nacamaki"
  },
  {
    "code" : "724",
    "display" : "Nacavanadi(Savusavu)"
  },
  {
    "code" : "578",
    "display" : "Nacavanadi(Vanuaso)"
  },
  {
    "code" : "881",
    "display" : "Nacereyaga"
  },
  {
    "code" : "714",
    "display" : "Naceroko"
  },
  {
    "code" : "427",
    "display" : "Naceva"
  },
  {
    "code" : "1207",
    "display" : "Nacobau"
  },
  {
    "code" : "529",
    "display" : "Nacobo"
  },
  {
    "code" : "54",
    "display" : "Nacokaika"
  },
  {
    "code" : "364",
    "display" : "Nacomoto"
  },
  {
    "code" : "912",
    "display" : "Nacula(Nacula)"
  },
  {
    "code" : "952",
    "display" : "Nacula(Qaliyalatina)"
  },
  {
    "code" : "701",
    "display" : "Nacula(Saqani)"
  },
  {
    "code" : "73",
    "display" : "Nadakuni"
  },
  {
    "code" : "269",
    "display" : "Nadali"
  },
  {
    "code" : "328",
    "display" : "Nadaro"
  },
  {
    "code" : "969",
    "display" : "Nadele(Korobebe)"
  },
  {
    "code" : "978",
    "display" : "Nadelei(Savatu)"
  },
  {
    "code" : "996",
    "display" : "Nadelei(Tavua)"
  },
  {
    "code" : "905",
    "display" : "Nadevo(Magodro)"
  },
  {
    "code" : "1090",
    "display" : "Nadevo(Namataku)"
  },
  {
    "code" : "793",
    "display" : "Nadi"
  },
  {
    "code" : "772",
    "display" : "Nadilo"
  },
  {
    "code" : "606",
    "display" : "Nadivakarua"
  },
  {
    "code" : "709",
    "display" : "Nadogo"
  },
  {
    "code" : "1157",
    "display" : "Nadogoloa"
  },
  {
    "code" : "148",
    "display" : "Nadoi"
  },
  {
    "code" : "146",
    "display" : "Nadori"
  },
  {
    "code" : "1041",
    "display" : "Nadrala(Conua)"
  },
  {
    "code" : "1096",
    "display" : "Nadrala(Naqalimare)"
  },
  {
    "code" : "1075",
    "display" : "Nadrau(Nadrau)"
  },
  {
    "code" : "981",
    "display" : "Nadrau(Savatu)"
  },
  {
    "code" : "1261",
    "display" : "Nadrauniivi"
  },
  {
    "code" : "1132",
    "display" : "Nadroumai"
  },
  {
    "code" : "644",
    "display" : "Nadua"
  },
  {
    "code" : "830",
    "display" : "Naduri(Macuata)"
  },
  {
    "code" : "1113",
    "display" : "Naduri(Nokonoko)"
  },
  {
    "code" : "777",
    "display" : "Naduri(Wainikeli)"
  },
  {
    "code" : "265",
    "display" : "Naduru"
  },
  {
    "code" : "908",
    "display" : "Nadurugu"
  },
  {
    "code" : "63",
    "display" : "Naduruloulou(Navuakece)"
  },
  {
    "code" : "77",
    "display" : "Naduruloulou(Nawaidina)"
  },
  {
    "code" : "1112",
    "display" : "Naduta"
  },
  {
    "code" : "1046",
    "display" : "Naevuevu"
  },
  {
    "code" : "595",
    "display" : "Nagadoa"
  },
  {
    "code" : "1017",
    "display" : "Nagaga"
  },
  {
    "code" : "972",
    "display" : "Nagatagata(Savatu)"
  },
  {
    "code" : "994",
    "display" : "Nagatagata(Tavua)"
  },
  {
    "code" : "720",
    "display" : "Nagigi"
  },
  {
    "code" : "402",
    "display" : "Nagonedau"
  },
  {
    "code" : "1056",
    "display" : "Nagusutabu"
  },
  {
    "code" : "749",
    "display" : "Naibalebale"
  },
  {
    "code" : "336",
    "display" : "Naibita"
  },
  {
    "code" : "304",
    "display" : "Naiborebore"
  },
  {
    "code" : "895",
    "display" : "Naibulukau"
  },
  {
    "code" : "539",
    "display" : "Naicabecabe"
  },
  {
    "code" : "1159",
    "display" : "Naicovo"
  },
  {
    "code" : "504",
    "display" : "Naiculaga"
  },
  {
    "code" : "717",
    "display" : "Naidi"
  },
  {
    "code" : "1063",
    "display" : "Naidiri"
  },
  {
    "code" : "507",
    "display" : "Naigani(Batiki)"
  },
  {
    "code" : "324",
    "display" : "Naigani(Verata)"
  },
  {
    "code" : "276",
    "display" : "Naiikawaqa"
  },
  {
    "code" : "428",
    "display" : "Naikeleyaga"
  },
  {
    "code" : "496",
    "display" : "Naikeleyara"
  },
  {
    "code" : "561",
    "display" : "Naikorokoro(Nasinu)"
  },
  {
    "code" : "399",
    "display" : "Naikorokoro(Sanima)"
  },
  {
    "code" : "239",
    "display" : "Naila"
  },
  {
    "code" : "924",
    "display" : "Nailaga"
  },
  {
    "code" : "1272",
    "display" : "Nailawa"
  },
  {
    "code" : "260",
    "display" : "Nailega(Tokaimalo)"
  },
  {
    "code" : "339",
    "display" : "Nailega(Wainibuka)"
  },
  {
    "code" : "743",
    "display" : "Nailou"
  },
  {
    "code" : "1283",
    "display" : "Nailuva"
  },
  {
    "code" : "249",
    "display" : "Naimalavau"
  },
  {
    "code" : "1224",
    "display" : "Naimasi"
  },
  {
    "code" : "199",
    "display" : "Naimasimasi(Nuku)"
  },
  {
    "code" : "330",
    "display" : "Naimasimasi(Vugalei)"
  },
  {
    "code" : "415",
    "display" : "Naioti"
  },
  {
    "code" : "4",
    "display" : "Nairukuruku(Matailobau)"
  },
  {
    "code" : "30",
    "display" : "Nairukuruku(Nadaravakawalu)"
  },
  {
    "code" : "865",
    "display" : "Naisamuwaqa"
  },
  {
    "code" : "303",
    "display" : "Naisauma"
  },
  {
    "code" : "214",
    "display" : "Naisausau(Bau)"
  },
  {
    "code" : "271",
    "display" : "Naisausau(Namara)"
  },
  {
    "code" : "1266",
    "display" : "Naiserelagi(Saivou)"
  },
  {
    "code" : "1273",
    "display" : "Naiserelagi(Tokaimalo)"
  },
  {
    "code" : "913",
    "display" : "Naisilisili"
  },
  {
    "code" : "238",
    "display" : "Naisogovau"
  },
  {
    "code" : "112",
    "display" : "Naisriti"
  },
  {
    "code" : "22",
    "display" : "Naitauvoli"
  },
  {
    "code" : "629",
    "display" : "Naivaka"
  },
  {
    "code" : "226",
    "display" : "Naivakacau"
  },
  {
    "code" : "398",
    "display" : "Naivakarauniniu"
  },
  {
    "code" : "835",
    "display" : "Naividamu(Macuata)"
  },
  {
    "code" : "503",
    "display" : "Naividamu(Vulaga)"
  },
  {
    "code" : "254",
    "display" : "Naivilaca(Nakelo)"
  },
  {
    "code" : "169",
    "display" : "Naivilaca(Noco)"
  },
  {
    "code" : "530",
    "display" : "Naiviteitei"
  },
  {
    "code" : "537",
    "display" : "Naivitiro"
  },
  {
    "code" : "1150",
    "display" : "Naivoco"
  },
  {
    "code" : "20",
    "display" : "Naivucini"
  },
  {
    "code" : "319",
    "display" : "Naivuruvuru"
  },
  {
    "code" : "1279",
    "display" : "Naivutu"
  },
  {
    "code" : "1260",
    "display" : "Naivuvuni"
  },
  {
    "code" : "1013",
    "display" : "Najia"
  },
  {
    "code" : "453",
    "display" : "Nakabaji"
  },
  {
    "code" : "1116",
    "display" : "Nakabuta"
  },
  {
    "code" : "315",
    "display" : "Nakaile"
  },
  {
    "code" : "1118",
    "display" : "Nakalavo"
  },
  {
    "code" : "275",
    "display" : "Nakalawaca"
  },
  {
    "code" : "847",
    "display" : "Nakalou"
  },
  {
    "code" : "778",
    "display" : "Nakaloutari"
  },
  {
    "code" : "889",
    "display" : "Nakama"
  },
  {
    "code" : "815",
    "display" : "Nakanacagi"
  },
  {
    "code" : "662",
    "display" : "Nakarabo(Korolau)"
  },
  {
    "code" : "791",
    "display" : "Nakarabo(Vaturova)"
  },
  {
    "code" : "753",
    "display" : "Nakasa Natua"
  },
  {
    "code" : "372",
    "display" : "Nakaugasele"
  },
  {
    "code" : "377",
    "display" : "Nakaunakoro"
  },
  {
    "code" : "163",
    "display" : "Nakauwaru"
  },
  {
    "code" : "918",
    "display" : "Nakavu(Nadi)"
  },
  {
    "code" : "126",
    "display" : "Nakavu(Veivatuloa)"
  },
  {
    "code" : "642",
    "display" : "Nakawakawa"
  },
  {
    "code" : "659",
    "display" : "Nakawaqa"
  },
  {
    "code" : "56",
    "display" : "Nakini"
  },
  {
    "code" : "655",
    "display" : "Nakobo"
  },
  {
    "code" : "569",
    "display" : "Nakobuna"
  },
  {
    "code" : "545",
    "display" : "Nakodu"
  },
  {
    "code" : "1111",
    "display" : "Nakoro"
  },
  {
    "code" : "1193",
    "display" : "Nakorodaluve"
  },
  {
    "code" : "212",
    "display" : "Nakoroivau"
  },
  {
    "code" : "272",
    "display" : "Nakorolevu"
  },
  {
    "code" : "365",
    "display" : "Nakoronawa"
  },
  {
    "code" : "33",
    "display" : "Nakorosule"
  },
  {
    "code" : "641",
    "display" : "Nakorotiki"
  },
  {
    "code" : "879",
    "display" : "Nakorotubu"
  },
  {
    "code" : "23",
    "display" : "Nakorovatu(Nadaravakawalu)"
  },
  {
    "code" : "88",
    "display" : "Nakorovatu(Rara)"
  },
  {
    "code" : "107",
    "display" : "Nakorovatu(Waima)"
  },
  {
    "code" : "187",
    "display" : "Nakorovou(Batiwai)"
  },
  {
    "code" : "147",
    "display" : "Nakorovou(Dreketi)"
  },
  {
    "code" : "607",
    "display" : "Nakorovou(Kubulau)"
  },
  {
    "code" : "1174",
    "display" : "Nakorovou(Lawaki)"
  },
  {
    "code" : "1181",
    "display" : "Nakorovou(Mataso)"
  },
  {
    "code" : "15",
    "display" : "Nakorovou(Muaira)"
  },
  {
    "code" : "1250",
    "display" : "Nakorovou(Navitilevu)"
  },
  {
    "code" : "79",
    "display" : "Nakorovou(Noimalu)"
  },
  {
    "code" : "982",
    "display" : "Nakorovou(Savatu)"
  },
  {
    "code" : "804",
    "display" : "Nakorovou(Vuna)"
  },
  {
    "code" : "1154",
    "display" : "Nakorowaiwai"
  },
  {
    "code" : "826",
    "display" : "Nakorowiri"
  },
  {
    "code" : "901",
    "display" : "Nakubuiwai"
  },
  {
    "code" : "790",
    "display" : "Nakuku"
  },
  {
    "code" : "75",
    "display" : "Nakula"
  },
  {
    "code" : "161",
    "display" : "Nakuriwai"
  },
  {
    "code" : "144",
    "display" : "Nalase"
  },
  {
    "code" : "1022",
    "display" : "Nalauwaki"
  },
  {
    "code" : "1184",
    "display" : "Nalawa"
  },
  {
    "code" : "1034",
    "display" : "Nalebaleba"
  },
  {
    "code" : "1062",
    "display" : "Nalele"
  },
  {
    "code" : "1155",
    "display" : "Nalidi"
  },
  {
    "code" : "219",
    "display" : "Nalima"
  },
  {
    "code" : "930",
    "display" : "Nalotawa"
  },
  {
    "code" : "287",
    "display" : "Naloto(Nasautoka)"
  },
  {
    "code" : "320",
    "display" : "Naloto(Verata)"
  },
  {
    "code" : "417",
    "display" : "Nalotu"
  },
  {
    "code" : "86",
    "display" : "Naluwai"
  },
  {
    "code" : "546",
    "display" : "Namacu"
  },
  {
    "code" : "1058",
    "display" : "Namada"
  },
  {
    "code" : "1293",
    "display" : "Namajiu"
  },
  {
    "code" : "306",
    "display" : "Namaka"
  },
  {
    "code" : "876",
    "display" : "Namakumaku"
  },
  {
    "code" : "601",
    "display" : "Namalata(Kubulau)"
  },
  {
    "code" : "450",
    "display" : "Namalata(Lomaloma)"
  },
  {
    "code" : "409",
    "display" : "Namalata(Tavuki)"
  },
  {
    "code" : "833",
    "display" : "Namama"
  },
  {
    "code" : "205",
    "display" : "Namaqumaqua"
  },
  {
    "code" : "1169",
    "display" : "Namara(Lawaki)"
  },
  {
    "code" : "1216",
    "display" : "Namara(Nalaba)"
  },
  {
    "code" : "1265",
    "display" : "Namara(Saivou)"
  },
  {
    "code" : "395",
    "display" : "Namara(Sanima)"
  },
  {
    "code" : "1025",
    "display" : "Namara(Waya)"
  },
  {
    "code" : "1206",
    "display" : "Namarai"
  },
  {
    "code" : "277",
    "display" : "Namata"
  },
  {
    "code" : "1050",
    "display" : "Namatakula"
  },
  {
    "code" : "556",
    "display" : "Namatana"
  },
  {
    "code" : "603",
    "display" : "Namatari"
  },
  {
    "code" : "1274",
    "display" : "Namatavikai"
  },
  {
    "code" : "1011",
    "display" : "Namatayale"
  },
  {
    "code" : "378",
    "display" : "Namatiu"
  },
  {
    "code" : "466",
    "display" : "Namoala"
  },
  {
    "code" : "1107",
    "display" : "Namoli(Noikoro)"
  },
  {
    "code" : "953",
    "display" : "Namoli(Qaliyalatina)"
  },
  {
    "code" : "1006",
    "display" : "Namoli(Vitogo)"
  },
  {
    "code" : "1010",
    "display" : "Namoli(Viwa)"
  },
  {
    "code" : "28",
    "display" : "Namosi(Nadaravakawalu)"
  },
  {
    "code" : "116",
    "display" : "Namosi(Namosi)"
  },
  {
    "code" : "290",
    "display" : "Namoto"
  },
  {
    "code" : "919",
    "display" : "Namotomoto"
  },
  {
    "code" : "1251",
    "display" : "Namuaimada"
  },
  {
    "code" : "1158",
    "display" : "Namuamua(Bureiwai)"
  },
  {
    "code" : "97",
    "display" : "Namuamua(Viria)"
  },
  {
    "code" : "132",
    "display" : "Namuamua(Wainikoroiluva)"
  },
  {
    "code" : "1213",
    "display" : "Namuana(Nakorotubu)"
  },
  {
    "code" : "401",
    "display" : "Namuana(Tavuki)"
  },
  {
    "code" : "617",
    "display" : "Namuavoivoi"
  },
  {
    "code" : "211",
    "display" : "Namuka(Bau)"
  },
  {
    "code" : "432",
    "display" : "Namuka(Kabara)"
  },
  {
    "code" : "250",
    "display" : "Namuka(Nakelo)"
  },
  {
    "code" : "807",
    "display" : "Namukalau"
  },
  {
    "code" : "946",
    "display" : "Namulomulo"
  },
  {
    "code" : "1248",
    "display" : "Namuriwai"
  },
  {
    "code" : "282",
    "display" : "Nananu(Namena)"
  },
  {
    "code" : "975",
    "display" : "Nananu(Savatu)"
  },
  {
    "code" : "1271",
    "display" : "Nananu(Tavua)"
  },
  {
    "code" : "534",
    "display" : "Naniubasaga"
  },
  {
    "code" : "1099",
    "display" : "Nanoko(Navatusila)"
  },
  {
    "code" : "956",
    "display" : "Nanoko(Qaliyalatina)"
  },
  {
    "code" : "980",
    "display" : "Nanoko(Savatu)"
  },
  {
    "code" : "657",
    "display" : "Nanuca"
  },
  {
    "code" : "932",
    "display" : "Nanuku"
  },
  {
    "code" : "1182",
    "display" : "Nanukuloa(Mataso)"
  },
  {
    "code" : "1263",
    "display" : "Nanukuloa(Saivou)"
  },
  {
    "code" : "548",
    "display" : "Naqaidamu"
  },
  {
    "code" : "102",
    "display" : "Naqali"
  },
  {
    "code" : "418",
    "display" : "Naqalotu"
  },
  {
    "code" : "381",
    "display" : "Naqara"
  },
  {
    "code" : "51",
    "display" : "Naqarani(Naitasiri)"
  },
  {
    "code" : "166",
    "display" : "Naqarani(Noco)"
  },
  {
    "code" : "121",
    "display" : "Naqarawai"
  },
  {
    "code" : "910",
    "display" : "Naqata"
  },
  {
    "code" : "280",
    "display" : "Naqeledamu"
  },
  {
    "code" : "62",
    "display" : "Naqeledretaki"
  },
  {
    "code" : "681",
    "display" : "Naqelelevu"
  },
  {
    "code" : "1152",
    "display" : "Naqeleqaqa"
  },
  {
    "code" : "113",
    "display" : "Naqelewai"
  },
  {
    "code" : "294",
    "display" : "Naqia"
  },
  {
    "code" : "843",
    "display" : "Naqumu"
  },
  {
    "code" : "974",
    "display" : "Narabulu(Savatu)"
  },
  {
    "code" : "997",
    "display" : "Narabulu(Tavua(Ba))"
  },
  {
    "code" : "1269",
    "display" : "Narabulu(Tavua(Ra))"
  },
  {
    "code" : "80",
    "display" : "Naraiyayawa(Namosi)"
  },
  {
    "code" : "1228",
    "display" : "Narara"
  },
  {
    "code" : "1285",
    "display" : "Nararavou"
  },
  {
    "code" : "1039",
    "display" : "Narata(Conua)"
  },
  {
    "code" : "1148",
    "display" : "Narata(Waicoka)"
  },
  {
    "code" : "1278",
    "display" : "Naraviravi"
  },
  {
    "code" : "882",
    "display" : "Nareqali"
  },
  {
    "code" : "917",
    "display" : "Narewa(Nadi)"
  },
  {
    "code" : "1257",
    "display" : "Narewa(Raviravi)"
  },
  {
    "code" : "1143",
    "display" : "Narewa(Waicoka)"
  },
  {
    "code" : "1180",
    "display" : "Narikoro(Mataso)"
  },
  {
    "code" : "383",
    "display" : "Narikoro(Ono)"
  },
  {
    "code" : "1282",
    "display" : "Nariri"
  },
  {
    "code" : "167",
    "display" : "Narocake"
  },
  {
    "code" : "447",
    "display" : "Narocivo(Lomaloma)"
  },
  {
    "code" : "150",
    "display" : "Narocivo(Lomanikoro)"
  },
  {
    "code" : "481",
    "display" : "Narocivo(Nayau)"
  },
  {
    "code" : "493",
    "display" : "Narocivo(Totoya)"
  },
  {
    "code" : "463",
    "display" : "Naroi"
  },
  {
    "code" : "967",
    "display" : "Narokoroko"
  },
  {
    "code" : "84",
    "display" : "Narokorokoyawa"
  },
  {
    "code" : "1038",
    "display" : "Naroro"
  },
  {
    "code" : "119",
    "display" : "Narukunibua"
  },
  {
    "code" : "160",
    "display" : "Naruru"
  },
  {
    "code" : "596",
    "display" : "Naruwai"
  },
  {
    "code" : "531",
    "display" : "Nasaga"
  },
  {
    "code" : "293",
    "display" : "Nasaibitu"
  },
  {
    "code" : "37",
    "display" : "Nasalia"
  },
  {
    "code" : "1128",
    "display" : "Nasama"
  },
  {
    "code" : "439",
    "display" : "Nasaqalau"
  },
  {
    "code" : "618",
    "display" : "Nasarawaqa(Lekutu)"
  },
  {
    "code" : "646",
    "display" : "Nasarowaqa(Wainunu)"
  },
  {
    "code" : "856",
    "display" : "Nasasa"
  },
  {
    "code" : "593",
    "display" : "Nasau(Dama)"
  },
  {
    "code" : "461",
    "display" : "Nasau(Moce)"
  },
  {
    "code" : "549",
    "display" : "Nasau(Mudu)"
  },
  {
    "code" : "40",
    "display" : "Nasau(Nagonenicolo)"
  },
  {
    "code" : "1219",
    "display" : "Nasau(Nalaba)"
  },
  {
    "code" : "256",
    "display" : "Nasau(Naloto)"
  },
  {
    "code" : "1235",
    "display" : "Nasau(Nasau)"
  },
  {
    "code" : "630",
    "display" : "Nasau(Navakasiga)"
  },
  {
    "code" : "1243",
    "display" : "Nasau(Navitilevu)"
  },
  {
    "code" : "1023",
    "display" : "Nasau(Waya)"
  },
  {
    "code" : "1086",
    "display" : "Nasaucoko"
  },
  {
    "code" : "528",
    "display" : "Nasaumatua"
  },
  {
    "code" : "1092",
    "display" : "Nasautabu"
  },
  {
    "code" : "1100",
    "display" : "Nasauvakarua"
  },
  {
    "code" : "78",
    "display" : "Nasauvere"
  },
  {
    "code" : "538",
    "display" : "Nasauvuki"
  },
  {
    "code" : "83",
    "display" : "Nasava"
  },
  {
    "code" : "619",
    "display" : "Nasavu(Nadi)"
  },
  {
    "code" : "89",
    "display" : "Nasavu(Rara)"
  },
  {
    "code" : "623",
    "display" : "Nasawana(Nadi)"
  },
  {
    "code" : "752",
    "display" : "Nasawana(Wailevu East)"
  },
  {
    "code" : "818",
    "display" : "Nasea(Labasa)"
  },
  {
    "code" : "844",
    "display" : "Nasea(Macuata)"
  },
  {
    "code" : "878",
    "display" : "Nasea(Sasa)"
  },
  {
    "code" : "817",
    "display" : "Naseakula"
  },
  {
    "code" : "877",
    "display" : "Nasealevu"
  },
  {
    "code" : "977",
    "display" : "Naseani"
  },
  {
    "code" : "387",
    "display" : "Nasegai"
  },
  {
    "code" : "298",
    "display" : "Naselai"
  },
  {
    "code" : "769",
    "display" : "Naselesele"
  },
  {
    "code" : "535",
    "display" : "Nasesara"
  },
  {
    "code" : "686",
    "display" : "Nasese"
  },
  {
    "code" : "72",
    "display" : "Naseuvou"
  },
  {
    "code" : "309",
    "display" : "Naseva"
  },
  {
    "code" : "998",
    "display" : "Naseyani(Tavua(Ba))"
  },
  {
    "code" : "1270",
    "display" : "Naseyani(Tavua(Ra))"
  },
  {
    "code" : "816",
    "display" : "Nasigasiga"
  },
  {
    "code" : "1124",
    "display" : "Nasigatoka"
  },
  {
    "code" : "153",
    "display" : "Nasilai(Lomanikoro)"
  },
  {
    "code" : "253",
    "display" : "Nasilai(Nakelo)"
  },
  {
    "code" : "235",
    "display" : "Nasinu(Dawasamu)"
  },
  {
    "code" : "671",
    "display" : "Nasinu(Korolau)"
  },
  {
    "code" : "559",
    "display" : "Nasinu(Nasinu)"
  },
  {
    "code" : "727",
    "display" : "Nasinu(Savusavu)"
  },
  {
    "code" : "67",
    "display" : "Nasirotu"
  },
  {
    "code" : "900",
    "display" : "Nasivikoso"
  },
  {
    "code" : "472",
    "display" : "Nasoki"
  },
  {
    "code" : "926",
    "display" : "Nasolo(Nadi)"
  },
  {
    "code" : "621",
    "display" : "Nasolo(Nailaga)"
  },
  {
    "code" : "957",
    "display" : "Nasolo(Qaliyalatina)"
  },
  {
    "code" : "634",
    "display" : "Nasolo(Solevu)"
  },
  {
    "code" : "43",
    "display" : "Nasoqo(Nagonenicolo)"
  },
  {
    "code" : "129",
    "display" : "Nasoqo(Veinuqa)"
  },
  {
    "code" : "115",
    "display" : "Nasoqo(Wainimala)"
  },
  {
    "code" : "1147",
    "display" : "Nasovatava"
  },
  {
    "code" : "868",
    "display" : "Nasovivi"
  },
  {
    "code" : "1238",
    "display" : "Nasukamai"
  },
  {
    "code" : "837",
    "display" : "Nasuva"
  },
  {
    "code" : "903",
    "display" : "Natabuquto"
  },
  {
    "code" : "232",
    "display" : "Natadradave"
  },
  {
    "code" : "965",
    "display" : "Natalau"
  },
  {
    "code" : "897",
    "display" : "Natalecake"
  },
  {
    "code" : "233",
    "display" : "Nataleira"
  },
  {
    "code" : "396",
    "display" : "Natanuku"
  },
  {
    "code" : "552",
    "display" : "Natauloa"
  },
  {
    "code" : "19",
    "display" : "Natavea"
  },
  {
    "code" : "297",
    "display" : "Natavea"
  },
  {
    "code" : "101",
    "display" : "Nataveicake"
  },
  {
    "code" : "99",
    "display" : "Nataveira"
  },
  {
    "code" : "1001",
    "display" : "Natawa(Vaturu)"
  },
  {
    "code" : "1024",
    "display" : "Natawa(Waya)"
  },
  {
    "code" : "1095",
    "display" : "Natawatawadi"
  },
  {
    "code" : "1053",
    "display" : "Natewa(Koroinasau)"
  },
  {
    "code" : "682",
    "display" : "Natewa(Natewa)"
  },
  {
    "code" : "213",
    "display" : "Natila"
  },
  {
    "code" : "1218",
    "display" : "Nativi"
  },
  {
    "code" : "53",
    "display" : "Natoaika"
  },
  {
    "code" : "74",
    "display" : "Natodre"
  },
  {
    "code" : "296",
    "display" : "Natogadravu"
  },
  {
    "code" : "1288",
    "display" : "Natokalau"
  },
  {
    "code" : "426",
    "display" : "Natokalau(Cicia)"
  },
  {
    "code" : "605",
    "display" : "Natokalau(Kubulau)"
  },
  {
    "code" : "454",
    "display" : "Natokalau(Matuku)"
  },
  {
    "code" : "562",
    "display" : "Natokalau(Nasinu)"
  },
  {
    "code" : "333",
    "display" : "Natokalau(Wailevu)"
  },
  {
    "code" : "421",
    "display" : "Natokalau(Yawe)"
  },
  {
    "code" : "806",
    "display" : "Natovutovu"
  },
  {
    "code" : "883",
    "display" : "Natua(Seaqaqa)"
  },
  {
    "code" : "765",
    "display" : "Natua(Wailevu West)"
  },
  {
    "code" : "257",
    "display" : "Natuku"
  },
  {
    "code" : "410",
    "display" : "Natumua"
  },
  {
    "code" : "898",
    "display" : "Natunuku"
  },
  {
    "code" : "1085",
    "display" : "Natutale"
  },
  {
    "code" : "925",
    "display" : "Natutu"
  },
  {
    "code" : "305",
    "display" : "Natuva"
  },
  {
    "code" : "295",
    "display" : "Natuvatuvavatu"
  },
  {
    "code" : "712",
    "display" : "Natuvu(Saqani)"
  },
  {
    "code" : "716",
    "display" : "Natuvu(Savusavu)"
  },
  {
    "code" : "767",
    "display" : "Natuvu(Wailevu West)"
  },
  {
    "code" : "735",
    "display" : "Natuvutuvu"
  },
  {
    "code" : "678",
    "display" : "Naua(Laucala)"
  },
  {
    "code" : "867",
    "display" : "Naua(Namuka)"
  },
  {
    "code" : "416",
    "display" : "Nauciwai"
  },
  {
    "code" : "243",
    "display" : "Nauluvatu(Nakelo)"
  },
  {
    "code" : "66",
    "display" : "Nauluvatu(Nawaidina)"
  },
  {
    "code" : "512",
    "display" : "Nauouo"
  },
  {
    "code" : "1239",
    "display" : "Nauria"
  },
  {
    "code" : "1222",
    "display" : "Nausori(Nalaba)"
  },
  {
    "code" : "1225",
    "display" : "Nausori(Nalawa)"
  },
  {
    "code" : "1083",
    "display" : "Nausori(Namataku)"
  },
  {
    "code" : "268",
    "display" : "Nausori(Nausori)"
  },
  {
    "code" : "1245",
    "display" : "Nausori(Navitilevu)"
  },
  {
    "code" : "945",
    "display" : "Nausori(Nawaka)"
  },
  {
    "code" : "518",
    "display" : "Navaga(Cawa)"
  },
  {
    "code" : "902",
    "display" : "Navaga(Magodro)"
  },
  {
    "code" : "164",
    "display" : "Navakama"
  },
  {
    "code" : "611",
    "display" : "Navakasali(Lekutu)"
  },
  {
    "code" : "645",
    "display" : "Navakasali(Wainunu)"
  },
  {
    "code" : "875",
    "display" : "Navakasobu"
  },
  {
    "code" : "949",
    "display" : "Navala"
  },
  {
    "code" : "602",
    "display" : "Navatu"
  },
  {
    "code" : "785",
    "display" : "Navatukana"
  },
  {
    "code" : "756",
    "display" : "Navatukawa"
  },
  {
    "code" : "93",
    "display" : "Navatukia"
  },
  {
    "code" : "105",
    "display" : "Navatuvula"
  },
  {
    "code" : "175",
    "display" : "Navatuyaba"
  },
  {
    "code" : "635",
    "display" : "Navave"
  },
  {
    "code" : "255",
    "display" : "Naveicovatu"
  },
  {
    "code" : "1179",
    "display" : "Naveidavutu"
  },
  {
    "code" : "710",
    "display" : "Navetau(Saqani)"
  },
  {
    "code" : "738",
    "display" : "Navetau(Tunuloa)"
  },
  {
    "code" : "1008",
    "display" : "Naviago"
  },
  {
    "code" : "58",
    "display" : "Navicila"
  },
  {
    "code" : "771",
    "display" : "Naviivi"
  },
  {
    "code" : "931",
    "display" : "Navilawa"
  },
  {
    "code" : "585",
    "display" : "Naviqiri(Bua)"
  },
  {
    "code" : "612",
    "display" : "Naviqiri(Lekutu)"
  },
  {
    "code" : "625",
    "display" : "Naviqiri(Navakasiga)"
  },
  {
    "code" : "1065",
    "display" : "Navisabasaba"
  },
  {
    "code" : "139",
    "display" : "Navisara"
  },
  {
    "code" : "1188",
    "display" : "Navitilevu"
  },
  {
    "code" : "1082",
    "display" : "Naviyago(Namataku)"
  },
  {
    "code" : "1003",
    "display" : "Naviyago(Vitogo)"
  },
  {
    "code" : "920",
    "display" : "Navoci"
  },
  {
    "code" : "18",
    "display" : "Navoka"
  },
  {
    "code" : "91",
    "display" : "Navoka"
  },
  {
    "code" : "100",
    "display" : "Navolau"
  },
  {
    "code" : "1252",
    "display" : "Navolau"
  },
  {
    "code" : "1190",
    "display" : "Navono"
  },
  {
    "code" : "355",
    "display" : "Navora"
  },
  {
    "code" : "914",
    "display" : "Navovua"
  },
  {
    "code" : "1068",
    "display" : "Navua"
  },
  {
    "code" : "1233",
    "display" : "Navuaga (Nokonoko)"
  },
  {
    "code" : "59",
    "display" : "Navuakece"
  },
  {
    "code" : "394",
    "display" : "Navuata"
  },
  {
    "code" : "1253",
    "display" : "Navuavua"
  },
  {
    "code" : "137",
    "display" : "Navugayago"
  },
  {
    "code" : "564",
    "display" : "Navukailagi"
  },
  {
    "code" : "532",
    "display" : "Navuloa"
  },
  {
    "code" : "117",
    "display" : "Navunibau"
  },
  {
    "code" : "108",
    "display" : "Navunidakua"
  },
  {
    "code" : "587",
    "display" : "Navunievu"
  },
  {
    "code" : "1249",
    "display" : "Navuniivi"
  },
  {
    "code" : "135",
    "display" : "Navunikabi"
  },
  {
    "code" : "322",
    "display" : "Navunimoli"
  },
  {
    "code" : "261",
    "display" : "Navunisole"
  },
  {
    "code" : "127",
    "display" : "Navunisoro"
  },
  {
    "code" : "3",
    "display" : "Navuniyaro"
  },
  {
    "code" : "5",
    "display" : "Navuniyasi(Matailobau)"
  },
  {
    "code" : "24",
    "display" : "Navuniyasi(Nadaravakawalu)"
  },
  {
    "code" : "120",
    "display" : "Navuniyasitu"
  },
  {
    "code" : "68",
    "display" : "Navurevure"
  },
  {
    "code" : "47",
    "display" : "Navuso"
  },
  {
    "code" : "543",
    "display" : "Navuti"
  },
  {
    "code" : "1205",
    "display" : "Navutu(Nakuailava)"
  },
  {
    "code" : "60",
    "display" : "Navutu(Navuakece)"
  },
  {
    "code" : "1142",
    "display" : "Navutu(Wai)"
  },
  {
    "code" : "1254",
    "display" : "Navutulevu(Rakiraki)"
  },
  {
    "code" : "202",
    "display" : "Navutulevu(Serua)"
  },
  {
    "code" : "1191",
    "display" : "Navutuqa"
  },
  {
    "code" : "597",
    "display" : "Nawaca"
  },
  {
    "code" : "638",
    "display" : "Nawaca"
  },
  {
    "code" : "631",
    "display" : "Nawaido"
  },
  {
    "code" : "570",
    "display" : "Nawaikama"
  },
  {
    "code" : "588",
    "display" : "Nawailevu"
  },
  {
    "code" : "1170",
    "display" : "Nawairuku"
  },
  {
    "code" : "36",
    "display" : "Nawaisomo"
  },
  {
    "code" : "943",
    "display" : "Nawaka"
  },
  {
    "code" : "1037",
    "display" : "Nawamagi"
  },
  {
    "code" : "1267",
    "display" : "Nawamagimagi (Vatukoro)(Saivou)"
  },
  {
    "code" : "1230",
    "display" : "Nawamagimagi(Naroko)"
  },
  {
    "code" : "1264",
    "display" : "Nawamagimagi(Saivou)"
  },
  {
    "code" : "61",
    "display" : "Nawaqabena"
  },
  {
    "code" : "959",
    "display" : "Nawaqadamu"
  },
  {
    "code" : "929",
    "display" : "Nawaqarua"
  },
  {
    "code" : "1074",
    "display" : "Nawau(Bavu)"
  },
  {
    "code" : "692",
    "display" : "Naweni"
  },
  {
    "code" : "652",
    "display" : "Nawi"
  },
  {
    "code" : "795",
    "display" : "Nayarabale"
  },
  {
    "code" : "761",
    "display" : "Nayaralagi"
  },
  {
    "code" : "494",
    "display" : "Nayau"
  },
  {
    "code" : "1276",
    "display" : "Nayaulevu"
  },
  {
    "code" : "292",
    "display" : "Nayavu"
  },
  {
    "code" : "1187",
    "display" : "Nayavuira(Nababa)"
  },
  {
    "code" : "1242",
    "display" : "Nayavuira(Navitilevu)"
  },
  {
    "code" : "1129",
    "display" : "Nayawa"
  },
  {
    "code" : "362",
    "display" : "Niudua"
  },
  {
    "code" : "842",
    "display" : "Niurua"
  },
  {
    "code" : "1232",
    "display" : "Nokonoko"
  },
  {
    "code" : "861",
    "display" : "Nubu"
  },
  {
    "code" : "1106",
    "display" : "Nubuiyanitu"
  },
  {
    "code" : "41",
    "display" : "Nubumakita(Nagonenicolo)"
  },
  {
    "code" : "1240",
    "display" : "Nubumakita(Nasau)"
  },
  {
    "code" : "829",
    "display" : "Nubuniyavula(Labasa)"
  },
  {
    "code" : "782",
    "display" : "Nubuniyavula(Wairiki)"
  },
  {
    "code" : "1078",
    "display" : "Nubutautau(Nadrau)"
  },
  {
    "code" : "1101",
    "display" : "Nubutautau(Navatusila)"
  },
  {
    "code" : "154",
    "display" : "Nuku(Lomanikoro)"
  },
  {
    "code" : "465",
    "display" : "Nuku(Moala)"
  },
  {
    "code" : "21",
    "display" : "Nuku(Nadaravakawalu)"
  },
  {
    "code" : "195",
    "display" : "Nuku(Nuku)"
  },
  {
    "code" : "713",
    "display" : "Nukubalavu"
  },
  {
    "code" : "658",
    "display" : "Nukubolu"
  },
  {
    "code" : "697",
    "display" : "Nukudamu"
  },
  {
    "code" : "1105",
    "display" : "Nukuilau"
  },
  {
    "code" : "42",
    "display" : "Nukulau(Nagonenicolo)"
  },
  {
    "code" : "1241",
    "display" : "Nukulau(Nasau)"
  },
  {
    "code" : "1",
    "display" : "Nukuloa(Lutu)"
  },
  {
    "code" : "574",
    "display" : "Nukuloa(Sawaieke)"
  },
  {
    "code" : "440",
    "display" : "Nukunuku(Lakeba)"
  },
  {
    "code" : "407",
    "display" : "Nukunuku(Tavuki)"
  },
  {
    "code" : "886",
    "display" : "Nukusa"
  },
  {
    "code" : "133",
    "display" : "Nukusere"
  },
  {
    "code" : "526",
    "display" : "Nukutocia"
  },
  {
    "code" : "367",
    "display" : "Nukuvou"
  },
  {
    "code" : "242",
    "display" : "Nululau"
  },
  {
    "code" : "486",
    "display" : "Onolevu"
  },
  {
    "code" : "1236",
    "display" : "Ovalau"
  },
  {
    "code" : "217",
    "display" : "Ovea"
  },
  {
    "code" : "455",
    "display" : "Qalikarua"
  },
  {
    "code" : "1077",
    "display" : "Qalinasavu(Nadrau)"
  },
  {
    "code" : "971",
    "display" : "Qalinasavu(Savatu)"
  },
  {
    "code" : "343",
    "display" : "Qalira"
  },
  {
    "code" : "566",
    "display" : "Qarani"
  },
  {
    "code" : "740",
    "display" : "Qaravutu"
  },
  {
    "code" : "283",
    "display" : "Qelekuro"
  },
  {
    "code" : "770",
    "display" : "Qeleni"
  },
  {
    "code" : "873",
    "display" : "Qelewara"
  },
  {
    "code" : "1119",
    "display" : "Qereqere"
  },
  {
    "code" : "264",
    "display" : "Qoma(Namalata)"
  },
  {
    "code" : "286",
    "display" : "Qoma(Namena)"
  },
  {
    "code" : "1009",
    "display" : "Ra"
  },
  {
    "code" : "1069",
    "display" : "Raiwaqa"
  },
  {
    "code" : "423",
    "display" : "Rakarua"
  },
  {
    "code" : "412",
    "display" : "Rakiraki"
  },
  {
    "code" : "278",
    "display" : "Raralevu"
  },
  {
    "code" : "366",
    "display" : "Rarama"
  },
  {
    "code" : "1192",
    "display" : "Raranivuli"
  },
  {
    "code" : "962",
    "display" : "Raraua"
  },
  {
    "code" : "1055",
    "display" : "Raunisosole"
  },
  {
    "code" : "809",
    "display" : "Rauriko(Dogotuki)"
  },
  {
    "code" : "708",
    "display" : "Rauriko(Saqani)"
  },
  {
    "code" : "604",
    "display" : "Raviravi(Kubulau)"
  },
  {
    "code" : "834",
    "display" : "Raviravi(Macuata)"
  },
  {
    "code" : "459",
    "display" : "Raviravi(Matuku)"
  },
  {
    "code" : "386",
    "display" : "Ravitaki"
  },
  {
    "code" : "1227",
    "display" : "Rewasa"
  },
  {
    "code" : "111",
    "display" : "Rewasau"
  },
  {
    "code" : "1183",
    "display" : "Rokovuaka"
  },
  {
    "code" : "351",
    "display" : "Rota"
  },
  {
    "code" : "514",
    "display" : "Rukuruku"
  },
  {
    "code" : "1044",
    "display" : "Rukurukulevu"
  },
  {
    "code" : "200",
    "display" : "Sabata"
  },
  {
    "code" : "1165",
    "display" : "Saioko"
  },
  {
    "code" : "482",
    "display" : "Salia(Nayau)"
  },
  {
    "code" : "742",
    "display" : "Salia(Tunuloa)"
  },
  {
    "code" : "82",
    "display" : "Saliadrau(Noimalu)"
  },
  {
    "code" : "136",
    "display" : "Saliadrau(Wainikoroiluva)"
  },
  {
    "code" : "1064",
    "display" : "Sanasana"
  },
  {
    "code" : "624",
    "display" : "Saolo"
  },
  {
    "code" : "695",
    "display" : "Saqani"
  },
  {
    "code" : "1052",
    "display" : "Saru"
  },
  {
    "code" : "894",
    "display" : "Sasa(Bulu)"
  },
  {
    "code" : "874",
    "display" : "Sasa(Sasa)"
  },
  {
    "code" : "663",
    "display" : "Satulaki(Korolau)"
  },
  {
    "code" : "779",
    "display" : "Satulaki(Wairiki)"
  },
  {
    "code" : "32",
    "display" : "Saumakita"
  },
  {
    "code" : "921",
    "display" : "Saunaka"
  },
  {
    "code" : "832",
    "display" : "Sautiki"
  },
  {
    "code" : "103",
    "display" : "Savu(Viria)"
  },
  {
    "code" : "327",
    "display" : "Savu(Vugalei)"
  },
  {
    "code" : "721",
    "display" : "Savudrodro"
  },
  {
    "code" : "718",
    "display" : "Savuiqali"
  },
  {
    "code" : "323",
    "display" : "Sawa"
  },
  {
    "code" : "567",
    "display" : "Sawaieke"
  },
  {
    "code" : "299",
    "display" : "Sawakasa"
  },
  {
    "code" : "443",
    "display" : "Sawana"
  },
  {
    "code" : "622",
    "display" : "Sawani(Nadi)"
  },
  {
    "code" : "104",
    "display" : "Sawani(Vuna)"
  },
  {
    "code" : "13",
    "display" : "Sawanukila"
  },
  {
    "code" : "1133",
    "display" : "Semo"
  },
  {
    "code" : "201",
    "display" : "Serua"
  },
  {
    "code" : "700",
    "display" : "Sese"
  },
  {
    "code" : "802",
    "display" : "Sevaci"
  },
  {
    "code" : "985",
    "display" : "Sikituru"
  },
  {
    "code" : "234",
    "display" : "Silana"
  },
  {
    "code" : "547",
    "display" : "Sinuvaca"
  },
  {
    "code" : "1196",
    "display" : "Soa"
  },
  {
    "code" : "855",
    "display" : "Sogobiau"
  },
  {
    "code" : "1120",
    "display" : "Solevu"
  },
  {
    "code" : "870",
    "display" : "Soloaru"
  },
  {
    "code" : "406",
    "display" : "Solodamu"
  },
  {
    "code" : "370",
    "display" : "Solotavui"
  },
  {
    "code" : "388",
    "display" : "Solovola"
  },
  {
    "code" : "647",
    "display" : "Somosomo(Cakaudrove)"
  },
  {
    "code" : "941",
    "display" : "Somosomo(Naviti)"
  },
  {
    "code" : "568",
    "display" : "Somosomo(Sawaieke)"
  },
  {
    "code" : "892",
    "display" : "Sorokoba"
  },
  {
    "code" : "210",
    "display" : "Soso(Bau)"
  },
  {
    "code" : "350",
    "display" : "Soso(Naceva)"
  },
  {
    "code" : "937",
    "display" : "Soso(Naviti)"
  },
  {
    "code" : "1047",
    "display" : "Sosoinaviti"
  },
  {
    "code" : "329",
    "display" : "Sote"
  },
  {
    "code" : "1149",
    "display" : "Sowa"
  },
  {
    "code" : "1168",
    "display" : "Soweri"
  },
  {
    "code" : "781",
    "display" : "Sueni"
  },
  {
    "code" : "449",
    "display" : "Susui"
  },
  {
    "code" : "143",
    "display" : "Suva"
  },
  {
    "code" : "174",
    "display" : "Suvavou"
  },
  {
    "code" : "904",
    "display" : "Tabalei"
  },
  {
    "code" : "274",
    "display" : "Tabalevu"
  },
  {
    "code" : "664",
    "display" : "Tabia(Korolau)"
  },
  {
    "code" : "888",
    "display" : "Tabia(Wailevu)"
  },
  {
    "code" : "159",
    "display" : "Taci"
  },
  {
    "code" : "694",
    "display" : "Tacilevu"
  },
  {
    "code" : "1057",
    "display" : "Tagaqe"
  },
  {
    "code" : "533",
    "display" : "Tai(Lovoni)"
  },
  {
    "code" : "1194",
    "display" : "Tai(Nakuailava)"
  },
  {
    "code" : "500",
    "display" : "Taira"
  },
  {
    "code" : "499",
    "display" : "Taira(Vanuavatu)"
  },
  {
    "code" : "345",
    "display" : "Talaulia"
  },
  {
    "code" : "145",
    "display" : "Talu"
  },
  {
    "code" : "48",
    "display" : "Tamavua"
  },
  {
    "code" : "1141",
    "display" : "Tau"
  },
  {
    "code" : "628",
    "display" : "Tavea"
  },
  {
    "code" : "610",
    "display" : "Taveya"
  },
  {
    "code" : "513",
    "display" : "Tavia"
  },
  {
    "code" : "517",
    "display" : "Tavua(Cawa)"
  },
  {
    "code" : "1122",
    "display" : "Tavua(Nokonoko)"
  },
  {
    "code" : "989",
    "display" : "Tavua(Tavua)"
  },
  {
    "code" : "1281",
    "display" : "Tavua(Tokaimalo)"
  },
  {
    "code" : "650",
    "display" : "Tavuki(Cakaudrove)"
  },
  {
    "code" : "400",
    "display" : "Tavuki(Tavuki)"
  },
  {
    "code" : "594",
    "display" : "Tavulomo"
  },
  {
    "code" : "1079",
    "display" : "Tawaleka"
  },
  {
    "code" : "422",
    "display" : "Tawava"
  },
  {
    "code" : "1028",
    "display" : "Teci"
  },
  {
    "code" : "1005",
    "display" : "Teidamu"
  },
  {
    "code" : "583",
    "display" : "Tiliva(Bua)"
  },
  {
    "code" : "371",
    "display" : "Tiliva(Nakasaleka)"
  },
  {
    "code" : "325",
    "display" : "Tobuniqio"
  },
  {
    "code" : "1093",
    "display" : "Toga"
  },
  {
    "code" : "893",
    "display" : "Togalevu"
  },
  {
    "code" : "909",
    "display" : "Toge(Magodro)"
  },
  {
    "code" : "954",
    "display" : "Toge(Qaliyalatina)"
  },
  {
    "code" : "679",
    "display" : "Togo"
  },
  {
    "code" : "1262",
    "display" : "Togovere(Raviravi)"
  },
  {
    "code" : "1145",
    "display" : "Togovere(Waicoka)"
  },
  {
    "code" : "429",
    "display" : "Tokalau"
  },
  {
    "code" : "510",
    "display" : "Toki(Bureta)"
  },
  {
    "code" : "1199",
    "display" : "Toki(Nakuailava)"
  },
  {
    "code" : "1084",
    "display" : "Toko"
  },
  {
    "code" : "560",
    "display" : "Tokou"
  },
  {
    "code" : "1014",
    "display" : "Tokovou"
  },
  {
    "code" : "811",
    "display" : "Tolaleka"
  },
  {
    "code" : "308",
    "display" : "Tonia"
  },
  {
    "code" : "1031",
    "display" : "Tonuve"
  },
  {
    "code" : "963",
    "display" : "Tore"
  },
  {
    "code" : "490",
    "display" : "Tovu"
  },
  {
    "code" : "558",
    "display" : "Tovulailai"
  },
  {
    "code" : "677",
    "display" : "Tovuto"
  },
  {
    "code" : "55",
    "display" : "Tovutovu"
  },
  {
    "code" : "550",
    "display" : "Tuatua"
  },
  {
    "code" : "1067",
    "display" : "Tubairata"
  },
  {
    "code" : "948",
    "display" : "Tubeinasolo"
  },
  {
    "code" : "434",
    "display" : "Tubou"
  },
  {
    "code" : "691",
    "display" : "Tukavesi"
  },
  {
    "code" : "933",
    "display" : "Tukuraki"
  },
  {
    "code" : "244",
    "display" : "Tumavia"
  },
  {
    "code" : "676",
    "display" : "Tutuna"
  },
  {
    "code" : "1032",
    "display" : "Tuvu(Bemana)"
  },
  {
    "code" : "848",
    "display" : "Tuvu(Macuata)"
  },
  {
    "code" : "984",
    "display" : "Tuvu(Savatu)"
  },
  {
    "code" : "451",
    "display" : "Tuvuca"
  },
  {
    "code" : "317",
    "display" : "Ucunivanua"
  },
  {
    "code" : "430",
    "display" : "Udu(Kabara)"
  },
  {
    "code" : "498",
    "display" : "Udu(Totoya)"
  },
  {
    "code" : "540",
    "display" : "Uluibau"
  },
  {
    "code" : "757",
    "display" : "Urata"
  },
  {
    "code" : "445",
    "display" : "Uruone"
  },
  {
    "code" : "960",
    "display" : "Uto"
  },
  {
    "code" : "379",
    "display" : "Vabea"
  },
  {
    "code" : "368",
    "display" : "Vacalea"
  },
  {
    "code" : "469",
    "display" : "Vadra"
  },
  {
    "code" : "251",
    "display" : "Vadrai"
  },
  {
    "code" : "896",
    "display" : "Vadravadra(Bulu)"
  },
  {
    "code" : "572",
    "display" : "Vadravadra(Sawaieke)"
  },
  {
    "code" : "523",
    "display" : "Vagadaci"
  },
  {
    "code" : "1144",
    "display" : "Vagadra"
  },
  {
    "code" : "1231",
    "display" : "Vaidoko"
  },
  {
    "code" : "1004",
    "display" : "Vakabuli"
  },
  {
    "code" : "442",
    "display" : "Vakano"
  },
  {
    "code" : "748",
    "display" : "Vakative"
  },
  {
    "code" : "704",
    "display" : "Valavoni(Saqani)"
  },
  {
    "code" : "799",
    "display" : "Valavoni(Vaturova)"
  },
  {
    "code" : "759",
    "display" : "Valeni"
  },
  {
    "code" : "313",
    "display" : "Vanuadina"
  },
  {
    "code" : "1220",
    "display" : "Vanuakula(Nalaba)"
  },
  {
    "code" : "1237",
    "display" : "Vanuakula(Nasau)"
  },
  {
    "code" : "64",
    "display" : "Vanuakula(Navuakece)"
  },
  {
    "code" : "76",
    "display" : "Vanuakula(Nawaidina)"
  },
  {
    "code" : "992",
    "display" : "Vanuakula(Tavua)"
  },
  {
    "code" : "316",
    "display" : "Vanualevu"
  },
  {
    "code" : "576",
    "display" : "Vanuaso"
  },
  {
    "code" : "702",
    "display" : "Vanuavou(Saqani)"
  },
  {
    "code" : "803",
    "display" : "Vanuavou(Vaturova)"
  },
  {
    "code" : "220",
    "display" : "Vatani"
  },
  {
    "code" : "215",
    "display" : "Vatoa(Bau)"
  },
  {
    "code" : "489",
    "display" : "Vatoa(Ono)"
  },
  {
    "code" : "734",
    "display" : "Vatu"
  },
  {
    "code" : "696",
    "display" : "Vatu(Tawake)"
  },
  {
    "code" : "1109",
    "display" : "Vatubalavu"
  },
  {
    "code" : "970",
    "display" : "Vatucere"
  },
  {
    "code" : "1229",
    "display" : "Vatukacevaceva"
  },
  {
    "code" : "511",
    "display" : "Vatukalo"
  },
  {
    "code" : "1035",
    "display" : "Vatukarasa(Conua)"
  },
  {
    "code" : "307",
    "display" : "Vatukarasa(Taivugalei)"
  },
  {
    "code" : "792",
    "display" : "Vatukuca"
  },
  {
    "code" : "521",
    "display" : "Vatulele"
  },
  {
    "code" : "890",
    "display" : "Vatulovona"
  },
  {
    "code" : "891",
    "display" : "Vatulovoni"
  },
  {
    "code" : "1000",
    "display" : "Vatunareba"
  },
  {
    "code" : "252",
    "display" : "Vaturua"
  },
  {
    "code" : "935",
    "display" : "Vaturukuya"
  },
  {
    "code" : "958",
    "display" : "Vatusei"
  },
  {
    "code" : "1255",
    "display" : "Vatusekiyasawa"
  },
  {
    "code" : "991",
    "display" : "Vatutavui"
  },
  {
    "code" : "1146",
    "display" : "Vatutoko"
  },
  {
    "code" : "944",
    "display" : "Vatutu"
  },
  {
    "code" : "745",
    "display" : "Vatuulo"
  },
  {
    "code" : "763",
    "display" : "Vatuvonu"
  },
  {
    "code" : "1177",
    "display" : "Veidavutu"
  },
  {
    "code" : "1247",
    "display" : "Veidrala"
  },
  {
    "code" : "259",
    "display" : "Veinuqa"
  },
  {
    "code" : "123",
    "display" : "Veivatuloa"
  },
  {
    "code" : "270",
    "display" : "Verata(Nausori)"
  },
  {
    "code" : "318",
    "display" : "Verata(Verata)"
  },
  {
    "code" : "1211",
    "display" : "Verevere"
  },
  {
    "code" : "852",
    "display" : "Vesi"
  },
  {
    "code" : "774",
    "display" : "Vidawa"
  },
  {
    "code" : "565",
    "display" : "Vione"
  },
  {
    "code" : "96",
    "display" : "Viria"
  },
  {
    "code" : "326",
    "display" : "Visa"
  },
  {
    "code" : "248",
    "display" : "Visama"
  },
  {
    "code" : "1015",
    "display" : "Viseisei"
  },
  {
    "code" : "168",
    "display" : "Visinu"
  },
  {
    "code" : "864",
    "display" : "Visoqo(Namuka)"
  },
  {
    "code" : "732",
    "display" : "Visoqo(Tawake)"
  },
  {
    "code" : "525",
    "display" : "Visoto"
  },
  {
    "code" : "1258",
    "display" : "Vitawa"
  },
  {
    "code" : "810",
    "display" : "Vitina(Dogotuki)"
  },
  {
    "code" : "705",
    "display" : "Vitina(Saqani)"
  },
  {
    "code" : "1002",
    "display" : "Vitogo"
  },
  {
    "code" : "722",
    "display" : "Vivili"
  },
  {
    "code" : "222",
    "display" : "Viwa"
  },
  {
    "code" : "1033",
    "display" : "Volinagerua"
  },
  {
    "code" : "1126",
    "display" : "Volivoli"
  },
  {
    "code" : "236",
    "display" : "Vorovoro(Dawasamu)"
  },
  {
    "code" : "849",
    "display" : "Vorovoro(Mali)"
  },
  {
    "code" : "1060",
    "display" : "Votua(Korolevuiwai)"
  },
  {
    "code" : "609",
    "display" : "Votua(Lekutu)"
  },
  {
    "code" : "928",
    "display" : "Votua(Nailaga)"
  },
  {
    "code" : "627",
    "display" : "Votua(Navakasiga)"
  },
  {
    "code" : "1040",
    "display" : "Votualailai(Conua)"
  },
  {
    "code" : "1059",
    "display" : "Votualailai(Korolevuiwai)"
  },
  {
    "code" : "1131",
    "display" : "Voua"
  },
  {
    "code" : "754",
    "display" : "Vuadomo"
  },
  {
    "code" : "916",
    "display" : "Vuaki"
  },
  {
    "code" : "687",
    "display" : "Vuasivo"
  },
  {
    "code" : "314",
    "display" : "Vuci"
  },
  {
    "code" : "661",
    "display" : "Vuinadi"
  },
  {
    "code" : "356",
    "display" : "Vukavu"
  },
  {
    "code" : "509",
    "display" : "Vuma"
  },
  {
    "code" : "961",
    "display" : "Vunamoli"
  },
  {
    "code" : "206",
    "display" : "Vunaniu"
  },
  {
    "code" : "1094",
    "display" : "Vunaqoru"
  },
  {
    "code" : "1117",
    "display" : "Vunatovau"
  },
  {
    "code" : "1127",
    "display" : "Vunavutu"
  },
  {
    "code" : "922",
    "display" : "Vunayasi"
  },
  {
    "code" : "189",
    "display" : "Vunibau"
  },
  {
    "code" : "95",
    "display" : "Vunidawa"
  },
  {
    "code" : "766",
    "display" : "Vunidawamoli"
  },
  {
    "code" : "665",
    "display" : "Vunidogoloa"
  },
  {
    "code" : "29",
    "display" : "Vuniduba"
  },
  {
    "code" : "6",
    "display" : "Vuniduba(Tailevu)"
  },
  {
    "code" : "527",
    "display" : "Vuniivisavu"
  },
  {
    "code" : "884",
    "display" : "Vunikodi"
  },
  {
    "code" : "827",
    "display" : "Vunimoli(Labasa)"
  },
  {
    "code" : "780",
    "display" : "Vunimoli(Wairiki)"
  },
  {
    "code" : "267",
    "display" : "Vunimono"
  },
  {
    "code" : "50",
    "display" : "Vuniniudrovu"
  },
  {
    "code" : "814",
    "display" : "Vunisea(Dreketi)"
  },
  {
    "code" : "1277",
    "display" : "Vunisea(Tokaimalo)"
  },
  {
    "code" : "358",
    "display" : "Vunisei(Naceva)"
  },
  {
    "code" : "176",
    "display" : "Vunisei(Toga)"
  },
  {
    "code" : "110",
    "display" : "Vunisiga"
  },
  {
    "code" : "141",
    "display" : "Vunisinu"
  },
  {
    "code" : "1259",
    "display" : "Vunitogoloa"
  },
  {
    "code" : "245",
    "display" : "Vunivaivai"
  },
  {
    "code" : "820",
    "display" : "Vunivau"
  },
  {
    "code" : "755",
    "display" : "Vunivesi"
  },
  {
    "code" : "862",
    "display" : "Vunivutu"
  },
  {
    "code" : "698",
    "display" : "Vuniwa"
  },
  {
    "code" : "789",
    "display" : "Vuniwai"
  },
  {
    "code" : "1280",
    "display" : "Vuniyaumunu"
  },
  {
    "code" : "157",
    "display" : "Vunuku(Lomanikoro)"
  },
  {
    "code" : "470",
    "display" : "Vunuku(Moala)"
  },
  {
    "code" : "824",
    "display" : "Vuo"
  },
  {
    "code" : "684",
    "display" : "Vusaratu"
  },
  {
    "code" : "555",
    "display" : "Vutuna"
  },
  {
    "code" : "950",
    "display" : "Vuvu"
  },
  {
    "code" : "637",
    "display" : "Vuya"
  },
  {
    "code" : "860",
    "display" : "Wabutubutu"
  },
  {
    "code" : "797",
    "display" : "Wacawaca"
  },
  {
    "code" : "436",
    "display" : "Waciwaci"
  },
  {
    "code" : "34",
    "display" : "Waibalavu"
  },
  {
    "code" : "16",
    "display" : "Waibasaga(Muaira)"
  },
  {
    "code" : "27",
    "display" : "Waibasaga(Nadaravakawalu)"
  },
  {
    "code" : "1089",
    "display" : "Waibasaga(Namataku)"
  },
  {
    "code" : "1104",
    "display" : "Waibasaga(Noikoro)"
  },
  {
    "code" : "85",
    "display" : "Waibasaga(Noimalu)"
  },
  {
    "code" : "216",
    "display" : "Waicoka"
  },
  {
    "code" : "90",
    "display" : "Waidracia"
  },
  {
    "code" : "92",
    "display" : "Waikalou"
  },
  {
    "code" : "31",
    "display" : "Waikalou(Nadaravakawalu)"
  },
  {
    "code" : "94",
    "display" : "Waikalou(Serea)"
  },
  {
    "code" : "247",
    "display" : "Waikete"
  },
  {
    "code" : "976",
    "display" : "Waikubukubu"
  },
  {
    "code" : "819",
    "display" : "Wailevu(Labasa)"
  },
  {
    "code" : "291",
    "display" : "Wailevu(Nasautoka)"
  },
  {
    "code" : "689",
    "display" : "Wailevu(Natewa)"
  },
  {
    "code" : "392",
    "display" : "Wailevu(Ravitaki)"
  },
  {
    "code" : "737",
    "display" : "Wailevu(Tunuloa)"
  },
  {
    "code" : "746",
    "display" : "Wailevu(Wailevu East)"
  },
  {
    "code" : "887",
    "display" : "Wailevu(Wailevu)"
  },
  {
    "code" : "335",
    "display" : "Wailevu(Wainibuka)"
  },
  {
    "code" : "331",
    "display" : "Wailotua"
  },
  {
    "code" : "162",
    "display" : "Waimakilu"
  },
  {
    "code" : "731",
    "display" : "Wainigadru"
  },
  {
    "code" : "730",
    "display" : "Wainika"
  },
  {
    "code" : "854",
    "display" : "Wainikoro"
  },
  {
    "code" : "131",
    "display" : "Wainilotulevu"
  },
  {
    "code" : "122",
    "display" : "Wainimakutu"
  },
  {
    "code" : "196",
    "display" : "Wainimataga"
  },
  {
    "code" : "337",
    "display" : "Wainitabua"
  },
  {
    "code" : "186",
    "display" : "Wainiyabia"
  },
  {
    "code" : "130",
    "display" : "Wainiyavu"
  },
  {
    "code" : "171",
    "display" : "Waiqanake"
  },
  {
    "code" : "762",
    "display" : "Waiqaqi"
  },
  {
    "code" : "484",
    "display" : "Waiqori"
  },
  {
    "code" : "639",
    "display" : "Wairiki"
  },
  {
    "code" : "35",
    "display" : "Wairuarua"
  },
  {
    "code" : "600",
    "display" : "Waisa"
  },
  {
    "code" : "109",
    "display" : "Waisa(Naqara)"
  },
  {
    "code" : "750",
    "display" : "Waisali"
  },
  {
    "code" : "182",
    "display" : "Waisalului"
  },
  {
    "code" : "382",
    "display" : "Waisomo(Ono)"
  },
  {
    "code" : "403",
    "display" : "Waisomo(Tavuki)"
  },
  {
    "code" : "586",
    "display" : "Waitabu(Bua)"
  },
  {
    "code" : "438",
    "display" : "Waitabu(Lakeba)"
  },
  {
    "code" : "775",
    "display" : "Waitabu(Wainikeli)"
  },
  {
    "code" : "557",
    "display" : "Waitoga"
  },
  {
    "code" : "1175",
    "display" : "Waituruturu"
  },
  {
    "code" : "118",
    "display" : "Waivaka"
  },
  {
    "code" : "140",
    "display" : "Waivou"
  },
  {
    "code" : "672",
    "display" : "Waivunia(Korolau)"
  },
  {
    "code" : "719",
    "display" : "Waivunia(Savusavu)"
  },
  {
    "code" : "184",
    "display" : "Waivunu"
  },
  {
    "code" : "1080",
    "display" : "Wala"
  },
  {
    "code" : "70",
    "display" : "Wanaqaqa"
  },
  {
    "code" : "667",
    "display" : "Wavu(Korolau)"
  },
  {
    "code" : "794",
    "display" : "Wavu(Vaturova)"
  },
  {
    "code" : "863",
    "display" : "Wavuwavu"
  },
  {
    "code" : "536",
    "display" : "Wawa"
  },
  {
    "code" : "1012",
    "display" : "Wayalevu(Viwa)"
  },
  {
    "code" : "1021",
    "display" : "Wayalevu(Waya)"
  },
  {
    "code" : "651",
    "display" : "Welagi"
  },
  {
    "code" : "656",
    "display" : "Yacata"
  },
  {
    "code" : "441",
    "display" : "Yadrana"
  },
  {
    "code" : "589",
    "display" : "Yadua(Bua)"
  },
  {
    "code" : "1045",
    "display" : "Yadua(Cuvu)"
  },
  {
    "code" : "573",
    "display" : "Yadua(Sawaieke)"
  },
  {
    "code" : "1007",
    "display" : "Yakani"
  },
  {
    "code" : "420",
    "display" : "Yakita"
  },
  {
    "code" : "1073",
    "display" : "Yako"
  },
  {
    "code" : "880",
    "display" : "Yalava"
  },
  {
    "code" : "1020",
    "display" : "Yalobi"
  },
  {
    "code" : "934",
    "display" : "Yaloku"
  },
  {
    "code" : "1121",
    "display" : "Yanua"
  },
  {
    "code" : "675",
    "display" : "Yanuca(Laucala)"
  },
  {
    "code" : "542",
    "display" : "Yanuca(Moturiki)"
  },
  {
    "code" : "203",
    "display" : "Yanuca(Serua)"
  },
  {
    "code" : "616",
    "display" : "Yaqaga"
  },
  {
    "code" : "1027",
    "display" : "Yaqeta"
  },
  {
    "code" : "840",
    "display" : "Yaro(Macuata)"
  },
  {
    "code" : "1123",
    "display" : "Yaro(Nokonoko)"
  },
  {
    "code" : "670",
    "display" : "Yaroi(Korolau)"
  },
  {
    "code" : "715",
    "display" : "Yaroi(Savusavu)"
  },
  {
    "code" : "515",
    "display" : "Yarovudi"
  },
  {
    "code" : "703",
    "display" : "Yasawa(Saqani)"
  },
  {
    "code" : "733",
    "display" : "Yasawa(Tawake)"
  },
  {
    "code" : "1026",
    "display" : "Yasawairara - Tamusua"
  },
  {
    "code" : "478",
    "display" : "Yavea"
  },
  {
    "code" : "353",
    "display" : "Yavitu"
  },
  {
    "code" : "506",
    "display" : "Yavu"
  },
  {
    "code" : "1115",
    "display" : "Yavulo(Nokonoko)"
  },
  {
    "code" : "1125",
    "display" : "Yavulo(Sigatoka)"
  },
  {
    "code" : "352",
    "display" : "Yavulu"
  },
  {
    "code" : "947",
    "display" : "Yavuna"
  },
  {
    "code" : "999",
    "display" : "Yavuni(Nagado)"
  },
  {
    "code" : "986",
    "display" : "Yavusania"
  },
  {
    "code" : "1164",
    "display" : "Yavutoka"
  },
  {
    "code" : "968",
    "display" : "Yawa"
  }]
}

```
