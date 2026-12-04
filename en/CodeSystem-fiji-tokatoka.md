# Fiji Tokatoka CodeSystem - Draft Fiji Core Implementation Guide v0.9.4

## CodeSystem: Fiji Tokatoka CodeSystem 

This Code system is referenced in the definition of the following value sets:

* [Fiji Tokatoka Value Set](ValueSet-fiji-tokatoka.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "fiji-tokatoka",
  "url" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-tokatoka",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.16.9"
  }],
  "version" : "0.9.4",
  "name" : "FijiTokatokaCS",
  "title" : "Fiji Tokatoka CodeSystem",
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
  "description" : "A code system representing Tokatoka for use in healthcare information exchange where identification of Tokatoka is required.\n\nCodes and display names below are derived from authoritative Fiji administrative dataset in 'Reference Data For FHIR IG.xlsx' workbook (see Docs).\n\nERRORS in source data (rows not written to the .fsh file)\n\nRow 153: description has no alphanumeric characters: '......'  [code='6368', description='......']\nRow 154: description has no alphanumeric characters: '..........'  [code='3155', description='..........']\nRow 155: description has no alphanumeric characters: '????'  [code='323', description='????']\nRow 156: description has no alphanumeric characters: '????'  [code='8410', description='????']\nRow 157: description has no alphanumeric characters: '????'  [code='8412', description='????']\nRow 158: description has no alphanumeric characters: '????'  [code='8413', description='????']\nRow 159: description has no alphanumeric characters: '????'  [code='8462', description='????']\nRow 160: description has no alphanumeric characters: '????'  [code='8948', description='????']",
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
  "count" : 12993,
  "concept" : [{
    "code" : "39",
    "display" : "(BALENAKULA)"
  },
  {
    "code" : "449",
    "display" : "(BETOVANI)"
  },
  {
    "code" : "92",
    "display" : "(BOLATAGANE)"
  },
  {
    "code" : "711",
    "display" : "(BULU)"
  },
  {
    "code" : "373",
    "display" : "(BULU)(KAI SABETO)"
  },
  {
    "code" : "275",
    "display" : "(CU)(KAI NADI)"
  },
  {
    "code" : "296",
    "display" : "(DELE)"
  },
  {
    "code" : "8875",
    "display" : "(DEWALA)"
  },
  {
    "code" : "76",
    "display" : "(DOKOVOCIVOCI)"
  },
  {
    "code" : "8447",
    "display" : "(GONEBATI)"
  },
  {
    "code" : "251",
    "display" : "(KAI BA)"
  },
  {
    "code" : "105",
    "display" : "(KAI COLO)"
  },
  {
    "code" : "9975",
    "display" : "(KAI KOROLEVU)"
  },
  {
    "code" : "11637",
    "display" : "(KAI NACERUKU)"
  },
  {
    "code" : "4516",
    "display" : "(KAI NACOVU)-VUGALEI"
  },
  {
    "code" : "106",
    "display" : "(KAI NADI)"
  },
  {
    "code" : "35",
    "display" : "(KAI NADI)"
  },
  {
    "code" : "250",
    "display" : "(KAI NAWAKA)"
  },
  {
    "code" : "269",
    "display" : "(KAI NAWAKA)"
  },
  {
    "code" : "11847",
    "display" : "(KAI TAMAVUA/NAITASIRI)"
  },
  {
    "code" : "6516",
    "display" : "(KAI TOGA)"
  },
  {
    "code" : "10509",
    "display" : "(KAI TOKATOKA/TAILEVU)"
  },
  {
    "code" : "276",
    "display" : "(KAI VATURU)"
  },
  {
    "code" : "7051",
    "display" : "(KAI VUTIA)"
  },
  {
    "code" : "7138",
    "display" : "(KAI WAIDINA)"
  },
  {
    "code" : "7732",
    "display" : "(KAI WAILEVU)"
  },
  {
    "code" : "36",
    "display" : "(KAI YASAWA)"
  },
  {
    "code" : "8581",
    "display" : "(KOROIBUKE)"
  },
  {
    "code" : "23",
    "display" : "(KOROINABULU)"
  },
  {
    "code" : "171",
    "display" : "(KOROKORO)"
  },
  {
    "code" : "154",
    "display" : "(KORONI)"
  },
  {
    "code" : "96",
    "display" : "(KORONI)"
  },
  {
    "code" : "764",
    "display" : "(KOROSEWA)"
  },
  {
    "code" : "178",
    "display" : "(LOVOKOQURU)"
  },
  {
    "code" : "225",
    "display" : "(LOVONATAKUBU)"
  },
  {
    "code" : "389",
    "display" : "(LOVONATAKUBU)"
  },
  {
    "code" : "8194",
    "display" : "(MATAMATA)"
  },
  {
    "code" : "8448",
    "display" : "(MAWEKIA)"
  },
  {
    "code" : "8876",
    "display" : "(NABAQATAI)"
  },
  {
    "code" : "54",
    "display" : "(NABOLABOLA)"
  },
  {
    "code" : "10254",
    "display" : "(NACEVA)"
  },
  {
    "code" : "147",
    "display" : "(NADIKILAGI(KAI MAROU)"
  },
  {
    "code" : "61",
    "display" : "(NADUA)(KAI NASAKIKI)"
  },
  {
    "code" : "73",
    "display" : "(NADUANIWAI)"
  },
  {
    "code" : "174",
    "display" : "(NADURUWAQA)"
  },
  {
    "code" : "160",
    "display" : "(NADUVUNISAU)"
  },
  {
    "code" : "75",
    "display" : "(NADUVUNISAU)"
  },
  {
    "code" : "91",
    "display" : "(NADUVUNISAU)"
  },
  {
    "code" : "422",
    "display" : "(NAGADELE)"
  },
  {
    "code" : "299",
    "display" : "(NAIKAUSA)"
  },
  {
    "code" : "161",
    "display" : "(NAIRUBENIMASEI)"
  },
  {
    "code" : "146",
    "display" : "(NAIRUBENIMASI)"
  },
  {
    "code" : "45",
    "display" : "(NAIRUBERUBE)"
  },
  {
    "code" : "5",
    "display" : "(NAISEVUBOKOLA)"
  },
  {
    "code" : "725",
    "display" : "(NAITONI)"
  },
  {
    "code" : "78",
    "display" : "(NAIVAKACABE)"
  },
  {
    "code" : "43",
    "display" : "(NAIVAKADRANU)"
  },
  {
    "code" : "8639",
    "display" : "(NAKARACIA)"
  },
  {
    "code" : "173",
    "display" : "(NAKAUVADRA)"
  },
  {
    "code" : "98",
    "display" : "(NAKAUVADRA)"
  },
  {
    "code" : "152",
    "display" : "(NAKIDROTO)"
  },
  {
    "code" : "10260",
    "display" : "(NAKOROWATALOA)"
  },
  {
    "code" : "70",
    "display" : "(NAKUBUTI)(KAI RA)"
  },
  {
    "code" : "46",
    "display" : "(NAKURUKURUVAKATINI)"
  },
  {
    "code" : "756",
    "display" : "(NALAUKAWA)"
  },
  {
    "code" : "142",
    "display" : "(NAMONO)"
  },
  {
    "code" : "745",
    "display" : "(NAMURIMURI)"
  },
  {
    "code" : "79",
    "display" : "(NANUKUDOLO)"
  },
  {
    "code" : "163",
    "display" : "(NAQAIQAI)"
  },
  {
    "code" : "120",
    "display" : "(NAQARADAMU)"
  },
  {
    "code" : "57",
    "display" : "(NAQARATAVA)"
  },
  {
    "code" : "170",
    "display" : "(NAQAVUI)"
  },
  {
    "code" : "99",
    "display" : "(NAROGOROGOBULU)"
  },
  {
    "code" : "344",
    "display" : "(NARUKUTABUA)(KAI VATURU)"
  },
  {
    "code" : "367",
    "display" : "(NASALIVAKARUA)(KAI VUDA)"
  },
  {
    "code" : "308",
    "display" : "(NASARU)"
  },
  {
    "code" : "8449",
    "display" : "(NASAUCOKO)"
  },
  {
    "code" : "248",
    "display" : "(NASAUTOROTORO)"
  },
  {
    "code" : "440",
    "display" : "(NASAUVAKARUA)"
  },
  {
    "code" : "249",
    "display" : "(NASAVECOKO)"
  },
  {
    "code" : "8333",
    "display" : "(NASAVUREWA)"
  },
  {
    "code" : "8880",
    "display" : "(NASESE)"
  },
  {
    "code" : "115",
    "display" : "(NASIGATOKA)"
  },
  {
    "code" : "226",
    "display" : "(NASIGATOKA)"
  },
  {
    "code" : "8207",
    "display" : "(NASIVIAWALU)"
  },
  {
    "code" : "427",
    "display" : "(NASOMILO)"
  },
  {
    "code" : "27",
    "display" : "(NATABUYAQONA)"
  },
  {
    "code" : "770",
    "display" : "(NATAMAVAKARUA)"
  },
  {
    "code" : "117",
    "display" : "(NATAUVIA)"
  },
  {
    "code" : "315",
    "display" : "(NATOBUNIGA)"
  },
  {
    "code" : "330",
    "display" : "(NATULA)"
  },
  {
    "code" : "439",
    "display" : "(NAVADALILI)"
  },
  {
    "code" : "176",
    "display" : "(NAVAKABOTEYAVU)"
  },
  {
    "code" : "28",
    "display" : "(NAVAKATALESAU)"
  },
  {
    "code" : "71",
    "display" : "(NAVAKATALESAU)"
  },
  {
    "code" : "8313",
    "display" : "(NAVATUYAQONA)"
  },
  {
    "code" : "93",
    "display" : "(NAVICAVAKI)"
  },
  {
    "code" : "8874",
    "display" : "(NAVISAMA)"
  },
  {
    "code" : "10251",
    "display" : "(NAVOLIVOLI)"
  },
  {
    "code" : "69",
    "display" : "(NAVUNIYASA)"
  },
  {
    "code" : "419",
    "display" : "(NAWAIMALUA)"
  },
  {
    "code" : "95",
    "display" : "(NAWALITOLITO)(KAI YASAWA)"
  },
  {
    "code" : "579",
    "display" : "(NAWAMATA)(KAI QERELEVU)"
  },
  {
    "code" : "392",
    "display" : "(OI)"
  },
  {
    "code" : "395",
    "display" : "(ONANITU)"
  },
  {
    "code" : "241",
    "display" : "(ONANITU)(KAI SABETO)"
  },
  {
    "code" : "4",
    "display" : "(QARA)"
  },
  {
    "code" : "8164",
    "display" : "(QARANIVUALIKU)"
  },
  {
    "code" : "289",
    "display" : "(RARABURA)"
  },
  {
    "code" : "294",
    "display" : "(RARABURA)"
  },
  {
    "code" : "125",
    "display" : "(RUKUNIVUTU)"
  },
  {
    "code" : "97",
    "display" : "(SAIVOU)"
  },
  {
    "code" : "10306",
    "display" : "(SALAUSA)"
  },
  {
    "code" : "333",
    "display" : "(SAWANA)"
  },
  {
    "code" : "137",
    "display" : "(SAWEILAU)"
  },
  {
    "code" : "177",
    "display" : "(SAWEILAU)"
  },
  {
    "code" : "77",
    "display" : "(SAWEILAU)"
  },
  {
    "code" : "327",
    "display" : "(SOVO)"
  },
  {
    "code" : "172",
    "display" : "(TAKONAVTU)"
  },
  {
    "code" : "162",
    "display" : "(TALENATUI)"
  },
  {
    "code" : "8309",
    "display" : "(TASAGA)"
  },
  {
    "code" : "8186",
    "display" : "(TAUKALELE)"
  },
  {
    "code" : "32",
    "display" : "(TAUKONAVATU)"
  },
  {
    "code" : "8165",
    "display" : "(TOTOKONALAGI)"
  },
  {
    "code" : "51",
    "display" : "(VABOGI)"
  },
  {
    "code" : "2",
    "display" : "(VATANITAWAKE)"
  },
  {
    "code" : "29",
    "display" : "(VATANITAWAKE)"
  },
  {
    "code" : "307",
    "display" : "(VATANITAWAKE)"
  },
  {
    "code" : "94",
    "display" : "(VATANITAWAKE)"
  },
  {
    "code" : "52",
    "display" : "(VATUKADIRI)"
  },
  {
    "code" : "8870",
    "display" : "(VOLIVOLI)"
  },
  {
    "code" : "291",
    "display" : "(VUNABALABALA)"
  },
  {
    "code" : "240",
    "display" : "(VUNAMASEI)(KAI NADI)"
  },
  {
    "code" : "8185",
    "display" : "(VUNAQORONILAU)"
  },
  {
    "code" : "8163",
    "display" : "(VUNATARUTARU)"
  },
  {
    "code" : "357",
    "display" : "(VUNATIVI)"
  },
  {
    "code" : "391",
    "display" : "(VUNATUBASALATO)"
  },
  {
    "code" : "360",
    "display" : "(VUNAVADRA)"
  },
  {
    "code" : "708",
    "display" : "(VUNAVUTU) TRANSF TO TOK 68 NAVITI DIS"
  },
  {
    "code" : "3",
    "display" : "(VUNIDILOSEWA)"
  },
  {
    "code" : "30",
    "display" : "(VUNIDILOSEWA)"
  },
  {
    "code" : "33",
    "display" : "(VUNIDILOSEWA)"
  },
  {
    "code" : "8331",
    "display" : "(VUNIMOLI)"
  },
  {
    "code" : "53",
    "display" : "(VUNIVESI)"
  },
  {
    "code" : "184",
    "display" : "(VUTUNA)"
  },
  {
    "code" : "8312",
    "display" : "(VUTUNA)"
  },
  {
    "code" : "606",
    "display" : "(WAICOBA)"
  },
  {
    "code" : "8865",
    "display" : "(WANA)"
  },
  {
    "code" : "7044",
    "display" : "(YAV.SOLOIRA)"
  },
  {
    "code" : "138",
    "display" : "(YAVUTU)"
  },
  {
    "code" : "50",
    "display" : "(YAVUTU)"
  },
  {
    "code" : "5406",
    "display" : "AITENE"
  },
  {
    "code" : "5442",
    "display" : "AITENE"
  },
  {
    "code" : "5568",
    "display" : "AITENE"
  },
  {
    "code" : "3904",
    "display" : "BA"
  },
  {
    "code" : "790",
    "display" : "BABA"
  },
  {
    "code" : "5543",
    "display" : "BABACEVA"
  },
  {
    "code" : "6795",
    "display" : "BABACEVA"
  },
  {
    "code" : "3891",
    "display" : "BABAIWAILEVU"
  },
  {
    "code" : "3515",
    "display" : "BABANILAVA"
  },
  {
    "code" : "9645",
    "display" : "BABAROTU"
  },
  {
    "code" : "4490",
    "display" : "BABAU"
  },
  {
    "code" : "6207",
    "display" : "BADOLO"
  },
  {
    "code" : "5065",
    "display" : "BAIBAI"
  },
  {
    "code" : "3458",
    "display" : "BAITABU"
  },
  {
    "code" : "3513",
    "display" : "BAITO"
  },
  {
    "code" : "12347",
    "display" : "BAIVASILI"
  },
  {
    "code" : "11017",
    "display" : "BALA"
  },
  {
    "code" : "2897",
    "display" : "BALABALA"
  },
  {
    "code" : "3552",
    "display" : "BALAGITA"
  },
  {
    "code" : "7551",
    "display" : "BALAUMA"
  },
  {
    "code" : "5944",
    "display" : "BALAWAVIRIKI"
  },
  {
    "code" : "1641",
    "display" : "BALEBALE"
  },
  {
    "code" : "3391",
    "display" : "BALEBALE"
  },
  {
    "code" : "6730",
    "display" : "BALEBALE"
  },
  {
    "code" : "9627",
    "display" : "BALEBALE"
  },
  {
    "code" : "6842",
    "display" : "BALEIMOTO"
  },
  {
    "code" : "1359",
    "display" : "BALEKINA"
  },
  {
    "code" : "10117",
    "display" : "BALEKINABUKA"
  },
  {
    "code" : "9540",
    "display" : "BALEKINACAGI"
  },
  {
    "code" : "7192",
    "display" : "BALEKONATIVI"
  },
  {
    "code" : "8465",
    "display" : "BALENA"
  },
  {
    "code" : "62",
    "display" : "BALENAKULA"
  },
  {
    "code" : "7741",
    "display" : "BALENAKULA"
  },
  {
    "code" : "7949",
    "display" : "BALENAKULA"
  },
  {
    "code" : "7966",
    "display" : "BALENAKULA"
  },
  {
    "code" : "7546",
    "display" : "BALENAWAI"
  },
  {
    "code" : "624",
    "display" : "BALEVUDI"
  },
  {
    "code" : "11652",
    "display" : "BALEVUKA"
  },
  {
    "code" : "6384",
    "display" : "BALEYAGANIDUNA"
  },
  {
    "code" : "10021",
    "display" : "BAMA"
  },
  {
    "code" : "2085",
    "display" : "BANI"
  },
  {
    "code" : "6513",
    "display" : "BANITO"
  },
  {
    "code" : "6450",
    "display" : "BANIVUAKA"
  },
  {
    "code" : "1660",
    "display" : "BARAGANI"
  },
  {
    "code" : "2396",
    "display" : "BARAURAU"
  },
  {
    "code" : "2494",
    "display" : "BARAURAU"
  },
  {
    "code" : "4244",
    "display" : "BARAVI"
  },
  {
    "code" : "3255",
    "display" : "BASAGAIDUA"
  },
  {
    "code" : "4268",
    "display" : "BASAGAIDUA"
  },
  {
    "code" : "910",
    "display" : "BASARA"
  },
  {
    "code" : "3084",
    "display" : "BASIYAUMA"
  },
  {
    "code" : "5002",
    "display" : "BATI"
  },
  {
    "code" : "5287",
    "display" : "BATI"
  },
  {
    "code" : "5291",
    "display" : "BATI"
  },
  {
    "code" : "3064",
    "display" : "BATIBATI"
  },
  {
    "code" : "5784",
    "display" : "BATIDRADRU"
  },
  {
    "code" : "4945",
    "display" : "BATIKADI"
  },
  {
    "code" : "2554",
    "display" : "BATIKAVUKAVU"
  },
  {
    "code" : "5311",
    "display" : "BATIKEITUINONO"
  },
  {
    "code" : "4293",
    "display" : "BATIKOTORAKI"
  },
  {
    "code" : "4854",
    "display" : "BATILEKALEKA"
  },
  {
    "code" : "11142",
    "display" : "BATILUVA"
  },
  {
    "code" : "3009",
    "display" : "BATINAITAI"
  },
  {
    "code" : "8226",
    "display" : "BATINAREBA"
  },
  {
    "code" : "5497",
    "display" : "BATINI"
  },
  {
    "code" : "10814",
    "display" : "BATINIDRUKA"
  },
  {
    "code" : "11731",
    "display" : "BATINIKELI"
  },
  {
    "code" : "6578",
    "display" : "BATINIKULA"
  },
  {
    "code" : "2643",
    "display" : "BATINILOVO BENAU"
  },
  {
    "code" : "11666",
    "display" : "BATINIRARA"
  },
  {
    "code" : "11966",
    "display" : "BATINIRARA"
  },
  {
    "code" : "5033",
    "display" : "BATINIRARA"
  },
  {
    "code" : "7503",
    "display" : "BATINIRARA"
  },
  {
    "code" : "4596",
    "display" : "BATINISALAIRA"
  },
  {
    "code" : "1446",
    "display" : "BATINISALAIVANUA"
  },
  {
    "code" : "1734",
    "display" : "BATINISALAIVANUA"
  },
  {
    "code" : "1742",
    "display" : "BATINISALAIVANUA"
  },
  {
    "code" : "1775",
    "display" : "BATINISALAIVANUA"
  },
  {
    "code" : "1736",
    "display" : "BATINISALAIWAI"
  },
  {
    "code" : "1743",
    "display" : "BATINISALAIWAI"
  },
  {
    "code" : "1777",
    "display" : "BATINISALAIWAI"
  },
  {
    "code" : "3483",
    "display" : "BATINISOLO"
  },
  {
    "code" : "10469",
    "display" : "BATINIUCIWAI"
  },
  {
    "code" : "4749",
    "display" : "BATINIVUCI"
  },
  {
    "code" : "4764",
    "display" : "BATINIVUCI"
  },
  {
    "code" : "4775",
    "display" : "BATINIVUCI"
  },
  {
    "code" : "2051",
    "display" : "BATINIWAI"
  },
  {
    "code" : "4007",
    "display" : "BATINIWAI"
  },
  {
    "code" : "5134",
    "display" : "BATINIWAILEVU"
  },
  {
    "code" : "10667",
    "display" : "BATIQA"
  },
  {
    "code" : "11465",
    "display" : "BATIRARA"
  },
  {
    "code" : "12524",
    "display" : "BATIRARA"
  },
  {
    "code" : "2195",
    "display" : "BATIRAVILEVU"
  },
  {
    "code" : "380",
    "display" : "BATIRI"
  },
  {
    "code" : "5814",
    "display" : "BATIRI"
  },
  {
    "code" : "6683",
    "display" : "BATIRI"
  },
  {
    "code" : "6107",
    "display" : "BATIROKOBOKA"
  },
  {
    "code" : "11946",
    "display" : "BATITOBE"
  },
  {
    "code" : "7292",
    "display" : "BATITUBA"
  },
  {
    "code" : "12096",
    "display" : "BATIVADRA"
  },
  {
    "code" : "4751",
    "display" : "BATIVAKASENUKU"
  },
  {
    "code" : "4788",
    "display" : "BATIVAKASENUKU"
  },
  {
    "code" : "4409",
    "display" : "BATIVANUA"
  },
  {
    "code" : "2775",
    "display" : "BATIVAVANUA"
  },
  {
    "code" : "4647",
    "display" : "BATIVAVANUA"
  },
  {
    "code" : "4109",
    "display" : "BATUBATU"
  },
  {
    "code" : "10155",
    "display" : "BAU"
  },
  {
    "code" : "10945",
    "display" : "BAU"
  },
  {
    "code" : "1159",
    "display" : "BAU"
  },
  {
    "code" : "1164",
    "display" : "BAU"
  },
  {
    "code" : "12623",
    "display" : "BAU"
  },
  {
    "code" : "2793",
    "display" : "BAU"
  },
  {
    "code" : "6386",
    "display" : "BAU"
  },
  {
    "code" : "8345",
    "display" : "BAU"
  },
  {
    "code" : "8760",
    "display" : "BAU"
  },
  {
    "code" : "9622",
    "display" : "BAU"
  },
  {
    "code" : "9721",
    "display" : "BAU"
  },
  {
    "code" : "2373",
    "display" : "BAULEVU"
  },
  {
    "code" : "3039",
    "display" : "BAUMOLI"
  },
  {
    "code" : "6044",
    "display" : "BAUMOLI"
  },
  {
    "code" : "2307",
    "display" : "BAVANA"
  },
  {
    "code" : "4148",
    "display" : "BAVASA"
  },
  {
    "code" : "6658",
    "display" : "BAVULAVULA"
  },
  {
    "code" : "503",
    "display" : "BAWA"
  },
  {
    "code" : "733",
    "display" : "BEKA"
  },
  {
    "code" : "1989",
    "display" : "BEKALEVU"
  },
  {
    "code" : "6228",
    "display" : "BEKANA"
  },
  {
    "code" : "818",
    "display" : "BEKASAISAI"
  },
  {
    "code" : "2913",
    "display" : "BELAGA"
  },
  {
    "code" : "824",
    "display" : "BELANA"
  },
  {
    "code" : "2459",
    "display" : "BELENI"
  },
  {
    "code" : "6219",
    "display" : "BELENI"
  },
  {
    "code" : "5140",
    "display" : "BELOVUSO"
  },
  {
    "code" : "8619",
    "display" : "BEMANA"
  },
  {
    "code" : "8009",
    "display" : "BENA"
  },
  {
    "code" : "7152",
    "display" : "BENARAU"
  },
  {
    "code" : "2644",
    "display" : "BENAU"
  },
  {
    "code" : "4217",
    "display" : "BENIKINI"
  },
  {
    "code" : "10820",
    "display" : "BEQA"
  },
  {
    "code" : "1800",
    "display" : "BEQA"
  },
  {
    "code" : "9856",
    "display" : "BEQA"
  },
  {
    "code" : "11106",
    "display" : "BERANABUKA"
  },
  {
    "code" : "10083",
    "display" : "BETE"
  },
  {
    "code" : "10452",
    "display" : "BETE"
  },
  {
    "code" : "11956",
    "display" : "BETE"
  },
  {
    "code" : "11984",
    "display" : "BETE"
  },
  {
    "code" : "11989",
    "display" : "BETE"
  },
  {
    "code" : "11990",
    "display" : "BETE"
  },
  {
    "code" : "11999",
    "display" : "BETE"
  },
  {
    "code" : "12003",
    "display" : "BETE"
  },
  {
    "code" : "12168",
    "display" : "BETE"
  },
  {
    "code" : "12195",
    "display" : "BETE"
  },
  {
    "code" : "12199",
    "display" : "BETE"
  },
  {
    "code" : "12226",
    "display" : "BETE"
  },
  {
    "code" : "12237",
    "display" : "BETE"
  },
  {
    "code" : "12426",
    "display" : "BETE"
  },
  {
    "code" : "12678",
    "display" : "BETE"
  },
  {
    "code" : "12681",
    "display" : "BETE"
  },
  {
    "code" : "12807",
    "display" : "BETE"
  },
  {
    "code" : "12849",
    "display" : "BETE"
  },
  {
    "code" : "4028",
    "display" : "BETE"
  },
  {
    "code" : "4864",
    "display" : "BETE"
  },
  {
    "code" : "4897",
    "display" : "BETE"
  },
  {
    "code" : "4928",
    "display" : "BETE"
  },
  {
    "code" : "5007",
    "display" : "BETE"
  },
  {
    "code" : "5031",
    "display" : "BETE"
  },
  {
    "code" : "5051",
    "display" : "BETE"
  },
  {
    "code" : "5128",
    "display" : "BETE"
  },
  {
    "code" : "5241",
    "display" : "BETE"
  },
  {
    "code" : "5269",
    "display" : "BETE"
  },
  {
    "code" : "5274",
    "display" : "BETE"
  },
  {
    "code" : "5283",
    "display" : "BETE"
  },
  {
    "code" : "5292",
    "display" : "BETE"
  },
  {
    "code" : "5351",
    "display" : "BETE"
  },
  {
    "code" : "5392",
    "display" : "BETE"
  },
  {
    "code" : "5419",
    "display" : "BETE"
  },
  {
    "code" : "5462",
    "display" : "BETE"
  },
  {
    "code" : "5484",
    "display" : "BETE"
  },
  {
    "code" : "5520",
    "display" : "BETE"
  },
  {
    "code" : "5718",
    "display" : "BETE"
  },
  {
    "code" : "7149",
    "display" : "BETE"
  },
  {
    "code" : "8863",
    "display" : "BETE"
  },
  {
    "code" : "12080",
    "display" : "BETEICAKE"
  },
  {
    "code" : "12081",
    "display" : "BETEIRA"
  },
  {
    "code" : "5513",
    "display" : "BETELEVU"
  },
  {
    "code" : "447",
    "display" : "BETOBALAVU"
  },
  {
    "code" : "496",
    "display" : "BETOBALAVU"
  },
  {
    "code" : "734",
    "display" : "BETOBALAVU"
  },
  {
    "code" : "698",
    "display" : "BETOLEKA"
  },
  {
    "code" : "477",
    "display" : "BETOLEVU"
  },
  {
    "code" : "244",
    "display" : "BETOSEWA"
  },
  {
    "code" : "420",
    "display" : "BETOSEWA"
  },
  {
    "code" : "8487",
    "display" : "BETOVANI"
  },
  {
    "code" : "12429",
    "display" : "BIAKOTORA"
  },
  {
    "code" : "8202",
    "display" : "BIAU"
  },
  {
    "code" : "3020",
    "display" : "BIAUGUNU"
  },
  {
    "code" : "2329",
    "display" : "BIAUGUNU(KAI VATUROVA)"
  },
  {
    "code" : "8504",
    "display" : "BIBIKAI"
  },
  {
    "code" : "8450",
    "display" : "BILISAU"
  },
  {
    "code" : "1517",
    "display" : "BITACA"
  },
  {
    "code" : "1202",
    "display" : "BITOBALAVU"
  },
  {
    "code" : "8156",
    "display" : "BITOBALAVU"
  },
  {
    "code" : "8210",
    "display" : "BITOBALAVU"
  },
  {
    "code" : "8244",
    "display" : "BITOBALAVU"
  },
  {
    "code" : "8321",
    "display" : "BITOBALAVU"
  },
  {
    "code" : "8442",
    "display" : "BITOBALAVU"
  },
  {
    "code" : "8575",
    "display" : "BITOBALAVU"
  },
  {
    "code" : "8267",
    "display" : "BITODRAKA"
  },
  {
    "code" : "8440",
    "display" : "BITODRAKA"
  },
  {
    "code" : "8430",
    "display" : "BITOIWAI"
  },
  {
    "code" : "8444",
    "display" : "BITOIYALOLO"
  },
  {
    "code" : "8103",
    "display" : "BITOIYATA"
  },
  {
    "code" : "11155",
    "display" : "BITOLEVU"
  },
  {
    "code" : "11171",
    "display" : "BITOLEVU"
  },
  {
    "code" : "8211",
    "display" : "BITOLEVU"
  },
  {
    "code" : "8435",
    "display" : "BITOLEVU"
  },
  {
    "code" : "8445",
    "display" : "BITOLEVU"
  },
  {
    "code" : "8510",
    "display" : "BITOLEVU"
  },
  {
    "code" : "8613",
    "display" : "BITOLEVU"
  },
  {
    "code" : "8681",
    "display" : "BITOLEVU"
  },
  {
    "code" : "8698",
    "display" : "BITOLEVU"
  },
  {
    "code" : "8709",
    "display" : "BITOLEVU"
  },
  {
    "code" : "569",
    "display" : "BITOMAGIMAGI"
  },
  {
    "code" : "8118",
    "display" : "BITOMAGIMAGI"
  },
  {
    "code" : "8600",
    "display" : "BITOMAGIMAGI"
  },
  {
    "code" : "8251",
    "display" : "BITONICAWA"
  },
  {
    "code" : "8557",
    "display" : "BITONIVALU"
  },
  {
    "code" : "8441",
    "display" : "BITONIVITUA"
  },
  {
    "code" : "8268",
    "display" : "BITOREWA"
  },
  {
    "code" : "11271",
    "display" : "BITOVANI"
  },
  {
    "code" : "1191",
    "display" : "BITOVANI"
  },
  {
    "code" : "8369",
    "display" : "BITOVANI"
  },
  {
    "code" : "8515",
    "display" : "BITOVANI"
  },
  {
    "code" : "8577",
    "display" : "BITOVANI"
  },
  {
    "code" : "8589",
    "display" : "BITOVANI"
  },
  {
    "code" : "8437",
    "display" : "BITOVIKO"
  },
  {
    "code" : "8157",
    "display" : "BITUCOKO"
  },
  {
    "code" : "8273",
    "display" : "BITUNIUSOUSO"
  },
  {
    "code" : "7170",
    "display" : "BIUBALE"
  },
  {
    "code" : "9790",
    "display" : "BIUKORAVOKA"
  },
  {
    "code" : "4202",
    "display" : "BOI"
  },
  {
    "code" : "4343",
    "display" : "BOITU"
  },
  {
    "code" : "4259",
    "display" : "BOKATA"
  },
  {
    "code" : "6252",
    "display" : "BOKE"
  },
  {
    "code" : "6505",
    "display" : "BOKE"
  },
  {
    "code" : "1012",
    "display" : "BOLABOLA"
  },
  {
    "code" : "8240",
    "display" : "BOLAWAKAI"
  },
  {
    "code" : "8565",
    "display" : "BOLAYA"
  },
  {
    "code" : "7469",
    "display" : "BOLE"
  },
  {
    "code" : "8780",
    "display" : "BOLE"
  },
  {
    "code" : "9093",
    "display" : "BOLE"
  },
  {
    "code" : "993",
    "display" : "BOLE"
  },
  {
    "code" : "12629",
    "display" : "BOLE(KAI NUBULEVU)"
  },
  {
    "code" : "2229",
    "display" : "BOLETAKI"
  },
  {
    "code" : "6015",
    "display" : "BONA"
  },
  {
    "code" : "1495",
    "display" : "BONAKALAVO"
  },
  {
    "code" : "8885",
    "display" : "BONAKINAQO"
  },
  {
    "code" : "8451",
    "display" : "BOSEWALE"
  },
  {
    "code" : "4447",
    "display" : "BOTEBOTE"
  },
  {
    "code" : "8739",
    "display" : "BOTILUVUKA"
  },
  {
    "code" : "8212",
    "display" : "BOULEKA"
  },
  {
    "code" : "10514",
    "display" : "BOUMA"
  },
  {
    "code" : "6558",
    "display" : "BOUMA"
  },
  {
    "code" : "4152",
    "display" : "BOUREWA"
  },
  {
    "code" : "11038",
    "display" : "BOUTA"
  },
  {
    "code" : "12390",
    "display" : "BOUTA"
  },
  {
    "code" : "7150",
    "display" : "BOUTA"
  },
  {
    "code" : "11080",
    "display" : "BOUTACI"
  },
  {
    "code" : "3334",
    "display" : "BOUTALEVU"
  },
  {
    "code" : "359",
    "display" : "BOUTOLU"
  },
  {
    "code" : "4019",
    "display" : "BOUTOLU"
  },
  {
    "code" : "4128",
    "display" : "BOUTOLU"
  },
  {
    "code" : "627",
    "display" : "BOUTOLU"
  },
  {
    "code" : "6410",
    "display" : "BOUTOLU"
  },
  {
    "code" : "688",
    "display" : "BOUTOLU"
  },
  {
    "code" : "9156",
    "display" : "BOUVA"
  },
  {
    "code" : "1037",
    "display" : "BOUWAQA"
  },
  {
    "code" : "8795",
    "display" : "BOUWAQA"
  },
  {
    "code" : "6326",
    "display" : "BOVONA"
  },
  {
    "code" : "2361",
    "display" : "BOYAGANIVUAKA"
  },
  {
    "code" : "12071",
    "display" : "BUA"
  },
  {
    "code" : "2507",
    "display" : "BUA"
  },
  {
    "code" : "2633",
    "display" : "BUA"
  },
  {
    "code" : "5799",
    "display" : "BUA"
  },
  {
    "code" : "6449",
    "display" : "BUA"
  },
  {
    "code" : "8755",
    "display" : "BUA"
  },
  {
    "code" : "9199",
    "display" : "BUA"
  },
  {
    "code" : "9273",
    "display" : "BUA"
  },
  {
    "code" : "9357",
    "display" : "BUA"
  },
  {
    "code" : "9382",
    "display" : "BUA"
  },
  {
    "code" : "9709",
    "display" : "BUA"
  },
  {
    "code" : "9730",
    "display" : "BUA"
  },
  {
    "code" : "6722",
    "display" : "BUABUAYALEWA"
  },
  {
    "code" : "514",
    "display" : "BUACIVO"
  },
  {
    "code" : "8269",
    "display" : "BUADRADRA"
  },
  {
    "code" : "10568",
    "display" : "BUAGATA"
  },
  {
    "code" : "1661",
    "display" : "BUAICAKE"
  },
  {
    "code" : "1255",
    "display" : "BUAIRA"
  },
  {
    "code" : "1662",
    "display" : "BUAIRA"
  },
  {
    "code" : "5835",
    "display" : "BUAITILIVA"
  },
  {
    "code" : "8752",
    "display" : "BUALEVU"
  },
  {
    "code" : "7439",
    "display" : "BUALOA"
  },
  {
    "code" : "5300",
    "display" : "BUANI"
  },
  {
    "code" : "397",
    "display" : "BUASALI"
  },
  {
    "code" : "6973",
    "display" : "BUASAUNI"
  },
  {
    "code" : "899",
    "display" : "BUASE"
  },
  {
    "code" : "8753",
    "display" : "BUASEWA"
  },
  {
    "code" : "6396",
    "display" : "BUAWAQA"
  },
  {
    "code" : "8996",
    "display" : "BUBU"
  },
  {
    "code" : "2196",
    "display" : "BUCA"
  },
  {
    "code" : "2951",
    "display" : "BUCA"
  },
  {
    "code" : "4092",
    "display" : "BUCA"
  },
  {
    "code" : "4469",
    "display" : "BUCA"
  },
  {
    "code" : "5469",
    "display" : "BUCA"
  },
  {
    "code" : "2823",
    "display" : "BUCABALAVU"
  },
  {
    "code" : "11957",
    "display" : "BUCAIRA"
  },
  {
    "code" : "2504",
    "display" : "BUCAIRA"
  },
  {
    "code" : "6687",
    "display" : "BUCAIRA"
  },
  {
    "code" : "2781",
    "display" : "BUCAIVANUA"
  },
  {
    "code" : "2357",
    "display" : "BUCAKOMOLI"
  },
  {
    "code" : "2338",
    "display" : "BUCALEVU"
  },
  {
    "code" : "9255",
    "display" : "BUCAMEIRAQILAI"
  },
  {
    "code" : "4193",
    "display" : "BUCAWAI"
  },
  {
    "code" : "676",
    "display" : "BUDUKA"
  },
  {
    "code" : "4245",
    "display" : "BUEVU"
  },
  {
    "code" : "1286",
    "display" : "BUI"
  },
  {
    "code" : "1342",
    "display" : "BUI"
  },
  {
    "code" : "10256",
    "display" : "BUKAMA"
  },
  {
    "code" : "2138",
    "display" : "BUKANI"
  },
  {
    "code" : "4138",
    "display" : "BUKANI"
  },
  {
    "code" : "3999",
    "display" : "BUKANITUGUA"
  },
  {
    "code" : "2369",
    "display" : "BUKEBUKELEVU"
  },
  {
    "code" : "8059",
    "display" : "BUKELEVU"
  },
  {
    "code" : "130",
    "display" : "BUKUTIA"
  },
  {
    "code" : "861",
    "display" : "BUKUYA"
  },
  {
    "code" : "4413",
    "display" : "BULAWIRI"
  },
  {
    "code" : "5824",
    "display" : "BULEBULEWA"
  },
  {
    "code" : "1695",
    "display" : "BULEYA"
  },
  {
    "code" : "1871",
    "display" : "BULEYA"
  },
  {
    "code" : "1696",
    "display" : "BULEYAICAKE"
  },
  {
    "code" : "1872",
    "display" : "BULEYAICAKE"
  },
  {
    "code" : "11870",
    "display" : "BULIA"
  },
  {
    "code" : "12122",
    "display" : "BULIA"
  },
  {
    "code" : "4232",
    "display" : "BULIA"
  },
  {
    "code" : "9659",
    "display" : "BULIA"
  },
  {
    "code" : "1698",
    "display" : "BULIAMUA"
  },
  {
    "code" : "1874",
    "display" : "BULIAMUA"
  },
  {
    "code" : "8714",
    "display" : "BULIVAKARUA"
  },
  {
    "code" : "1548",
    "display" : "BULIYA"
  },
  {
    "code" : "3964",
    "display" : "BULIYA"
  },
  {
    "code" : "1203",
    "display" : "BULU"
  },
  {
    "code" : "1537",
    "display" : "BULU"
  },
  {
    "code" : "398",
    "display" : "BULU"
  },
  {
    "code" : "6204",
    "display" : "BULU"
  },
  {
    "code" : "6334",
    "display" : "BULU"
  },
  {
    "code" : "8126",
    "display" : "BULU"
  },
  {
    "code" : "9164",
    "display" : "BULU"
  },
  {
    "code" : "6873",
    "display" : "BULUARERE"
  },
  {
    "code" : "9609",
    "display" : "BULUKINADALI"
  },
  {
    "code" : "9359",
    "display" : "BULUKINAMASI"
  },
  {
    "code" : "9649",
    "display" : "BULUKINAMASI"
  },
  {
    "code" : "2817",
    "display" : "BULUVATU"
  },
  {
    "code" : "11052",
    "display" : "BULUYA"
  },
  {
    "code" : "6767",
    "display" : "BULUYA"
  },
  {
    "code" : "7194",
    "display" : "BULUYA"
  },
  {
    "code" : "7884",
    "display" : "BULUYA"
  },
  {
    "code" : "10590",
    "display" : "BURE"
  },
  {
    "code" : "10734",
    "display" : "BURE"
  },
  {
    "code" : "11849",
    "display" : "BURE"
  },
  {
    "code" : "12345",
    "display" : "BURE"
  },
  {
    "code" : "2685",
    "display" : "BURE"
  },
  {
    "code" : "4946",
    "display" : "BURE"
  },
  {
    "code" : "6560",
    "display" : "BURE"
  },
  {
    "code" : "6770",
    "display" : "BURE"
  },
  {
    "code" : "3982",
    "display" : "BUREBA"
  },
  {
    "code" : "12215",
    "display" : "BUREBASAGA"
  },
  {
    "code" : "6806",
    "display" : "BUREBASAGA"
  },
  {
    "code" : "10073",
    "display" : "BUREBEBE"
  },
  {
    "code" : "2612",
    "display" : "BUREBOLA"
  },
  {
    "code" : "1130",
    "display" : "BUREBURE"
  },
  {
    "code" : "1142",
    "display" : "BUREBURE"
  },
  {
    "code" : "7902",
    "display" : "BURECA"
  },
  {
    "code" : "12448",
    "display" : "BUREDIGO"
  },
  {
    "code" : "2484",
    "display" : "BUREI"
  },
  {
    "code" : "10076",
    "display" : "BUREIBAU"
  },
  {
    "code" : "5586",
    "display" : "BUREICAKE"
  },
  {
    "code" : "5068",
    "display" : "BUREIDIGILO"
  },
  {
    "code" : "10978",
    "display" : "BUREINAVESI"
  },
  {
    "code" : "11082",
    "display" : "BUREIQIO"
  },
  {
    "code" : "5587",
    "display" : "BUREIRA"
  },
  {
    "code" : "5836",
    "display" : "BUREISENI"
  },
  {
    "code" : "1455",
    "display" : "BUREITU"
  },
  {
    "code" : "3325",
    "display" : "BUREIWELA"
  },
  {
    "code" : "10707",
    "display" : "BUREKALOU"
  },
  {
    "code" : "10787",
    "display" : "BUREKALOU"
  },
  {
    "code" : "11108",
    "display" : "BUREKALOU"
  },
  {
    "code" : "11408",
    "display" : "BUREKALOU"
  },
  {
    "code" : "11843",
    "display" : "BUREKALOU"
  },
  {
    "code" : "12267",
    "display" : "BUREKALOU"
  },
  {
    "code" : "12505",
    "display" : "BUREKALOU"
  },
  {
    "code" : "6903",
    "display" : "BUREKALOU"
  },
  {
    "code" : "7873",
    "display" : "BUREKALOU"
  },
  {
    "code" : "8026",
    "display" : "BUREKALOU"
  },
  {
    "code" : "8052",
    "display" : "BUREKALOU"
  },
  {
    "code" : "11539",
    "display" : "BUREKASIVI"
  },
  {
    "code" : "4933",
    "display" : "BUREKIONE"
  },
  {
    "code" : "11940",
    "display" : "BUREKIWAI"
  },
  {
    "code" : "12281",
    "display" : "BUREKIWAI"
  },
  {
    "code" : "10650",
    "display" : "BUREKODREKETI"
  },
  {
    "code" : "11330",
    "display" : "BUREKONASEI"
  },
  {
    "code" : "8471",
    "display" : "BUREKULA"
  },
  {
    "code" : "12364",
    "display" : "BURELA"
  },
  {
    "code" : "10467",
    "display" : "BURELADA"
  },
  {
    "code" : "11794",
    "display" : "BURELADA"
  },
  {
    "code" : "7280",
    "display" : "BURELADA"
  },
  {
    "code" : "11445",
    "display" : "BURELAILAI"
  },
  {
    "code" : "11509",
    "display" : "BURELAILAI"
  },
  {
    "code" : "12011",
    "display" : "BURELAILAI"
  },
  {
    "code" : "12181",
    "display" : "BURELAILAI"
  },
  {
    "code" : "12201",
    "display" : "BURELAILAI"
  },
  {
    "code" : "12355",
    "display" : "BURELAILAI"
  },
  {
    "code" : "4938",
    "display" : "BURELAILAI"
  },
  {
    "code" : "5651",
    "display" : "BURELAILAI"
  },
  {
    "code" : "10158",
    "display" : "BURELEVU"
  },
  {
    "code" : "11221",
    "display" : "BURELEVU"
  },
  {
    "code" : "11257",
    "display" : "BURELEVU"
  },
  {
    "code" : "11428",
    "display" : "BURELEVU"
  },
  {
    "code" : "12202",
    "display" : "BURELEVU"
  },
  {
    "code" : "12440",
    "display" : "BURELEVU"
  },
  {
    "code" : "1598",
    "display" : "BURELEVU"
  },
  {
    "code" : "3284",
    "display" : "BURELEVU"
  },
  {
    "code" : "3585",
    "display" : "BURELEVU"
  },
  {
    "code" : "4936",
    "display" : "BURELEVU"
  },
  {
    "code" : "5493",
    "display" : "BURELEVU"
  },
  {
    "code" : "5531",
    "display" : "BURELEVU"
  },
  {
    "code" : "7850",
    "display" : "BURELEVU"
  },
  {
    "code" : "8161",
    "display" : "BURELEVU"
  },
  {
    "code" : "8635",
    "display" : "BURELEVU"
  },
  {
    "code" : "8926",
    "display" : "BURELEVU"
  },
  {
    "code" : "9560",
    "display" : "BURELEVU"
  },
  {
    "code" : "9811",
    "display" : "BURELEVU (KAI NABUCOBUCO)"
  },
  {
    "code" : "1561",
    "display" : "BURELEVU(KAI WAI)"
  },
  {
    "code" : "3214",
    "display" : "BURELIWALIWA"
  },
  {
    "code" : "10337",
    "display" : "BURELOA"
  },
  {
    "code" : "6927",
    "display" : "BURELOA"
  },
  {
    "code" : "7768",
    "display" : "BURELOA"
  },
  {
    "code" : "7886",
    "display" : "BURELOA"
  },
  {
    "code" : "12405",
    "display" : "BUREMACI"
  },
  {
    "code" : "6827",
    "display" : "BUREMACI"
  },
  {
    "code" : "7026",
    "display" : "BUREMACI"
  },
  {
    "code" : "7398",
    "display" : "BUREMACI"
  },
  {
    "code" : "8053",
    "display" : "BUREMALASI"
  },
  {
    "code" : "12781",
    "display" : "BUREMATAU"
  },
  {
    "code" : "4135",
    "display" : "BURENI"
  },
  {
    "code" : "4453",
    "display" : "BURENI"
  },
  {
    "code" : "5535",
    "display" : "BURENI"
  },
  {
    "code" : "10802",
    "display" : "BURENICAGI"
  },
  {
    "code" : "12764",
    "display" : "BURENICAU"
  },
  {
    "code" : "7067",
    "display" : "BURENICAVA"
  },
  {
    "code" : "7126",
    "display" : "BURENICAVA"
  },
  {
    "code" : "6483",
    "display" : "BURENIDAWAI"
  },
  {
    "code" : "11159",
    "display" : "BURENIKADI"
  },
  {
    "code" : "4790",
    "display" : "BURENIKADI"
  },
  {
    "code" : "8403",
    "display" : "BURENIKITU"
  },
  {
    "code" : "3006",
    "display" : "BURENIKULA"
  },
  {
    "code" : "4745",
    "display" : "BURENIMAKA"
  },
  {
    "code" : "2839",
    "display" : "BURENISA"
  },
  {
    "code" : "1234",
    "display" : "BURENISAU"
  },
  {
    "code" : "12178",
    "display" : "BURENISIGA"
  },
  {
    "code" : "10055",
    "display" : "BURENITU"
  },
  {
    "code" : "12737",
    "display" : "BURENITU"
  },
  {
    "code" : "1751",
    "display" : "BURENITU"
  },
  {
    "code" : "1935",
    "display" : "BURENITU"
  },
  {
    "code" : "1946",
    "display" : "BURENITU"
  },
  {
    "code" : "1955",
    "display" : "BURENITU"
  },
  {
    "code" : "4963",
    "display" : "BURENITU"
  },
  {
    "code" : "5855",
    "display" : "BURENITU"
  },
  {
    "code" : "6173",
    "display" : "BURENITU"
  },
  {
    "code" : "9519",
    "display" : "BURENITU"
  },
  {
    "code" : "9625",
    "display" : "BURENITU"
  },
  {
    "code" : "9716",
    "display" : "BURENITU"
  },
  {
    "code" : "9755",
    "display" : "BURENITU"
  },
  {
    "code" : "9896",
    "display" : "BURENITU"
  },
  {
    "code" : "9949",
    "display" : "BURENITU"
  },
  {
    "code" : "1302",
    "display" : "BURENITUISALA"
  },
  {
    "code" : "1859",
    "display" : "BURENITUISALA"
  },
  {
    "code" : "11195",
    "display" : "BURENIU"
  },
  {
    "code" : "6074",
    "display" : "BURENIVAI"
  },
  {
    "code" : "10140",
    "display" : "BURENIVALU"
  },
  {
    "code" : "11351",
    "display" : "BURENIVALU"
  },
  {
    "code" : "12265",
    "display" : "BURENIVALU"
  },
  {
    "code" : "12321",
    "display" : "BURENIVALU"
  },
  {
    "code" : "12531",
    "display" : "BURENIVALU"
  },
  {
    "code" : "5908",
    "display" : "BURENIVALU"
  },
  {
    "code" : "7994",
    "display" : "BURENIVALU"
  },
  {
    "code" : "6826",
    "display" : "BURENIVUAKA"
  },
  {
    "code" : "11743",
    "display" : "BUREQELE"
  },
  {
    "code" : "12845",
    "display" : "BUREQELE"
  },
  {
    "code" : "3078",
    "display" : "BURERE"
  },
  {
    "code" : "11919",
    "display" : "BURERUA"
  },
  {
    "code" : "12000",
    "display" : "BURERUA"
  },
  {
    "code" : "9907",
    "display" : "BURESALA"
  },
  {
    "code" : "4765",
    "display" : "BURESALUSALU"
  },
  {
    "code" : "1261",
    "display" : "BURESE"
  },
  {
    "code" : "12984",
    "display" : "BURESE"
  },
  {
    "code" : "5613",
    "display" : "BURESE"
  },
  {
    "code" : "9698",
    "display" : "BURESE"
  },
  {
    "code" : "12352",
    "display" : "BURESELEI"
  },
  {
    "code" : "7196",
    "display" : "BURESELEI"
  },
  {
    "code" : "1369",
    "display" : "BURESIVO"
  },
  {
    "code" : "1379",
    "display" : "BURESIVO"
  },
  {
    "code" : "1384",
    "display" : "BURESIVO"
  },
  {
    "code" : "1389",
    "display" : "BURESIVO"
  },
  {
    "code" : "1599",
    "display" : "BURESIVO"
  },
  {
    "code" : "1993",
    "display" : "BURESIVO"
  },
  {
    "code" : "2948",
    "display" : "BURESIVO"
  },
  {
    "code" : "11544",
    "display" : "BURETA"
  },
  {
    "code" : "12570",
    "display" : "BURETA"
  },
  {
    "code" : "4863",
    "display" : "BURETA"
  },
  {
    "code" : "4866",
    "display" : "BURETA"
  },
  {
    "code" : "12516",
    "display" : "BURETABU"
  },
  {
    "code" : "7840",
    "display" : "BURETABUA"
  },
  {
    "code" : "1558",
    "display" : "BURETAKELO(KAI WAI)"
  },
  {
    "code" : "11734",
    "display" : "BURETU"
  },
  {
    "code" : "7425",
    "display" : "BUREULUULU"
  },
  {
    "code" : "12661",
    "display" : "BUREVALE"
  },
  {
    "code" : "7341",
    "display" : "BUREVALE"
  },
  {
    "code" : "12054",
    "display" : "BUREVEISOVA"
  },
  {
    "code" : "7735",
    "display" : "BUREWALA"
  },
  {
    "code" : "5809",
    "display" : "BUREWAQA"
  },
  {
    "code" : "4690",
    "display" : "BUREWARU"
  },
  {
    "code" : "4691",
    "display" : "BUREWARU"
  },
  {
    "code" : "12360",
    "display" : "BUREWATUWATU"
  },
  {
    "code" : "12480",
    "display" : "BUREWATUWATU"
  },
  {
    "code" : "7661",
    "display" : "BUREWATUWATU"
  },
  {
    "code" : "8089",
    "display" : "BUREYAKI"
  },
  {
    "code" : "11196",
    "display" : "BUREYAWA"
  },
  {
    "code" : "10373",
    "display" : "BUROTU"
  },
  {
    "code" : "10387",
    "display" : "BUROTU"
  },
  {
    "code" : "10399",
    "display" : "BUROTU"
  },
  {
    "code" : "10416",
    "display" : "BUROTU"
  },
  {
    "code" : "10433",
    "display" : "BUROTU"
  },
  {
    "code" : "10447",
    "display" : "BUROTU"
  },
  {
    "code" : "10525",
    "display" : "BUROTU"
  },
  {
    "code" : "10899",
    "display" : "BUROTU"
  },
  {
    "code" : "1505",
    "display" : "BUROTU"
  },
  {
    "code" : "1530",
    "display" : "BUROTU"
  },
  {
    "code" : "34",
    "display" : "BUROTU"
  },
  {
    "code" : "4113",
    "display" : "BUROTU"
  },
  {
    "code" : "11559",
    "display" : "BUROTU(KAI NAKOROWAIWAI)"
  },
  {
    "code" : "218",
    "display" : "BURUA"
  },
  {
    "code" : "10948",
    "display" : "BUSA"
  },
  {
    "code" : "11201",
    "display" : "BUSA"
  },
  {
    "code" : "4001",
    "display" : "BUSA"
  },
  {
    "code" : "1207",
    "display" : "BUTINI"
  },
  {
    "code" : "3780",
    "display" : "BUTO"
  },
  {
    "code" : "3658",
    "display" : "BUTOBUTO"
  },
  {
    "code" : "4205",
    "display" : "BUTOBUTO"
  },
  {
    "code" : "3625",
    "display" : "BUTOILAUWAKI"
  },
  {
    "code" : "3505",
    "display" : "BUTOIRA"
  },
  {
    "code" : "4049",
    "display" : "BUTOISAU"
  },
  {
    "code" : "4361",
    "display" : "BUTONI"
  },
  {
    "code" : "4371",
    "display" : "BUTONI"
  },
  {
    "code" : "4079",
    "display" : "BUTONIKORO"
  },
  {
    "code" : "4059",
    "display" : "BUTONIVANUA"
  },
  {
    "code" : "4477",
    "display" : "BUTONIVANUA"
  },
  {
    "code" : "3957",
    "display" : "BUTUKORO"
  },
  {
    "code" : "4037",
    "display" : "BUTUKORO"
  },
  {
    "code" : "5454",
    "display" : "CA"
  },
  {
    "code" : "6720",
    "display" : "CABALEVU"
  },
  {
    "code" : "8145",
    "display" : "CABE"
  },
  {
    "code" : "2033",
    "display" : "CABENAQIO"
  },
  {
    "code" : "2313",
    "display" : "CABEU"
  },
  {
    "code" : "9217",
    "display" : "CABO"
  },
  {
    "code" : "11020",
    "display" : "CAGIRA"
  },
  {
    "code" : "4316",
    "display" : "CAKA-A"
  },
  {
    "code" : "5804",
    "display" : "CAKAUDROVE"
  },
  {
    "code" : "4527",
    "display" : "CAKAULEKALEKA"
  },
  {
    "code" : "5039",
    "display" : "CAKAULEVU"
  },
  {
    "code" : "4799",
    "display" : "CAKAUNAWA"
  },
  {
    "code" : "5185",
    "display" : "CAKAUNIBULISOVA"
  },
  {
    "code" : "11967",
    "display" : "CAKAUNITERA"
  },
  {
    "code" : "10673",
    "display" : "CAKAUNIVULA"
  },
  {
    "code" : "4816",
    "display" : "CAKAUNUKU"
  },
  {
    "code" : "5303",
    "display" : "CAKAUVUKI"
  },
  {
    "code" : "7285",
    "display" : "CAKAUWAIDROKA"
  },
  {
    "code" : "10741",
    "display" : "CAKE"
  },
  {
    "code" : "1299",
    "display" : "CAKE"
  },
  {
    "code" : "1844",
    "display" : "CAKE"
  },
  {
    "code" : "2280",
    "display" : "CAKE"
  },
  {
    "code" : "2676",
    "display" : "CAKE"
  },
  {
    "code" : "3965",
    "display" : "CAKE"
  },
  {
    "code" : "1339",
    "display" : "CAKOVA"
  },
  {
    "code" : "5358",
    "display" : "CAKOWAKAYA"
  },
  {
    "code" : "7563",
    "display" : "CAKUIVERATA"
  },
  {
    "code" : "4877",
    "display" : "CALIMA"
  },
  {
    "code" : "10165",
    "display" : "CALOVI"
  },
  {
    "code" : "8737",
    "display" : "CALUA"
  },
  {
    "code" : "9936",
    "display" : "CAMAMA"
  },
  {
    "code" : "2262",
    "display" : "CANAWAQA"
  },
  {
    "code" : "4380",
    "display" : "CANAWAQA"
  },
  {
    "code" : "12609",
    "display" : "CAQUCAQU"
  },
  {
    "code" : "10025",
    "display" : "CAQURU"
  },
  {
    "code" : "1720",
    "display" : "CARAKINAYAGI"
  },
  {
    "code" : "1896",
    "display" : "CARAKINAYAGI"
  },
  {
    "code" : "3321",
    "display" : "CAUBABA"
  },
  {
    "code" : "6117",
    "display" : "CAUBOROA"
  },
  {
    "code" : "2270",
    "display" : "CAULEVE"
  },
  {
    "code" : "1931",
    "display" : "CAUMATA"
  },
  {
    "code" : "4943",
    "display" : "CAUMATA"
  },
  {
    "code" : "6477",
    "display" : "CAUMATALEVU"
  },
  {
    "code" : "10515",
    "display" : "CAURAVOU"
  },
  {
    "code" : "4994",
    "display" : "CAUTANI"
  },
  {
    "code" : "8998",
    "display" : "CAUTOKA"
  },
  {
    "code" : "9017",
    "display" : "CAUTOKA"
  },
  {
    "code" : "8935",
    "display" : "CAUTOKO"
  },
  {
    "code" : "9737",
    "display" : "CAVAWAWA"
  },
  {
    "code" : "5883",
    "display" : "CAVU"
  },
  {
    "code" : "4419",
    "display" : "CAVUCOROGA"
  },
  {
    "code" : "5243",
    "display" : "CAVUISAU"
  },
  {
    "code" : "9044",
    "display" : "CAVUKOTORA"
  },
  {
    "code" : "10660",
    "display" : "CAVULA"
  },
  {
    "code" : "6155",
    "display" : "CAVULILI"
  },
  {
    "code" : "1042",
    "display" : "CAWA"
  },
  {
    "code" : "8905",
    "display" : "CAWA"
  },
  {
    "code" : "12422",
    "display" : "CAWACI"
  },
  {
    "code" : "7333",
    "display" : "CAWACI"
  },
  {
    "code" : "1518",
    "display" : "CAWADREKA"
  },
  {
    "code" : "6534",
    "display" : "CAWAIRA"
  },
  {
    "code" : "6536",
    "display" : "CAWAIRA"
  },
  {
    "code" : "6170",
    "display" : "CAWAKABI"
  },
  {
    "code" : "5317",
    "display" : "CAWALEVU"
  },
  {
    "code" : "6200",
    "display" : "CAWALEVU"
  },
  {
    "code" : "8668",
    "display" : "CAWANIQELE"
  },
  {
    "code" : "11840",
    "display" : "CAWATARA"
  },
  {
    "code" : "6506",
    "display" : "CEBEWIRI"
  },
  {
    "code" : "2539",
    "display" : "CECENAUAVA"
  },
  {
    "code" : "6211",
    "display" : "CECENAUAVA"
  },
  {
    "code" : "8599",
    "display" : "CEGUVAKAWALU"
  },
  {
    "code" : "6660",
    "display" : "CEINAILELE"
  },
  {
    "code" : "2542",
    "display" : "CEKEBULI"
  },
  {
    "code" : "1143",
    "display" : "CELEMA"
  },
  {
    "code" : "2580",
    "display" : "CIBACIBA"
  },
  {
    "code" : "5464",
    "display" : "CIBACIBA"
  },
  {
    "code" : "9309",
    "display" : "CIBALEDRAU"
  },
  {
    "code" : "2402",
    "display" : "CIBANA"
  },
  {
    "code" : "2031",
    "display" : "CIBANAMALUMU"
  },
  {
    "code" : "9543",
    "display" : "CIBIA"
  },
  {
    "code" : "5485",
    "display" : "CICIA"
  },
  {
    "code" : "9989",
    "display" : "CIRIKIWAI"
  },
  {
    "code" : "9780",
    "display" : "CIRIKIYASAWA"
  },
  {
    "code" : "8664",
    "display" : "CIRINATOGA"
  },
  {
    "code" : "8817",
    "display" : "CIRINATOGA"
  },
  {
    "code" : "7211",
    "display" : "CIVALI"
  },
  {
    "code" : "2087",
    "display" : "CIVOA"
  },
  {
    "code" : "943",
    "display" : "CIWA"
  },
  {
    "code" : "2296",
    "display" : "CIYA"
  },
  {
    "code" : "1103",
    "display" : "COBE"
  },
  {
    "code" : "3985",
    "display" : "COKENIKORO"
  },
  {
    "code" : "2341",
    "display" : "COKOMECE"
  },
  {
    "code" : "618",
    "display" : "COKOTUIQELE"
  },
  {
    "code" : "10932",
    "display" : "COLADUKI"
  },
  {
    "code" : "7543",
    "display" : "COLAINAILEGA"
  },
  {
    "code" : "2004",
    "display" : "COLAMANU"
  },
  {
    "code" : "4844",
    "display" : "COLASAU"
  },
  {
    "code" : "6849",
    "display" : "COLAWAIMARO"
  },
  {
    "code" : "4615",
    "display" : "COLO"
  },
  {
    "code" : "7758",
    "display" : "COLO"
  },
  {
    "code" : "5503",
    "display" : "COLOCI"
  },
  {
    "code" : "9507",
    "display" : "COLOIVILAVA"
  },
  {
    "code" : "7042",
    "display" : "COLOIWAIMARO"
  },
  {
    "code" : "6681",
    "display" : "COQELOA"
  },
  {
    "code" : "10181",
    "display" : "CORIKA"
  },
  {
    "code" : "10274",
    "display" : "CORIKA"
  },
  {
    "code" : "10292",
    "display" : "CORIKA"
  },
  {
    "code" : "641",
    "display" : "COVUCOVU"
  },
  {
    "code" : "735",
    "display" : "CU"
  },
  {
    "code" : "10264",
    "display" : "CUBU"
  },
  {
    "code" : "2456",
    "display" : "CUKUILEKUTU"
  },
  {
    "code" : "2457",
    "display" : "CUKULEVU"
  },
  {
    "code" : "996",
    "display" : "CUKUMOTU"
  },
  {
    "code" : "2472",
    "display" : "CULALABASA"
  },
  {
    "code" : "10853",
    "display" : "CULANUKU"
  },
  {
    "code" : "2218",
    "display" : "CULE"
  },
  {
    "code" : "2271",
    "display" : "CULE"
  },
  {
    "code" : "5968",
    "display" : "CUQENI"
  },
  {
    "code" : "12929",
    "display" : "CURUKIVADA"
  },
  {
    "code" : "12775",
    "display" : "CURUVOTU"
  },
  {
    "code" : "10012",
    "display" : "CUVA"
  },
  {
    "code" : "9597",
    "display" : "CUWAINEKE"
  },
  {
    "code" : "10074",
    "display" : "CUYABE"
  },
  {
    "code" : "6880",
    "display" : "DABOLO"
  },
  {
    "code" : "2976",
    "display" : "DABU"
  },
  {
    "code" : "3042",
    "display" : "DABU"
  },
  {
    "code" : "12601",
    "display" : "DABUKAWAQA"
  },
  {
    "code" : "558",
    "display" : "DADA"
  },
  {
    "code" : "6092",
    "display" : "DAEREERE(KAI NAUSA)"
  },
  {
    "code" : "11140",
    "display" : "DAGA"
  },
  {
    "code" : "3326",
    "display" : "DAGA"
  },
  {
    "code" : "3337",
    "display" : "DAGA"
  },
  {
    "code" : "3446",
    "display" : "DAGA"
  },
  {
    "code" : "3647",
    "display" : "DAGA"
  },
  {
    "code" : "4260",
    "display" : "DAGA"
  },
  {
    "code" : "713",
    "display" : "DAGA"
  },
  {
    "code" : "3526",
    "display" : "DAGAI"
  },
  {
    "code" : "9601",
    "display" : "DAGINA"
  },
  {
    "code" : "8356",
    "display" : "DAINABA"
  },
  {
    "code" : "3578",
    "display" : "DAIVATU"
  },
  {
    "code" : "3579",
    "display" : "DAIVATUICAKE"
  },
  {
    "code" : "4009",
    "display" : "DAKORO"
  },
  {
    "code" : "11029",
    "display" : "DAKU"
  },
  {
    "code" : "11359",
    "display" : "DAKU"
  },
  {
    "code" : "2189",
    "display" : "DAKU"
  },
  {
    "code" : "2701",
    "display" : "DAKU"
  },
  {
    "code" : "2829",
    "display" : "DAKU"
  },
  {
    "code" : "3370",
    "display" : "DAKU"
  },
  {
    "code" : "3615",
    "display" : "DAKU"
  },
  {
    "code" : "5521",
    "display" : "DAKU"
  },
  {
    "code" : "5830",
    "display" : "DAKU"
  },
  {
    "code" : "6628",
    "display" : "DAKUCAKAWA"
  },
  {
    "code" : "8997",
    "display" : "DAKUDA"
  },
  {
    "code" : "9042",
    "display" : "DAKUDA"
  },
  {
    "code" : "9241",
    "display" : "DAKUDA"
  },
  {
    "code" : "9323",
    "display" : "DAKUDA"
  },
  {
    "code" : "9569",
    "display" : "DAKUDA"
  },
  {
    "code" : "9583",
    "display" : "DAKUDA"
  },
  {
    "code" : "9817",
    "display" : "DAKUDA"
  },
  {
    "code" : "9819",
    "display" : "DAKUDA"
  },
  {
    "code" : "2130",
    "display" : "DAKUDAKU"
  },
  {
    "code" : "1850",
    "display" : "DAKUI"
  },
  {
    "code" : "9946",
    "display" : "DAKUI"
  },
  {
    "code" : "3459",
    "display" : "DAKUIBAITABU"
  },
  {
    "code" : "1295",
    "display" : "DAKUIBEQA"
  },
  {
    "code" : "10976",
    "display" : "DAKUICAKE"
  },
  {
    "code" : "12874",
    "display" : "DAKUIDAMA(EXTINCT)"
  },
  {
    "code" : "7266",
    "display" : "DAKUIDREKETI"
  },
  {
    "code" : "5205",
    "display" : "DAKUILAU"
  },
  {
    "code" : "6988",
    "display" : "DAKUINABARAMAI"
  },
  {
    "code" : "7142",
    "display" : "DAKUINADOI"
  },
  {
    "code" : "7733",
    "display" : "DAKUINADUBA"
  },
  {
    "code" : "11868",
    "display" : "DAKUINAKASAVA"
  },
  {
    "code" : "4770",
    "display" : "DAKUINAKOROLEVU"
  },
  {
    "code" : "4730",
    "display" : "DAKUINAMARA"
  },
  {
    "code" : "5498",
    "display" : "DAKUINASAU"
  },
  {
    "code" : "8857",
    "display" : "DAKUINAVAKADREKETI"
  },
  {
    "code" : "5801",
    "display" : "DAKUIRA"
  },
  {
    "code" : "3531",
    "display" : "DAKUIRAVITAKI"
  },
  {
    "code" : "12847",
    "display" : "DAKUISAMOA"
  },
  {
    "code" : "4317",
    "display" : "DAKUISAWANA"
  },
  {
    "code" : "5361",
    "display" : "DAKUISELEI"
  },
  {
    "code" : "6335",
    "display" : "DAKUITABARAKI"
  },
  {
    "code" : "10172",
    "display" : "DAKUITOGA"
  },
  {
    "code" : "9926",
    "display" : "DAKUITOGA"
  },
  {
    "code" : "9917",
    "display" : "DAKUITUNU"
  },
  {
    "code" : "4088",
    "display" : "DAKUITUVANA"
  },
  {
    "code" : "11372",
    "display" : "DAKUIVAKALI"
  },
  {
    "code" : "11384",
    "display" : "DAKUIVAKALI"
  },
  {
    "code" : "5164",
    "display" : "DAKUIVATU"
  },
  {
    "code" : "3875",
    "display" : "DAKUIWAYA"
  },
  {
    "code" : "4684",
    "display" : "DAKULAWAKI"
  },
  {
    "code" : "281",
    "display" : "DAKUNA"
  },
  {
    "code" : "3068",
    "display" : "DAKUNAKIWAI"
  },
  {
    "code" : "11023",
    "display" : "DAKUNI"
  },
  {
    "code" : "8055",
    "display" : "DAKUNIBURE"
  },
  {
    "code" : "12006",
    "display" : "DAKUNIKAIOLOI"
  },
  {
    "code" : "3043",
    "display" : "DAKUNIKALOU"
  },
  {
    "code" : "6701",
    "display" : "DAKUNIKALOU"
  },
  {
    "code" : "10837",
    "display" : "DAKUNIKORO"
  },
  {
    "code" : "11877",
    "display" : "DAKUNIKORO"
  },
  {
    "code" : "2847",
    "display" : "DAKUNIKORO"
  },
  {
    "code" : "3947",
    "display" : "DAKUNIKORO"
  },
  {
    "code" : "10611",
    "display" : "DAKUNISAVA"
  },
  {
    "code" : "3793",
    "display" : "DAKUNITUBA"
  },
  {
    "code" : "3806",
    "display" : "DAKUNITUBA"
  },
  {
    "code" : "3838",
    "display" : "DAKUNITUBA"
  },
  {
    "code" : "2978",
    "display" : "DAKUNIVALE"
  },
  {
    "code" : "4703",
    "display" : "DAKUNIVALE"
  },
  {
    "code" : "5885",
    "display" : "DAKUNIVALE"
  },
  {
    "code" : "3915",
    "display" : "DAKUNIVANUA"
  },
  {
    "code" : "9098",
    "display" : "DAKUNIVANUA"
  },
  {
    "code" : "8952",
    "display" : "DAKUNIVATU"
  },
  {
    "code" : "7703",
    "display" : "DAKUVATU"
  },
  {
    "code" : "10037",
    "display" : "DALABOKA"
  },
  {
    "code" : "2815",
    "display" : "DALAU"
  },
  {
    "code" : "9980",
    "display" : "DALAVATANITI"
  },
  {
    "code" : "9620",
    "display" : "DALAVUNIKULKA"
  },
  {
    "code" : "5279",
    "display" : "DALISILA"
  },
  {
    "code" : "10246",
    "display" : "DALITAULEVU"
  },
  {
    "code" : "2091",
    "display" : "DALITUIMUA"
  },
  {
    "code" : "1291",
    "display" : "DALOMO"
  },
  {
    "code" : "1502",
    "display" : "DALOMO"
  },
  {
    "code" : "994",
    "display" : "DALOMO"
  },
  {
    "code" : "10077",
    "display" : "DAMA"
  },
  {
    "code" : "1969",
    "display" : "DAMA"
  },
  {
    "code" : "1189",
    "display" : "DAMU"
  },
  {
    "code" : "6016",
    "display" : "DAMULOMULO"
  },
  {
    "code" : "4598",
    "display" : "DAMUOVEA"
  },
  {
    "code" : "4679",
    "display" : "DAMURA"
  },
  {
    "code" : "2096",
    "display" : "DANA"
  },
  {
    "code" : "9842",
    "display" : "DANALEBA"
  },
  {
    "code" : "1013",
    "display" : "DANUKUTA"
  },
  {
    "code" : "12899",
    "display" : "DAOBA"
  },
  {
    "code" : "2760",
    "display" : "DAQOMO"
  },
  {
    "code" : "9534",
    "display" : "DARA"
  },
  {
    "code" : "849",
    "display" : "DARAKORATU"
  },
  {
    "code" : "10326",
    "display" : "DARASA"
  },
  {
    "code" : "1108",
    "display" : "DARATA"
  },
  {
    "code" : "475",
    "display" : "DARATA"
  },
  {
    "code" : "518",
    "display" : "DARATA"
  },
  {
    "code" : "68",
    "display" : "DARATA"
  },
  {
    "code" : "1199",
    "display" : "DARATALEVU"
  },
  {
    "code" : "1208",
    "display" : "DARATALEVU"
  },
  {
    "code" : "80",
    "display" : "DARATALEVU"
  },
  {
    "code" : "4969",
    "display" : "DARAWAU"
  },
  {
    "code" : "4721",
    "display" : "DAULAKA"
  },
  {
    "code" : "5038",
    "display" : "DAULAKEBA"
  },
  {
    "code" : "12110",
    "display" : "DAULEVU"
  },
  {
    "code" : "10968",
    "display" : "DAUMALABI"
  },
  {
    "code" : "4341",
    "display" : "DAUNASOMO"
  },
  {
    "code" : "5407",
    "display" : "DAUNASOMO"
  },
  {
    "code" : "10151",
    "display" : "DAUNAVATU"
  },
  {
    "code" : "5616",
    "display" : "DAUNAVATU"
  },
  {
    "code" : "4937",
    "display" : "DAUNIBAU"
  },
  {
    "code" : "6752",
    "display" : "DAUNIBUWAQA"
  },
  {
    "code" : "11089",
    "display" : "DAUNICAKAU"
  },
  {
    "code" : "6753",
    "display" : "DAUNIKOROVOU"
  },
  {
    "code" : "12114",
    "display" : "DAUNIKUVA"
  },
  {
    "code" : "6754",
    "display" : "DAUNINAIVISERE"
  },
  {
    "code" : "11446",
    "display" : "DAUNINAKELO"
  },
  {
    "code" : "6789",
    "display" : "DAUNINAQALI"
  },
  {
    "code" : "12792",
    "display" : "DAUNINAVATU"
  },
  {
    "code" : "6768",
    "display" : "DAUNINAVUREVURE"
  },
  {
    "code" : "11107",
    "display" : "DAUNIVUWAI"
  },
  {
    "code" : "10952",
    "display" : "DAURAVIRAVI"
  },
  {
    "code" : "9981",
    "display" : "DAUSIGA"
  },
  {
    "code" : "12271",
    "display" : "DAUSIGAWALU"
  },
  {
    "code" : "5617",
    "display" : "DAUVAKATURAGA"
  },
  {
    "code" : "1167",
    "display" : "DAVEKADRA"
  },
  {
    "code" : "9145",
    "display" : "DAVEKADRA"
  },
  {
    "code" : "10327",
    "display" : "DAVETA"
  },
  {
    "code" : "5146",
    "display" : "DAVETA"
  },
  {
    "code" : "11878",
    "display" : "DAVETALEVU"
  },
  {
    "code" : "3661",
    "display" : "DAVETALEVU"
  },
  {
    "code" : "6441",
    "display" : "DAVETALEVU"
  },
  {
    "code" : "10817",
    "display" : "DAVETAMUDU"
  },
  {
    "code" : "11905",
    "display" : "DAVETANIBULA"
  },
  {
    "code" : "11774",
    "display" : "DAVETANIIVI"
  },
  {
    "code" : "1391",
    "display" : "DAVIKO"
  },
  {
    "code" : "1672",
    "display" : "DAVIKO"
  },
  {
    "code" : "8170",
    "display" : "DAVIQELE"
  },
  {
    "code" : "6129",
    "display" : "DAVOAIRARA"
  },
  {
    "code" : "3184",
    "display" : "DAVUI"
  },
  {
    "code" : "6493",
    "display" : "DAVUI"
  },
  {
    "code" : "10893",
    "display" : "DAVUILEVU"
  },
  {
    "code" : "12538",
    "display" : "DAVUILEVU"
  },
  {
    "code" : "9076",
    "display" : "DAVUIVATU"
  },
  {
    "code" : "501",
    "display" : "DAVUKE"
  },
  {
    "code" : "2010",
    "display" : "DAVUKELEVU"
  },
  {
    "code" : "10714",
    "display" : "DAVUKENIMADRAI"
  },
  {
    "code" : "12007",
    "display" : "DAVUKENIMADRAI"
  },
  {
    "code" : "3860",
    "display" : "DAVUKENIMADRAI"
  },
  {
    "code" : "10163",
    "display" : "DAVULE"
  },
  {
    "code" : "9509",
    "display" : "DAVULE"
  },
  {
    "code" : "10485",
    "display" : "DAVURA"
  },
  {
    "code" : "1425",
    "display" : "DAVUTU"
  },
  {
    "code" : "2878",
    "display" : "DAWA"
  },
  {
    "code" : "7212",
    "display" : "DAWA"
  },
  {
    "code" : "4569",
    "display" : "DAWABUKA"
  },
  {
    "code" : "4077",
    "display" : "DAWACAGO"
  },
  {
    "code" : "2006",
    "display" : "DAWACUMU"
  },
  {
    "code" : "5507",
    "display" : "DAWADAIGA"
  },
  {
    "code" : "9002",
    "display" : "DAWADIGO"
  },
  {
    "code" : "9014",
    "display" : "DAWADIGO"
  },
  {
    "code" : "4990",
    "display" : "DAWADUGU"
  },
  {
    "code" : "5105",
    "display" : "DAWADUGU"
  },
  {
    "code" : "2668",
    "display" : "DAWAEGA"
  },
  {
    "code" : "6574",
    "display" : "DAWAIRAVU"
  },
  {
    "code" : "2730",
    "display" : "DAWAKADRAGI"
  },
  {
    "code" : "5536",
    "display" : "DAWAKEI"
  },
  {
    "code" : "4773",
    "display" : "DAWAKORONI"
  },
  {
    "code" : "3072",
    "display" : "DAWAKULI"
  },
  {
    "code" : "5046",
    "display" : "DAWALA"
  },
  {
    "code" : "3082",
    "display" : "DAWALEKA"
  },
  {
    "code" : "2530",
    "display" : "DAWALOA"
  },
  {
    "code" : "12711",
    "display" : "DAWALOSI"
  },
  {
    "code" : "5175",
    "display" : "DAWALUTU"
  },
  {
    "code" : "1357",
    "display" : "DAWAMOLI"
  },
  {
    "code" : "6176",
    "display" : "DAWAMONA"
  },
  {
    "code" : "2705",
    "display" : "DAWANA"
  },
  {
    "code" : "2694",
    "display" : "DAWANAISAWANA"
  },
  {
    "code" : "2695",
    "display" : "DAWANAIVANUA"
  },
  {
    "code" : "5037",
    "display" : "DAWANIKINI"
  },
  {
    "code" : "9892",
    "display" : "DAWARAWA"
  },
  {
    "code" : "12630",
    "display" : "DAWASAMU"
  },
  {
    "code" : "3053",
    "display" : "DAWASAMU"
  },
  {
    "code" : "7488",
    "display" : "DAWASAMU"
  },
  {
    "code" : "8512",
    "display" : "DAWASAMU"
  },
  {
    "code" : "11579",
    "display" : "DAWAU"
  },
  {
    "code" : "11869",
    "display" : "DAWAU"
  },
  {
    "code" : "6194",
    "display" : "DAWAUTO"
  },
  {
    "code" : "1399",
    "display" : "DAWAVA"
  },
  {
    "code" : "1620",
    "display" : "DAWAVATU"
  },
  {
    "code" : "10335",
    "display" : "DEBEDEBELAKI"
  },
  {
    "code" : "2906",
    "display" : "DELA"
  },
  {
    "code" : "609",
    "display" : "DELABIA"
  },
  {
    "code" : "9266",
    "display" : "DELADELA"
  },
  {
    "code" : "4695",
    "display" : "DELADRANU"
  },
  {
    "code" : "4696",
    "display" : "DELADRANU"
  },
  {
    "code" : "12799",
    "display" : "DELADUA"
  },
  {
    "code" : "4838",
    "display" : "DELAI"
  },
  {
    "code" : "4858",
    "display" : "DELAI"
  },
  {
    "code" : "5500",
    "display" : "DELAI"
  },
  {
    "code" : "6974",
    "display" : "DELAI"
  },
  {
    "code" : "7264",
    "display" : "DELAI"
  },
  {
    "code" : "7657",
    "display" : "DELAI"
  },
  {
    "code" : "9617",
    "display" : "DELAI"
  },
  {
    "code" : "9816",
    "display" : "DELAI"
  },
  {
    "code" : "9832",
    "display" : "DELAI"
  },
  {
    "code" : "9710",
    "display" : "DELAIBEQA"
  },
  {
    "code" : "9729",
    "display" : "DELAIBEQA"
  },
  {
    "code" : "9820",
    "display" : "DELAIBEQA"
  },
  {
    "code" : "9827",
    "display" : "DELAIBEQA"
  },
  {
    "code" : "9864",
    "display" : "DELAIBEQA"
  },
  {
    "code" : "3285",
    "display" : "DELAIBUKELEVU"
  },
  {
    "code" : "3490",
    "display" : "DELAIBUTUKORO"
  },
  {
    "code" : "12075",
    "display" : "DELAIDAKU(VALELEVU)"
  },
  {
    "code" : "7708",
    "display" : "DELAIDIRIDIRI"
  },
  {
    "code" : "12923",
    "display" : "DELAIDRAU"
  },
  {
    "code" : "4957",
    "display" : "DELAIGAU"
  },
  {
    "code" : "3695",
    "display" : "DELAIKALOKALO"
  },
  {
    "code" : "12464",
    "display" : "DELAIKAVUKAVU"
  },
  {
    "code" : "5293",
    "display" : "DELAIKUBULAU"
  },
  {
    "code" : "6897",
    "display" : "DELAIKUVUKUVU"
  },
  {
    "code" : "11318",
    "display" : "DELAILAGI"
  },
  {
    "code" : "1266",
    "display" : "DELAILAGI"
  },
  {
    "code" : "2236",
    "display" : "DELAIMA(QOTA)"
  },
  {
    "code" : "2167",
    "display" : "DELAIMAGO"
  },
  {
    "code" : "4841",
    "display" : "DELAIMAROICAKE"
  },
  {
    "code" : "4839",
    "display" : "DELAIMAROIWAI"
  },
  {
    "code" : "7300",
    "display" : "DELAINABU"
  },
  {
    "code" : "7876",
    "display" : "DELAINACAU"
  },
  {
    "code" : "5816",
    "display" : "DELAINADI"
  },
  {
    "code" : "10638",
    "display" : "DELAINAKARAWA"
  },
  {
    "code" : "4212",
    "display" : "DELAINAKEVA"
  },
  {
    "code" : "11540",
    "display" : "DELAINANANU"
  },
  {
    "code" : "11532",
    "display" : "DELAINANANU(KAI KUKU)"
  },
  {
    "code" : "12014",
    "display" : "DELAINANIU"
  },
  {
    "code" : "3600",
    "display" : "DELAINARONA"
  },
  {
    "code" : "5225",
    "display" : "DELAINAVAU"
  },
  {
    "code" : "10243",
    "display" : "DELAINONO"
  },
  {
    "code" : "9478",
    "display" : "DELAINUBU"
  },
  {
    "code" : "2418",
    "display" : "DELAIONE"
  },
  {
    "code" : "10223",
    "display" : "DELAISONI"
  },
  {
    "code" : "10287",
    "display" : "DELAISONI"
  },
  {
    "code" : "6788",
    "display" : "DELAITAI"
  },
  {
    "code" : "10082",
    "display" : "DELAITALO"
  },
  {
    "code" : "7158",
    "display" : "DELAITUNUMA"
  },
  {
    "code" : "7419",
    "display" : "DELAIVALEVOU"
  },
  {
    "code" : "12284",
    "display" : "DELAIVATU"
  },
  {
    "code" : "12777",
    "display" : "DELAIVATUKALU"
  },
  {
    "code" : "7024",
    "display" : "DELAIVEIVICO"
  },
  {
    "code" : "11442",
    "display" : "DELAIVITI"
  },
  {
    "code" : "7379",
    "display" : "DELAIWAIGA"
  },
  {
    "code" : "4060",
    "display" : "DELAIWAWA"
  },
  {
    "code" : "5230",
    "display" : "DELALAVE"
  },
  {
    "code" : "12406",
    "display" : "DELANA"
  },
  {
    "code" : "2802",
    "display" : "DELANA"
  },
  {
    "code" : "6322",
    "display" : "DELANA"
  },
  {
    "code" : "7367",
    "display" : "DELANA"
  },
  {
    "code" : "7416",
    "display" : "DELANA"
  },
  {
    "code" : "7470",
    "display" : "DELANA"
  },
  {
    "code" : "7862",
    "display" : "DELANASAMA"
  },
  {
    "code" : "4704",
    "display" : "DELANIKORO"
  },
  {
    "code" : "4787",
    "display" : "DELANIKORO"
  },
  {
    "code" : "4826",
    "display" : "DELANIKORO"
  },
  {
    "code" : "4475",
    "display" : "DELANIVATU"
  },
  {
    "code" : "10265",
    "display" : "DELARAIWAQA"
  },
  {
    "code" : "179",
    "display" : "DELAVATU"
  },
  {
    "code" : "9870",
    "display" : "DELAVEISAMA"
  },
  {
    "code" : "4603",
    "display" : "DELAWAIVIA"
  },
  {
    "code" : "257",
    "display" : "DELE"
  },
  {
    "code" : "8954",
    "display" : "DELEDELE"
  },
  {
    "code" : "9228",
    "display" : "DELEDELE"
  },
  {
    "code" : "9263",
    "display" : "DELEDELE"
  },
  {
    "code" : "1214",
    "display" : "DELEVATU"
  },
  {
    "code" : "714",
    "display" : "DENAWINI"
  },
  {
    "code" : "520",
    "display" : "DENIWINI"
  },
  {
    "code" : "4022",
    "display" : "DERE"
  },
  {
    "code" : "7172",
    "display" : "DERE"
  },
  {
    "code" : "7427",
    "display" : "DERE"
  },
  {
    "code" : "10293",
    "display" : "DERIKIA"
  },
  {
    "code" : "5868",
    "display" : "DEVO"
  },
  {
    "code" : "12179",
    "display" : "DEVODEVO"
  },
  {
    "code" : "12831",
    "display" : "DEVODEVO"
  },
  {
    "code" : "12944",
    "display" : "DEVODEVO"
  },
  {
    "code" : "7904",
    "display" : "DEVODEVO"
  },
  {
    "code" : "6538",
    "display" : "DEVOIYALIYALI"
  },
  {
    "code" : "8596",
    "display" : "DEVONAVOLE"
  },
  {
    "code" : "9873",
    "display" : "DEVOSALIA"
  },
  {
    "code" : "11945",
    "display" : "DEWALA"
  },
  {
    "code" : "2856",
    "display" : "DEWALA"
  },
  {
    "code" : "5471",
    "display" : "DEWALA"
  },
  {
    "code" : "8895",
    "display" : "DEWALA"
  },
  {
    "code" : "9807",
    "display" : "DEWALA"
  },
  {
    "code" : "7160",
    "display" : "DIDI"
  },
  {
    "code" : "1519",
    "display" : "DIGARU"
  },
  {
    "code" : "1528",
    "display" : "DIGARU"
  },
  {
    "code" : "699",
    "display" : "DIGIDIGI"
  },
  {
    "code" : "803",
    "display" : "DIGIO"
  },
  {
    "code" : "6336",
    "display" : "DILAU"
  },
  {
    "code" : "2272",
    "display" : "DILIKAMOU"
  },
  {
    "code" : "3299",
    "display" : "DILIKAMOU"
  },
  {
    "code" : "473",
    "display" : "DIRIMA"
  },
  {
    "code" : "2627",
    "display" : "DOBULEVU"
  },
  {
    "code" : "1575",
    "display" : "DOGOMOTU"
  },
  {
    "code" : "4442",
    "display" : "DOGORAVA"
  },
  {
    "code" : "1556",
    "display" : "DOIDOI"
  },
  {
    "code" : "4832",
    "display" : "DOKADAMUNI"
  },
  {
    "code" : "12166",
    "display" : "DOKAMAKITA"
  },
  {
    "code" : "3554",
    "display" : "DOKANA"
  },
  {
    "code" : "6833",
    "display" : "DOKANA"
  },
  {
    "code" : "6108",
    "display" : "DOKANAISUVA"
  },
  {
    "code" : "2479",
    "display" : "DOKANIU"
  },
  {
    "code" : "3013",
    "display" : "DOKANIVALE"
  },
  {
    "code" : "5354",
    "display" : "DOLEA"
  },
  {
    "code" : "5929",
    "display" : "DOLODOLOVATU"
  },
  {
    "code" : "7748",
    "display" : "DOLOKAVU"
  },
  {
    "code" : "3232",
    "display" : "DOMOKALAVO"
  },
  {
    "code" : "6417",
    "display" : "DOMONIMATA"
  },
  {
    "code" : "12613",
    "display" : "DOMONISAVU"
  },
  {
    "code" : "2505",
    "display" : "DOMONISAVU"
  },
  {
    "code" : "5980",
    "display" : "DOMONISAVU"
  },
  {
    "code" : "5946",
    "display" : "DOMONITEVO"
  },
  {
    "code" : "5890",
    "display" : "DOMONIWAI"
  },
  {
    "code" : "6201",
    "display" : "DOMONIWAI"
  },
  {
    "code" : "9829",
    "display" : "DONUMAIBULU"
  },
  {
    "code" : "11246",
    "display" : "DOVIA"
  },
  {
    "code" : "2248",
    "display" : "DRAGA"
  },
  {
    "code" : "11545",
    "display" : "DRAGENA"
  },
  {
    "code" : "2898",
    "display" : "DRAI"
  },
  {
    "code" : "4661",
    "display" : "DRAIBA"
  },
  {
    "code" : "4971",
    "display" : "DRAIBA"
  },
  {
    "code" : "2348",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "2949",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "8803",
    "display" : "DRALA"
  },
  {
    "code" : "4031",
    "display" : "DRALAKAKA"
  },
  {
    "code" : "1790",
    "display" : "DRAMA"
  },
  {
    "code" : "2544",
    "display" : "DRAMEA"
  },
  {
    "code" : "2710",
    "display" : "DRAMEA"
  },
  {
    "code" : "5973",
    "display" : "DRAMEA"
  },
  {
    "code" : "6285",
    "display" : "DRAMEAQ"
  },
  {
    "code" : "3180",
    "display" : "DRANICO"
  },
  {
    "code" : "7040",
    "display" : "DRANIDURU"
  },
  {
    "code" : "709",
    "display" : "DRANIKABA"
  },
  {
    "code" : "12597",
    "display" : "DRANIKAU"
  },
  {
    "code" : "4904",
    "display" : "DRANIKAU"
  },
  {
    "code" : "10123",
    "display" : "DRANIWAVUDI"
  },
  {
    "code" : "2131",
    "display" : "DRANO"
  },
  {
    "code" : "2907",
    "display" : "DRANO"
  },
  {
    "code" : "5280",
    "display" : "DRANO"
  },
  {
    "code" : "6000",
    "display" : "DRANO"
  },
  {
    "code" : "6072",
    "display" : "DRANO"
  },
  {
    "code" : "6212",
    "display" : "DRANO"
  },
  {
    "code" : "6234",
    "display" : "DRANO"
  },
  {
    "code" : "6388",
    "display" : "DRANO"
  },
  {
    "code" : "8019",
    "display" : "DRANO"
  },
  {
    "code" : "5916",
    "display" : "DRANOKAIKULA"
  },
  {
    "code" : "11912",
    "display" : "DRANU"
  },
  {
    "code" : "12652",
    "display" : "DRANU"
  },
  {
    "code" : "5537",
    "display" : "DRANU"
  },
  {
    "code" : "5566",
    "display" : "DRANU"
  },
  {
    "code" : "9955",
    "display" : "DRANU"
  },
  {
    "code" : "5548",
    "display" : "DRANUDRANU"
  },
  {
    "code" : "9358",
    "display" : "DRANUKULA"
  },
  {
    "code" : "9584",
    "display" : "DRANUKULA"
  },
  {
    "code" : "3460",
    "display" : "DRAQALI"
  },
  {
    "code" : "8899",
    "display" : "DRAQARA"
  },
  {
    "code" : "7180",
    "display" : "DRATOKAYA"
  },
  {
    "code" : "10603",
    "display" : "DRAUGASAU"
  },
  {
    "code" : "12856",
    "display" : "DRAUKORO"
  },
  {
    "code" : "7537",
    "display" : "DRAUKOSOVA"
  },
  {
    "code" : "7639",
    "display" : "DRAULEBO"
  },
  {
    "code" : "10471",
    "display" : "DRAUMAKITA"
  },
  {
    "code" : "10592",
    "display" : "DRAUMAKITA"
  },
  {
    "code" : "742",
    "display" : "DRAUNAIO"
  },
  {
    "code" : "10331",
    "display" : "DRAUNAKULA"
  },
  {
    "code" : "7830",
    "display" : "DRAUNIDAKUA"
  },
  {
    "code" : "12240",
    "display" : "DRAUNIKAU"
  },
  {
    "code" : "12246",
    "display" : "DRAUNIKAU"
  },
  {
    "code" : "4806",
    "display" : "DRAUNIKAU"
  },
  {
    "code" : "11778",
    "display" : "DRAUNIMABA"
  },
  {
    "code" : "12342",
    "display" : "DRAUNIMAKITA"
  },
  {
    "code" : "525",
    "display" : "DRAUNIMASI"
  },
  {
    "code" : "12838",
    "display" : "DRAUNIVAU"
  },
  {
    "code" : "12602",
    "display" : "DRAUTALE"
  },
  {
    "code" : "7298",
    "display" : "DRAVEI"
  },
  {
    "code" : "9876",
    "display" : "DRAVIDAMU"
  },
  {
    "code" : "11646",
    "display" : "DRAVO"
  },
  {
    "code" : "3509",
    "display" : "DRAVUKAVASA"
  },
  {
    "code" : "3865",
    "display" : "DRAVUNI"
  },
  {
    "code" : "5016",
    "display" : "DRAVUNI"
  },
  {
    "code" : "5097",
    "display" : "DRAVUNI"
  },
  {
    "code" : "6832",
    "display" : "DRAVUNI"
  },
  {
    "code" : "8656",
    "display" : "DRAVUNI"
  },
  {
    "code" : "457",
    "display" : "DRAVUWALU"
  },
  {
    "code" : "4685",
    "display" : "DRAVUWALU"
  },
  {
    "code" : "5394",
    "display" : "DRAVUWALU"
  },
  {
    "code" : "5401",
    "display" : "DRAVUWALU"
  },
  {
    "code" : "1611",
    "display" : "DREDREAVUAKA"
  },
  {
    "code" : "12065",
    "display" : "DREDRESILA"
  },
  {
    "code" : "3114",
    "display" : "DREKA"
  },
  {
    "code" : "6634",
    "display" : "DREKABULU"
  },
  {
    "code" : "6034",
    "display" : "DREKADREKA"
  },
  {
    "code" : "6491",
    "display" : "DREKADREKADAMU"
  },
  {
    "code" : "3238",
    "display" : "DREKASIKA"
  },
  {
    "code" : "1919",
    "display" : "DREKEDAMU"
  },
  {
    "code" : "7430",
    "display" : "DREKEDREKE"
  },
  {
    "code" : "10940",
    "display" : "DREKENA"
  },
  {
    "code" : "4045",
    "display" : "DREKENISAVA"
  },
  {
    "code" : "4958",
    "display" : "DREKENIVANUA"
  },
  {
    "code" : "12066",
    "display" : "DREKENIWAI"
  },
  {
    "code" : "12648",
    "display" : "DREKENIWAI"
  },
  {
    "code" : "7236",
    "display" : "DREKENIWAI"
  },
  {
    "code" : "7288",
    "display" : "DREKENIWAI"
  },
  {
    "code" : "7754",
    "display" : "DREKENIWAI"
  },
  {
    "code" : "9911",
    "display" : "DREKENIWAI"
  },
  {
    "code" : "10207",
    "display" : "DREKETI"
  },
  {
    "code" : "12917",
    "display" : "DREKETI"
  },
  {
    "code" : "1706",
    "display" : "DREKETI"
  },
  {
    "code" : "1882",
    "display" : "DREKETI"
  },
  {
    "code" : "2650",
    "display" : "DREKETI"
  },
  {
    "code" : "2747",
    "display" : "DREKETI"
  },
  {
    "code" : "2870",
    "display" : "DREKETI"
  },
  {
    "code" : "5101",
    "display" : "DREKETI"
  },
  {
    "code" : "7385",
    "display" : "DREKETI"
  },
  {
    "code" : "7807",
    "display" : "DREKETI"
  },
  {
    "code" : "9213",
    "display" : "DREKETI"
  },
  {
    "code" : "9251",
    "display" : "DREKETI"
  },
  {
    "code" : "9420",
    "display" : "DREKETI"
  },
  {
    "code" : "9524",
    "display" : "DREKETI"
  },
  {
    "code" : "9824",
    "display" : "DREKETI"
  },
  {
    "code" : "11242",
    "display" : "DREKETI (KAI DREKETI)"
  },
  {
    "code" : "5921",
    "display" : "DREUDREU"
  },
  {
    "code" : "6674",
    "display" : "DREVA"
  },
  {
    "code" : "7495",
    "display" : "DREVEKAI"
  },
  {
    "code" : "8670",
    "display" : "DRIGIEULU"
  },
  {
    "code" : "8802",
    "display" : "DRIGIEULU"
  },
  {
    "code" : "8481",
    "display" : "DRILI"
  },
  {
    "code" : "428",
    "display" : "DRIODRIO"
  },
  {
    "code" : "8671",
    "display" : "DRIODRIO"
  },
  {
    "code" : "1605",
    "display" : "DRITISORI"
  },
  {
    "code" : "7956",
    "display" : "DRIVIDAMU"
  },
  {
    "code" : "1239",
    "display" : "DROLA"
  },
  {
    "code" : "1245",
    "display" : "DROMUDROMU"
  },
  {
    "code" : "5098",
    "display" : "DROMUDROMU"
  },
  {
    "code" : "9400",
    "display" : "DROMUKINAVULA"
  },
  {
    "code" : "3677",
    "display" : "DRONA"
  },
  {
    "code" : "8112",
    "display" : "DRONU"
  },
  {
    "code" : "7188",
    "display" : "DRUDRUVAKAMO"
  },
  {
    "code" : "1278",
    "display" : "DRUIDRUI"
  },
  {
    "code" : "12956",
    "display" : "DRUIDRUI"
  },
  {
    "code" : "11412",
    "display" : "DRUKUVAKATINI"
  },
  {
    "code" : "6871",
    "display" : "DRUKUYA"
  },
  {
    "code" : "7700",
    "display" : "DRUKUYA"
  },
  {
    "code" : "11147",
    "display" : "DRUWARA"
  },
  {
    "code" : "704",
    "display" : "DUA"
  },
  {
    "code" : "8544",
    "display" : "DUA"
  },
  {
    "code" : "809",
    "display" : "DUAIRA"
  },
  {
    "code" : "807",
    "display" : "DUAIYATA"
  },
  {
    "code" : "8203",
    "display" : "DUANASALI"
  },
  {
    "code" : "12757",
    "display" : "DUATASAU"
  },
  {
    "code" : "12520",
    "display" : "DUATUA"
  },
  {
    "code" : "12870",
    "display" : "DUBAWALU"
  },
  {
    "code" : "2525",
    "display" : "DUBULEVU"
  },
  {
    "code" : "6621",
    "display" : "DUGUDUGUBOKOLA"
  },
  {
    "code" : "1184",
    "display" : "DUGUIVALU"
  },
  {
    "code" : "2500",
    "display" : "DUGUIVALU"
  },
  {
    "code" : "8553",
    "display" : "DUGUIVALU"
  },
  {
    "code" : "977",
    "display" : "DUGULUTU"
  },
  {
    "code" : "3286",
    "display" : "DUGUSOLO"
  },
  {
    "code" : "6629",
    "display" : "DUGUYAQONA"
  },
  {
    "code" : "8472",
    "display" : "DUISAVUSAVU"
  },
  {
    "code" : "12996",
    "display" : "DUKUQELEQELE"
  },
  {
    "code" : "12997",
    "display" : "DUKUQELEQELE"
  },
  {
    "code" : "8561",
    "display" : "DUKUQELEQELE"
  },
  {
    "code" : "2550",
    "display" : "DULEDUGUA"
  },
  {
    "code" : "5959",
    "display" : "DULUABETE"
  },
  {
    "code" : "6478",
    "display" : "DULUKONAVATU"
  },
  {
    "code" : "402",
    "display" : "DUNADRAVO"
  },
  {
    "code" : "3074",
    "display" : "DURUBALABALA"
  },
  {
    "code" : "3398",
    "display" : "DURUBALABALA"
  },
  {
    "code" : "4644",
    "display" : "DURUCOKO"
  },
  {
    "code" : "6844",
    "display" : "DURUCOKO"
  },
  {
    "code" : "820",
    "display" : "DURUKUNA"
  },
  {
    "code" : "9632",
    "display" : "DURUKUNA"
  },
  {
    "code" : "8558",
    "display" : "DURUTAMATA"
  },
  {
    "code" : "8679",
    "display" : "DURUTAMATA"
  },
  {
    "code" : "531",
    "display" : "DURUTAQA"
  },
  {
    "code" : "2602",
    "display" : "DURUVANA"
  },
  {
    "code" : "11980",
    "display" : "DUVAGA"
  },
  {
    "code" : "4492",
    "display" : "DUVAGA"
  },
  {
    "code" : "5577",
    "display" : "DUVAGA"
  },
  {
    "code" : "10370",
    "display" : "DUVUDUVU"
  },
  {
    "code" : "10384",
    "display" : "DUVUDUVU"
  },
  {
    "code" : "10413",
    "display" : "DUVUDUVU"
  },
  {
    "code" : "10430",
    "display" : "DUVUDUVU"
  },
  {
    "code" : "10444",
    "display" : "DUVUDUVU"
  },
  {
    "code" : "4177",
    "display" : "EBALAILAI"
  },
  {
    "code" : "4175",
    "display" : "EBALEVU"
  },
  {
    "code" : "601",
    "display" : "EBUTO"
  },
  {
    "code" : "8303",
    "display" : "EBUTO"
  },
  {
    "code" : "10580",
    "display" : "ECIWA"
  },
  {
    "code" : "10694",
    "display" : "ECIWA"
  },
  {
    "code" : "694",
    "display" : "EDRONU"
  },
  {
    "code" : "8363",
    "display" : "EDRONU"
  },
  {
    "code" : "11207",
    "display" : "EKUBU"
  },
  {
    "code" : "8436",
    "display" : "EKUBU"
  },
  {
    "code" : "9555",
    "display" : "EKUBU"
  },
  {
    "code" : "9605",
    "display" : "EKUBU"
  },
  {
    "code" : "9815",
    "display" : "EKUBU"
  },
  {
    "code" : "1038",
    "display" : "ELAULAU"
  },
  {
    "code" : "8358",
    "display" : "ELOTO"
  },
  {
    "code" : "2378",
    "display" : "ELUWA"
  },
  {
    "code" : "302",
    "display" : "EMALU"
  },
  {
    "code" : "556",
    "display" : "EMALU"
  },
  {
    "code" : "8476",
    "display" : "EMALU"
  },
  {
    "code" : "11251",
    "display" : "EMALU (KAI NOIMALU)"
  },
  {
    "code" : "8367",
    "display" : "EMALUMALU"
  },
  {
    "code" : "1197",
    "display" : "EMASAGA"
  },
  {
    "code" : "210",
    "display" : "EMUA"
  },
  {
    "code" : "24",
    "display" : "EMUA"
  },
  {
    "code" : "415",
    "display" : "EMUA"
  },
  {
    "code" : "779",
    "display" : "EMUA"
  },
  {
    "code" : "980",
    "display" : "ENELO"
  },
  {
    "code" : "8137",
    "display" : "ERENALAYA"
  },
  {
    "code" : "511",
    "display" : "ERENU"
  },
  {
    "code" : "1689",
    "display" : "ESIVOU"
  },
  {
    "code" : "1865",
    "display" : "ESIVOU"
  },
  {
    "code" : "4136",
    "display" : "FOLO"
  },
  {
    "code" : "8657",
    "display" : "FUSUVATU"
  },
  {
    "code" : "1178",
    "display" : "GADELE"
  },
  {
    "code" : "926",
    "display" : "GAGA"
  },
  {
    "code" : "5182",
    "display" : "GALOA"
  },
  {
    "code" : "539",
    "display" : "GALOA"
  },
  {
    "code" : "5654",
    "display" : "GALOA"
  },
  {
    "code" : "9887",
    "display" : "GALU"
  },
  {
    "code" : "7164",
    "display" : "GALUNATOA"
  },
  {
    "code" : "2339",
    "display" : "GANIVATU"
  },
  {
    "code" : "2207",
    "display" : "GASAU"
  },
  {
    "code" : "3948",
    "display" : "GASAUBARA"
  },
  {
    "code" : "679",
    "display" : "GASAUSE"
  },
  {
    "code" : "7122",
    "display" : "GASELE"
  },
  {
    "code" : "7406",
    "display" : "GASELE"
  },
  {
    "code" : "4935",
    "display" : "GAU"
  },
  {
    "code" : "8868",
    "display" : "GAU"
  },
  {
    "code" : "11864",
    "display" : "GAUGAU"
  },
  {
    "code" : "3967",
    "display" : "GAUNA"
  },
  {
    "code" : "889",
    "display" : "GIVIA"
  },
  {
    "code" : "12788",
    "display" : "GONEBATI"
  },
  {
    "code" : "5004",
    "display" : "GONEBATI"
  },
  {
    "code" : "10058",
    "display" : "GOVIYAWA"
  },
  {
    "code" : "8314",
    "display" : "GUDRUNALIWALIWA"
  },
  {
    "code" : "5202",
    "display" : "GUDUVAU"
  },
  {
    "code" : "10455",
    "display" : "GUNUVAKATINI"
  },
  {
    "code" : "1237",
    "display" : "GUSUNIKALU"
  },
  {
    "code" : "8788",
    "display" : "GUSUVARORO"
  },
  {
    "code" : "4459",
    "display" : "HA'APAI"
  },
  {
    "code" : "686",
    "display" : "ILOVARAVARA"
  },
  {
    "code" : "8672",
    "display" : "ITAVA"
  },
  {
    "code" : "3969",
    "display" : "JAFAU"
  },
  {
    "code" : "4080",
    "display" : "JAFAU"
  },
  {
    "code" : "4163",
    "display" : "JAFAU"
  },
  {
    "code" : "4199",
    "display" : "JIRO"
  },
  {
    "code" : "4078",
    "display" : "JIROLEVU"
  },
  {
    "code" : "8301",
    "display" : "KABA"
  },
  {
    "code" : "9849",
    "display" : "KABA"
  },
  {
    "code" : "636",
    "display" : "KABALO"
  },
  {
    "code" : "5336",
    "display" : "KABARA"
  },
  {
    "code" : "5099",
    "display" : "KABE"
  },
  {
    "code" : "610",
    "display" : "KABEOKIRA"
  },
  {
    "code" : "3343",
    "display" : "KABITI"
  },
  {
    "code" : "12685",
    "display" : "KACIKACI"
  },
  {
    "code" : "2117",
    "display" : "KACUTA"
  },
  {
    "code" : "6644",
    "display" : "KADAKADAIVUAKA"
  },
  {
    "code" : "10183",
    "display" : "KADAVU"
  },
  {
    "code" : "5812",
    "display" : "KADAVU"
  },
  {
    "code" : "8304",
    "display" : "KADAWA"
  },
  {
    "code" : "1678",
    "display" : "KADE"
  },
  {
    "code" : "8790",
    "display" : "KADE"
  },
  {
    "code" : "2654",
    "display" : "KADI"
  },
  {
    "code" : "7885",
    "display" : "KAI DRIVIDAMU"
  },
  {
    "code" : "10726",
    "display" : "KAI LOMAINASAU"
  },
  {
    "code" : "660",
    "display" : "KAI NAWAKA"
  },
  {
    "code" : "7053",
    "display" : "KAIBURE"
  },
  {
    "code" : "12176",
    "display" : "KAIMUA"
  },
  {
    "code" : "11033",
    "display" : "KAINAGOLE"
  },
  {
    "code" : "12755",
    "display" : "KAIRAKABO"
  },
  {
    "code" : "10586",
    "display" : "KAISALA"
  },
  {
    "code" : "4251",
    "display" : "KAIWA"
  },
  {
    "code" : "9218",
    "display" : "KAKA"
  },
  {
    "code" : "6256",
    "display" : "KALAKALA"
  },
  {
    "code" : "2902",
    "display" : "KAMA"
  },
  {
    "code" : "5762",
    "display" : "KAMA"
  },
  {
    "code" : "12369",
    "display" : "KAMARUSI"
  },
  {
    "code" : "8622",
    "display" : "KANA"
  },
  {
    "code" : "7028",
    "display" : "KANANAKAI"
  },
  {
    "code" : "9405",
    "display" : "KANAWA"
  },
  {
    "code" : "9209",
    "display" : "KANISESE"
  },
  {
    "code" : "255",
    "display" : "KARAWA"
  },
  {
    "code" : "351",
    "display" : "KARAWA"
  },
  {
    "code" : "10014",
    "display" : "KAROKA"
  },
  {
    "code" : "12668",
    "display" : "KASAVU"
  },
  {
    "code" : "5063",
    "display" : "KASAVU"
  },
  {
    "code" : "450",
    "display" : "KASIBALE"
  },
  {
    "code" : "4698",
    "display" : "KASIKASI"
  },
  {
    "code" : "4699",
    "display" : "KASIKASI"
  },
  {
    "code" : "5438",
    "display" : "KASODOLOU"
  },
  {
    "code" : "5439",
    "display" : "KASOVESI"
  },
  {
    "code" : "4114",
    "display" : "KATOKA"
  },
  {
    "code" : "4912",
    "display" : "KATUBALEVU (KAI VIWA"
  },
  {
    "code" : "6378",
    "display" : "KAUKAUNIBEKA"
  },
  {
    "code" : "10858",
    "display" : "KAUNA"
  },
  {
    "code" : "6649",
    "display" : "KAUNIREWA"
  },
  {
    "code" : "10972",
    "display" : "KAUVALA"
  },
  {
    "code" : "1150",
    "display" : "KAUYALI"
  },
  {
    "code" : "1490",
    "display" : "KAVAGA"
  },
  {
    "code" : "5745",
    "display" : "KAVEWA"
  },
  {
    "code" : "3580",
    "display" : "KAVIKA"
  },
  {
    "code" : "3586",
    "display" : "KAVIKA"
  },
  {
    "code" : "3546",
    "display" : "KAVIKATA"
  },
  {
    "code" : "6553",
    "display" : "KAVUGALEI"
  },
  {
    "code" : "10022",
    "display" : "KAVULA"
  },
  {
    "code" : "10132",
    "display" : "KAVULA"
  },
  {
    "code" : "10161",
    "display" : "KAVULA"
  },
  {
    "code" : "2060",
    "display" : "KAVULA"
  },
  {
    "code" : "5475",
    "display" : "KAVULA"
  },
  {
    "code" : "8152",
    "display" : "KAVULEI"
  },
  {
    "code" : "5922",
    "display" : "KAVURUYAGA"
  },
  {
    "code" : "6",
    "display" : "KAVUWA"
  },
  {
    "code" : "131",
    "display" : "KAWA"
  },
  {
    "code" : "11126",
    "display" : "KAWABU"
  },
  {
    "code" : "2943",
    "display" : "KAWACA"
  },
  {
    "code" : "5992",
    "display" : "KAWACI"
  },
  {
    "code" : "11214",
    "display" : "KAWAIRA"
  },
  {
    "code" : "12511",
    "display" : "KAWAIRALUVE"
  },
  {
    "code" : "10084",
    "display" : "KAWAIVUNIVALU"
  },
  {
    "code" : "6351",
    "display" : "KAWAKAWADOGO"
  },
  {
    "code" : "6607",
    "display" : "KAWAKAWADOGO"
  },
  {
    "code" : "6494",
    "display" : "KAWAKAWANIU"
  },
  {
    "code" : "9684",
    "display" : "KAWAKAWAVESI"
  },
  {
    "code" : "8902",
    "display" : "KAWALEVU"
  },
  {
    "code" : "8918",
    "display" : "KAWALEVU"
  },
  {
    "code" : "6481",
    "display" : "KAWARI"
  },
  {
    "code" : "8135",
    "display" : "KAYA"
  },
  {
    "code" : "1200",
    "display" : "KAYAKAYA"
  },
  {
    "code" : "6645",
    "display" : "KEDEIRA"
  },
  {
    "code" : "6397",
    "display" : "KEDEKEDE"
  },
  {
    "code" : "4093",
    "display" : "KELEASUVI"
  },
  {
    "code" : "12380",
    "display" : "KELIA"
  },
  {
    "code" : "7078",
    "display" : "KELIA"
  },
  {
    "code" : "10201",
    "display" : "KELIKINAWAI"
  },
  {
    "code" : "4046",
    "display" : "KELOA"
  },
  {
    "code" : "6379",
    "display" : "KESA"
  },
  {
    "code" : "5010",
    "display" : "KESE"
  },
  {
    "code" : "4681",
    "display" : "KESU"
  },
  {
    "code" : "2766",
    "display" : "KETEI"
  },
  {
    "code" : "2821",
    "display" : "KETEI"
  },
  {
    "code" : "3679",
    "display" : "KETEI"
  },
  {
    "code" : "11263",
    "display" : "KETEIBEQA"
  },
  {
    "code" : "1168",
    "display" : "KETEKETE"
  },
  {
    "code" : "1050",
    "display" : "KETEKOVOKI"
  },
  {
    "code" : "121",
    "display" : "KETENARATU"
  },
  {
    "code" : "1073",
    "display" : "KETENASAU"
  },
  {
    "code" : "1090",
    "display" : "KETENASAU"
  },
  {
    "code" : "159",
    "display" : "KETENASAU"
  },
  {
    "code" : "789",
    "display" : "KETENASAU"
  },
  {
    "code" : "911",
    "display" : "KETENASAU"
  },
  {
    "code" : "983",
    "display" : "KETENASAU"
  },
  {
    "code" : "11173",
    "display" : "KETENATUKANI"
  },
  {
    "code" : "6248",
    "display" : "KETENI"
  },
  {
    "code" : "6933",
    "display" : "KETEWAI"
  },
  {
    "code" : "7888",
    "display" : "KETEWAI"
  },
  {
    "code" : "3532",
    "display" : "KEWA"
  },
  {
    "code" : "3993",
    "display" : "KIAKAVO"
  },
  {
    "code" : "2122",
    "display" : "KICILA"
  },
  {
    "code" : "6293",
    "display" : "KICIWALU"
  },
  {
    "code" : "1316",
    "display" : "KICU"
  },
  {
    "code" : "1334",
    "display" : "KICU"
  },
  {
    "code" : "1913",
    "display" : "KICUWALU"
  },
  {
    "code" : "7178",
    "display" : "KIKIYA"
  },
  {
    "code" : "3172",
    "display" : "KILAKA"
  },
  {
    "code" : "9844",
    "display" : "KINIKINITIA"
  },
  {
    "code" : "1476",
    "display" : "KIOBO"
  },
  {
    "code" : "3463",
    "display" : "KIOBO"
  },
  {
    "code" : "10990",
    "display" : "KIOWA"
  },
  {
    "code" : "6475",
    "display" : "KISOKISO"
  },
  {
    "code" : "6435",
    "display" : "KIVIKIVI"
  },
  {
    "code" : "2008",
    "display" : "KIYA"
  },
  {
    "code" : "950",
    "display" : "KO"
  },
  {
    "code" : "10512",
    "display" : "KOLIDAMU"
  },
  {
    "code" : "3992",
    "display" : "KOLILOA"
  },
  {
    "code" : "12589",
    "display" : "KORASILAKI"
  },
  {
    "code" : "3287",
    "display" : "KORITAQILA"
  },
  {
    "code" : "1018",
    "display" : "KORO"
  },
  {
    "code" : "3499",
    "display" : "KORO"
  },
  {
    "code" : "3520",
    "display" : "KORO"
  },
  {
    "code" : "4249",
    "display" : "KORO"
  },
  {
    "code" : "4780",
    "display" : "KORO"
  },
  {
    "code" : "747",
    "display" : "KORO"
  },
  {
    "code" : "8199",
    "display" : "KORO"
  },
  {
    "code" : "8343",
    "display" : "KORO"
  },
  {
    "code" : "8634",
    "display" : "KORO"
  },
  {
    "code" : "8643",
    "display" : "KORO"
  },
  {
    "code" : "8688",
    "display" : "KORO"
  },
  {
    "code" : "8805",
    "display" : "KORO"
  },
  {
    "code" : "8819",
    "display" : "KORO"
  },
  {
    "code" : "915",
    "display" : "KORO"
  },
  {
    "code" : "5301",
    "display" : "KOROALAU"
  },
  {
    "code" : "4893",
    "display" : "KOROBABA"
  },
  {
    "code" : "8717",
    "display" : "KOROBASILELE"
  },
  {
    "code" : "8814",
    "display" : "KOROBASILELE"
  },
  {
    "code" : "998",
    "display" : "KOROBENA"
  },
  {
    "code" : "8341",
    "display" : "KOROBITU"
  },
  {
    "code" : "9992",
    "display" : "KOROBOLE"
  },
  {
    "code" : "6421",
    "display" : "KOROBUA"
  },
  {
    "code" : "6296",
    "display" : "KOROBUGANI"
  },
  {
    "code" : "9373",
    "display" : "KOROBUKENI"
  },
  {
    "code" : "4676",
    "display" : "KOROBULI"
  },
  {
    "code" : "4688",
    "display" : "KOROBULI"
  },
  {
    "code" : "4689",
    "display" : "KOROBULI"
  },
  {
    "code" : "9360",
    "display" : "KOROBULI"
  },
  {
    "code" : "6385",
    "display" : "KOROCA"
  },
  {
    "code" : "9587",
    "display" : "KOROCIVO"
  },
  {
    "code" : "119",
    "display" : "KOROCULA"
  },
  {
    "code" : "3399",
    "display" : "KORODUGUCA"
  },
  {
    "code" : "122",
    "display" : "KOROGASAU"
  },
  {
    "code" : "10902",
    "display" : "KOROI"
  },
  {
    "code" : "4094",
    "display" : "KOROI"
  },
  {
    "code" : "4817",
    "display" : "KOROI"
  },
  {
    "code" : "927",
    "display" : "KOROIBISI"
  },
  {
    "code" : "8689",
    "display" : "KOROIBUKE"
  },
  {
    "code" : "6028",
    "display" : "KOROICARACARA"
  },
  {
    "code" : "3507",
    "display" : "KOROIDAGA"
  },
  {
    "code" : "2408",
    "display" : "KOROIDALI"
  },
  {
    "code" : "12968",
    "display" : "KOROIDIRI"
  },
  {
    "code" : "4637",
    "display" : "KOROIDIRI"
  },
  {
    "code" : "6229",
    "display" : "KOROIDRANO"
  },
  {
    "code" : "6550",
    "display" : "KOROIGA"
  },
  {
    "code" : "9976",
    "display" : "KOROIGETI"
  },
  {
    "code" : "8789",
    "display" : "KOROIIKAVUKA"
  },
  {
    "code" : "3406",
    "display" : "KOROIKASE"
  },
  {
    "code" : "9152",
    "display" : "KOROIKELI"
  },
  {
    "code" : "3790",
    "display" : "KOROILAGI"
  },
  {
    "code" : "3803",
    "display" : "KOROILAGI"
  },
  {
    "code" : "3812",
    "display" : "KOROILAGI"
  },
  {
    "code" : "3818",
    "display" : "KOROILAGI"
  },
  {
    "code" : "835",
    "display" : "KOROILAGI"
  },
  {
    "code" : "8551",
    "display" : "KOROILAGI"
  },
  {
    "code" : "3204",
    "display" : "KOROILOLO"
  },
  {
    "code" : "7938",
    "display" : "KOROILOMA"
  },
  {
    "code" : "3430",
    "display" : "KOROILUTUYA"
  },
  {
    "code" : "1193",
    "display" : "KOROIMATAONO"
  },
  {
    "code" : "1218",
    "display" : "KOROIMAVUA"
  },
  {
    "code" : "2362",
    "display" : "KOROIMEKA"
  },
  {
    "code" : "5648",
    "display" : "KOROIMILA"
  },
  {
    "code" : "15",
    "display" : "KOROINABULU"
  },
  {
    "code" : "1131",
    "display" : "KOROINAMOLI"
  },
  {
    "code" : "11202",
    "display" : "KOROINARARA"
  },
  {
    "code" : "1204",
    "display" : "KOROINASAU"
  },
  {
    "code" : "619",
    "display" : "KOROINASAU"
  },
  {
    "code" : "11203",
    "display" : "KOROINAVOTA"
  },
  {
    "code" : "3470",
    "display" : "KOROINAVOVO"
  },
  {
    "code" : "5227",
    "display" : "KOROINOVU"
  },
  {
    "code" : "11204",
    "display" : "KOROINUBU"
  },
  {
    "code" : "8316",
    "display" : "KOROIOSUNA"
  },
  {
    "code" : "8357",
    "display" : "KOROIRA"
  },
  {
    "code" : "8500",
    "display" : "KOROIRA"
  },
  {
    "code" : "8584",
    "display" : "KOROIRA"
  },
  {
    "code" : "3791",
    "display" : "KOROIRI"
  },
  {
    "code" : "3804",
    "display" : "KOROIRI"
  },
  {
    "code" : "12042",
    "display" : "KOROIROA"
  },
  {
    "code" : "11287",
    "display" : "KOROIROKO"
  },
  {
    "code" : "11275",
    "display" : "KOROIROVA"
  },
  {
    "code" : "6616",
    "display" : "KOROIROVAROVA"
  },
  {
    "code" : "9227",
    "display" : "KOROIRUVE"
  },
  {
    "code" : "5767",
    "display" : "KOROISAQAYA"
  },
  {
    "code" : "5773",
    "display" : "KOROISATU"
  },
  {
    "code" : "2463",
    "display" : "KOROISAVUKA"
  },
  {
    "code" : "11605",
    "display" : "KOROISAWAKULU"
  },
  {
    "code" : "11613",
    "display" : "KOROISAWAKULU"
  },
  {
    "code" : "4732",
    "display" : "KOROISOBO"
  },
  {
    "code" : "6188",
    "display" : "KOROISONI"
  },
  {
    "code" : "2474",
    "display" : "KOROISOVI"
  },
  {
    "code" : "8327",
    "display" : "KOROITAU"
  },
  {
    "code" : "3866",
    "display" : "KOROITAUVA"
  },
  {
    "code" : "8496",
    "display" : "KOROITAVEU"
  },
  {
    "code" : "11297",
    "display" : "KOROITOSE"
  },
  {
    "code" : "9268",
    "display" : "KOROITU"
  },
  {
    "code" : "11256",
    "display" : "KOROIVABEKA (KAI NOIMALU)"
  },
  {
    "code" : "8213",
    "display" : "KOROIVAGA"
  },
  {
    "code" : "8317",
    "display" : "KOROIVATILELE"
  },
  {
    "code" : "313",
    "display" : "KOROIVITOGO"
  },
  {
    "code" : "2449",
    "display" : "KOROIVOCO"
  },
  {
    "code" : "5189",
    "display" : "KOROIVONU"
  },
  {
    "code" : "850",
    "display" : "KOROIVULA"
  },
  {
    "code" : "6291",
    "display" : "KOROIWALOLO"
  },
  {
    "code" : "2315",
    "display" : "KOROIWAVU"
  },
  {
    "code" : "8147",
    "display" : "KOROIYATA"
  },
  {
    "code" : "3182",
    "display" : "KOROKA"
  },
  {
    "code" : "9861",
    "display" : "KOROKALAU"
  },
  {
    "code" : "6018",
    "display" : "KOROKALOU"
  },
  {
    "code" : "9282",
    "display" : "KOROKARUA"
  },
  {
    "code" : "103",
    "display" : "KOROKORO"
  },
  {
    "code" : "1046",
    "display" : "KOROKORO"
  },
  {
    "code" : "215",
    "display" : "KOROKORO"
  },
  {
    "code" : "3538",
    "display" : "KOROKOROINIMA"
  },
  {
    "code" : "4638",
    "display" : "KOROKORONIDAVUI"
  },
  {
    "code" : "967",
    "display" : "KOROKUNEA"
  },
  {
    "code" : "2509",
    "display" : "KOROLAGI"
  },
  {
    "code" : "11182",
    "display" : "KOROLAILAI"
  },
  {
    "code" : "3280",
    "display" : "KOROLAILAI"
  },
  {
    "code" : "8354",
    "display" : "KOROLALA"
  },
  {
    "code" : "8259",
    "display" : "KOROLAVUTU"
  },
  {
    "code" : "12945",
    "display" : "KOROLAWE"
  },
  {
    "code" : "2380",
    "display" : "KOROLEKA"
  },
  {
    "code" : "6189",
    "display" : "KOROLEKA"
  },
  {
    "code" : "10106",
    "display" : "KOROLEVU"
  },
  {
    "code" : "12971",
    "display" : "KOROLEVU"
  },
  {
    "code" : "194",
    "display" : "KOROLEVU"
  },
  {
    "code" : "2568",
    "display" : "KOROLEVU"
  },
  {
    "code" : "2618",
    "display" : "KOROLEVU"
  },
  {
    "code" : "2733",
    "display" : "KOROLEVU"
  },
  {
    "code" : "2853",
    "display" : "KOROLEVU"
  },
  {
    "code" : "44",
    "display" : "KOROLEVU"
  },
  {
    "code" : "5786",
    "display" : "KOROLEVU"
  },
  {
    "code" : "7389",
    "display" : "KOROLEVU"
  },
  {
    "code" : "7665",
    "display" : "KOROLEVU"
  },
  {
    "code" : "8491",
    "display" : "KOROLEVU"
  },
  {
    "code" : "8552",
    "display" : "KOROLEVU"
  },
  {
    "code" : "8872",
    "display" : "KOROLEVU"
  },
  {
    "code" : "8906",
    "display" : "KOROLEVU"
  },
  {
    "code" : "8908",
    "display" : "KOROLEVU"
  },
  {
    "code" : "9067",
    "display" : "KOROLEVU"
  },
  {
    "code" : "9994",
    "display" : "KOROLEVU"
  },
  {
    "code" : "2635",
    "display" : "KOROLOLO"
  },
  {
    "code" : "607",
    "display" : "KOROLOLO"
  },
  {
    "code" : "5771",
    "display" : "KOROMA"
  },
  {
    "code" : "1265",
    "display" : "KOROMALEVU"
  },
  {
    "code" : "8786",
    "display" : "KOROMASINA"
  },
  {
    "code" : "8597",
    "display" : "KOROMASUGA"
  },
  {
    "code" : "8721",
    "display" : "KOROMASUGA"
  },
  {
    "code" : "8252",
    "display" : "KOROMASUNA"
  },
  {
    "code" : "3240",
    "display" : "KOROMATAITINI"
  },
  {
    "code" : "2149",
    "display" : "KOROMODI"
  },
  {
    "code" : "10226",
    "display" : "KOROMOTO"
  },
  {
    "code" : "1545",
    "display" : "KORONAIVI"
  },
  {
    "code" : "12634",
    "display" : "KORONAMA"
  },
  {
    "code" : "9704",
    "display" : "KORONAWA"
  },
  {
    "code" : "2097",
    "display" : "KORONI"
  },
  {
    "code" : "4783",
    "display" : "KORONI"
  },
  {
    "code" : "6723",
    "display" : "KORONI"
  },
  {
    "code" : "5206",
    "display" : "KORONIBELO"
  },
  {
    "code" : "7504",
    "display" : "KORONIBICI"
  },
  {
    "code" : "11357",
    "display" : "KORONIBOTO"
  },
  {
    "code" : "3539",
    "display" : "KORONIBUA"
  },
  {
    "code" : "6323",
    "display" : "KORONIBUSI"
  },
  {
    "code" : "7667",
    "display" : "KORONICAGI"
  },
  {
    "code" : "12653",
    "display" : "KORONIDAWAI"
  },
  {
    "code" : "4219",
    "display" : "KORONIDEIDEI"
  },
  {
    "code" : "7906",
    "display" : "KORONIGOGO"
  },
  {
    "code" : "258",
    "display" : "KORONIKALAI"
  },
  {
    "code" : "8748",
    "display" : "KORONIKALAI"
  },
  {
    "code" : "2935",
    "display" : "KORONIKULA"
  },
  {
    "code" : "8640",
    "display" : "KORONIKULA"
  },
  {
    "code" : "2464",
    "display" : "KORONILEVE"
  },
  {
    "code" : "3033",
    "display" : "KORONIMAYA"
  },
  {
    "code" : "5825",
    "display" : "KORONISAITAVA"
  },
  {
    "code" : "8280",
    "display" : "KORONISETA"
  },
  {
    "code" : "8452",
    "display" : "KORONISIGALEVU"
  },
  {
    "code" : "8523",
    "display" : "KORONISIGALEVU"
  },
  {
    "code" : "5412",
    "display" : "KORONISOLESOLE"
  },
  {
    "code" : "8411",
    "display" : "KORONITABALEVU"
  },
  {
    "code" : "5769",
    "display" : "KORONITANA"
  },
  {
    "code" : "1533",
    "display" : "KORONITIDO"
  },
  {
    "code" : "5630",
    "display" : "KORONITOGA"
  },
  {
    "code" : "6575",
    "display" : "KORONIVARAVARA"
  },
  {
    "code" : "4262",
    "display" : "KORONIVIA"
  },
  {
    "code" : "4359",
    "display" : "KORONIVONO"
  },
  {
    "code" : "4822",
    "display" : "KORONIWALA"
  },
  {
    "code" : "576",
    "display" : "KORONIYADA"
  },
  {
    "code" : "8004",
    "display" : "KORONIYALEWA"
  },
  {
    "code" : "3162",
    "display" : "KORONUCI"
  },
  {
    "code" : "10992",
    "display" : "KORONUQANUQA"
  },
  {
    "code" : "11011",
    "display" : "KORONUQANUQA"
  },
  {
    "code" : "8391",
    "display" : "KORONUTA"
  },
  {
    "code" : "8461",
    "display" : "KOROOSI"
  },
  {
    "code" : "6080",
    "display" : "KOROQARA"
  },
  {
    "code" : "2412",
    "display" : "KOROQATO"
  },
  {
    "code" : "6283",
    "display" : "KOROQATO"
  },
  {
    "code" : "6345",
    "display" : "KOROQATO"
  },
  {
    "code" : "10046",
    "display" : "KOROQELE"
  },
  {
    "code" : "12649",
    "display" : "KOROQELE"
  },
  {
    "code" : "2490",
    "display" : "KOROQELE"
  },
  {
    "code" : "3881",
    "display" : "KOROQELE"
  },
  {
    "code" : "7471",
    "display" : "KOROQELE"
  },
  {
    "code" : "9711",
    "display" : "KOROQELE"
  },
  {
    "code" : "9731",
    "display" : "KOROQELE"
  },
  {
    "code" : "9749",
    "display" : "KOROQELE (KAI NAKOROQELE)"
  },
  {
    "code" : "8258",
    "display" : "KORORUKURUKU"
  },
  {
    "code" : "4715",
    "display" : "KOROSEGASEGA"
  },
  {
    "code" : "750",
    "display" : "KOROSEWA"
  },
  {
    "code" : "8438",
    "display" : "KOROSEWA"
  },
  {
    "code" : "8661",
    "display" : "KOROSEWA"
  },
  {
    "code" : "753",
    "display" : "KOROSIKAVI"
  },
  {
    "code" : "8826",
    "display" : "KOROSOKAI"
  },
  {
    "code" : "3394",
    "display" : "KOROSOLO"
  },
  {
    "code" : "7458",
    "display" : "KOROSOLO"
  },
  {
    "code" : "5910",
    "display" : "KOROSOMO"
  },
  {
    "code" : "9163",
    "display" : "KOROSOMO"
  },
  {
    "code" : "7677",
    "display" : "KOROSOVAU"
  },
  {
    "code" : "9341",
    "display" : "KOROSOVAULEVU"
  },
  {
    "code" : "9385",
    "display" : "KOROSOVAULEVU"
  },
  {
    "code" : "8168",
    "display" : "KOROTABU"
  },
  {
    "code" : "5948",
    "display" : "KOROTANAVA"
  },
  {
    "code" : "2777",
    "display" : "KOROTIKI"
  },
  {
    "code" : "3252",
    "display" : "KOROTIKI"
  },
  {
    "code" : "2475",
    "display" : "KOROTIVI"
  },
  {
    "code" : "12955",
    "display" : "KOROTOLU"
  },
  {
    "code" : "369",
    "display" : "KOROTU"
  },
  {
    "code" : "8699",
    "display" : "KOROTUBULI"
  },
  {
    "code" : "8807",
    "display" : "KOROTUBULI"
  },
  {
    "code" : "10463",
    "display" : "KOROTULA"
  },
  {
    "code" : "593",
    "display" : "KOROTUVULEVU"
  },
  {
    "code" : "8191",
    "display" : "KOROVAKAYALEWA"
  },
  {
    "code" : "8572",
    "display" : "KOROVASILI"
  },
  {
    "code" : "10044",
    "display" : "KOROVATU"
  },
  {
    "code" : "298",
    "display" : "KOROVATU"
  },
  {
    "code" : "9153",
    "display" : "KOROVATU"
  },
  {
    "code" : "9549",
    "display" : "KOROVATU"
  },
  {
    "code" : "9717",
    "display" : "KOROVATU"
  },
  {
    "code" : "740",
    "display" : "KOROVAU"
  },
  {
    "code" : "9510",
    "display" : "KOROVOCE"
  },
  {
    "code" : "5977",
    "display" : "KOROVOTA"
  },
  {
    "code" : "1160",
    "display" : "KOROVOU"
  },
  {
    "code" : "3281",
    "display" : "KOROVOU"
  },
  {
    "code" : "377",
    "display" : "KOROVOU"
  },
  {
    "code" : "4952",
    "display" : "KOROVOU"
  },
  {
    "code" : "7944",
    "display" : "KOROVOU"
  },
  {
    "code" : "8148",
    "display" : "KOROVOU"
  },
  {
    "code" : "9158",
    "display" : "KOROVOU"
  },
  {
    "code" : "9545",
    "display" : "KOROVOU"
  },
  {
    "code" : "1171",
    "display" : "KOROVUTO"
  },
  {
    "code" : "2871",
    "display" : "KOROWAIWAI"
  },
  {
    "code" : "5753",
    "display" : "KOROWAIWAI"
  },
  {
    "code" : "8315",
    "display" : "KOROWAIWAI"
  },
  {
    "code" : "8414",
    "display" : "KOROWAIWAI"
  },
  {
    "code" : "8482",
    "display" : "KOROWAIWAI"
  },
  {
    "code" : "5913",
    "display" : "KOROWAVULA"
  },
  {
    "code" : "5793",
    "display" : "KOROWAWAIVANUA"
  },
  {
    "code" : "482",
    "display" : "KOROYAKE"
  },
  {
    "code" : "6152",
    "display" : "KOTOLEVULEVU"
  },
  {
    "code" : "6439",
    "display" : "KUBOLU"
  },
  {
    "code" : "10548",
    "display" : "KUBUI"
  },
  {
    "code" : "4266",
    "display" : "KUBUICAUA"
  },
  {
    "code" : "8521",
    "display" : "KUBUIYALO"
  },
  {
    "code" : "2688",
    "display" : "KUBULAU"
  },
  {
    "code" : "8976",
    "display" : "KUBULAU"
  },
  {
    "code" : "9496",
    "display" : "KUBULAU"
  },
  {
    "code" : "9521",
    "display" : "KUBULAU"
  },
  {
    "code" : "9752",
    "display" : "KUBULAU"
  },
  {
    "code" : "11109",
    "display" : "KUBUNA"
  },
  {
    "code" : "12625",
    "display" : "KUBUNA"
  },
  {
    "code" : "2742",
    "display" : "KUBUNA"
  },
  {
    "code" : "3060",
    "display" : "KUBUNA"
  },
  {
    "code" : "6059",
    "display" : "KUBUNA"
  },
  {
    "code" : "8127",
    "display" : "KUBUNIKORO"
  },
  {
    "code" : "8284",
    "display" : "KUBUNIKORO"
  },
  {
    "code" : "8420",
    "display" : "KUBUNIKORO"
  },
  {
    "code" : "6046",
    "display" : "KULASISI"
  },
  {
    "code" : "4428",
    "display" : "KULEKULE"
  },
  {
    "code" : "8383",
    "display" : "KULIKULITIA"
  },
  {
    "code" : "3073",
    "display" : "KULUCUVU"
  },
  {
    "code" : "3136",
    "display" : "KULUCUVU"
  },
  {
    "code" : "894",
    "display" : "KULUKIDA"
  },
  {
    "code" : "6220",
    "display" : "KULUTA"
  },
  {
    "code" : "9375",
    "display" : "KULUVOTU"
  },
  {
    "code" : "2726",
    "display" : "KUMAMA"
  },
  {
    "code" : "8644",
    "display" : "KUMI"
  },
  {
    "code" : "9680",
    "display" : "KUMI"
  },
  {
    "code" : "4464",
    "display" : "KUNEABOTA"
  },
  {
    "code" : "4940",
    "display" : "KURUALEBA"
  },
  {
    "code" : "4717",
    "display" : "KUTAU"
  },
  {
    "code" : "9960",
    "display" : "LABA"
  },
  {
    "code" : "551",
    "display" : "LABASA"
  },
  {
    "code" : "7314",
    "display" : "LABASA"
  },
  {
    "code" : "8275",
    "display" : "LABASA"
  },
  {
    "code" : "8919",
    "display" : "LABASA"
  },
  {
    "code" : "9404",
    "display" : "LABERUA"
  },
  {
    "code" : "663",
    "display" : "LABULU"
  },
  {
    "code" : "7842",
    "display" : "LACAYA"
  },
  {
    "code" : "3014",
    "display" : "LACEWA"
  },
  {
    "code" : "9589",
    "display" : "LADO"
  },
  {
    "code" : "3282",
    "display" : "LAGALAGATOQALI"
  },
  {
    "code" : "10785",
    "display" : "LAGI"
  },
  {
    "code" : "2597",
    "display" : "LAGI"
  },
  {
    "code" : "416",
    "display" : "LAGI"
  },
  {
    "code" : "4939",
    "display" : "LAGI"
  },
  {
    "code" : "6180",
    "display" : "LAGI"
  },
  {
    "code" : "9626",
    "display" : "LAGILEVU"
  },
  {
    "code" : "3118",
    "display" : "LAGITA"
  },
  {
    "code" : "9593",
    "display" : "LAITOA"
  },
  {
    "code" : "6471",
    "display" : "LAIVOLI"
  },
  {
    "code" : "1415",
    "display" : "LAKEBA"
  },
  {
    "code" : "2141",
    "display" : "LAKEBA"
  },
  {
    "code" : "8200",
    "display" : "LAKEBA"
  },
  {
    "code" : "8494",
    "display" : "LAKEBA"
  },
  {
    "code" : "2480",
    "display" : "LAKELAU"
  },
  {
    "code" : "5828",
    "display" : "LALAKORO"
  },
  {
    "code" : "1043",
    "display" : "LALALO"
  },
  {
    "code" : "3952",
    "display" : "LALALO"
  },
  {
    "code" : "10954",
    "display" : "LALATI"
  },
  {
    "code" : "3548",
    "display" : "LALAVAKATINI"
  },
  {
    "code" : "6109",
    "display" : "LALINI"
  },
  {
    "code" : "6611",
    "display" : "LALINI(KAI LAKEBA MAI NAMUKA)"
  },
  {
    "code" : "1577",
    "display" : "LALO"
  },
  {
    "code" : "361",
    "display" : "LALO"
  },
  {
    "code" : "5554",
    "display" : "LAMANIKORO"
  },
  {
    "code" : "5391",
    "display" : "LAMITI"
  },
  {
    "code" : "4641",
    "display" : "LAMUDU"
  },
  {
    "code" : "8255",
    "display" : "LANIWAI"
  },
  {
    "code" : "4465",
    "display" : "LAQATA"
  },
  {
    "code" : "7132",
    "display" : "LAQATA"
  },
  {
    "code" : "2330",
    "display" : "LAQERE"
  },
  {
    "code" : "7977",
    "display" : "LAQERE(KAI NADAKUNI)"
  },
  {
    "code" : "5747",
    "display" : "LAQEREQERE"
  },
  {
    "code" : "811",
    "display" : "LASA"
  },
  {
    "code" : "10757",
    "display" : "LASAKAU"
  },
  {
    "code" : "1116",
    "display" : "LASAKAU"
  },
  {
    "code" : "11660",
    "display" : "LASAKAU"
  },
  {
    "code" : "11769",
    "display" : "LASAKAU"
  },
  {
    "code" : "2584",
    "display" : "LASAKAU"
  },
  {
    "code" : "5003",
    "display" : "LASAKAU"
  },
  {
    "code" : "5249",
    "display" : "LASAKAU"
  },
  {
    "code" : "5530",
    "display" : "LASAKAU"
  },
  {
    "code" : "5704",
    "display" : "LASAKAU"
  },
  {
    "code" : "628",
    "display" : "LASAWA"
  },
  {
    "code" : "957",
    "display" : "LASAWA"
  },
  {
    "code" : "12128",
    "display" : "LASE"
  },
  {
    "code" : "7742",
    "display" : "LASE"
  },
  {
    "code" : "1328",
    "display" : "LASEA"
  },
  {
    "code" : "6214",
    "display" : "LASEA"
  },
  {
    "code" : "2278",
    "display" : "LASEKATA"
  },
  {
    "code" : "10017",
    "display" : "LASELASE"
  },
  {
    "code" : "2723",
    "display" : "LASELASE"
  },
  {
    "code" : "4635",
    "display" : "LASELASE"
  },
  {
    "code" : "8158",
    "display" : "LASELASE"
  },
  {
    "code" : "8204",
    "display" : "LASELASE"
  },
  {
    "code" : "8224",
    "display" : "LASELASE"
  },
  {
    "code" : "9284",
    "display" : "LASELASE"
  },
  {
    "code" : "9561",
    "display" : "LASELASE"
  },
  {
    "code" : "11222",
    "display" : "LASELEVU"
  },
  {
    "code" : "11258",
    "display" : "LASELEVU"
  },
  {
    "code" : "8104",
    "display" : "LATITAMATA"
  },
  {
    "code" : "1999",
    "display" : "LATO"
  },
  {
    "code" : "2359",
    "display" : "LATUETUE"
  },
  {
    "code" : "3403",
    "display" : "LATUIQELE"
  },
  {
    "code" : "10214",
    "display" : "LAU"
  },
  {
    "code" : "10280",
    "display" : "LAU"
  },
  {
    "code" : "523",
    "display" : "LAU"
  },
  {
    "code" : "702",
    "display" : "LAU"
  },
  {
    "code" : "7903",
    "display" : "LAU"
  },
  {
    "code" : "9578",
    "display" : "LAU"
  },
  {
    "code" : "3935",
    "display" : "LAUA"
  },
  {
    "code" : "4146",
    "display" : "LAUFEU"
  },
  {
    "code" : "9270",
    "display" : "LAUKINAMOTO"
  },
  {
    "code" : "3511",
    "display" : "LAULANA"
  },
  {
    "code" : "2615",
    "display" : "LAUMATA"
  },
  {
    "code" : "293",
    "display" : "LAUVATU"
  },
  {
    "code" : "587",
    "display" : "LAUVATU"
  },
  {
    "code" : "928",
    "display" : "LAUVATU"
  },
  {
    "code" : "1652",
    "display" : "LAUVIA"
  },
  {
    "code" : "3310",
    "display" : "LAUWAKI"
  },
  {
    "code" : "7643",
    "display" : "LAUWAKI"
  },
  {
    "code" : "8001",
    "display" : "LAUWAKI"
  },
  {
    "code" : "8376",
    "display" : "LAVISA"
  },
  {
    "code" : "6702",
    "display" : "LAWA"
  },
  {
    "code" : "11061",
    "display" : "LAWACIKASI"
  },
  {
    "code" : "10587",
    "display" : "LAWAKI"
  },
  {
    "code" : "11482",
    "display" : "LAWAKI"
  },
  {
    "code" : "1602",
    "display" : "LAWAKI"
  },
  {
    "code" : "2080",
    "display" : "LAWAKI"
  },
  {
    "code" : "3413",
    "display" : "LAWAKI"
  },
  {
    "code" : "512",
    "display" : "LAWAKILEVU"
  },
  {
    "code" : "8453",
    "display" : "LAWAKILEVU"
  },
  {
    "code" : "8696",
    "display" : "LAWAKILEVU"
  },
  {
    "code" : "4250",
    "display" : "LAWAKIUCIWAI"
  },
  {
    "code" : "12508",
    "display" : "LAWALAWA"
  },
  {
    "code" : "3927",
    "display" : "LAWATUIQELE"
  },
  {
    "code" : "11133",
    "display" : "LAWAVOLO"
  },
  {
    "code" : "8502",
    "display" : "LAWAVOLO"
  },
  {
    "code" : "8726",
    "display" : "LAWAVOLO"
  },
  {
    "code" : "4294",
    "display" : "LAWEGA"
  },
  {
    "code" : "6925",
    "display" : "LAWENA"
  },
  {
    "code" : "2724",
    "display" : "LEA"
  },
  {
    "code" : "4240",
    "display" : "LEBA-A"
  },
  {
    "code" : "5132",
    "display" : "LEBAICAKE"
  },
  {
    "code" : "5133",
    "display" : "LEBAIVALU"
  },
  {
    "code" : "6002",
    "display" : "LEBAIVALU"
  },
  {
    "code" : "856",
    "display" : "LEGA"
  },
  {
    "code" : "4160",
    "display" : "LEIYA"
  },
  {
    "code" : "9276",
    "display" : "LEKANAVUDA"
  },
  {
    "code" : "2242",
    "display" : "LEKUTU"
  },
  {
    "code" : "6708",
    "display" : "LEKUTU"
  },
  {
    "code" : "1324",
    "display" : "LEKUTUCUABE"
  },
  {
    "code" : "1421",
    "display" : "LEKUTUCUABE"
  },
  {
    "code" : "2512",
    "display" : "LEKUTULEVU"
  },
  {
    "code" : "11647",
    "display" : "LELE"
  },
  {
    "code" : "12743",
    "display" : "LELE"
  },
  {
    "code" : "2374",
    "display" : "LELE"
  },
  {
    "code" : "6160",
    "display" : "LELE"
  },
  {
    "code" : "358",
    "display" : "LELENAVULA"
  },
  {
    "code" : "3130",
    "display" : "LELEUVIA"
  },
  {
    "code" : "8945",
    "display" : "LELEYAWA"
  },
  {
    "code" : "9123",
    "display" : "LELEYAWA"
  },
  {
    "code" : "9269",
    "display" : "LELEYAWA"
  },
  {
    "code" : "9391",
    "display" : "LELEYAWA"
  },
  {
    "code" : "8901",
    "display" : "LELEYAWA (KAI NACOLO)"
  },
  {
    "code" : "3970",
    "display" : "LEMAKI"
  },
  {
    "code" : "4062",
    "display" : "LEMAKI"
  },
  {
    "code" : "3435",
    "display" : "LENISAU"
  },
  {
    "code" : "4888",
    "display" : "LENISAU"
  },
  {
    "code" : "9871",
    "display" : "LEQA"
  },
  {
    "code" : "9910",
    "display" : "LEQA"
  },
  {
    "code" : "6915",
    "display" : "LEQAYA"
  },
  {
    "code" : "1642",
    "display" : "LESIASERU"
  },
  {
    "code" : "9812",
    "display" : "LESILESI"
  },
  {
    "code" : "6517",
    "display" : "LEUBA"
  },
  {
    "code" : "11771",
    "display" : "LEVUKA"
  },
  {
    "code" : "11831",
    "display" : "LEVUKA"
  },
  {
    "code" : "12126",
    "display" : "LEVUKA"
  },
  {
    "code" : "12135",
    "display" : "LEVUKA"
  },
  {
    "code" : "12227",
    "display" : "LEVUKA"
  },
  {
    "code" : "2052",
    "display" : "LEVUKA"
  },
  {
    "code" : "2452",
    "display" : "LEVUKA"
  },
  {
    "code" : "2955",
    "display" : "LEVUKA"
  },
  {
    "code" : "3069",
    "display" : "LEVUKA"
  },
  {
    "code" : "3112",
    "display" : "LEVUKA"
  },
  {
    "code" : "3215",
    "display" : "LEVUKA"
  },
  {
    "code" : "3760",
    "display" : "LEVUKA"
  },
  {
    "code" : "4124",
    "display" : "LEVUKA"
  },
  {
    "code" : "4718",
    "display" : "LEVUKA"
  },
  {
    "code" : "5375",
    "display" : "LEVUKA"
  },
  {
    "code" : "5426",
    "display" : "LEVUKA"
  },
  {
    "code" : "5541",
    "display" : "LEVUKA"
  },
  {
    "code" : "9220",
    "display" : "LEVUKA"
  },
  {
    "code" : "11717",
    "display" : "LEVUKAIBAU"
  },
  {
    "code" : "2284",
    "display" : "LEVUKALAILAI"
  },
  {
    "code" : "12157",
    "display" : "LEVUKANA"
  },
  {
    "code" : "4842",
    "display" : "LEVUKANA"
  },
  {
    "code" : "5591",
    "display" : "LEVUKANA"
  },
  {
    "code" : "7811",
    "display" : "LEVUKANA"
  },
  {
    "code" : "10268",
    "display" : "LEVUKANIWAI"
  },
  {
    "code" : "7693",
    "display" : "LEVUKANIWAI"
  },
  {
    "code" : "7327",
    "display" : "LEWA"
  },
  {
    "code" : "11042",
    "display" : "LEWALOLO"
  },
  {
    "code" : "3058",
    "display" : "LEWASAUSICI"
  },
  {
    "code" : "5494",
    "display" : "LEWATABUROGO"
  },
  {
    "code" : "6596",
    "display" : "LEWATINI"
  },
  {
    "code" : "2950",
    "display" : "LEWELEWE"
  },
  {
    "code" : "11075",
    "display" : "LEWENA"
  },
  {
    "code" : "11098",
    "display" : "LEWENISAU"
  },
  {
    "code" : "3306",
    "display" : "LEWENISAU"
  },
  {
    "code" : "3783",
    "display" : "LEWENISAU"
  },
  {
    "code" : "7991",
    "display" : "LEWENISAU(KAI NABORO)"
  },
  {
    "code" : "6672",
    "display" : "LEWVULEVU"
  },
  {
    "code" : "5069",
    "display" : "LIGADUDU"
  },
  {
    "code" : "8038",
    "display" : "LIGANIMOVI"
  },
  {
    "code" : "12851",
    "display" : "LIGANISOVU"
  },
  {
    "code" : "2430",
    "display" : "LIGAQAQA"
  },
  {
    "code" : "1851",
    "display" : "LIGAU"
  },
  {
    "code" : "2468",
    "display" : "LIGAU"
  },
  {
    "code" : "4120",
    "display" : "LIGAU"
  },
  {
    "code" : "4246",
    "display" : "LIGAU"
  },
  {
    "code" : "5459",
    "display" : "LIGAU"
  },
  {
    "code" : "6249",
    "display" : "LIGAU"
  },
  {
    "code" : "6100",
    "display" : "LIGAUKITIKITI"
  },
  {
    "code" : "6149",
    "display" : "LIGAUKITIKITI"
  },
  {
    "code" : "1263",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "1925",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "4264",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "5584",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "5736",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "5775",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "6662",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "6380",
    "display" : "LIGAULOA"
  },
  {
    "code" : "5797",
    "display" : "LIGAUU"
  },
  {
    "code" : "4153",
    "display" : "LIKU"
  },
  {
    "code" : "907",
    "display" : "LIKU"
  },
  {
    "code" : "4387",
    "display" : "LIKUSOGEA"
  },
  {
    "code" : "6114",
    "display" : "LILIO"
  },
  {
    "code" : "326",
    "display" : "LITOVIA"
  },
  {
    "code" : "1051",
    "display" : "LOA"
  },
  {
    "code" : "2725",
    "display" : "LOA"
  },
  {
    "code" : "2840",
    "display" : "LOALOA"
  },
  {
    "code" : "10169",
    "display" : "LOBAU"
  },
  {
    "code" : "2690",
    "display" : "LOBAU"
  },
  {
    "code" : "3472",
    "display" : "LOBAU"
  },
  {
    "code" : "4443",
    "display" : "LOBAU"
  },
  {
    "code" : "4886",
    "display" : "LOBAU"
  },
  {
    "code" : "839",
    "display" : "LOBAU"
  },
  {
    "code" : "8665",
    "display" : "LOBAU"
  },
  {
    "code" : "7206",
    "display" : "LOBI"
  },
  {
    "code" : "1238",
    "display" : "LOBODEGEI"
  },
  {
    "code" : "597",
    "display" : "LOBODEGEI"
  },
  {
    "code" : "8398",
    "display" : "LOBODEGEI"
  },
  {
    "code" : "8578",
    "display" : "LOBODEGEI"
  },
  {
    "code" : "8620",
    "display" : "LOBODEGEI"
  },
  {
    "code" : "1070",
    "display" : "LOBOLOBO"
  },
  {
    "code" : "8638",
    "display" : "LOBOYA"
  },
  {
    "code" : "6045",
    "display" : "LOGAI"
  },
  {
    "code" : "2804",
    "display" : "LOGANI"
  },
  {
    "code" : "5941",
    "display" : "LOGANI"
  },
  {
    "code" : "4437",
    "display" : "LOGANIU"
  },
  {
    "code" : "2598",
    "display" : "LOGANIVOSA"
  },
  {
    "code" : "2681",
    "display" : "LOGATABUA"
  },
  {
    "code" : "908",
    "display" : "LOGIA"
  },
  {
    "code" : "8641",
    "display" : "LOKALEVU"
  },
  {
    "code" : "6221",
    "display" : "LOKALOKA"
  },
  {
    "code" : "7325",
    "display" : "LOKIA"
  },
  {
    "code" : "8507",
    "display" : "LOKUVURA"
  },
  {
    "code" : "7796",
    "display" : "LOLIA"
  },
  {
    "code" : "1020",
    "display" : "LOLO"
  },
  {
    "code" : "1076",
    "display" : "LOLO"
  },
  {
    "code" : "4513",
    "display" : "LOLOBU"
  },
  {
    "code" : "6231",
    "display" : "LOLOKAOA"
  },
  {
    "code" : "1172",
    "display" : "LOLOLEVU"
  },
  {
    "code" : "5077",
    "display" : "LOLOLO"
  },
  {
    "code" : "1058",
    "display" : "LOLOTI"
  },
  {
    "code" : "6101",
    "display" : "LOLOTI"
  },
  {
    "code" : "4674",
    "display" : "LOLOWAI"
  },
  {
    "code" : "10639",
    "display" : "LOMA"
  },
  {
    "code" : "12768",
    "display" : "LOMA"
  },
  {
    "code" : "2076",
    "display" : "LOMA"
  },
  {
    "code" : "6892",
    "display" : "LOMA"
  },
  {
    "code" : "7720",
    "display" : "LOMA"
  },
  {
    "code" : "7766",
    "display" : "LOMA"
  },
  {
    "code" : "9200",
    "display" : "LOMA"
  },
  {
    "code" : "8047",
    "display" : "LOMA(KAI SOLOIRA)"
  },
  {
    "code" : "11523",
    "display" : "LOMAI"
  },
  {
    "code" : "9029",
    "display" : "LOMAI"
  },
  {
    "code" : "11319",
    "display" : "LOMAIBAU"
  },
  {
    "code" : "6567",
    "display" : "LOMAICAKE"
  },
  {
    "code" : "3986",
    "display" : "LOMAICENO"
  },
  {
    "code" : "5431",
    "display" : "LOMAICUKU"
  },
  {
    "code" : "2882",
    "display" : "LOMAIKAMA"
  },
  {
    "code" : "4436",
    "display" : "LOMAINADAWA"
  },
  {
    "code" : "4981",
    "display" : "LOMAINASAU"
  },
  {
    "code" : "4999",
    "display" : "LOMAINASAU"
  },
  {
    "code" : "6568",
    "display" : "LOMAIRA"
  },
  {
    "code" : "4987",
    "display" : "LOMAIRARA"
  },
  {
    "code" : "12292",
    "display" : "LOMAITAI"
  },
  {
    "code" : "4012",
    "display" : "LOMAITILOU"
  },
  {
    "code" : "9688",
    "display" : "LOMAIWALU"
  },
  {
    "code" : "3576",
    "display" : "LOMAIYAWE"
  },
  {
    "code" : "4388",
    "display" : "LOMAJI-I-RARA"
  },
  {
    "code" : "4400",
    "display" : "LOMAJI-I-VANUA"
  },
  {
    "code" : "5896",
    "display" : "LOMAKAMICA"
  },
  {
    "code" : "12517",
    "display" : "LOMALAGI"
  },
  {
    "code" : "12646",
    "display" : "LOMALAGI"
  },
  {
    "code" : "11958",
    "display" : "LOMALO"
  },
  {
    "code" : "3390",
    "display" : "LOMALOMA"
  },
  {
    "code" : "10150",
    "display" : "LOMANA"
  },
  {
    "code" : "1257",
    "display" : "LOMANA"
  },
  {
    "code" : "9805",
    "display" : "LOMANA"
  },
  {
    "code" : "9874",
    "display" : "LOMANA"
  },
  {
    "code" : "5260",
    "display" : "LOMANIBUCA"
  },
  {
    "code" : "11077",
    "display" : "LOMANIKAYA"
  },
  {
    "code" : "4252",
    "display" : "LOMANIKAYA"
  },
  {
    "code" : "4303",
    "display" : "LOMANIKAYA"
  },
  {
    "code" : "4322",
    "display" : "LOMANIKAYA"
  },
  {
    "code" : "629",
    "display" : "LOMANIKAYA"
  },
  {
    "code" : "10768",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "11725",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "2179",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "2203",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "2259",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "3300",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "3307",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "3348",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "3500",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "3560",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "4039",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "4218",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "4410",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "4486",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "7057",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "11027",
    "display" : "LOMANIVANUA"
  },
  {
    "code" : "5315",
    "display" : "LOMANIVANUA"
  },
  {
    "code" : "1284",
    "display" : "LOMATE"
  },
  {
    "code" : "1340",
    "display" : "LOMATE"
  },
  {
    "code" : "5740",
    "display" : "LOMATE"
  },
  {
    "code" : "4528",
    "display" : "LOMATI"
  },
  {
    "code" : "4977",
    "display" : "LOMATI"
  },
  {
    "code" : "8963",
    "display" : "LOMATI"
  },
  {
    "code" : "8921",
    "display" : "LOMOLI"
  },
  {
    "code" : "1822",
    "display" : "LOMOLOMO"
  },
  {
    "code" : "3366",
    "display" : "LOMOLOMO"
  },
  {
    "code" : "3397",
    "display" : "LOMOLOMO"
  },
  {
    "code" : "6546",
    "display" : "LOMOLOMO"
  },
  {
    "code" : "8562",
    "display" : "LOMOLOMOLEVU"
  },
  {
    "code" : "5059",
    "display" : "LOMU"
  },
  {
    "code" : "5655",
    "display" : "LOMU"
  },
  {
    "code" : "8955",
    "display" : "LOQA"
  },
  {
    "code" : "10230",
    "display" : "LOSIKALA"
  },
  {
    "code" : "8936",
    "display" : "LOTIO"
  },
  {
    "code" : "5089",
    "display" : "LOTOICAKE"
  },
  {
    "code" : "5102",
    "display" : "LOTOICAKE"
  },
  {
    "code" : "6036",
    "display" : "LOTUA"
  },
  {
    "code" : "12939",
    "display" : "LOTUMA"
  },
  {
    "code" : "934",
    "display" : "LOTUMA"
  },
  {
    "code" : "7595",
    "display" : "LOU"
  },
  {
    "code" : "8808",
    "display" : "LOUNATAWA"
  },
  {
    "code" : "11160",
    "display" : "LOUVATU"
  },
  {
    "code" : "11253",
    "display" : "LOUVATU"
  },
  {
    "code" : "8276",
    "display" : "LOUVATU"
  },
  {
    "code" : "8310",
    "display" : "LOUVATU"
  },
  {
    "code" : "8636",
    "display" : "LOUVATU"
  },
  {
    "code" : "786",
    "display" : "LOVA"
  },
  {
    "code" : "8128",
    "display" : "LOVALEVU"
  },
  {
    "code" : "8860",
    "display" : "LOVEKAVEKA"
  },
  {
    "code" : "9062",
    "display" : "LOVEKAVEKA"
  },
  {
    "code" : "2988",
    "display" : "LOVELOVE"
  },
  {
    "code" : "141",
    "display" : "LOVO"
  },
  {
    "code" : "9319",
    "display" : "LOVO"
  },
  {
    "code" : "2746",
    "display" : "LOVOMOLI"
  },
  {
    "code" : "8618",
    "display" : "LOVONATAKA"
  },
  {
    "code" : "110",
    "display" : "LOVONATAKUBU"
  },
  {
    "code" : "652",
    "display" : "LOVONATAKUBU"
  },
  {
    "code" : "8149",
    "display" : "LOVONAWAQE"
  },
  {
    "code" : "8535",
    "display" : "LOVONAWAQE"
  },
  {
    "code" : "12216",
    "display" : "LOVONI"
  },
  {
    "code" : "2125",
    "display" : "LOVONI"
  },
  {
    "code" : "4584",
    "display" : "LOVONI"
  },
  {
    "code" : "7120",
    "display" : "LOVONI"
  },
  {
    "code" : "2257",
    "display" : "LOVONIQAI"
  },
  {
    "code" : "6070",
    "display" : "LOVONIQAI"
  },
  {
    "code" : "6678",
    "display" : "LOVONIVONU"
  },
  {
    "code" : "2364",
    "display" : "LOVONIVUAKA"
  },
  {
    "code" : "1579",
    "display" : "LOVONIYABIA"
  },
  {
    "code" : "6254",
    "display" : "LOVONIYABIA"
  },
  {
    "code" : "6718",
    "display" : "LOVONIYABIA"
  },
  {
    "code" : "4882",
    "display" : "LOVOSA"
  },
  {
    "code" : "602",
    "display" : "LOVOSEWA"
  },
  {
    "code" : "8123",
    "display" : "LOVOSEWA"
  },
  {
    "code" : "1496",
    "display" : "LOVU"
  },
  {
    "code" : "1501",
    "display" : "LOVU"
  },
  {
    "code" : "1622",
    "display" : "LOVU"
  },
  {
    "code" : "5440",
    "display" : "LOVU"
  },
  {
    "code" : "6042",
    "display" : "LOVU"
  },
  {
    "code" : "2501",
    "display" : "LULEVU"
  },
  {
    "code" : "6311",
    "display" : "LULUSIKA"
  },
  {
    "code" : "12854",
    "display" : "LUTU"
  },
  {
    "code" : "6856",
    "display" : "LUTU"
  },
  {
    "code" : "7310",
    "display" : "LUTU"
  },
  {
    "code" : "7323",
    "display" : "LUTU"
  },
  {
    "code" : "7739",
    "display" : "LUTU"
  },
  {
    "code" : "9463",
    "display" : "LUTUKINADREGA"
  },
  {
    "code" : "9999",
    "display" : "LUTUKINAKODRO"
  },
  {
    "code" : "6008",
    "display" : "LUTUKOBAU"
  },
  {
    "code" : "3233",
    "display" : "LUTULEVU"
  },
  {
    "code" : "12965",
    "display" : "LUTUMA"
  },
  {
    "code" : "2293",
    "display" : "LUTUMA"
  },
  {
    "code" : "6398",
    "display" : "LUTUMA"
  },
  {
    "code" : "7752",
    "display" : "LUTUNALAGI"
  },
  {
    "code" : "2035",
    "display" : "LUTUNAMALUMU"
  },
  {
    "code" : "309",
    "display" : "LUTUNAMOROMORO"
  },
  {
    "code" : "11570",
    "display" : "LUTUROUROU"
  },
  {
    "code" : "2502",
    "display" : "LUTUWAGA"
  },
  {
    "code" : "338",
    "display" : "LUTUYA"
  },
  {
    "code" : "6855",
    "display" : "LUVENIMATE"
  },
  {
    "code" : "8205",
    "display" : "LUVUKA"
  },
  {
    "code" : "951",
    "display" : "LUVUKA"
  },
  {
    "code" : "1272",
    "display" : "LUVULUVU"
  },
  {
    "code" : "1588",
    "display" : "LUVULUVU"
  },
  {
    "code" : "1675",
    "display" : "LUVULUVU"
  },
  {
    "code" : "6601",
    "display" : "LUVULUVU"
  },
  {
    "code" : "10314",
    "display" : "LUVUNIDRAVO"
  },
  {
    "code" : "5938",
    "display" : "LUVUTU"
  },
  {
    "code" : "4814",
    "display" : "MAAKEBU"
  },
  {
    "code" : "10805",
    "display" : "MABUALAU"
  },
  {
    "code" : "11850",
    "display" : "MABUALAU"
  },
  {
    "code" : "12072",
    "display" : "MABUALAU"
  },
  {
    "code" : "2932",
    "display" : "MACAVU(KAI WELITOA)"
  },
  {
    "code" : "12833",
    "display" : "MACAWAI"
  },
  {
    "code" : "5024",
    "display" : "MACUATA"
  },
  {
    "code" : "430",
    "display" : "MADABUA"
  },
  {
    "code" : "8605",
    "display" : "MADABUA"
  },
  {
    "code" : "11338",
    "display" : "MADANABORO"
  },
  {
    "code" : "11922",
    "display" : "MADANACO"
  },
  {
    "code" : "12963",
    "display" : "MADRA"
  },
  {
    "code" : "3241",
    "display" : "MADRAIKEIMASAU"
  },
  {
    "code" : "4224",
    "display" : "MADRALI"
  },
  {
    "code" : "7669",
    "display" : "MADRAYA"
  },
  {
    "code" : "6670",
    "display" : "MAELA"
  },
  {
    "code" : "5549",
    "display" : "MAGIMAGI"
  },
  {
    "code" : "7882",
    "display" : "MAGODRO"
  },
  {
    "code" : "345",
    "display" : "MAKAYA"
  },
  {
    "code" : "2288",
    "display" : "MAKIRIKIRI"
  },
  {
    "code" : "4462",
    "display" : "MAKITOGA"
  },
  {
    "code" : "9768",
    "display" : "MAKODRAGA"
  },
  {
    "code" : "6775",
    "display" : "MAKOI"
  },
  {
    "code" : "5562",
    "display" : "MAKUBU"
  },
  {
    "code" : "12383",
    "display" : "MAKUBUNIGONE"
  },
  {
    "code" : "4808",
    "display" : "MAKUBUNIMATE"
  },
  {
    "code" : "4815",
    "display" : "MAKUBUNIMATE"
  },
  {
    "code" : "4910",
    "display" : "MAKULUVA"
  },
  {
    "code" : "986",
    "display" : "MALA"
  },
  {
    "code" : "11934",
    "display" : "MALAKE"
  },
  {
    "code" : "9655",
    "display" : "MALAKE"
  },
  {
    "code" : "6370",
    "display" : "MALAQEO"
  },
  {
    "code" : "1682",
    "display" : "MALAWAI"
  },
  {
    "code" : "3194",
    "display" : "MALAWAI"
  },
  {
    "code" : "3763",
    "display" : "MALAWAI"
  },
  {
    "code" : "978",
    "display" : "MALELE"
  },
  {
    "code" : "4221",
    "display" : "MALEVU"
  },
  {
    "code" : "1683",
    "display" : "MALI"
  },
  {
    "code" : "2842",
    "display" : "MALI"
  },
  {
    "code" : "3021",
    "display" : "MALI"
  },
  {
    "code" : "8942",
    "display" : "MALI (KAI MALI)"
  },
  {
    "code" : "4373",
    "display" : "MALIA"
  },
  {
    "code" : "963",
    "display" : "MALIEWAQA"
  },
  {
    "code" : "5757",
    "display" : "MALILA"
  },
  {
    "code" : "6068",
    "display" : "MALILA"
  },
  {
    "code" : "12034",
    "display" : "MALIMA"
  },
  {
    "code" : "2873",
    "display" : "MALIMA"
  },
  {
    "code" : "6465",
    "display" : "MALIMA"
  },
  {
    "code" : "4099",
    "display" : "MALIVU"
  },
  {
    "code" : "9328",
    "display" : "MALODAMU"
  },
  {
    "code" : "12749",
    "display" : "MALOI"
  },
  {
    "code" : "12268",
    "display" : "MALOIKULI"
  },
  {
    "code" : "12446",
    "display" : "MALOIVANUA"
  },
  {
    "code" : "5072",
    "display" : "MALOIVANUA"
  },
  {
    "code" : "5074",
    "display" : "MALOIWAI"
  },
  {
    "code" : "5183",
    "display" : "MALOKU"
  },
  {
    "code" : "7032",
    "display" : "MALOLO"
  },
  {
    "code" : "8524",
    "display" : "MALOLO"
  },
  {
    "code" : "1793",
    "display" : "MALOMAI"
  },
  {
    "code" : "9546",
    "display" : "MALOMALO"
  },
  {
    "code" : "12447",
    "display" : "MALOWAI"
  },
  {
    "code" : "6994",
    "display" : "MALOYA"
  },
  {
    "code" : "3367",
    "display" : "MALUA"
  },
  {
    "code" : "8454",
    "display" : "MALUA"
  },
  {
    "code" : "11013",
    "display" : "MALUGU"
  },
  {
    "code" : "2071",
    "display" : "MALUWA"
  },
  {
    "code" : "885",
    "display" : "MALUWA"
  },
  {
    "code" : "2558",
    "display" : "MAMI"
  },
  {
    "code" : "6245",
    "display" : "MAMILEVU"
  },
  {
    "code" : "4709",
    "display" : "MANA"
  },
  {
    "code" : "8",
    "display" : "MANA"
  },
  {
    "code" : "3371",
    "display" : "MANONO"
  },
  {
    "code" : "3645",
    "display" : "MANUKALOU"
  },
  {
    "code" : "916",
    "display" : "MANUKIBA"
  },
  {
    "code" : "6004",
    "display" : "MANUKU"
  },
  {
    "code" : "5107",
    "display" : "MANUKUICAKE"
  },
  {
    "code" : "4089",
    "display" : "MANUKUIRA"
  },
  {
    "code" : "5118",
    "display" : "MANUKUIRA"
  },
  {
    "code" : "5268",
    "display" : "MANUKUIRA"
  },
  {
    "code" : "5313",
    "display" : "MANUKUISAU"
  },
  {
    "code" : "12137",
    "display" : "MANUMANUWAQA"
  },
  {
    "code" : "1035",
    "display" : "MANUQILA"
  },
  {
    "code" : "320",
    "display" : "MANUQILA"
  },
  {
    "code" : "2234",
    "display" : "MANUTE"
  },
  {
    "code" : "8981",
    "display" : "MANUYAVA"
  },
  {
    "code" : "10808",
    "display" : "MARAKI"
  },
  {
    "code" : "10879",
    "display" : "MARAKI"
  },
  {
    "code" : "11481",
    "display" : "MARAKI"
  },
  {
    "code" : "11491",
    "display" : "MARAKI"
  },
  {
    "code" : "11688",
    "display" : "MARAKI"
  },
  {
    "code" : "11916",
    "display" : "MARAKIBATI"
  },
  {
    "code" : "11784",
    "display" : "MARAKIBUI"
  },
  {
    "code" : "11855",
    "display" : "MARAKIBUI"
  },
  {
    "code" : "11828",
    "display" : "MARAKIKA"
  },
  {
    "code" : "11495",
    "display" : "MARAKILEVU"
  },
  {
    "code" : "11822",
    "display" : "MARAKILEWA"
  },
  {
    "code" : "11326",
    "display" : "MARAKILOKOLOKO"
  },
  {
    "code" : "11890",
    "display" : "MARAKIMATAUSE"
  },
  {
    "code" : "11817",
    "display" : "MARAKIRUA"
  },
  {
    "code" : "11443",
    "display" : "MARAKISOVU"
  },
  {
    "code" : "11375",
    "display" : "MARAKISUKA"
  },
  {
    "code" : "11387",
    "display" : "MARAKISUKA"
  },
  {
    "code" : "11807",
    "display" : "MARAKISUSU"
  },
  {
    "code" : "11738",
    "display" : "MARAKITEVU"
  },
  {
    "code" : "7074",
    "display" : "MARAKIVELI"
  },
  {
    "code" : "10866",
    "display" : "MARAKIVUGA"
  },
  {
    "code" : "11757",
    "display" : "MARAKIWAQA"
  },
  {
    "code" : "11267",
    "display" : "MARANAQAVOTA"
  },
  {
    "code" : "11067",
    "display" : "MARANIBA"
  },
  {
    "code" : "11039",
    "display" : "MARANIKAVULA"
  },
  {
    "code" : "9880",
    "display" : "MARANIVUKAVUKA"
  },
  {
    "code" : "9982",
    "display" : "MARASAKUKA"
  },
  {
    "code" : "2624",
    "display" : "MARAVU"
  },
  {
    "code" : "2825",
    "display" : "MARAVU"
  },
  {
    "code" : "2142",
    "display" : "MAREKABA"
  },
  {
    "code" : "399",
    "display" : "MARIKO"
  },
  {
    "code" : "1692",
    "display" : "MARINO"
  },
  {
    "code" : "1868",
    "display" : "MARINO"
  },
  {
    "code" : "6177",
    "display" : "MARISE"
  },
  {
    "code" : "8140",
    "display" : "MAROU"
  },
  {
    "code" : "11240",
    "display" : "MAROU (KAI MAROU)"
  },
  {
    "code" : "3335",
    "display" : "MASA"
  },
  {
    "code" : "11003",
    "display" : "MASALA"
  },
  {
    "code" : "11959",
    "display" : "MASAU"
  },
  {
    "code" : "3535",
    "display" : "MASAWALEVU"
  },
  {
    "code" : "1",
    "display" : "MASEKONALAGI"
  },
  {
    "code" : "5126",
    "display" : "MASICAKE"
  },
  {
    "code" : "2053",
    "display" : "MASICIWA"
  },
  {
    "code" : "5124",
    "display" : "MASIRA"
  },
  {
    "code" : "9084",
    "display" : "MASIRAITENA"
  },
  {
    "code" : "9621",
    "display" : "MASIRAITENA"
  },
  {
    "code" : "9168",
    "display" : "MASIRAITENA (KAI SAIVOU)"
  },
  {
    "code" : "3211",
    "display" : "MASITUKUCA"
  },
  {
    "code" : "8877",
    "display" : "MASITUNAVUA"
  },
  {
    "code" : "3222",
    "display" : "MASIVAU"
  },
  {
    "code" : "1513",
    "display" : "MATA"
  },
  {
    "code" : "4181",
    "display" : "MATA"
  },
  {
    "code" : "4692",
    "display" : "MATA"
  },
  {
    "code" : "4693",
    "display" : "MATA"
  },
  {
    "code" : "3627",
    "display" : "MATACAKA"
  },
  {
    "code" : "8286",
    "display" : "MATACAKE"
  },
  {
    "code" : "25",
    "display" : "MATACAWA"
  },
  {
    "code" : "270",
    "display" : "MATACAWA"
  },
  {
    "code" : "8741",
    "display" : "MATACAWA"
  },
  {
    "code" : "12084",
    "display" : "MATACO"
  },
  {
    "code" : "9551",
    "display" : "MATADAWASAMU"
  },
  {
    "code" : "231",
    "display" : "MATADRAGA"
  },
  {
    "code" : "11282",
    "display" : "MATADRIU (KAI WELITOA)"
  },
  {
    "code" : "12940",
    "display" : "MATAI"
  },
  {
    "code" : "3376",
    "display" : "MATAI"
  },
  {
    "code" : "3633",
    "display" : "MATAI"
  },
  {
    "code" : "5296",
    "display" : "MATAI"
  },
  {
    "code" : "5328",
    "display" : "MATAI"
  },
  {
    "code" : "4105",
    "display" : "MATAI (LEMAKI)"
  },
  {
    "code" : "7647",
    "display" : "MATAIBAU"
  },
  {
    "code" : "12339",
    "display" : "MATAIBE"
  },
  {
    "code" : "604",
    "display" : "MATAIBITO"
  },
  {
    "code" : "3634",
    "display" : "MATAIBUROTU"
  },
  {
    "code" : "12136",
    "display" : "MATAICOLO"
  },
  {
    "code" : "12937",
    "display" : "MATAIDAMU(EXTINCT)"
  },
  {
    "code" : "11110",
    "display" : "MATAIDAVETA"
  },
  {
    "code" : "2818",
    "display" : "MATAIDEKE"
  },
  {
    "code" : "10043",
    "display" : "MATAIDREKE"
  },
  {
    "code" : "10177",
    "display" : "MATAIDREKE"
  },
  {
    "code" : "1322",
    "display" : "MATAIDROUDROU"
  },
  {
    "code" : "1417",
    "display" : "MATAIDROUDROU"
  },
  {
    "code" : "5738",
    "display" : "MATAIDROUDROU"
  },
  {
    "code" : "12669",
    "display" : "MATAIELA"
  },
  {
    "code" : "12018",
    "display" : "MATAIGAU"
  },
  {
    "code" : "2044",
    "display" : "MATAIKADAVU"
  },
  {
    "code" : "9522",
    "display" : "MATAIKARA"
  },
  {
    "code" : "2054",
    "display" : "MATAIKORO"
  },
  {
    "code" : "1563",
    "display" : "MATAIKORO(KAI WAI)"
  },
  {
    "code" : "11701",
    "display" : "MATAIKUBUNA"
  },
  {
    "code" : "9207",
    "display" : "MATAIKURO"
  },
  {
    "code" : "12827",
    "display" : "MATAILAKEBA"
  },
  {
    "code" : "3971",
    "display" : "MATAILAKEBA"
  },
  {
    "code" : "8377",
    "display" : "MATAILATINI"
  },
  {
    "code" : "8415",
    "display" : "MATAILATINI"
  },
  {
    "code" : "3588",
    "display" : "MATAILAWAKI"
  },
  {
    "code" : "2752",
    "display" : "MATAILEVU"
  },
  {
    "code" : "7429",
    "display" : "MATAILOBAU"
  },
  {
    "code" : "7446",
    "display" : "MATAILOBAU"
  },
  {
    "code" : "798",
    "display" : "MATAILOBAU"
  },
  {
    "code" : "2180",
    "display" : "MATAILOGAUTO"
  },
  {
    "code" : "4055",
    "display" : "MATAIMALOU"
  },
  {
    "code" : "3639",
    "display" : "MATAINABALA"
  },
  {
    "code" : "5486",
    "display" : "MATAINABULICA"
  },
  {
    "code" : "7426",
    "display" : "MATAINACOVU"
  },
  {
    "code" : "5446",
    "display" : "MATAINADAWA"
  },
  {
    "code" : "2392",
    "display" : "MATAINADI"
  },
  {
    "code" : "7552",
    "display" : "MATAINADOI"
  },
  {
    "code" : "5220",
    "display" : "MATAINALOTA"
  },
  {
    "code" : "5600",
    "display" : "MATAINALOTA"
  },
  {
    "code" : "2715",
    "display" : "MATAINAMAWA"
  },
  {
    "code" : "7123",
    "display" : "MATAINAQEREKABA"
  },
  {
    "code" : "10629",
    "display" : "MATAINARO"
  },
  {
    "code" : "11448",
    "display" : "MATAINAVAKA"
  },
  {
    "code" : "11667",
    "display" : "MATAINIYAVU"
  },
  {
    "code" : "12185",
    "display" : "MATAINUKUOCA"
  },
  {
    "code" : "12207",
    "display" : "MATAINUKUOCA"
  },
  {
    "code" : "5011",
    "display" : "MATAIONO"
  },
  {
    "code" : "11595",
    "display" : "MATAIOVEA"
  },
  {
    "code" : "11101",
    "display" : "MATAIQEREQERE"
  },
  {
    "code" : "7887",
    "display" : "MATAIQEREQERE"
  },
  {
    "code" : "8043",
    "display" : "MATAIQEREQERE"
  },
  {
    "code" : "5320",
    "display" : "MATAIRASEA"
  },
  {
    "code" : "12889",
    "display" : "MATAIROKO"
  },
  {
    "code" : "10967",
    "display" : "MATAISAU"
  },
  {
    "code" : "11312",
    "display" : "MATAISAU"
  },
  {
    "code" : "3737",
    "display" : "MATAISAU"
  },
  {
    "code" : "5711",
    "display" : "MATAISAU"
  },
  {
    "code" : "7685",
    "display" : "MATAISAVULEVU"
  },
  {
    "code" : "1787",
    "display" : "MATAISEA"
  },
  {
    "code" : "10494",
    "display" : "MATAISOLIA"
  },
  {
    "code" : "7889",
    "display" : "MATAISOLOIRA"
  },
  {
    "code" : "12055",
    "display" : "MATAITELAU"
  },
  {
    "code" : "2070",
    "display" : "MATAITOGA"
  },
  {
    "code" : "2081",
    "display" : "MATAITOGA"
  },
  {
    "code" : "3958",
    "display" : "MATAITOGA"
  },
  {
    "code" : "6862",
    "display" : "MATAITOGA"
  },
  {
    "code" : "7686",
    "display" : "MATAITOGA"
  },
  {
    "code" : "3260",
    "display" : "MATAITUBALEVU"
  },
  {
    "code" : "12219",
    "display" : "MATAIVUDA"
  },
  {
    "code" : "12133",
    "display" : "MATAIVUNILAUCI"
  },
  {
    "code" : "3673",
    "display" : "MATAIWELAGI"
  },
  {
    "code" : "12476",
    "display" : "MATAKALOKALO"
  },
  {
    "code" : "6787",
    "display" : "MATAKANASULO"
  },
  {
    "code" : "9674",
    "display" : "MATAKASAVU"
  },
  {
    "code" : "9492",
    "display" : "MATAKASEI"
  },
  {
    "code" : "4032",
    "display" : "MATAKEI"
  },
  {
    "code" : "339",
    "display" : "MATAKI"
  },
  {
    "code" : "11973",
    "display" : "MATAKIBAU"
  },
  {
    "code" : "11985",
    "display" : "MATAKIBAU"
  },
  {
    "code" : "12115",
    "display" : "MATAKIBAU"
  },
  {
    "code" : "12131",
    "display" : "MATAKIBAU"
  },
  {
    "code" : "5322",
    "display" : "MATAKIBAU"
  },
  {
    "code" : "11991",
    "display" : "MATAKIBAU(NAISOGO)"
  },
  {
    "code" : "4467",
    "display" : "MATAKILAUWA"
  },
  {
    "code" : "3861",
    "display" : "MATAKIWAI"
  },
  {
    "code" : "9434",
    "display" : "MATAKIWAI"
  },
  {
    "code" : "12067",
    "display" : "MATAKONAGA"
  },
  {
    "code" : "6365",
    "display" : "MATAKUTA"
  },
  {
    "code" : "6638",
    "display" : "MATAKUTA"
  },
  {
    "code" : "9465",
    "display" : "MATALALI"
  },
  {
    "code" : "616",
    "display" : "MATALAMILAMI"
  },
  {
    "code" : "370",
    "display" : "MATALAQERE"
  },
  {
    "code" : "11119",
    "display" : "MATALASE"
  },
  {
    "code" : "11174",
    "display" : "MATALASE"
  },
  {
    "code" : "6945",
    "display" : "MATALASE"
  },
  {
    "code" : "7617",
    "display" : "MATALASE"
  },
  {
    "code" : "9517",
    "display" : "MATALAWAKI"
  },
  {
    "code" : "12228",
    "display" : "MATALEVU"
  },
  {
    "code" : "3174",
    "display" : "MATALEVU"
  },
  {
    "code" : "9795",
    "display" : "MATALEVU"
  },
  {
    "code" : "1173",
    "display" : "MATALIMA"
  },
  {
    "code" : "2414",
    "display" : "MATALOLO"
  },
  {
    "code" : "10626",
    "display" : "MATAMATA"
  },
  {
    "code" : "2350",
    "display" : "MATAMATA"
  },
  {
    "code" : "3270",
    "display" : "MATAMATA"
  },
  {
    "code" : "3293",
    "display" : "MATAMATA"
  },
  {
    "code" : "3349",
    "display" : "MATAMATA"
  },
  {
    "code" : "8171",
    "display" : "MATAMATA"
  },
  {
    "code" : "8346",
    "display" : "MATAMATA"
  },
  {
    "code" : "295",
    "display" : "MATAMAYAWA"
  },
  {
    "code" : "9247",
    "display" : "MATAMEIRABEA"
  },
  {
    "code" : "6150",
    "display" : "MATAMEITUBU"
  },
  {
    "code" : "7105",
    "display" : "MATAMEIVOLA"
  },
  {
    "code" : "7435",
    "display" : "MATAMEIVUAKA"
  },
  {
    "code" : "11015",
    "display" : "MATANA"
  },
  {
    "code" : "5078",
    "display" : "MATANA"
  },
  {
    "code" : "6937",
    "display" : "MATANA"
  },
  {
    "code" : "7959",
    "display" : "MATANA"
  },
  {
    "code" : "8044",
    "display" : "MATANA"
  },
  {
    "code" : "8770",
    "display" : "MATANA"
  },
  {
    "code" : "11294",
    "display" : "MATANABILALEVU"
  },
  {
    "code" : "1247",
    "display" : "MATANABUA"
  },
  {
    "code" : "6312",
    "display" : "MATANACAGO"
  },
  {
    "code" : "11992",
    "display" : "MATANACIKA(BETE)"
  },
  {
    "code" : "9438",
    "display" : "MATANACOVU"
  },
  {
    "code" : "4767",
    "display" : "MATANADONU"
  },
  {
    "code" : "4793",
    "display" : "MATANADONU"
  },
  {
    "code" : "7140",
    "display" : "MATANADONU"
  },
  {
    "code" : "8710",
    "display" : "MATANADONU"
  },
  {
    "code" : "2243",
    "display" : "MATANAIRA"
  },
  {
    "code" : "3611",
    "display" : "MATANAISESE"
  },
  {
    "code" : "2314",
    "display" : "MATANAKACUWAI"
  },
  {
    "code" : "6419",
    "display" : "MATANAKEREI"
  },
  {
    "code" : "8536",
    "display" : "MATANAKOVU"
  },
  {
    "code" : "4531",
    "display" : "MATANALEVU"
  },
  {
    "code" : "8404",
    "display" : "MATANASA"
  },
  {
    "code" : "9479",
    "display" : "MATANASAU"
  },
  {
    "code" : "3706",
    "display" : "MATANASAVU"
  },
  {
    "code" : "3573",
    "display" : "MATANASEI"
  },
  {
    "code" : "6739",
    "display" : "MATANATOA"
  },
  {
    "code" : "10532",
    "display" : "MATANATU"
  },
  {
    "code" : "11430",
    "display" : "MATANAVAKA"
  },
  {
    "code" : "10249",
    "display" : "MATANAVATU"
  },
  {
    "code" : "621",
    "display" : "MATANAVATU"
  },
  {
    "code" : "8540",
    "display" : "MATANAVATU"
  },
  {
    "code" : "9948",
    "display" : "MATANAVATU"
  },
  {
    "code" : "12562",
    "display" : "MATANAVUGA"
  },
  {
    "code" : "2864",
    "display" : "MATANIBURE"
  },
  {
    "code" : "8896",
    "display" : "MATANIBURE"
  },
  {
    "code" : "400",
    "display" : "MATANIBUYA"
  },
  {
    "code" : "6868",
    "display" : "MATANICIRICIRI"
  },
  {
    "code" : "7007",
    "display" : "MATANICIRICIRI"
  },
  {
    "code" : "10153",
    "display" : "MATANIDAU"
  },
  {
    "code" : "11907",
    "display" : "MATANIDUBA"
  },
  {
    "code" : "12231",
    "display" : "MATANIDUBA"
  },
  {
    "code" : "12222",
    "display" : "MATANIIKA"
  },
  {
    "code" : "6636",
    "display" : "MATANIIKADROKA"
  },
  {
    "code" : "11917",
    "display" : "MATANIKORO"
  },
  {
    "code" : "11935",
    "display" : "MATANIKORO"
  },
  {
    "code" : "2023",
    "display" : "MATANIKORO"
  },
  {
    "code" : "3662",
    "display" : "MATANIKORO"
  },
  {
    "code" : "3698",
    "display" : "MATANIKORO"
  },
  {
    "code" : "4855",
    "display" : "MATANIKORO"
  },
  {
    "code" : "5397",
    "display" : "MATANIKORO"
  },
  {
    "code" : "5428",
    "display" : "MATANIKORO"
  },
  {
    "code" : "5522",
    "display" : "MATANIKORO"
  },
  {
    "code" : "5555",
    "display" : "MATANIKORO"
  },
  {
    "code" : "580",
    "display" : "MATANIKORO"
  },
  {
    "code" : "588",
    "display" : "MATANIKORO"
  },
  {
    "code" : "6564",
    "display" : "MATANIKORO"
  },
  {
    "code" : "6609",
    "display" : "MATANIKORO"
  },
  {
    "code" : "4376",
    "display" : "MATANIKOROISAWANA"
  },
  {
    "code" : "4237",
    "display" : "MATANIKOROTU"
  },
  {
    "code" : "6769",
    "display" : "MATANIKOROVATU"
  },
  {
    "code" : "6748",
    "display" : "MATANIKUTU"
  },
  {
    "code" : "6757",
    "display" : "MATANIKUTU"
  },
  {
    "code" : "10737",
    "display" : "MATANIMARA"
  },
  {
    "code" : "2789",
    "display" : "MATANIMEYAU"
  },
  {
    "code" : "6641",
    "display" : "MATANIMO"
  },
  {
    "code" : "6632",
    "display" : "MATANIMOTO"
  },
  {
    "code" : "8323",
    "display" : "MATANIQARA"
  },
  {
    "code" : "8399",
    "display" : "MATANIQARA"
  },
  {
    "code" : "9886",
    "display" : "MATANIQARA"
  },
  {
    "code" : "8066",
    "display" : "MATANIQAVI"
  },
  {
    "code" : "11818",
    "display" : "MATANISIGA"
  },
  {
    "code" : "12333",
    "display" : "MATANISIGA"
  },
  {
    "code" : "2244",
    "display" : "MATANISIGA"
  },
  {
    "code" : "8189",
    "display" : "MATANISIGA"
  },
  {
    "code" : "4149",
    "display" : "MATANISUWE"
  },
  {
    "code" : "3392",
    "display" : "MATANITIRO"
  },
  {
    "code" : "4791",
    "display" : "MATANITOBU"
  },
  {
    "code" : "4654",
    "display" : "MATANITORA"
  },
  {
    "code" : "9222",
    "display" : "MATANITUBA"
  },
  {
    "code" : "2168",
    "display" : "MATANITURUKU"
  },
  {
    "code" : "2918",
    "display" : "MATANITUVU"
  },
  {
    "code" : "10950",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "11968",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "11997",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "12758",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "3468",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "5042",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "5216",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "5242",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "5285",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "5294",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "5307",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "5323",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "6082",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "6093",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "9839",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "4900",
    "display" : "MATANIVUNUKU"
  },
  {
    "code" : "11186",
    "display" : "MATANIWAI"
  },
  {
    "code" : "11765",
    "display" : "MATANIWAI"
  },
  {
    "code" : "2012",
    "display" : "MATANIWAI"
  },
  {
    "code" : "2370",
    "display" : "MATANIWAI"
  },
  {
    "code" : "2450",
    "display" : "MATANIWAI"
  },
  {
    "code" : "2945",
    "display" : "MATANIWAI"
  },
  {
    "code" : "3709",
    "display" : "MATANIWAI"
  },
  {
    "code" : "4010",
    "display" : "MATANIWAI"
  },
  {
    "code" : "4075",
    "display" : "MATANIWAI"
  },
  {
    "code" : "4476",
    "display" : "MATANIWAI"
  },
  {
    "code" : "4481",
    "display" : "MATANIWAI"
  },
  {
    "code" : "5112",
    "display" : "MATANIWAI"
  },
  {
    "code" : "5177",
    "display" : "MATANIWAI"
  },
  {
    "code" : "5768",
    "display" : "MATANIWAI"
  },
  {
    "code" : "7381",
    "display" : "MATANIWAI"
  },
  {
    "code" : "7443",
    "display" : "MATANIWAI"
  },
  {
    "code" : "7619",
    "display" : "MATANIWAI"
  },
  {
    "code" : "2204",
    "display" : "MATANIWAQA"
  },
  {
    "code" : "11063",
    "display" : "MATANIYALA"
  },
  {
    "code" : "5371",
    "display" : "MATANUKUYAWENI"
  },
  {
    "code" : "8012",
    "display" : "MATAONO"
  },
  {
    "code" : "8537",
    "display" : "MATAOTAVUNI"
  },
  {
    "code" : "2068",
    "display" : "MATAPULE"
  },
  {
    "code" : "2228",
    "display" : "MATAPULE"
  },
  {
    "code" : "9530",
    "display" : "MATARAVUA"
  },
  {
    "code" : "3046",
    "display" : "MATAREBATA"
  },
  {
    "code" : "3755",
    "display" : "MATARI"
  },
  {
    "code" : "1680",
    "display" : "MATARICAGI"
  },
  {
    "code" : "5742",
    "display" : "MATARICAGI"
  },
  {
    "code" : "763",
    "display" : "MATARISIGA"
  },
  {
    "code" : "9184",
    "display" : "MATARISIGA"
  },
  {
    "code" : "9201",
    "display" : "MATARISIGA"
  },
  {
    "code" : "9274",
    "display" : "MATARISIGA"
  },
  {
    "code" : "999",
    "display" : "MATARISIGA"
  },
  {
    "code" : "10981",
    "display" : "MATARUA"
  },
  {
    "code" : "1117",
    "display" : "MATARUA"
  },
  {
    "code" : "1132",
    "display" : "MATARUA"
  },
  {
    "code" : "6987",
    "display" : "MATARUA"
  },
  {
    "code" : "715",
    "display" : "MATARUA"
  },
  {
    "code" : "8279",
    "display" : "MATARUA"
  },
  {
    "code" : "8416",
    "display" : "MATARUA"
  },
  {
    "code" : "8858",
    "display" : "MATARUA"
  },
  {
    "code" : "8871",
    "display" : "MATARUA"
  },
  {
    "code" : "9602",
    "display" : "MATARUA"
  },
  {
    "code" : "9883",
    "display" : "MATARUA"
  },
  {
    "code" : "9374",
    "display" : "MATASALATO"
  },
  {
    "code" : "6694",
    "display" : "MATASALIA"
  },
  {
    "code" : "10921",
    "display" : "MATASAU"
  },
  {
    "code" : "10930",
    "display" : "MATASAU"
  },
  {
    "code" : "11104",
    "display" : "MATASAU"
  },
  {
    "code" : "11549",
    "display" : "MATASAU"
  },
  {
    "code" : "11892",
    "display" : "MATASAU"
  },
  {
    "code" : "11988",
    "display" : "MATASAU"
  },
  {
    "code" : "12082",
    "display" : "MATASAU"
  },
  {
    "code" : "12427",
    "display" : "MATASAU"
  },
  {
    "code" : "12691",
    "display" : "MATASAU"
  },
  {
    "code" : "4566",
    "display" : "MATASAU"
  },
  {
    "code" : "4824",
    "display" : "MATASAU"
  },
  {
    "code" : "4898",
    "display" : "MATASAU"
  },
  {
    "code" : "6750",
    "display" : "MATASAU"
  },
  {
    "code" : "6755",
    "display" : "MATASAU"
  },
  {
    "code" : "6761",
    "display" : "MATASAU"
  },
  {
    "code" : "6780",
    "display" : "MATASAU"
  },
  {
    "code" : "6825",
    "display" : "MATASAU"
  },
  {
    "code" : "6831",
    "display" : "MATASAU"
  },
  {
    "code" : "6836",
    "display" : "MATASAU"
  },
  {
    "code" : "7049",
    "display" : "MATASAU"
  },
  {
    "code" : "11543",
    "display" : "MATASAU(KAI NABILIA/NAITASIRI)"
  },
  {
    "code" : "11555",
    "display" : "MATASAU(KAI NABILIA/NAITASIRI)"
  },
  {
    "code" : "12301",
    "display" : "MATASAWA"
  },
  {
    "code" : "4228",
    "display" : "MATASAWA"
  },
  {
    "code" : "6619",
    "display" : "MATASAWAISINU"
  },
  {
    "code" : "1491",
    "display" : "MATASAWALEVU"
  },
  {
    "code" : "3100",
    "display" : "MATASAWALEVU"
  },
  {
    "code" : "5821",
    "display" : "MATASAWALEVU"
  },
  {
    "code" : "5935",
    "display" : "MATASAWALEVU"
  },
  {
    "code" : "5990",
    "display" : "MATASAWALEVU"
  },
  {
    "code" : "10216",
    "display" : "MATASO"
  },
  {
    "code" : "10328",
    "display" : "MATASO"
  },
  {
    "code" : "3473",
    "display" : "MATASO"
  },
  {
    "code" : "7706",
    "display" : "MATASO"
  },
  {
    "code" : "7908",
    "display" : "MATASO"
  },
  {
    "code" : "4118",
    "display" : "MATASOATA"
  },
  {
    "code" : "6360",
    "display" : "MATASOATA"
  },
  {
    "code" : "8513",
    "display" : "MATATINI"
  },
  {
    "code" : "8401",
    "display" : "MATATOLU"
  },
  {
    "code" : "3743",
    "display" : "MATATUBA"
  },
  {
    "code" : "3761",
    "display" : "MATATUBA"
  },
  {
    "code" : "11829",
    "display" : "MATAUTA"
  },
  {
    "code" : "10783",
    "display" : "MATAVA"
  },
  {
    "code" : "11920",
    "display" : "MATAVA"
  },
  {
    "code" : "2727",
    "display" : "MATAVATU"
  },
  {
    "code" : "8777",
    "display" : "MATAVATU"
  },
  {
    "code" : "11585",
    "display" : "MATAVIA"
  },
  {
    "code" : "11792",
    "display" : "MATAVUKICA"
  },
  {
    "code" : "12190",
    "display" : "MATAVULE"
  },
  {
    "code" : "5073",
    "display" : "MATAVULE"
  },
  {
    "code" : "3885",
    "display" : "MATAVULI"
  },
  {
    "code" : "10107",
    "display" : "MATAVULONI"
  },
  {
    "code" : "10955",
    "display" : "MATAVURA"
  },
  {
    "code" : "11018",
    "display" : "MATAVURA"
  },
  {
    "code" : "2274",
    "display" : "MATAVURA"
  },
  {
    "code" : "3308",
    "display" : "MATAVURA"
  },
  {
    "code" : "4417",
    "display" : "MATAVURALEVUICAKE"
  },
  {
    "code" : "4418",
    "display" : "MATAVURALEVUISAWANA"
  },
  {
    "code" : "9445",
    "display" : "MATAWAILEVU"
  },
  {
    "code" : "9585",
    "display" : "MATAWAIVURE"
  },
  {
    "code" : "573",
    "display" : "MATAWALU"
  },
  {
    "code" : "8968",
    "display" : "MATAWAQA"
  },
  {
    "code" : "8713",
    "display" : "MATENALO"
  },
  {
    "code" : "259",
    "display" : "MATENIWAI"
  },
  {
    "code" : "7399",
    "display" : "MATI"
  },
  {
    "code" : "6418",
    "display" : "MATIAVAI"
  },
  {
    "code" : "11726",
    "display" : "MATILEKA"
  },
  {
    "code" : "1623",
    "display" : "MATOVO"
  },
  {
    "code" : "195",
    "display" : "MATUKU"
  },
  {
    "code" : "3003",
    "display" : "MATUKU"
  },
  {
    "code" : "5006",
    "display" : "MATUKU"
  },
  {
    "code" : "6017",
    "display" : "MATUKU"
  },
  {
    "code" : "7581",
    "display" : "MATUKU"
  },
  {
    "code" : "8489",
    "display" : "MATUKU"
  },
  {
    "code" : "890",
    "display" : "MATUKU"
  },
  {
    "code" : "3980",
    "display" : "MAUCORI"
  },
  {
    "code" : "2219",
    "display" : "MAUMI"
  },
  {
    "code" : "2674",
    "display" : "MAUMI"
  },
  {
    "code" : "4439",
    "display" : "MAUMI"
  },
  {
    "code" : "12477",
    "display" : "MAUTA"
  },
  {
    "code" : "9369",
    "display" : "MAWA"
  },
  {
    "code" : "9692",
    "display" : "MAWA"
  },
  {
    "code" : "3930",
    "display" : "MEDRE"
  },
  {
    "code" : "12004",
    "display" : "MEREKE"
  },
  {
    "code" : "5842",
    "display" : "MEREKE"
  },
  {
    "code" : "11177",
    "display" : "MIDRA"
  },
  {
    "code" : "5659",
    "display" : "MOALA"
  },
  {
    "code" : "8384",
    "display" : "MOCEVAKASIGA"
  },
  {
    "code" : "9242",
    "display" : "MODI"
  },
  {
    "code" : "3168",
    "display" : "MODRIKI"
  },
  {
    "code" : "4351",
    "display" : "MOKANI"
  },
  {
    "code" : "7101",
    "display" : "MOKANI"
  },
  {
    "code" : "2333",
    "display" : "MOKEYA"
  },
  {
    "code" : "3659",
    "display" : "MOKOWINI"
  },
  {
    "code" : "2903",
    "display" : "MOLAU"
  },
  {
    "code" : "1965",
    "display" : "MOLI"
  },
  {
    "code" : "816",
    "display" : "MOLI"
  },
  {
    "code" : "7704",
    "display" : "MOLIMAKETE"
  },
  {
    "code" : "8977",
    "display" : "MOLIMATAKOSA"
  },
  {
    "code" : "5837",
    "display" : "MOLINAIYARA"
  },
  {
    "code" : "12353",
    "display" : "MOLITAQIRI"
  },
  {
    "code" : "8342",
    "display" : "MOLITI"
  },
  {
    "code" : "5281",
    "display" : "MONALAU"
  },
  {
    "code" : "10530",
    "display" : "MONIA"
  },
  {
    "code" : "3218",
    "display" : "MONO"
  },
  {
    "code" : "11167",
    "display" : "MOSA"
  },
  {
    "code" : "12407",
    "display" : "MOSI"
  },
  {
    "code" : "8143",
    "display" : "MOSIDI"
  },
  {
    "code" : "8623",
    "display" : "MOSIDI"
  },
  {
    "code" : "6731",
    "display" : "MOTA"
  },
  {
    "code" : "8475",
    "display" : "MOTA"
  },
  {
    "code" : "9694",
    "display" : "MOTI"
  },
  {
    "code" : "7189",
    "display" : "MOTOIRATU"
  },
  {
    "code" : "7564",
    "display" : "MOTONOKA"
  },
  {
    "code" : "11635",
    "display" : "MOTURIKI"
  },
  {
    "code" : "11981",
    "display" : "MOTURIKI"
  },
  {
    "code" : "4156",
    "display" : "MOTUTU"
  },
  {
    "code" : "10977",
    "display" : "MOWARO"
  },
  {
    "code" : "2209",
    "display" : "MUA"
  },
  {
    "code" : "2670",
    "display" : "MUA"
  },
  {
    "code" : "2995",
    "display" : "MUA"
  },
  {
    "code" : "3524",
    "display" : "MUA"
  },
  {
    "code" : "9104",
    "display" : "MUA"
  },
  {
    "code" : "9198",
    "display" : "MUA"
  },
  {
    "code" : "9699",
    "display" : "MUA"
  },
  {
    "code" : "3436",
    "display" : "MUAICAKAU"
  },
  {
    "code" : "3464",
    "display" : "MUAICAKAU"
  },
  {
    "code" : "3477",
    "display" : "MUAICAKAU"
  },
  {
    "code" : "6765",
    "display" : "MUAICOLO"
  },
  {
    "code" : "6837",
    "display" : "MUAICOLO"
  },
  {
    "code" : "6941",
    "display" : "MUAICOLO"
  },
  {
    "code" : "7247",
    "display" : "MUAICOLO"
  },
  {
    "code" : "7896",
    "display" : "MUAICOLO"
  },
  {
    "code" : "5344",
    "display" : "MUAIGAU"
  },
  {
    "code" : "7489",
    "display" : "MUAILAGI"
  },
  {
    "code" : "3400",
    "display" : "MUAILATI"
  },
  {
    "code" : "11016",
    "display" : "MUAILEVUKA"
  },
  {
    "code" : "11876",
    "display" : "MUAINABAKA"
  },
  {
    "code" : "12960",
    "display" : "MUAINAGALA"
  },
  {
    "code" : "7770",
    "display" : "MUAINASAU"
  },
  {
    "code" : "10488",
    "display" : "MUAIRA"
  },
  {
    "code" : "3518",
    "display" : "MUAIRA"
  },
  {
    "code" : "6902",
    "display" : "MUAIRA"
  },
  {
    "code" : "5239",
    "display" : "MUAIREWA"
  },
  {
    "code" : "5574",
    "display" : "MUAIREWA"
  },
  {
    "code" : "10453",
    "display" : "MUAITAVUKENA"
  },
  {
    "code" : "7442",
    "display" : "MUAITIVI"
  },
  {
    "code" : "2469",
    "display" : "MUAIUDU"
  },
  {
    "code" : "1709",
    "display" : "MUAIVUNITIVI"
  },
  {
    "code" : "1885",
    "display" : "MUAIVUNITIVI"
  },
  {
    "code" : "1039",
    "display" : "MUAIYATA"
  },
  {
    "code" : "1539",
    "display" : "MUALEVU"
  },
  {
    "code" : "10359",
    "display" : "MUANA"
  },
  {
    "code" : "10402",
    "display" : "MUANA"
  },
  {
    "code" : "10422",
    "display" : "MUANA"
  },
  {
    "code" : "10436",
    "display" : "MUANA"
  },
  {
    "code" : "10856",
    "display" : "MUANA"
  },
  {
    "code" : "11475",
    "display" : "MUANA"
  },
  {
    "code" : "692",
    "display" : "MUANA"
  },
  {
    "code" : "8563",
    "display" : "MUANA"
  },
  {
    "code" : "1431",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "2017",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "2294",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "2460",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "3949",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "5800",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "1607",
    "display" : "MUANAIRA"
  },
  {
    "code" : "2289",
    "display" : "MUANAIRA"
  },
  {
    "code" : "2351",
    "display" : "MUANAIRA"
  },
  {
    "code" : "4016",
    "display" : "MUANAIRA"
  },
  {
    "code" : "4095",
    "display" : "MUANAIRA"
  },
  {
    "code" : "5580",
    "display" : "MUANAIRA"
  },
  {
    "code" : "5755",
    "display" : "MUANAIRA"
  },
  {
    "code" : "6266",
    "display" : "MUANAIRA"
  },
  {
    "code" : "6633",
    "display" : "MUANAIRA"
  },
  {
    "code" : "6676",
    "display" : "MUANAIRA"
  },
  {
    "code" : "7408",
    "display" : "MUANAIRA"
  },
  {
    "code" : "7081",
    "display" : "MUANALEKA"
  },
  {
    "code" : "8225",
    "display" : "MUANAWENI"
  },
  {
    "code" : "4005",
    "display" : "MUANAYALI"
  },
  {
    "code" : "3506",
    "display" : "MUANI"
  },
  {
    "code" : "5889",
    "display" : "MUANICULA"
  },
  {
    "code" : "6339",
    "display" : "MUANICULA"
  },
  {
    "code" : "8873",
    "display" : "MUANICULA"
  },
  {
    "code" : "10900",
    "display" : "MUANIKAU"
  },
  {
    "code" : "3357",
    "display" : "MUANILAU"
  },
  {
    "code" : "3562",
    "display" : "MUANILAU"
  },
  {
    "code" : "11370",
    "display" : "MUANIMARA"
  },
  {
    "code" : "3556",
    "display" : "MUANINUKU"
  },
  {
    "code" : "3831",
    "display" : "MUANINUKU"
  },
  {
    "code" : "9637",
    "display" : "MUANISAVA"
  },
  {
    "code" : "3425",
    "display" : "MUANISOLO"
  },
  {
    "code" : "8692",
    "display" : "MUANITOKOLU"
  },
  {
    "code" : "10896",
    "display" : "MUANIVANUA"
  },
  {
    "code" : "4090",
    "display" : "MUANIVANUA"
  },
  {
    "code" : "8339",
    "display" : "MUANIVANUA"
  },
  {
    "code" : "3497",
    "display" : "MUANIVATU"
  },
  {
    "code" : "3766",
    "display" : "MUANIVATU"
  },
  {
    "code" : "4383",
    "display" : "MUANIVATU"
  },
  {
    "code" : "5250",
    "display" : "MUANIVATU"
  },
  {
    "code" : "3621",
    "display" : "MUANIWAQATU"
  },
  {
    "code" : "4385",
    "display" : "MUANUKU"
  },
  {
    "code" : "10557",
    "display" : "MUARARA"
  },
  {
    "code" : "12162",
    "display" : "MUARARA"
  },
  {
    "code" : "11148",
    "display" : "MUASARA"
  },
  {
    "code" : "10761",
    "display" : "MUATABU"
  },
  {
    "code" : "12590",
    "display" : "MUDUNABURE"
  },
  {
    "code" : "880",
    "display" : "MUDUNAMALI"
  },
  {
    "code" : "12587",
    "display" : "MUDUYA"
  },
  {
    "code" : "12811",
    "display" : "MULOMULO"
  },
  {
    "code" : "5141",
    "display" : "MUMUNA"
  },
  {
    "code" : "4270",
    "display" : "MURIMURI"
  },
  {
    "code" : "65",
    "display" : "MURIMURIA"
  },
  {
    "code" : "7237",
    "display" : "NAAIVICAGO"
  },
  {
    "code" : "1597",
    "display" : "NABA"
  },
  {
    "code" : "2398",
    "display" : "NABA"
  },
  {
    "code" : "9054",
    "display" : "NABA"
  },
  {
    "code" : "9810",
    "display" : "NABA"
  },
  {
    "code" : "2763",
    "display" : "NABABA"
  },
  {
    "code" : "3098",
    "display" : "NABABA"
  },
  {
    "code" : "7255",
    "display" : "NABABAIBOKA"
  },
  {
    "code" : "4517",
    "display" : "NABABITU"
  },
  {
    "code" : "153",
    "display" : "NABACAGI"
  },
  {
    "code" : "3017",
    "display" : "NABACI"
  },
  {
    "code" : "1920",
    "display" : "NABACOKO"
  },
  {
    "code" : "2018",
    "display" : "NABADAKAI"
  },
  {
    "code" : "5765",
    "display" : "NABADOVU"
  },
  {
    "code" : "11034",
    "display" : "NABADRAUDRAU"
  },
  {
    "code" : "3083",
    "display" : "NABAGASAU"
  },
  {
    "code" : "2441",
    "display" : "NABAI"
  },
  {
    "code" : "9628",
    "display" : "NABAIGALA"
  },
  {
    "code" : "9853",
    "display" : "NABAIGALA"
  },
  {
    "code" : "7093",
    "display" : "NABAIGASAU"
  },
  {
    "code" : "7369",
    "display" : "NABAIGASAU"
  },
  {
    "code" : "7868",
    "display" : "NABAIGASAU"
  },
  {
    "code" : "9471",
    "display" : "NABAIMATA"
  },
  {
    "code" : "11373",
    "display" : "NABAINIVUAKA"
  },
  {
    "code" : "11385",
    "display" : "NABAINIVUAKA"
  },
  {
    "code" : "10601",
    "display" : "NABAIQILI"
  },
  {
    "code" : "1290",
    "display" : "NABAIRA"
  },
  {
    "code" : "6943",
    "display" : "NABAITABUA"
  },
  {
    "code" : "7894",
    "display" : "NABAITABUA"
  },
  {
    "code" : "9286",
    "display" : "NABAIVUDI"
  },
  {
    "code" : "11053",
    "display" : "NABAKA"
  },
  {
    "code" : "11333",
    "display" : "NABAKA"
  },
  {
    "code" : "3344",
    "display" : "NABAKA"
  },
  {
    "code" : "5254",
    "display" : "NABAKA"
  },
  {
    "code" : "329",
    "display" : "NABAKAI"
  },
  {
    "code" : "12670",
    "display" : "NABAKANAWA"
  },
  {
    "code" : "4631",
    "display" : "NABAKANIBOKOLA"
  },
  {
    "code" : "3131",
    "display" : "NABAKAULOA"
  },
  {
    "code" : "1447",
    "display" : "NABAKEIRA"
  },
  {
    "code" : "1749",
    "display" : "NABAKEIRA"
  },
  {
    "code" : "1753",
    "display" : "NABAKEIRA"
  },
  {
    "code" : "1759",
    "display" : "NABAKEIRA"
  },
  {
    "code" : "4623",
    "display" : "NABAKIMATA"
  },
  {
    "code" : "8292",
    "display" : "NABAKIMOTU"
  },
  {
    "code" : "1273",
    "display" : "NABALA"
  },
  {
    "code" : "6548",
    "display" : "NABALA"
  },
  {
    "code" : "9139",
    "display" : "NABALABALA"
  },
  {
    "code" : "7343",
    "display" : "NABALABALAWA"
  },
  {
    "code" : "7892",
    "display" : "NABALABALAWA"
  },
  {
    "code" : "10336",
    "display" : "NABALAWA"
  },
  {
    "code" : "12560",
    "display" : "NABALAWA"
  },
  {
    "code" : "2559",
    "display" : "NABALAWA"
  },
  {
    "code" : "3718",
    "display" : "NABALAWA"
  },
  {
    "code" : "9449",
    "display" : "NABALAWA"
  },
  {
    "code" : "9957",
    "display" : "NABALAWA"
  },
  {
    "code" : "12243",
    "display" : "NABALAWAVERE"
  },
  {
    "code" : "6617",
    "display" : "NABALEA"
  },
  {
    "code" : "1456",
    "display" : "NABALEBALE"
  },
  {
    "code" : "1752",
    "display" : "NABALEBALE"
  },
  {
    "code" : "1757",
    "display" : "NABALEBALE"
  },
  {
    "code" : "1763",
    "display" : "NABALEBALE"
  },
  {
    "code" : "9558",
    "display" : "NABALEBALE"
  },
  {
    "code" : "9608",
    "display" : "NABALEBALE"
  },
  {
    "code" : "9813",
    "display" : "NABALEBALE"
  },
  {
    "code" : "9988",
    "display" : "NABALEBALE"
  },
  {
    "code" : "272",
    "display" : "NABALEI"
  },
  {
    "code" : "4291",
    "display" : "NABALEI"
  },
  {
    "code" : "8408",
    "display" : "NABALEI"
  },
  {
    "code" : "10294",
    "display" : "NABALESERE"
  },
  {
    "code" : "9804",
    "display" : "NABALESERE"
  },
  {
    "code" : "5826",
    "display" : "NABALEVU"
  },
  {
    "code" : "6883",
    "display" : "NABAMA"
  },
  {
    "code" : "6898",
    "display" : "NABAMA"
  },
  {
    "code" : "7726",
    "display" : "NABAMA"
  },
  {
    "code" : "8077",
    "display" : "NABAMA"
  },
  {
    "code" : "8091",
    "display" : "NABAMA"
  },
  {
    "code" : "8027",
    "display" : "NABAMA(KAI SOLOIRA)"
  },
  {
    "code" : "5794",
    "display" : "NABANA"
  },
  {
    "code" : "8539",
    "display" : "NABANIDAKAI"
  },
  {
    "code" : "3192",
    "display" : "NABANIKAIKAI"
  },
  {
    "code" : "364",
    "display" : "NABAOLI"
  },
  {
    "code" : "9315",
    "display" : "NABAQA"
  },
  {
    "code" : "11040",
    "display" : "NABARAMAI"
  },
  {
    "code" : "2113",
    "display" : "NABARAMAI"
  },
  {
    "code" : "7836",
    "display" : "NABARAMAI"
  },
  {
    "code" : "7981",
    "display" : "NABARAMAI"
  },
  {
    "code" : "8669",
    "display" : "NABARARA"
  },
  {
    "code" : "1474",
    "display" : "NABARAVI"
  },
  {
    "code" : "9535",
    "display" : "NABARAVI"
  },
  {
    "code" : "6190",
    "display" : "NABARE"
  },
  {
    "code" : "10152",
    "display" : "NABARI"
  },
  {
    "code" : "2055",
    "display" : "NABARIQI"
  },
  {
    "code" : "5589",
    "display" : "NABARIQI"
  },
  {
    "code" : "5758",
    "display" : "NABARIQI"
  },
  {
    "code" : "5772",
    "display" : "NABASA"
  },
  {
    "code" : "7202",
    "display" : "NABASAGA"
  },
  {
    "code" : "213",
    "display" : "NABASAU"
  },
  {
    "code" : "6496",
    "display" : "NABASERE"
  },
  {
    "code" : "6164",
    "display" : "NABASIGA"
  },
  {
    "code" : "5982",
    "display" : "NABATAVO"
  },
  {
    "code" : "10124",
    "display" : "NABATI"
  },
  {
    "code" : "1458",
    "display" : "NABATI"
  },
  {
    "code" : "1764",
    "display" : "NABATI"
  },
  {
    "code" : "4560",
    "display" : "NABATI"
  },
  {
    "code" : "4835",
    "display" : "NABATI"
  },
  {
    "code" : "2671",
    "display" : "NABATI(KAI RATAIKADAVU)"
  },
  {
    "code" : "1365",
    "display" : "NABATIAKO"
  },
  {
    "code" : "3261",
    "display" : "NABATICOVI"
  },
  {
    "code" : "4529",
    "display" : "NABATIDREUDREU"
  },
  {
    "code" : "11662",
    "display" : "NABATINILOVO"
  },
  {
    "code" : "9320",
    "display" : "NABATINIVATU"
  },
  {
    "code" : "4924",
    "display" : "NABATIRA"
  },
  {
    "code" : "11528",
    "display" : "NABATIVUNILAGI"
  },
  {
    "code" : "3461",
    "display" : "NABATIWAI"
  },
  {
    "code" : "11346",
    "display" : "NABATIYARA"
  },
  {
    "code" : "2197",
    "display" : "NABAU"
  },
  {
    "code" : "2213",
    "display" : "NABAU"
  },
  {
    "code" : "2619",
    "display" : "NABAU"
  },
  {
    "code" : "3688",
    "display" : "NABAU"
  },
  {
    "code" : "4155",
    "display" : "NABAU"
  },
  {
    "code" : "4188",
    "display" : "NABAU"
  },
  {
    "code" : "4402",
    "display" : "NABAU"
  },
  {
    "code" : "4416",
    "display" : "NABAU"
  },
  {
    "code" : "4488",
    "display" : "NABAU"
  },
  {
    "code" : "5840",
    "display" : "NABAU"
  },
  {
    "code" : "7318",
    "display" : "NABAU"
  },
  {
    "code" : "9808",
    "display" : "NABAU"
  },
  {
    "code" : "3164",
    "display" : "NABAUBAU"
  },
  {
    "code" : "5984",
    "display" : "NABAUBAU"
  },
  {
    "code" : "7282",
    "display" : "NABAUBAU"
  },
  {
    "code" : "7238",
    "display" : "NABAUBAUCA"
  },
  {
    "code" : "7832",
    "display" : "NABAULEVU"
  },
  {
    "code" : "9472",
    "display" : "NABAULEVU"
  },
  {
    "code" : "9568",
    "display" : "NABAULEVU"
  },
  {
    "code" : "9224",
    "display" : "NABAUSAVI"
  },
  {
    "code" : "9581",
    "display" : "NABAUSAVI"
  },
  {
    "code" : "10023",
    "display" : "NABAVATU"
  },
  {
    "code" : "1036",
    "display" : "NABAVATU"
  },
  {
    "code" : "4020",
    "display" : "NABAVATU"
  },
  {
    "code" : "5298",
    "display" : "NABAVATU"
  },
  {
    "code" : "6330",
    "display" : "NABAVATU"
  },
  {
    "code" : "7100",
    "display" : "NABAVATU"
  },
  {
    "code" : "8378",
    "display" : "NABAVATU"
  },
  {
    "code" : "8473",
    "display" : "NABAVATU"
  },
  {
    "code" : "12921",
    "display" : "NABAVUVU(EXTINCT)"
  },
  {
    "code" : "101",
    "display" : "NABAWAQA"
  },
  {
    "code" : "8232",
    "display" : "NABAYA"
  },
  {
    "code" : "972",
    "display" : "NABEBE"
  },
  {
    "code" : "1981",
    "display" : "NABECU"
  },
  {
    "code" : "7245",
    "display" : "NABEI"
  },
  {
    "code" : "2118",
    "display" : "NABEKA"
  },
  {
    "code" : "462",
    "display" : "NABEKA"
  },
  {
    "code" : "6395",
    "display" : "NABEKA"
  },
  {
    "code" : "7420",
    "display" : "NABENA"
  },
  {
    "code" : "8715",
    "display" : "NABENU"
  },
  {
    "code" : "10554",
    "display" : "NABENUCA"
  },
  {
    "code" : "1929",
    "display" : "NABENUKIWAI"
  },
  {
    "code" : "3364",
    "display" : "NABENUKIWAI"
  },
  {
    "code" : "10815",
    "display" : "NABENUYA"
  },
  {
    "code" : "1276",
    "display" : "NABEQA"
  },
  {
    "code" : "1480",
    "display" : "NABEQA"
  },
  {
    "code" : "2734",
    "display" : "NABEQA"
  },
  {
    "code" : "2986",
    "display" : "NABEQA"
  },
  {
    "code" : "6549",
    "display" : "NABEQA"
  },
  {
    "code" : "6372",
    "display" : "NABEQARUA"
  },
  {
    "code" : "2666",
    "display" : "NABERA"
  },
  {
    "code" : "3878",
    "display" : "NABERAKINA"
  },
  {
    "code" : "12915",
    "display" : "NABERAMAITACI"
  },
  {
    "code" : "6308",
    "display" : "NABEREI"
  },
  {
    "code" : "8633",
    "display" : "NABERESE"
  },
  {
    "code" : "1578",
    "display" : "NABERETA"
  },
  {
    "code" : "4567",
    "display" : "NABETE"
  },
  {
    "code" : "4880",
    "display" : "NABETE"
  },
  {
    "code" : "4983",
    "display" : "NABETE"
  },
  {
    "code" : "5000",
    "display" : "NABETE"
  },
  {
    "code" : "5111",
    "display" : "NABETE"
  },
  {
    "code" : "5122",
    "display" : "NABETE"
  },
  {
    "code" : "10492",
    "display" : "NABIAU"
  },
  {
    "code" : "7232",
    "display" : "NABIAU"
  },
  {
    "code" : "7301",
    "display" : "NABIAU"
  },
  {
    "code" : "492",
    "display" : "NABIAUKULA"
  },
  {
    "code" : "5544",
    "display" : "NABIAUVA"
  },
  {
    "code" : "1226",
    "display" : "NABIBI"
  },
  {
    "code" : "7447",
    "display" : "NABIBILO"
  },
  {
    "code" : "10208",
    "display" : "NABICIBICI"
  },
  {
    "code" : "10500",
    "display" : "NABIKARAKA"
  },
  {
    "code" : "11964",
    "display" : "NABIKARAKA"
  },
  {
    "code" : "10544",
    "display" : "NABIKARAKA(MATQ.NAISADOGO YAV.NAKAMAKAMA)"
  },
  {
    "code" : "3749",
    "display" : "NABILA"
  },
  {
    "code" : "493",
    "display" : "NABILA"
  },
  {
    "code" : "12047",
    "display" : "NABILAILAI(NASAVALEVU)"
  },
  {
    "code" : "862",
    "display" : "NABILAVOU"
  },
  {
    "code" : "11254",
    "display" : "NABILI"
  },
  {
    "code" : "1581",
    "display" : "NABILI"
  },
  {
    "code" : "8854",
    "display" : "NABILI"
  },
  {
    "code" : "11071",
    "display" : "NABILIA"
  },
  {
    "code" : "9316",
    "display" : "NABILIA"
  },
  {
    "code" : "7992",
    "display" : "NABILIA(KAI NABORO)"
  },
  {
    "code" : "7799",
    "display" : "NABILIBILITU"
  },
  {
    "code" : "1416",
    "display" : "NABILISA"
  },
  {
    "code" : "8253",
    "display" : "NABILISAU"
  },
  {
    "code" : "10705",
    "display" : "NABILIVATA"
  },
  {
    "code" : "11862",
    "display" : "NABILIVERE"
  },
  {
    "code" : "2497",
    "display" : "NABINIVONU"
  },
  {
    "code" : "5620",
    "display" : "NABIRIKI"
  },
  {
    "code" : "10528",
    "display" : "NABISOVI"
  },
  {
    "code" : "2753",
    "display" : "NABITI"
  },
  {
    "code" : "2921",
    "display" : "NABITI"
  },
  {
    "code" : "6485",
    "display" : "NABITI"
  },
  {
    "code" : "3036",
    "display" : "NABITIBITI"
  },
  {
    "code" : "10063",
    "display" : "NABITU"
  },
  {
    "code" : "11741",
    "display" : "NABITU"
  },
  {
    "code" : "5253",
    "display" : "NABITU"
  },
  {
    "code" : "7864",
    "display" : "NABITUNIDRODRE"
  },
  {
    "code" : "9675",
    "display" : "NABITUVEILEBABA"
  },
  {
    "code" : "8642",
    "display" : "NABIYAU"
  },
  {
    "code" : "143",
    "display" : "NABIYAUSEVU"
  },
  {
    "code" : "5365",
    "display" : "NABOCA"
  },
  {
    "code" : "7226",
    "display" : "NABOCA"
  },
  {
    "code" : "9246",
    "display" : "NABOCA"
  },
  {
    "code" : "9301",
    "display" : "NABOCO"
  },
  {
    "code" : "4377",
    "display" : "NABODUA"
  },
  {
    "code" : "12957",
    "display" : "NABOGASAU"
  },
  {
    "code" : "1212",
    "display" : "NABOGIKOLO"
  },
  {
    "code" : "5332",
    "display" : "NABOGINIBOLA"
  },
  {
    "code" : "9494",
    "display" : "NABOGIVAKARUA"
  },
  {
    "code" : "2647",
    "display" : "NABOIDRADRA"
  },
  {
    "code" : "9130",
    "display" : "NABOILUVA"
  },
  {
    "code" : "3786",
    "display" : "NABOIVI"
  },
  {
    "code" : "5179",
    "display" : "NABOIVONOVONO"
  },
  {
    "code" : "4519",
    "display" : "NABOKA"
  },
  {
    "code" : "7633",
    "display" : "NABOKA"
  },
  {
    "code" : "8771",
    "display" : "NABOKA"
  },
  {
    "code" : "9364",
    "display" : "NABOKA"
  },
  {
    "code" : "3077",
    "display" : "NABOKABOKA"
  },
  {
    "code" : "6715",
    "display" : "NABOKABOKA"
  },
  {
    "code" : "2056",
    "display" : "NABOLA"
  },
  {
    "code" : "12377",
    "display" : "NABOLABOLA"
  },
  {
    "code" : "1243",
    "display" : "NABOLABOLA"
  },
  {
    "code" : "1305",
    "display" : "NABOLABOLA"
  },
  {
    "code" : "1477",
    "display" : "NABOLABOLA"
  },
  {
    "code" : "6013",
    "display" : "NABOLABOLA"
  },
  {
    "code" : "2929",
    "display" : "NABONAKOTO"
  },
  {
    "code" : "1419",
    "display" : "NABONONI"
  },
  {
    "code" : "2424",
    "display" : "NABONU"
  },
  {
    "code" : "8297",
    "display" : "NABORIBOTO"
  },
  {
    "code" : "8360",
    "display" : "NABORIBOTO"
  },
  {
    "code" : "10099",
    "display" : "NABORO"
  },
  {
    "code" : "10120",
    "display" : "NABORO"
  },
  {
    "code" : "10164",
    "display" : "NABORO"
  },
  {
    "code" : "12802",
    "display" : "NABORO"
  },
  {
    "code" : "7648",
    "display" : "NABORO"
  },
  {
    "code" : "9941",
    "display" : "NABORO"
  },
  {
    "code" : "3502",
    "display" : "NABORUA"
  },
  {
    "code" : "11686",
    "display" : "NABOSACIRI"
  },
  {
    "code" : "9702",
    "display" : "NABOSAQIWA"
  },
  {
    "code" : "12097",
    "display" : "NABOSERAURAU"
  },
  {
    "code" : "4652",
    "display" : "NABOSERAURAU"
  },
  {
    "code" : "8886",
    "display" : "NABOTABOTA"
  },
  {
    "code" : "8866",
    "display" : "NABOTANITIVI"
  },
  {
    "code" : "9342",
    "display" : "NABOTINI"
  },
  {
    "code" : "9490",
    "display" : "NABOTINI"
  },
  {
    "code" : "9040",
    "display" : "NABOTOLA"
  },
  {
    "code" : "3212",
    "display" : "NABOTOLAKI"
  },
  {
    "code" : "11455",
    "display" : "NABOU"
  },
  {
    "code" : "3738",
    "display" : "NABOU"
  },
  {
    "code" : "8129",
    "display" : "NABOU"
  },
  {
    "code" : "480",
    "display" : "NABOUCAWA"
  },
  {
    "code" : "8261",
    "display" : "NABOUCIWA"
  },
  {
    "code" : "8585",
    "display" : "NABOUCIWA"
  },
  {
    "code" : "9427",
    "display" : "NABOUDAWA"
  },
  {
    "code" : "10344",
    "display" : "NABOUDUA"
  },
  {
    "code" : "2809",
    "display" : "NABOUDUA"
  },
  {
    "code" : "3294",
    "display" : "NABOUDUA"
  },
  {
    "code" : "3415",
    "display" : "NABOUDUA"
  },
  {
    "code" : "164",
    "display" : "NABOUKAVIKA"
  },
  {
    "code" : "8432",
    "display" : "NABOUKAVIKA"
  },
  {
    "code" : "7583",
    "display" : "NABOUKOKA"
  },
  {
    "code" : "7587",
    "display" : "NABOUKOKA"
  },
  {
    "code" : "8719",
    "display" : "NABOUKULA"
  },
  {
    "code" : "8424",
    "display" : "NABOUKULU"
  },
  {
    "code" : "9347",
    "display" : "NABOULAWA"
  },
  {
    "code" : "4431",
    "display" : "NABOULEVU"
  },
  {
    "code" : "4585",
    "display" : "NABOUMAKO"
  },
  {
    "code" : "661",
    "display" : "NABOUMOLI"
  },
  {
    "code" : "8791",
    "display" : "NABOUNAWA"
  },
  {
    "code" : "8291",
    "display" : "NABOUNIU"
  },
  {
    "code" : "8519",
    "display" : "NABOUNIU"
  },
  {
    "code" : "9425",
    "display" : "NABOUNIU"
  },
  {
    "code" : "4455",
    "display" : "NABOUONO"
  },
  {
    "code" : "5838",
    "display" : "NABOUONO"
  },
  {
    "code" : "6852",
    "display" : "NABOUONO"
  },
  {
    "code" : "11124",
    "display" : "NABOUQARO"
  },
  {
    "code" : "421",
    "display" : "NABOUSAKIKI"
  },
  {
    "code" : "8318",
    "display" : "NABOUTAWA"
  },
  {
    "code" : "2372",
    "display" : "NABOUTINI"
  },
  {
    "code" : "2476",
    "display" : "NABOUTINI"
  },
  {
    "code" : "2936",
    "display" : "NABOUTINI"
  },
  {
    "code" : "8687",
    "display" : "NABOUTINI"
  },
  {
    "code" : "9452",
    "display" : "NABOUTINI"
  },
  {
    "code" : "9942",
    "display" : "NABOUTINI"
  },
  {
    "code" : "2237",
    "display" : "NABOUTOLU"
  },
  {
    "code" : "8564",
    "display" : "NABOUTU"
  },
  {
    "code" : "958",
    "display" : "NABOUVATU"
  },
  {
    "code" : "7819",
    "display" : "NABOUVESI"
  },
  {
    "code" : "1229",
    "display" : "NABOUVITU"
  },
  {
    "code" : "10350",
    "display" : "NABOUWALU"
  },
  {
    "code" : "11120",
    "display" : "NABOUWALU"
  },
  {
    "code" : "437",
    "display" : "NABOUWALU"
  },
  {
    "code" : "8016",
    "display" : "NABOUWALU"
  },
  {
    "code" : "5386",
    "display" : "NABOUWAQA"
  },
  {
    "code" : "11197",
    "display" : "NABOVA"
  },
  {
    "code" : "4988",
    "display" : "NABOVESI"
  },
  {
    "code" : "5668",
    "display" : "NABOWAI"
  },
  {
    "code" : "2427",
    "display" : "NABU"
  },
  {
    "code" : "3129",
    "display" : "NABU"
  },
  {
    "code" : "10540",
    "display" : "NABUA"
  },
  {
    "code" : "1077",
    "display" : "NABUA"
  },
  {
    "code" : "11793",
    "display" : "NABUA"
  },
  {
    "code" : "12927",
    "display" : "NABUA"
  },
  {
    "code" : "2169",
    "display" : "NABUA"
  },
  {
    "code" : "3640",
    "display" : "NABUA"
  },
  {
    "code" : "3781",
    "display" : "NABUA"
  },
  {
    "code" : "4578",
    "display" : "NABUA"
  },
  {
    "code" : "4856",
    "display" : "NABUA"
  },
  {
    "code" : "589",
    "display" : "NABUA"
  },
  {
    "code" : "6240",
    "display" : "NABUA"
  },
  {
    "code" : "7878",
    "display" : "NABUA"
  },
  {
    "code" : "10762",
    "display" : "NABUABUA"
  },
  {
    "code" : "8045",
    "display" : "NABUACOKO"
  },
  {
    "code" : "5998",
    "display" : "NABUALAILAI"
  },
  {
    "code" : "10088",
    "display" : "NABUALAU"
  },
  {
    "code" : "11278",
    "display" : "NABUASA"
  },
  {
    "code" : "1312",
    "display" : "NABUASA"
  },
  {
    "code" : "3185",
    "display" : "NABUASA"
  },
  {
    "code" : "4507",
    "display" : "NABUASAQORA"
  },
  {
    "code" : "7900",
    "display" : "NABUASORO"
  },
  {
    "code" : "11736",
    "display" : "NABUATOKA"
  },
  {
    "code" : "10288",
    "display" : "NABUATU"
  },
  {
    "code" : "10224",
    "display" : "NABUAVATU"
  },
  {
    "code" : "1732",
    "display" : "NABUBU"
  },
  {
    "code" : "1773",
    "display" : "NABUBU"
  },
  {
    "code" : "5850",
    "display" : "NABUBU"
  },
  {
    "code" : "7750",
    "display" : "NABUCA"
  },
  {
    "code" : "6105",
    "display" : "NABUCABUCA"
  },
  {
    "code" : "6740",
    "display" : "NABUCAUKURO"
  },
  {
    "code" : "5382",
    "display" : "NABUCO"
  },
  {
    "code" : "2171",
    "display" : "NABUDRAU"
  },
  {
    "code" : "7387",
    "display" : "NABUDRAU"
  },
  {
    "code" : "9216",
    "display" : "NABUILUVA"
  },
  {
    "code" : "7213",
    "display" : "NABUKADROU"
  },
  {
    "code" : "1409",
    "display" : "NABUKAI"
  },
  {
    "code" : "8943",
    "display" : "NABUKAI"
  },
  {
    "code" : "10000",
    "display" : "NABUKAIKADO"
  },
  {
    "code" : "11560",
    "display" : "NABUKAIVITI"
  },
  {
    "code" : "12009",
    "display" : "NABUKAIVITI"
  },
  {
    "code" : "5927",
    "display" : "NABUKAIVITI"
  },
  {
    "code" : "5222",
    "display" : "NABUKAIVUA"
  },
  {
    "code" : "3465",
    "display" : "NABUKALOU"
  },
  {
    "code" : "1062",
    "display" : "NABUKAMA"
  },
  {
    "code" : "5512",
    "display" : "NABUKANI"
  },
  {
    "code" : "11994",
    "display" : "NABUKANIBOKOLA"
  },
  {
    "code" : "5304",
    "display" : "NABUKANIBOLOMO"
  },
  {
    "code" : "2527",
    "display" : "NABUKARABE"
  },
  {
    "code" : "5994",
    "display" : "NABUKARABE"
  },
  {
    "code" : "6289",
    "display" : "NABUKARABE"
  },
  {
    "code" : "433",
    "display" : "NABUKATINI"
  },
  {
    "code" : "7645",
    "display" : "NABUKAWAI"
  },
  {
    "code" : "8034",
    "display" : "NABUKAWAI"
  },
  {
    "code" : "8064",
    "display" : "NABUKAWAI"
  },
  {
    "code" : "9075",
    "display" : "NABUKE"
  },
  {
    "code" : "9685",
    "display" : "NABUKE"
  },
  {
    "code" : "10842",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "11368",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "12796",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "1464",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "1779",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "7946",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "7955",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "8021",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "8028",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "8042",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "8060",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "8068",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "8076",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "12925",
    "display" : "NABUKEBUKEDUA"
  },
  {
    "code" : "1915",
    "display" : "NABUKEIDALO"
  },
  {
    "code" : "1253",
    "display" : "NABUKEIWAIRUA"
  },
  {
    "code" : "1311",
    "display" : "NABUKEIWAIRUA"
  },
  {
    "code" : "3675",
    "display" : "NABUKELEVU"
  },
  {
    "code" : "5680",
    "display" : "NABUKELEVU"
  },
  {
    "code" : "7659",
    "display" : "NABUKELEVU"
  },
  {
    "code" : "8756",
    "display" : "NABUKELEVU"
  },
  {
    "code" : "9588",
    "display" : "NABUKENI"
  },
  {
    "code" : "8153",
    "display" : "NABUKUILAGI"
  },
  {
    "code" : "1629",
    "display" : "NABUKUMOTU"
  },
  {
    "code" : "1909",
    "display" : "NABUKUNI"
  },
  {
    "code" : "11638",
    "display" : "NABULA"
  },
  {
    "code" : "4029",
    "display" : "NABULAILAI"
  },
  {
    "code" : "7541",
    "display" : "NABULAIVATU"
  },
  {
    "code" : "12903",
    "display" : "NABULAWA"
  },
  {
    "code" : "2309",
    "display" : "NABULEBULEWA"
  },
  {
    "code" : "9031",
    "display" : "NABULENIWAI"
  },
  {
    "code" : "4030",
    "display" : "NABULEVU"
  },
  {
    "code" : "10609",
    "display" : "NABULI"
  },
  {
    "code" : "3478",
    "display" : "NABULI"
  },
  {
    "code" : "3044",
    "display" : "NABULIA"
  },
  {
    "code" : "3066",
    "display" : "NABULIBULI"
  },
  {
    "code" : "9774",
    "display" : "NABULIBULIGONE"
  },
  {
    "code" : "11308",
    "display" : "NABULICAGI"
  },
  {
    "code" : "11322",
    "display" : "NABULICAUCAU"
  },
  {
    "code" : "11974",
    "display" : "NABULIDUA"
  },
  {
    "code" : "3960",
    "display" : "NABULIDUA"
  },
  {
    "code" : "10846",
    "display" : "NABULIGERA"
  },
  {
    "code" : "2406",
    "display" : "NABULINI"
  },
  {
    "code" : "9505",
    "display" : "NABULINI"
  },
  {
    "code" : "9612",
    "display" : "NABULINI"
  },
  {
    "code" : "12905",
    "display" : "NABULINI(EXTINCT)"
  },
  {
    "code" : "3322",
    "display" : "NABULIQAVOTA"
  },
  {
    "code" : "58",
    "display" : "NABULITU"
  },
  {
    "code" : "6612",
    "display" : "NABULIYAGA"
  },
  {
    "code" : "4276",
    "display" : "NABULOA"
  },
  {
    "code" : "6288",
    "display" : "NABULOU"
  },
  {
    "code" : "801",
    "display" : "NABULOU"
  },
  {
    "code" : "7011",
    "display" : "NABULOUTINI"
  },
  {
    "code" : "7597",
    "display" : "NABULOUTINI"
  },
  {
    "code" : "1801",
    "display" : "NABULU"
  },
  {
    "code" : "11305",
    "display" : "NABULUTINA"
  },
  {
    "code" : "192",
    "display" : "NABUMAKITA"
  },
  {
    "code" : "7539",
    "display" : "NABUMU"
  },
  {
    "code" : "10542",
    "display" : "NABUNA"
  },
  {
    "code" : "12876",
    "display" : "NABUNA"
  },
  {
    "code" : "12947",
    "display" : "NABUNA"
  },
  {
    "code" : "1346",
    "display" : "NABUNA"
  },
  {
    "code" : "1356",
    "display" : "NABUNA"
  },
  {
    "code" : "2390",
    "display" : "NABUNA"
  },
  {
    "code" : "3868",
    "display" : "NABUNA"
  },
  {
    "code" : "4438",
    "display" : "NABUNA"
  },
  {
    "code" : "5121",
    "display" : "NABUNA"
  },
  {
    "code" : "5218",
    "display" : "NABUNA"
  },
  {
    "code" : "5346",
    "display" : "NABUNA"
  },
  {
    "code" : "9410",
    "display" : "NABUNA"
  },
  {
    "code" : "3067",
    "display" : "NABUNABUNA"
  },
  {
    "code" : "1941",
    "display" : "NABUNAICAKE"
  },
  {
    "code" : "1950",
    "display" : "NABUNAICAKE"
  },
  {
    "code" : "1959",
    "display" : "NABUNAICAKE"
  },
  {
    "code" : "2428",
    "display" : "NABUNAKI"
  },
  {
    "code" : "4548",
    "display" : "NABUNARUA"
  },
  {
    "code" : "821",
    "display" : "NABUNASIGA"
  },
  {
    "code" : "6433",
    "display" : "NABUNAVOU"
  },
  {
    "code" : "1444",
    "display" : "NABUNAWAI"
  },
  {
    "code" : "1728",
    "display" : "NABUNAWAI"
  },
  {
    "code" : "1738",
    "display" : "NABUNAWAI"
  },
  {
    "code" : "1769",
    "display" : "NABUNAWAI"
  },
  {
    "code" : "4953",
    "display" : "NABUNIIKA"
  },
  {
    "code" : "11834",
    "display" : "NABUNITU"
  },
  {
    "code" : "3663",
    "display" : "NABUNITUNA"
  },
  {
    "code" : "6733",
    "display" : "NABUNIYAVULA"
  },
  {
    "code" : "11931",
    "display" : "NABUONO"
  },
  {
    "code" : "7609",
    "display" : "NABURARA"
  },
  {
    "code" : "3495",
    "display" : "NABUREBURE"
  },
  {
    "code" : "5508",
    "display" : "NABUREBURE"
  },
  {
    "code" : "9223",
    "display" : "NABURECIRI"
  },
  {
    "code" : "12842",
    "display" : "NABUREIRA"
  },
  {
    "code" : "7786",
    "display" : "NABUREKULA"
  },
  {
    "code" : "1649",
    "display" : "NABUREKUTA"
  },
  {
    "code" : "10219",
    "display" : "NABURELOA"
  },
  {
    "code" : "892",
    "display" : "NABUREMALASE"
  },
  {
    "code" : "11710",
    "display" : "NABUREMARAMA"
  },
  {
    "code" : "6509",
    "display" : "NABURENI"
  },
  {
    "code" : "6599",
    "display" : "NABURENI"
  },
  {
    "code" : "4573",
    "display" : "NABURENICOLO"
  },
  {
    "code" : "7525",
    "display" : "NABURENIGADRO"
  },
  {
    "code" : "9457",
    "display" : "NABURENIKADI"
  },
  {
    "code" : "9348",
    "display" : "NABURENIKAVU"
  },
  {
    "code" : "10148",
    "display" : "NABURENIKIA"
  },
  {
    "code" : "9566",
    "display" : "NABURENIKIA"
  },
  {
    "code" : "9635",
    "display" : "NABURENIKIA"
  },
  {
    "code" : "9646",
    "display" : "NABURENIKIA"
  },
  {
    "code" : "9781",
    "display" : "NABURENIKIA"
  },
  {
    "code" : "10007",
    "display" : "NABURENIMASI"
  },
  {
    "code" : "9707",
    "display" : "NABURENIQUMU"
  },
  {
    "code" : "9802",
    "display" : "NABURENIQUMU"
  },
  {
    "code" : "9350",
    "display" : "NABURENIRADU"
  },
  {
    "code" : "9395",
    "display" : "NABURENIRADU"
  },
  {
    "code" : "9556",
    "display" : "NABURENIRADU"
  },
  {
    "code" : "9606",
    "display" : "NABURENIRADU"
  },
  {
    "code" : "9618",
    "display" : "NABURENIRADU"
  },
  {
    "code" : "9703",
    "display" : "NABURENISAU"
  },
  {
    "code" : "12232",
    "display" : "NABURENISIGA"
  },
  {
    "code" : "5403",
    "display" : "NABURENISIGA"
  },
  {
    "code" : "5472",
    "display" : "NABURENISIGA"
  },
  {
    "code" : "5628",
    "display" : "NABURENITOTOKA"
  },
  {
    "code" : "12343",
    "display" : "NABURENIVALU"
  },
  {
    "code" : "256",
    "display" : "NABURENIVALU"
  },
  {
    "code" : "6816",
    "display" : "NABURENIVALU"
  },
  {
    "code" : "9484",
    "display" : "NABURENIVALU"
  },
  {
    "code" : "12155",
    "display" : "NABURENIVO"
  },
  {
    "code" : "10209",
    "display" : "NABURENIVONU"
  },
  {
    "code" : "4389",
    "display" : "NABURETO"
  },
  {
    "code" : "9924",
    "display" : "NABURETO"
  },
  {
    "code" : "6794",
    "display" : "NABURETUIWAI"
  },
  {
    "code" : "7466",
    "display" : "NABUREVAKULA"
  },
  {
    "code" : "12793",
    "display" : "NABUREVOROQA"
  },
  {
    "code" : "7926",
    "display" : "NABUROGO"
  },
  {
    "code" : "8177",
    "display" : "NABUROKO"
  },
  {
    "code" : "8370",
    "display" : "NABURUAVATU"
  },
  {
    "code" : "866",
    "display" : "NABUTO"
  },
  {
    "code" : "4551",
    "display" : "NABUTOLOA"
  },
  {
    "code" : "9952",
    "display" : "NABUTONI"
  },
  {
    "code" : "7055",
    "display" : "NABUTU"
  },
  {
    "code" : "10270",
    "display" : "NABUTUBOLA"
  },
  {
    "code" : "1538",
    "display" : "NABUTUBUTU"
  },
  {
    "code" : "1995",
    "display" : "NABUTUBUTU"
  },
  {
    "code" : "9150",
    "display" : "NABUWAQAWAQA"
  },
  {
    "code" : "1118",
    "display" : "NABUYA"
  },
  {
    "code" : "1151",
    "display" : "NABUYA"
  },
  {
    "code" : "857",
    "display" : "NABUYA"
  },
  {
    "code" : "944",
    "display" : "NABUYA"
  },
  {
    "code" : "12035",
    "display" : "NACABATA"
  },
  {
    "code" : "8631",
    "display" : "NACABOKOLAIRA"
  },
  {
    "code" : "8632",
    "display" : "NACABOKOLAIYATA"
  },
  {
    "code" : "8796",
    "display" : "NACACA"
  },
  {
    "code" : "9531",
    "display" : "NACADRASOBU"
  },
  {
    "code" : "844",
    "display" : "NACAGINITOBA"
  },
  {
    "code" : "11223",
    "display" : "NACAKEYAGA"
  },
  {
    "code" : "11259",
    "display" : "NACAKEYAGA"
  },
  {
    "code" : "1823",
    "display" : "NACAKIBUKETE"
  },
  {
    "code" : "10711",
    "display" : "NACAKOSO"
  },
  {
    "code" : "145",
    "display" : "NACAKOVUTUA"
  },
  {
    "code" : "7423",
    "display" : "NACALAMAI"
  },
  {
    "code" : "2535",
    "display" : "NACAMUSU"
  },
  {
    "code" : "1078",
    "display" : "NACANITI"
  },
  {
    "code" : "4739",
    "display" : "NACANITI"
  },
  {
    "code" : "1262",
    "display" : "NACAQARA"
  },
  {
    "code" : "9700",
    "display" : "NACAQARA"
  },
  {
    "code" : "7215",
    "display" : "NACAQARU"
  },
  {
    "code" : "8049",
    "display" : "NACAQAVOTA"
  },
  {
    "code" : "7874",
    "display" : "NACAQAVOTU"
  },
  {
    "code" : "11884",
    "display" : "NACAQUMA"
  },
  {
    "code" : "4766",
    "display" : "NACAQUWALE"
  },
  {
    "code" : "12662",
    "display" : "NACARA"
  },
  {
    "code" : "10498",
    "display" : "NACARATA"
  },
  {
    "code" : "11510",
    "display" : "NACARATA"
  },
  {
    "code" : "12909",
    "display" : "NACAU"
  },
  {
    "code" : "1802",
    "display" : "NACAU"
  },
  {
    "code" : "206",
    "display" : "NACAU"
  },
  {
    "code" : "2563",
    "display" : "NACAU"
  },
  {
    "code" : "5988",
    "display" : "NACAU"
  },
  {
    "code" : "6864",
    "display" : "NACAUBUTA"
  },
  {
    "code" : "6969",
    "display" : "NACAUBUTA"
  },
  {
    "code" : "7003",
    "display" : "NACAUBUTA"
  },
  {
    "code" : "7689",
    "display" : "NACAUBUTA"
  },
  {
    "code" : "7964",
    "display" : "NACAUBUTA"
  },
  {
    "code" : "8063",
    "display" : "NACAUBUTA"
  },
  {
    "code" : "6178",
    "display" : "NACAUCAU"
  },
  {
    "code" : "4072",
    "display" : "NACAUICAKE"
  },
  {
    "code" : "4073",
    "display" : "NACAUIRA"
  },
  {
    "code" : "4381",
    "display" : "NACAULEVU"
  },
  {
    "code" : "12664",
    "display" : "NACAUROKO"
  },
  {
    "code" : "260",
    "display" : "NACAVACOLA"
  },
  {
    "code" : "632",
    "display" : "NACAVACOLA"
  },
  {
    "code" : "8757",
    "display" : "NACAVAMATE"
  },
  {
    "code" : "11335",
    "display" : "NACAVANAKI"
  },
  {
    "code" : "12039",
    "display" : "NACAVARUA"
  },
  {
    "code" : "7936",
    "display" : "NACAVODO"
  },
  {
    "code" : "2158",
    "display" : "NACAWA"
  },
  {
    "code" : "3557",
    "display" : "NACAWA"
  },
  {
    "code" : "4534",
    "display" : "NACAWA"
  },
  {
    "code" : "10323",
    "display" : "NACAWALEVU"
  },
  {
    "code" : "8431",
    "display" : "NACAWATINI"
  },
  {
    "code" : "1630",
    "display" : "NACEBEWIRI"
  },
  {
    "code" : "3224",
    "display" : "NACEBEWIRI"
  },
  {
    "code" : "11272",
    "display" : "NACEGUVAKAWALU"
  },
  {
    "code" : "425",
    "display" : "NACEKAYA"
  },
  {
    "code" : "4752",
    "display" : "NACEQEBULA"
  },
  {
    "code" : "1179",
    "display" : "NACERAQA"
  },
  {
    "code" : "11471",
    "display" : "NACERECERE"
  },
  {
    "code" : "5974",
    "display" : "NACEREKACEWA"
  },
  {
    "code" : "6279",
    "display" : "NACEREKACEWA"
  },
  {
    "code" : "396",
    "display" : "NACERU"
  },
  {
    "code" : "11728",
    "display" : "NACERUKU"
  },
  {
    "code" : "11921",
    "display" : "NACERUKU"
  },
  {
    "code" : "10273",
    "display" : "NACEVA"
  },
  {
    "code" : "1923",
    "display" : "NACEVA"
  },
  {
    "code" : "4142",
    "display" : "NACEVA"
  },
  {
    "code" : "7679",
    "display" : "NACEVA"
  },
  {
    "code" : "9791",
    "display" : "NACEVA"
  },
  {
    "code" : "4554",
    "display" : "NACEVA (KAI WAKAYA)"
  },
  {
    "code" : "4917",
    "display" : "NACEVA (KAI WAKAYA)"
  },
  {
    "code" : "7412",
    "display" : "NACEWA"
  },
  {
    "code" : "3309",
    "display" : "NACIBA"
  },
  {
    "code" : "10101",
    "display" : "NACIBACIBA"
  },
  {
    "code" : "7937",
    "display" : "NACIBAIWAQA"
  },
  {
    "code" : "11863",
    "display" : "NACIBAWALE"
  },
  {
    "code" : "9005",
    "display" : "NACILAU"
  },
  {
    "code" : "552",
    "display" : "NACIOVOLILI"
  },
  {
    "code" : "6909",
    "display" : "NACIRI"
  },
  {
    "code" : "8056",
    "display" : "NACIRI"
  },
  {
    "code" : "11144",
    "display" : "NACIRIYATA"
  },
  {
    "code" : "2225",
    "display" : "NACIVACIVA"
  },
  {
    "code" : "11149",
    "display" : "NACIWA"
  },
  {
    "code" : "2190",
    "display" : "NACO"
  },
  {
    "code" : "5195",
    "display" : "NACOBAU"
  },
  {
    "code" : "4686",
    "display" : "NACOBEKA"
  },
  {
    "code" : "9742",
    "display" : "NACOBICIBICI"
  },
  {
    "code" : "643",
    "display" : "NACOBO"
  },
  {
    "code" : "12598",
    "display" : "NACOBOGI"
  },
  {
    "code" : "126",
    "display" : "NACOBOWALE"
  },
  {
    "code" : "452",
    "display" : "NACOBOWALE"
  },
  {
    "code" : "11676",
    "display" : "NACOCEVA"
  },
  {
    "code" : "7778",
    "display" : "NACODA"
  },
  {
    "code" : "4587",
    "display" : "NACODAMU"
  },
  {
    "code" : "11692",
    "display" : "NACODREDRE"
  },
  {
    "code" : "10832",
    "display" : "NACOEVU"
  },
  {
    "code" : "5991",
    "display" : "NACOGAGA"
  },
  {
    "code" : "2045",
    "display" : "NACOKACALA"
  },
  {
    "code" : "10566",
    "display" : "NACOKADI"
  },
  {
    "code" : "11187",
    "display" : "NACOKADI"
  },
  {
    "code" : "11950",
    "display" : "NACOKADI"
  },
  {
    "code" : "7233",
    "display" : "NACOKADI"
  },
  {
    "code" : "7303",
    "display" : "NACOKADI"
  },
  {
    "code" : "7939",
    "display" : "NACOKAIBILI"
  },
  {
    "code" : "2038",
    "display" : "NACOKAILAGI"
  },
  {
    "code" : "10699",
    "display" : "NACOKAIMATA"
  },
  {
    "code" : "5709",
    "display" : "NACOKALOKO"
  },
  {
    "code" : "10615",
    "display" : "NACOKAMUNAGA"
  },
  {
    "code" : "10052",
    "display" : "NACOKAVAKALIA"
  },
  {
    "code" : "1562",
    "display" : "NACOKAVOSA(KAI WAI)"
  },
  {
    "code" : "591",
    "display" : "NACOKILAGI"
  },
  {
    "code" : "1153",
    "display" : "NACOKO"
  },
  {
    "code" : "1133",
    "display" : "NACOKOBASAGA"
  },
  {
    "code" : "1144",
    "display" : "NACOKOBASAGA"
  },
  {
    "code" : "9943",
    "display" : "NACOKOMURI"
  },
  {
    "code" : "334",
    "display" : "NACOKONIVALU"
  },
  {
    "code" : "1540",
    "display" : "NACOKOTA"
  },
  {
    "code" : "181",
    "display" : "NACOKOVAKARUA"
  },
  {
    "code" : "8818",
    "display" : "NACOKOVAKARUA"
  },
  {
    "code" : "10753",
    "display" : "NACOKULA"
  },
  {
    "code" : "11969",
    "display" : "NACOKULA"
  },
  {
    "code" : "12931",
    "display" : "NACOKULA"
  },
  {
    "code" : "2046",
    "display" : "NACOKULA"
  },
  {
    "code" : "2958",
    "display" : "NACOKULA"
  },
  {
    "code" : "479",
    "display" : "NACOKULA"
  },
  {
    "code" : "5288",
    "display" : "NACOKULA"
  },
  {
    "code" : "9170",
    "display" : "NACOKULA"
  },
  {
    "code" : "2394",
    "display" : "NACOLACOLA"
  },
  {
    "code" : "10234",
    "display" : "NACOLASE"
  },
  {
    "code" : "10341",
    "display" : "NACOLASE"
  },
  {
    "code" : "9689",
    "display" : "NACOLASE"
  },
  {
    "code" : "9969",
    "display" : "NACOLASE"
  },
  {
    "code" : "7516",
    "display" : "NACOLAWE"
  },
  {
    "code" : "9771",
    "display" : "NACOLAWE"
  },
  {
    "code" : "9292",
    "display" : "NACOLO"
  },
  {
    "code" : "11781",
    "display" : "NACOLOLO"
  },
  {
    "code" : "6727",
    "display" : "NACOMADA"
  },
  {
    "code" : "4310",
    "display" : "NACOMAGIMAGI"
  },
  {
    "code" : "8666",
    "display" : "NACOMEKE"
  },
  {
    "code" : "11449",
    "display" : "NACONAVANAVA"
  },
  {
    "code" : "9592",
    "display" : "NACOQAVOTA"
  },
  {
    "code" : "5914",
    "display" : "NACOQE"
  },
  {
    "code" : "3244",
    "display" : "NACORA"
  },
  {
    "code" : "2865",
    "display" : "NACORI"
  },
  {
    "code" : "12471",
    "display" : "NACORICAKE"
  },
  {
    "code" : "12123",
    "display" : "NACORIKO"
  },
  {
    "code" : "3730",
    "display" : "NACORIKO"
  },
  {
    "code" : "6605",
    "display" : "NACORIKOTO"
  },
  {
    "code" : "3124",
    "display" : "NACOROCORO"
  },
  {
    "code" : "10490",
    "display" : "NACOROGA"
  },
  {
    "code" : "12828",
    "display" : "NACOSALATO"
  },
  {
    "code" : "1983",
    "display" : "NACOSALUSALU"
  },
  {
    "code" : "10651",
    "display" : "NACOSAMUSAMU"
  },
  {
    "code" : "12881",
    "display" : "NACOTURAGA"
  },
  {
    "code" : "8838",
    "display" : "NACOTURAGA"
  },
  {
    "code" : "952",
    "display" : "NACOVA"
  },
  {
    "code" : "7184",
    "display" : "NACOVAI"
  },
  {
    "code" : "4625",
    "display" : "NACOVONO"
  },
  {
    "code" : "6981",
    "display" : "NACOVONO"
  },
  {
    "code" : "10882",
    "display" : "NACOVU"
  },
  {
    "code" : "12852",
    "display" : "NACOVU"
  },
  {
    "code" : "7171",
    "display" : "NACOVU"
  },
  {
    "code" : "7521",
    "display" : "NACOVU"
  },
  {
    "code" : "7932",
    "display" : "NACOVU"
  },
  {
    "code" : "8799",
    "display" : "NACOVU"
  },
  {
    "code" : "8662",
    "display" : "NACOVUKAKA"
  },
  {
    "code" : "4809",
    "display" : "NACOVUTIVUTI"
  },
  {
    "code" : "4860",
    "display" : "NACOWAI"
  },
  {
    "code" : "7239",
    "display" : "NACOWALIVA"
  },
  {
    "code" : "5904",
    "display" : "NACOYALEWA"
  },
  {
    "code" : "5939",
    "display" : "NACOYALEWA"
  },
  {
    "code" : "10668",
    "display" : "NACOYAQONA"
  },
  {
    "code" : "12305",
    "display" : "NACOYAQONA"
  },
  {
    "code" : "12532",
    "display" : "NACOYAQONA"
  },
  {
    "code" : "2748",
    "display" : "NACUBU"
  },
  {
    "code" : "2888",
    "display" : "NACULA"
  },
  {
    "code" : "5766",
    "display" : "NACULA"
  },
  {
    "code" : "5962",
    "display" : "NACULA"
  },
  {
    "code" : "2600",
    "display" : "NACULA(KAI NAMEDRO)"
  },
  {
    "code" : "3127",
    "display" : "NACULACULA"
  },
  {
    "code" : "3080",
    "display" : "NACULALEVU"
  },
  {
    "code" : "1330",
    "display" : "NACULAWI"
  },
  {
    "code" : "565",
    "display" : "NACULE"
  },
  {
    "code" : "7464",
    "display" : "NACUMAI"
  },
  {
    "code" : "1301",
    "display" : "NACUQUMA"
  },
  {
    "code" : "1858",
    "display" : "NACUQUMA"
  },
  {
    "code" : "5999",
    "display" : "NACURU"
  },
  {
    "code" : "10919",
    "display" : "NACURUICAKE"
  },
  {
    "code" : "5509",
    "display" : "NACURUSOSO"
  },
  {
    "code" : "4760",
    "display" : "NACURUTUTU"
  },
  {
    "code" : "5333",
    "display" : "NACURUTUTU"
  },
  {
    "code" : "1991",
    "display" : "NACURUVAKADUA"
  },
  {
    "code" : "4768",
    "display" : "NACURUVAKADUA"
  },
  {
    "code" : "9174",
    "display" : "NACURUVEIVALI"
  },
  {
    "code" : "3079",
    "display" : "NACURUVONO"
  },
  {
    "code" : "5448",
    "display" : "NACURUWADALIA"
  },
  {
    "code" : "5949",
    "display" : "NACUWAGA"
  },
  {
    "code" : "2134",
    "display" : "NADABELEVU"
  },
  {
    "code" : "4735",
    "display" : "NADABI"
  },
  {
    "code" : "7628",
    "display" : "NADAGADAGA"
  },
  {
    "code" : "11953",
    "display" : "NADAKEKE"
  },
  {
    "code" : "11752",
    "display" : "NADAKILI"
  },
  {
    "code" : "2477",
    "display" : "NADAKUA"
  },
  {
    "code" : "3352",
    "display" : "NADAKUA"
  },
  {
    "code" : "11048",
    "display" : "NADAKUNI"
  },
  {
    "code" : "6912",
    "display" : "NADAKUNIBURE"
  },
  {
    "code" : "7858",
    "display" : "NADAKUNIBURE"
  },
  {
    "code" : "7970",
    "display" : "NADAKUNIBURE"
  },
  {
    "code" : "7978",
    "display" : "NADAKUNIBURE(KAI NADAKUNI)"
  },
  {
    "code" : "3176",
    "display" : "NADAKUNIMARAMA"
  },
  {
    "code" : "368",
    "display" : "NADALA"
  },
  {
    "code" : "382",
    "display" : "NADALA"
  },
  {
    "code" : "788",
    "display" : "NADALA"
  },
  {
    "code" : "1589",
    "display" : "NADALI"
  },
  {
    "code" : "12334",
    "display" : "NADALIA"
  },
  {
    "code" : "11596",
    "display" : "NADALICAMA"
  },
  {
    "code" : "11721",
    "display" : "NADALICAMA"
  },
  {
    "code" : "2465",
    "display" : "NADALICE"
  },
  {
    "code" : "9890",
    "display" : "NADALIKAWA"
  },
  {
    "code" : "9230",
    "display" : "NADALISIGASIGA"
  },
  {
    "code" : "12105",
    "display" : "NADAMANU"
  },
  {
    "code" : "1635",
    "display" : "NADAMANU"
  },
  {
    "code" : "12988",
    "display" : "NADAMOLE"
  },
  {
    "code" : "6213",
    "display" : "NADAMOLE"
  },
  {
    "code" : "959",
    "display" : "NADANIA"
  },
  {
    "code" : "6891",
    "display" : "NADANUYA"
  },
  {
    "code" : "6905",
    "display" : "NADANUYA"
  },
  {
    "code" : "7724",
    "display" : "NADANUYA"
  },
  {
    "code" : "10809",
    "display" : "NADARABALE"
  },
  {
    "code" : "872",
    "display" : "NADARIVATU"
  },
  {
    "code" : "9466",
    "display" : "NADARO"
  },
  {
    "code" : "3630",
    "display" : "NADAU"
  },
  {
    "code" : "9782",
    "display" : "NADAU"
  },
  {
    "code" : "5018",
    "display" : "NADAULAWA"
  },
  {
    "code" : "10569",
    "display" : "NADAUSIGA"
  },
  {
    "code" : "11590",
    "display" : "NADAUSIGARUA"
  },
  {
    "code" : "3081",
    "display" : "NADAVACI"
  },
  {
    "code" : "3386",
    "display" : "NADAVE"
  },
  {
    "code" : "3692",
    "display" : "NADAVE"
  },
  {
    "code" : "3850",
    "display" : "NADAVE"
  },
  {
    "code" : "4457",
    "display" : "NADAVE"
  },
  {
    "code" : "8285",
    "display" : "NADAVE"
  },
  {
    "code" : "9190",
    "display" : "NADAVETA"
  },
  {
    "code" : "9590",
    "display" : "NADAVETA"
  },
  {
    "code" : "9821",
    "display" : "NADAVETA"
  },
  {
    "code" : "9866",
    "display" : "NADAVETA"
  },
  {
    "code" : "2198",
    "display" : "NADAVILAI"
  },
  {
    "code" : "4555",
    "display" : "NADAVILAI"
  },
  {
    "code" : "12671",
    "display" : "NADAVOGA"
  },
  {
    "code" : "11760",
    "display" : "NADAVUI"
  },
  {
    "code" : "2290",
    "display" : "NADAVUI"
  },
  {
    "code" : "7456",
    "display" : "NADAVUKE"
  },
  {
    "code" : "10715",
    "display" : "NADAWA"
  },
  {
    "code" : "10969",
    "display" : "NADAWA"
  },
  {
    "code" : "12868",
    "display" : "NADAWA"
  },
  {
    "code" : "1395",
    "display" : "NADAWA"
  },
  {
    "code" : "2135",
    "display" : "NADAWA"
  },
  {
    "code" : "2152",
    "display" : "NADAWA"
  },
  {
    "code" : "2155",
    "display" : "NADAWA"
  },
  {
    "code" : "2445",
    "display" : "NADAWA"
  },
  {
    "code" : "4040",
    "display" : "NADAWA"
  },
  {
    "code" : "4267",
    "display" : "NADAWA"
  },
  {
    "code" : "4326",
    "display" : "NADAWA"
  },
  {
    "code" : "4836",
    "display" : "NADAWA"
  },
  {
    "code" : "4905",
    "display" : "NADAWA"
  },
  {
    "code" : "5251",
    "display" : "NADAWA"
  },
  {
    "code" : "5349",
    "display" : "NADAWA"
  },
  {
    "code" : "5416",
    "display" : "NADAWA"
  },
  {
    "code" : "5418",
    "display" : "NADAWA"
  },
  {
    "code" : "6584",
    "display" : "NADAWA"
  },
  {
    "code" : "6637",
    "display" : "NADAWA"
  },
  {
    "code" : "7041",
    "display" : "NADAWA"
  },
  {
    "code" : "7308",
    "display" : "NADAWA"
  },
  {
    "code" : "9854",
    "display" : "NADAWA"
  },
  {
    "code" : "4440",
    "display" : "NADAWABUKA"
  },
  {
    "code" : "4435",
    "display" : "NADAWAICAKE"
  },
  {
    "code" : "1667",
    "display" : "NADAWAKACA"
  },
  {
    "code" : "5350",
    "display" : "NADAWAKALOU"
  },
  {
    "code" : "11298",
    "display" : "NADAWAKAU"
  },
  {
    "code" : "4482",
    "display" : "NADAWALEKA"
  },
  {
    "code" : "11000",
    "display" : "NADAWALO"
  },
  {
    "code" : "1348",
    "display" : "NADAWAMOLI"
  },
  {
    "code" : "1586",
    "display" : "NADAWAMOLI"
  },
  {
    "code" : "7623",
    "display" : "NADAWARAU"
  },
  {
    "code" : "7905",
    "display" : "NADAWARUA"
  },
  {
    "code" : "4483",
    "display" : "NADAWAUTO"
  },
  {
    "code" : "4677",
    "display" : "NADAWAUTO"
  },
  {
    "code" : "1668",
    "display" : "NADAWAVATU"
  },
  {
    "code" : "4446",
    "display" : "NADAWAVULA"
  },
  {
    "code" : "5578",
    "display" : "NADEDEKUROWALE"
  },
  {
    "code" : "4330",
    "display" : "NADELA"
  },
  {
    "code" : "12514",
    "display" : "NADELANIMATA"
  },
  {
    "code" : "9891",
    "display" : "NADELANIQELE"
  },
  {
    "code" : "9570",
    "display" : "NADELE"
  },
  {
    "code" : "11982",
    "display" : "NADELEVA"
  },
  {
    "code" : "9888",
    "display" : "NADENAIVALU"
  },
  {
    "code" : "9110",
    "display" : "NADENIMAKA"
  },
  {
    "code" : "12419",
    "display" : "NADEREIVALU"
  },
  {
    "code" : "12550",
    "display" : "NADEREIVALU"
  },
  {
    "code" : "12571",
    "display" : "NADEVO"
  },
  {
    "code" : "3681",
    "display" : "NADEVO"
  },
  {
    "code" : "4150",
    "display" : "NADEVO"
  },
  {
    "code" : "548",
    "display" : "NADEVO"
  },
  {
    "code" : "5851",
    "display" : "NADEVO"
  },
  {
    "code" : "9515",
    "display" : "NADEVO"
  },
  {
    "code" : "9877",
    "display" : "NADEVO"
  },
  {
    "code" : "5389",
    "display" : "NADEVODEVO"
  },
  {
    "code" : "6120",
    "display" : "NADEVODEVO"
  },
  {
    "code" : "7038",
    "display" : "NADEVOTU"
  },
  {
    "code" : "2057",
    "display" : "NADI"
  },
  {
    "code" : "2485",
    "display" : "NADI"
  },
  {
    "code" : "6565",
    "display" : "NADI"
  },
  {
    "code" : "1371",
    "display" : "NADICAKE"
  },
  {
    "code" : "1380",
    "display" : "NADICAKE"
  },
  {
    "code" : "1385",
    "display" : "NADICAKE"
  },
  {
    "code" : "1390",
    "display" : "NADICAKE"
  },
  {
    "code" : "11737",
    "display" : "NADIDIMOCE"
  },
  {
    "code" : "11929",
    "display" : "NADIGIA"
  },
  {
    "code" : "1592",
    "display" : "NADIGILAGI"
  },
  {
    "code" : "12916",
    "display" : "NADIGILODAMU"
  },
  {
    "code" : "9340",
    "display" : "NADIGILODAMU"
  },
  {
    "code" : "9855",
    "display" : "NADIGOVIA"
  },
  {
    "code" : "112",
    "display" : "NADIKILAGI"
  },
  {
    "code" : "1551",
    "display" : "NADILAU"
  },
  {
    "code" : "1489",
    "display" : "NADILEVU"
  },
  {
    "code" : "1498",
    "display" : "NADILEVU"
  },
  {
    "code" : "11715",
    "display" : "NADILIKITOA"
  },
  {
    "code" : "7869",
    "display" : "NADILIVA"
  },
  {
    "code" : "10867",
    "display" : "NADILO"
  },
  {
    "code" : "2304",
    "display" : "NADILO"
  },
  {
    "code" : "5153",
    "display" : "NADILO"
  },
  {
    "code" : "9376",
    "display" : "NADILO"
  },
  {
    "code" : "11344",
    "display" : "NADINA"
  },
  {
    "code" : "11353",
    "display" : "NADINA"
  },
  {
    "code" : "11405",
    "display" : "NADINA"
  },
  {
    "code" : "7573",
    "display" : "NADINA"
  },
  {
    "code" : "7586",
    "display" : "NADINA"
  },
  {
    "code" : "8098",
    "display" : "NADINA"
  },
  {
    "code" : "9401",
    "display" : "NADINADINA"
  },
  {
    "code" : "2803",
    "display" : "NADIODAMU"
  },
  {
    "code" : "12410",
    "display" : "NADIOKA"
  },
  {
    "code" : "4298",
    "display" : "NADIRIDUA"
  },
  {
    "code" : "10156",
    "display" : "NADITACI"
  },
  {
    "code" : "10340",
    "display" : "NADITACI"
  },
  {
    "code" : "9572",
    "display" : "NADITACI"
  },
  {
    "code" : "9577",
    "display" : "NADITACI"
  },
  {
    "code" : "12878",
    "display" : "NADITI"
  },
  {
    "code" : "9355",
    "display" : "NADITI"
  },
  {
    "code" : "10823",
    "display" : "NADIVIA"
  },
  {
    "code" : "5863",
    "display" : "NADODO"
  },
  {
    "code" : "7838",
    "display" : "NADODOLE"
  },
  {
    "code" : "2628",
    "display" : "NADOGO"
  },
  {
    "code" : "2993",
    "display" : "NADOGO"
  },
  {
    "code" : "6047",
    "display" : "NADOGO"
  },
  {
    "code" : "6284",
    "display" : "NADOGO"
  },
  {
    "code" : "10758",
    "display" : "NADOGODAMU"
  },
  {
    "code" : "2629",
    "display" : "NADOGOIRA"
  },
  {
    "code" : "12718",
    "display" : "NADOGOLOA"
  },
  {
    "code" : "11192",
    "display" : "NADOI"
  },
  {
    "code" : "12615",
    "display" : "NADOI"
  },
  {
    "code" : "12663",
    "display" : "NADOI"
  },
  {
    "code" : "563",
    "display" : "NADOI"
  },
  {
    "code" : "6818",
    "display" : "NADOI"
  },
  {
    "code" : "2712",
    "display" : "NADOKADRAU"
  },
  {
    "code" : "7852",
    "display" : "NADOKANA"
  },
  {
    "code" : "796",
    "display" : "NADOKANA"
  },
  {
    "code" : "9003",
    "display" : "NADOKANA (KAWA NEI NEMANI)"
  },
  {
    "code" : "3206",
    "display" : "NADOLAVA"
  },
  {
    "code" : "6993",
    "display" : "NADOLOI"
  },
  {
    "code" : "7712",
    "display" : "NADOLOI"
  },
  {
    "code" : "8039",
    "display" : "NADOLOI"
  },
  {
    "code" : "2393",
    "display" : "NADOLOWA"
  },
  {
    "code" : "11742",
    "display" : "NADOMIA"
  },
  {
    "code" : "4621",
    "display" : "NADOMOCA"
  },
  {
    "code" : "6949",
    "display" : "NADOMOCA"
  },
  {
    "code" : "7603",
    "display" : "NADOMOCA"
  },
  {
    "code" : "3978",
    "display" : "NADOMOLE"
  },
  {
    "code" : "11893",
    "display" : "NADOMONA"
  },
  {
    "code" : "4025",
    "display" : "NADOMONA"
  },
  {
    "code" : "12611",
    "display" : "NADOMONIA"
  },
  {
    "code" : "7589",
    "display" : "NADONIMAI"
  },
  {
    "code" : "10001",
    "display" : "NADONUMAI"
  },
  {
    "code" : "10004",
    "display" : "NADONUMAI"
  },
  {
    "code" : "10119",
    "display" : "NADONUMAI"
  },
  {
    "code" : "10329",
    "display" : "NADONUMAI"
  },
  {
    "code" : "11094",
    "display" : "NADONUMAI"
  },
  {
    "code" : "1154",
    "display" : "NADONUMAI"
  },
  {
    "code" : "12850",
    "display" : "NADONUMAI"
  },
  {
    "code" : "10818",
    "display" : "NADONUYA"
  },
  {
    "code" : "12933",
    "display" : "NADOTADRA"
  },
  {
    "code" : "6946",
    "display" : "NADOUDOU"
  },
  {
    "code" : "8883",
    "display" : "NADOVI"
  },
  {
    "code" : "11001",
    "display" : "NADOYA"
  },
  {
    "code" : "11068",
    "display" : "NADOYA"
  },
  {
    "code" : "6742",
    "display" : "NADRAGA"
  },
  {
    "code" : "7034",
    "display" : "NADRAKATA"
  },
  {
    "code" : "10061",
    "display" : "NADRAKORO"
  },
  {
    "code" : "2585",
    "display" : "NADRAKUMA"
  },
  {
    "code" : "8349",
    "display" : "NADRAKUMA"
  },
  {
    "code" : "9024",
    "display" : "NADRAKUMA"
  },
  {
    "code" : "11722",
    "display" : "NADRALA"
  },
  {
    "code" : "2645",
    "display" : "NADRALA"
  },
  {
    "code" : "7629",
    "display" : "NADRALA"
  },
  {
    "code" : "5963",
    "display" : "NADRAMICA"
  },
  {
    "code" : "1813",
    "display" : "NADRANO"
  },
  {
    "code" : "1845",
    "display" : "NADRANO"
  },
  {
    "code" : "2436",
    "display" : "NADRANO"
  },
  {
    "code" : "2979",
    "display" : "NADRANO"
  },
  {
    "code" : "3177",
    "display" : "NADRANO"
  },
  {
    "code" : "6719",
    "display" : "NADRANO"
  },
  {
    "code" : "2384",
    "display" : "NADRANU"
  },
  {
    "code" : "9325",
    "display" : "NADRANU"
  },
  {
    "code" : "9775",
    "display" : "NADRANU"
  },
  {
    "code" : "12350",
    "display" : "NADRASAVU"
  },
  {
    "code" : "11243",
    "display" : "NADRAU"
  },
  {
    "code" : "706",
    "display" : "NADRAU"
  },
  {
    "code" : "10535",
    "display" : "NADRAUGASAU"
  },
  {
    "code" : "10295",
    "display" : "NADRAUKAWA"
  },
  {
    "code" : "9257",
    "display" : "NADRAUKAWA"
  },
  {
    "code" : "7737",
    "display" : "NADRAUMAKITA"
  },
  {
    "code" : "7621",
    "display" : "NADRAUNIMASI"
  },
  {
    "code" : "7361",
    "display" : "NADRAVU"
  },
  {
    "code" : "5061",
    "display" : "NADRAVUSA"
  },
  {
    "code" : "2613",
    "display" : "NADRE"
  },
  {
    "code" : "6268",
    "display" : "NADREILAGI"
  },
  {
    "code" : "5978",
    "display" : "NADRENA"
  },
  {
    "code" : "9429",
    "display" : "NADREWEDREWE"
  },
  {
    "code" : "2848",
    "display" : "NADRIKA"
  },
  {
    "code" : "9682",
    "display" : "NADRIKANIDAWA"
  },
  {
    "code" : "8700",
    "display" : "NADRIUCE"
  },
  {
    "code" : "6888",
    "display" : "NADRIVIDAMU"
  },
  {
    "code" : "7295",
    "display" : "NADRIVIDAMU"
  },
  {
    "code" : "11823",
    "display" : "NADRODRODRO"
  },
  {
    "code" : "11164",
    "display" : "NADROGA"
  },
  {
    "code" : "7856",
    "display" : "NADROGA"
  },
  {
    "code" : "8031",
    "display" : "NADROGA"
  },
  {
    "code" : "8832",
    "display" : "NADROGO"
  },
  {
    "code" : "11190",
    "display" : "NADROMU"
  },
  {
    "code" : "7637",
    "display" : "NADROU"
  },
  {
    "code" : "4930",
    "display" : "NADRUGU"
  },
  {
    "code" : "5785",
    "display" : "NADRUGUADRAU"
  },
  {
    "code" : "11951",
    "display" : "NADRUGUCA"
  },
  {
    "code" : "3797",
    "display" : "NADRUGUCAVA"
  },
  {
    "code" : "3810",
    "display" : "NADRUGUCAVA"
  },
  {
    "code" : "4333",
    "display" : "NADRUGULAGI"
  },
  {
    "code" : "5564",
    "display" : "NADRUGUNIVALU"
  },
  {
    "code" : "4820",
    "display" : "NADRUKU"
  },
  {
    "code" : "10703",
    "display" : "NADRUKULO"
  },
  {
    "code" : "11970",
    "display" : "NADRUKUTA"
  },
  {
    "code" : "4340",
    "display" : "NADRUKUTA"
  },
  {
    "code" : "10674",
    "display" : "NADRUKUWALE"
  },
  {
    "code" : "6525",
    "display" : "NADRUMA"
  },
  {
    "code" : "6863",
    "display" : "NADRUMA"
  },
  {
    "code" : "7687",
    "display" : "NADRUMA"
  },
  {
    "code" : "1054",
    "display" : "NADUA"
  },
  {
    "code" : "207",
    "display" : "NADUA"
  },
  {
    "code" : "253",
    "display" : "NADUA"
  },
  {
    "code" : "3581",
    "display" : "NADUA"
  },
  {
    "code" : "474",
    "display" : "NADUA"
  },
  {
    "code" : "819",
    "display" : "NADUA"
  },
  {
    "code" : "10125",
    "display" : "NADUADUA"
  },
  {
    "code" : "12967",
    "display" : "NADUADUA"
  },
  {
    "code" : "7098",
    "display" : "NADUADUA"
  },
  {
    "code" : "7764",
    "display" : "NADUADUA"
  },
  {
    "code" : "877",
    "display" : "NADUADUA"
  },
  {
    "code" : "9476",
    "display" : "NADUADUA"
  },
  {
    "code" : "9906",
    "display" : "NADUADUA (KAI NAILEGA)"
  },
  {
    "code" : "3568",
    "display" : "NADUAITINI"
  },
  {
    "code" : "11562",
    "display" : "NADUAIYABE"
  },
  {
    "code" : "7486",
    "display" : "NADUAIYABE"
  },
  {
    "code" : "8477",
    "display" : "NADUAIYABE"
  },
  {
    "code" : "12366",
    "display" : "NADUALAKAU"
  },
  {
    "code" : "7036",
    "display" : "NADUANIMATA"
  },
  {
    "code" : "321",
    "display" : "NADUANITU"
  },
  {
    "code" : "337",
    "display" : "NADUANITU"
  },
  {
    "code" : "371",
    "display" : "NADUANITU"
  },
  {
    "code" : "14",
    "display" : "NADUANIWAI"
  },
  {
    "code" : "10888",
    "display" : "NADUAVATU"
  },
  {
    "code" : "12941",
    "display" : "NADUAVATU"
  },
  {
    "code" : "7893",
    "display" : "NADUAVATU"
  },
  {
    "code" : "9611",
    "display" : "NADUAVATU"
  },
  {
    "code" : "4346",
    "display" : "NADUBA"
  },
  {
    "code" : "9411",
    "display" : "NADUBA"
  },
  {
    "code" : "2110",
    "display" : "NADUDU"
  },
  {
    "code" : "1559",
    "display" : "NADUDU(KAI WAI)"
  },
  {
    "code" : "10541",
    "display" : "NADUDUNA"
  },
  {
    "code" : "12765",
    "display" : "NADUGU"
  },
  {
    "code" : "3228",
    "display" : "NADUGU"
  },
  {
    "code" : "7009",
    "display" : "NADUGU"
  },
  {
    "code" : "7697",
    "display" : "NADUGU"
  },
  {
    "code" : "9033",
    "display" : "NADUGU"
  },
  {
    "code" : "9356",
    "display" : "NADUGU"
  },
  {
    "code" : "9366",
    "display" : "NADUGU"
  },
  {
    "code" : "9903",
    "display" : "NADUGU"
  },
  {
    "code" : "9961",
    "display" : "NADUGU"
  },
  {
    "code" : "10838",
    "display" : "NADUGUBIA"
  },
  {
    "code" : "4993",
    "display" : "NADUGUCA"
  },
  {
    "code" : "6847",
    "display" : "NADUGUCA"
  },
  {
    "code" : "11288",
    "display" : "NADUGUIVALU"
  },
  {
    "code" : "6592",
    "display" : "NADUGUIVALU"
  },
  {
    "code" : "7371",
    "display" : "NADUGUIVALU"
  },
  {
    "code" : "8017",
    "display" : "NADUGUIVALU"
  },
  {
    "code" : "8816",
    "display" : "NADUGUIVALU"
  },
  {
    "code" : "738",
    "display" : "NADUGULAGI"
  },
  {
    "code" : "1509",
    "display" : "NADUGUOROORO"
  },
  {
    "code" : "4848",
    "display" : "NADUGUVATU"
  },
  {
    "code" : "11708",
    "display" : "NADUGUVOLI"
  },
  {
    "code" : "11832",
    "display" : "NADUIKAKA"
  },
  {
    "code" : "166",
    "display" : "NADUIVALU"
  },
  {
    "code" : "8684",
    "display" : "NADUKECE"
  },
  {
    "code" : "11844",
    "display" : "NADUKU"
  },
  {
    "code" : "8122",
    "display" : "NADUKUKAYA"
  },
  {
    "code" : "8701",
    "display" : "NADUKUQELEQELE"
  },
  {
    "code" : "773",
    "display" : "NADULA"
  },
  {
    "code" : "3602",
    "display" : "NADULE"
  },
  {
    "code" : "6324",
    "display" : "NADULENIMOTO"
  },
  {
    "code" : "3635",
    "display" : "NADULEWALU"
  },
  {
    "code" : "9388",
    "display" : "NADUMA"
  },
  {
    "code" : "4627",
    "display" : "NADUMUKA"
  },
  {
    "code" : "6544",
    "display" : "NADUNA"
  },
  {
    "code" : "6916",
    "display" : "NADURA"
  },
  {
    "code" : "5583",
    "display" : "NADURATOKA"
  },
  {
    "code" : "5629",
    "display" : "NADURATOKA"
  },
  {
    "code" : "3311",
    "display" : "NADURE"
  },
  {
    "code" : "7942",
    "display" : "NADUREDAVUI"
  },
  {
    "code" : "12860",
    "display" : "NADURENI"
  },
  {
    "code" : "11188",
    "display" : "NADURI"
  },
  {
    "code" : "6130",
    "display" : "NADURI"
  },
  {
    "code" : "11664",
    "display" : "NADURU"
  },
  {
    "code" : "1817",
    "display" : "NADURU"
  },
  {
    "code" : "4978",
    "display" : "NADURU"
  },
  {
    "code" : "6168",
    "display" : "NADURU"
  },
  {
    "code" : "10720",
    "display" : "NADURUBALABALA"
  },
  {
    "code" : "774",
    "display" : "NADURUBALABALA"
  },
  {
    "code" : "8966",
    "display" : "NADURUBALABALA"
  },
  {
    "code" : "9252",
    "display" : "NADURUBALABALA"
  },
  {
    "code" : "10510",
    "display" : "NADURUBASAGA"
  },
  {
    "code" : "5633",
    "display" : "NADURUBASAGA"
  },
  {
    "code" : "5634",
    "display" : "NADURUBUA"
  },
  {
    "code" : "10482",
    "display" : "NADURUDABI"
  },
  {
    "code" : "7272",
    "display" : "NADURUDABI"
  },
  {
    "code" : "6166",
    "display" : "NADURUDABILA"
  },
  {
    "code" : "12118",
    "display" : "NADURUDAKUA"
  },
  {
    "code" : "3732",
    "display" : "NADURUDOLOUTO"
  },
  {
    "code" : "11749",
    "display" : "NADURUDUA"
  },
  {
    "code" : "11866",
    "display" : "NADURUDUA"
  },
  {
    "code" : "12893",
    "display" : "NADURUDUA"
  },
  {
    "code" : "3186",
    "display" : "NADURUDUA"
  },
  {
    "code" : "9423",
    "display" : "NADURUDUA"
  },
  {
    "code" : "10640",
    "display" : "NADURUKASI"
  },
  {
    "code" : "2689",
    "display" : "NADURUKAVIKA"
  },
  {
    "code" : "2769",
    "display" : "NADURUKAVIKA"
  },
  {
    "code" : "7234",
    "display" : "NADURUKAVIKA"
  },
  {
    "code" : "3267",
    "display" : "NADURUKOKA"
  },
  {
    "code" : "328",
    "display" : "NADURUKULU"
  },
  {
    "code" : "453",
    "display" : "NADURULOULOU"
  },
  {
    "code" : "11241",
    "display" : "NADURUMAKITA (KAI NAKOROYANITU)"
  },
  {
    "code" : "10610",
    "display" : "NADURUNIU"
  },
  {
    "code" : "5129",
    "display" : "NADURUNIU"
  },
  {
    "code" : "5196",
    "display" : "NADURUNIU"
  },
  {
    "code" : "12151",
    "display" : "NADURUNUQA"
  },
  {
    "code" : "11598",
    "display" : "NADURUSAGALE"
  },
  {
    "code" : "11639",
    "display" : "NADURUSAGALE"
  },
  {
    "code" : "12146",
    "display" : "NADURUSAGALE"
  },
  {
    "code" : "12354",
    "display" : "NADURUSAGALE"
  },
  {
    "code" : "2019",
    "display" : "NADURUSAGALE"
  },
  {
    "code" : "7016",
    "display" : "NADURUSAGALE"
  },
  {
    "code" : "8474",
    "display" : "NADURUSILA"
  },
  {
    "code" : "3256",
    "display" : "NADURUSOLO"
  },
  {
    "code" : "3606",
    "display" : "NADURUSOLO"
  },
  {
    "code" : "11739",
    "display" : "NADURUTABUA"
  },
  {
    "code" : "7223",
    "display" : "NADURUTABUA"
  },
  {
    "code" : "11813",
    "display" : "NADURUTAVO"
  },
  {
    "code" : "10477",
    "display" : "NADURUTAVOLA"
  },
  {
    "code" : "11663",
    "display" : "NADURUTAVOLA"
  },
  {
    "code" : "12293",
    "display" : "NADURUTOKA"
  },
  {
    "code" : "11478",
    "display" : "NADURUVATU"
  },
  {
    "code" : "2021",
    "display" : "NADURUVATU"
  },
  {
    "code" : "394",
    "display" : "NADURUVATU"
  },
  {
    "code" : "524",
    "display" : "NADURUVATU"
  },
  {
    "code" : "5622",
    "display" : "NADURUVATU"
  },
  {
    "code" : "6457",
    "display" : "NADURUVATU"
  },
  {
    "code" : "6886",
    "display" : "NADURUVATU"
  },
  {
    "code" : "6985",
    "display" : "NADURUVATU"
  },
  {
    "code" : "7045",
    "display" : "NADURUVATU"
  },
  {
    "code" : "7644",
    "display" : "NADURUVATU"
  },
  {
    "code" : "863",
    "display" : "NADURUVATU"
  },
  {
    "code" : "867",
    "display" : "NADURUVAU"
  },
  {
    "code" : "10013",
    "display" : "NADURUVESI"
  },
  {
    "code" : "10712",
    "display" : "NADURUVESI"
  },
  {
    "code" : "10811",
    "display" : "NADURUVESI"
  },
  {
    "code" : "10873",
    "display" : "NADURUVESI"
  },
  {
    "code" : "10916",
    "display" : "NADURUVESI"
  },
  {
    "code" : "10994",
    "display" : "NADURUVESI"
  },
  {
    "code" : "11024",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12244",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12310",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12338",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12456",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12483",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12489",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12490",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12535",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12624",
    "display" : "NADURUVESI"
  },
  {
    "code" : "12977",
    "display" : "NADURUVESI"
  },
  {
    "code" : "3432",
    "display" : "NADURUVESI"
  },
  {
    "code" : "3491",
    "display" : "NADURUVESI"
  },
  {
    "code" : "3549",
    "display" : "NADURUVESI"
  },
  {
    "code" : "4363",
    "display" : "NADURUVESI"
  },
  {
    "code" : "5180",
    "display" : "NADURUVESI"
  },
  {
    "code" : "5398",
    "display" : "NADURUVESI"
  },
  {
    "code" : "5413",
    "display" : "NADURUVESI"
  },
  {
    "code" : "5449",
    "display" : "NADURUVESI"
  },
  {
    "code" : "5515",
    "display" : "NADURUVESI"
  },
  {
    "code" : "86",
    "display" : "NADURUVESI"
  },
  {
    "code" : "3054",
    "display" : "NADURUWAQA"
  },
  {
    "code" : "10960",
    "display" : "NADUTA"
  },
  {
    "code" : "6269",
    "display" : "NADUTA"
  },
  {
    "code" : "9571",
    "display" : "NADUTABALAVU"
  },
  {
    "code" : "3018",
    "display" : "NADUTU"
  },
  {
    "code" : "9065",
    "display" : "NADUTU"
  },
  {
    "code" : "5795",
    "display" : "NADUTUA"
  },
  {
    "code" : "9574",
    "display" : "NADUTUBALAVU"
  },
  {
    "code" : "7326",
    "display" : "NADUVA"
  },
  {
    "code" : "2621",
    "display" : "NADUVESI"
  },
  {
    "code" : "1044",
    "display" : "NADUVU"
  },
  {
    "code" : "10607",
    "display" : "NADUVUNIQELE"
  },
  {
    "code" : "5597",
    "display" : "NADUVUNIQELE"
  },
  {
    "code" : "403",
    "display" : "NADUVUNISAU"
  },
  {
    "code" : "6884",
    "display" : "NADUVUNISILI"
  },
  {
    "code" : "7397",
    "display" : "NADUVUNISILI"
  },
  {
    "code" : "7490",
    "display" : "NADUVUNISILI"
  },
  {
    "code" : "7499",
    "display" : "NADUVUNISILI"
  },
  {
    "code" : "6896",
    "display" : "NADUVUNIVASILI"
  },
  {
    "code" : "1174",
    "display" : "NAERECOKO"
  },
  {
    "code" : "438",
    "display" : "NAERECOKO"
  },
  {
    "code" : "8673",
    "display" : "NAERECOKO"
  },
  {
    "code" : "12572",
    "display" : "NAGACA"
  },
  {
    "code" : "10630",
    "display" : "NAGACAGI"
  },
  {
    "code" : "9971",
    "display" : "NAGACALI"
  },
  {
    "code" : "6500",
    "display" : "NAGACEU"
  },
  {
    "code" : "712",
    "display" : "NAGADELE"
  },
  {
    "code" : "1615",
    "display" : "NAGADOA"
  },
  {
    "code" : "1221",
    "display" : "NAGAGA"
  },
  {
    "code" : "1534",
    "display" : "NAGAGA"
  },
  {
    "code" : "533",
    "display" : "NAGAGA"
  },
  {
    "code" : "7200",
    "display" : "NAGAGA"
  },
  {
    "code" : "9140",
    "display" : "NAGAGA"
  },
  {
    "code" : "9701",
    "display" : "NAGAGACIA"
  },
  {
    "code" : "1182",
    "display" : "NAGAGALE"
  },
  {
    "code" : "9984",
    "display" : "NAGAIGAI"
  },
  {
    "code" : "6593",
    "display" : "NAGALU"
  },
  {
    "code" : "8032",
    "display" : "NAGALU"
  },
  {
    "code" : "8083",
    "display" : "NAGALU"
  },
  {
    "code" : "8322",
    "display" : "NAGANIWA"
  },
  {
    "code" : "374",
    "display" : "NAGARUTIA"
  },
  {
    "code" : "11329",
    "display" : "NAGASAIVALU"
  },
  {
    "code" : "10197",
    "display" : "NAGASAU"
  },
  {
    "code" : "10215",
    "display" : "NAGASAU"
  },
  {
    "code" : "2859",
    "display" : "NAGASAU"
  },
  {
    "code" : "4830",
    "display" : "NAGASAU"
  },
  {
    "code" : "10913",
    "display" : "NAGASAUBOKOLA"
  },
  {
    "code" : "6453",
    "display" : "NAGASAUDRAU"
  },
  {
    "code" : "6158",
    "display" : "NAGASAURUA"
  },
  {
    "code" : "5113",
    "display" : "NAGASAUVASI"
  },
  {
    "code" : "1718",
    "display" : "NAGASAUVULAVULA"
  },
  {
    "code" : "1894",
    "display" : "NAGASAUVULAVULA"
  },
  {
    "code" : "9179",
    "display" : "NAGASAUVULAVULA"
  },
  {
    "code" : "8206",
    "display" : "NAGATA"
  },
  {
    "code" : "200",
    "display" : "NAGATAGATA"
  },
  {
    "code" : "620",
    "display" : "NAGATAGATA"
  },
  {
    "code" : "772",
    "display" : "NAGATAGATA"
  },
  {
    "code" : "8325",
    "display" : "NAGATAGATA"
  },
  {
    "code" : "7109",
    "display" : "NAGATALEMAI"
  },
  {
    "code" : "3379",
    "display" : "NAGAULUTU"
  },
  {
    "code" : "7244",
    "display" : "NAGAVUGAVU"
  },
  {
    "code" : "5437",
    "display" : "NAGIGI"
  },
  {
    "code" : "4831",
    "display" : "NAGIGITU"
  },
  {
    "code" : "12982",
    "display" : "NAGILOGILO"
  },
  {
    "code" : "3137",
    "display" : "NAGILOGILO"
  },
  {
    "code" : "5614",
    "display" : "NAGILOGILO"
  },
  {
    "code" : "592",
    "display" : "NAGUDRUVOLILI"
  },
  {
    "code" : "8455",
    "display" : "NAGUDRUVOLILI"
  },
  {
    "code" : "9000",
    "display" : "NAGULEGULETABUA"
  },
  {
    "code" : "3452",
    "display" : "NAGUNIKANA"
  },
  {
    "code" : "12839",
    "display" : "NAGUNUGUNU"
  },
  {
    "code" : "12167",
    "display" : "NAGUNUMAI"
  },
  {
    "code" : "3756",
    "display" : "NAGUNUMAI"
  },
  {
    "code" : "3886",
    "display" : "NAGURU"
  },
  {
    "code" : "3739",
    "display" : "NAGUSU"
  },
  {
    "code" : "5572",
    "display" : "NAGUSU"
  },
  {
    "code" : "11309",
    "display" : "NAGUSUDINA"
  },
  {
    "code" : "12174",
    "display" : "NAGUSUISIVO"
  },
  {
    "code" : "11168",
    "display" : "NAGUSULA"
  },
  {
    "code" : "8907",
    "display" : "NAGUSUNAKILAGI"
  },
  {
    "code" : "11134",
    "display" : "NAGUSUNIKALOU"
  },
  {
    "code" : "7091",
    "display" : "NAGUSUNISETA"
  },
  {
    "code" : "1213",
    "display" : "NAGUSUNITUBA"
  },
  {
    "code" : "12746",
    "display" : "NAGUTUVA"
  },
  {
    "code" : "7414",
    "display" : "NAI-KASAGA"
  },
  {
    "code" : "10979",
    "display" : "NAIBALE"
  },
  {
    "code" : "10704",
    "display" : "NAIBALEBALE"
  },
  {
    "code" : "10970",
    "display" : "NAIBALEBALE"
  },
  {
    "code" : "3469",
    "display" : "NAIBALEBALE"
  },
  {
    "code" : "3474",
    "display" : "NAIBALEBALE"
  },
  {
    "code" : "3655",
    "display" : "NAIBALEBALE"
  },
  {
    "code" : "3959",
    "display" : "NAIBALEBALE"
  },
  {
    "code" : "3262",
    "display" : "NAIBALEGA"
  },
  {
    "code" : "10616",
    "display" : "NAIBATI"
  },
  {
    "code" : "11323",
    "display" : "NAIBATI"
  },
  {
    "code" : "4827",
    "display" : "NAIBATICIQI"
  },
  {
    "code" : "12692",
    "display" : "NAIBATIKI"
  },
  {
    "code" : "3936",
    "display" : "NAIBENUBENU"
  },
  {
    "code" : "3450",
    "display" : "NAIBIBIBI"
  },
  {
    "code" : "10358",
    "display" : "NAIBILI"
  },
  {
    "code" : "10361",
    "display" : "NAIBILI"
  },
  {
    "code" : "10376",
    "display" : "NAIBILI"
  },
  {
    "code" : "10390",
    "display" : "NAIBILI"
  },
  {
    "code" : "10404",
    "display" : "NAIBILI"
  },
  {
    "code" : "10424",
    "display" : "NAIBILI"
  },
  {
    "code" : "10438",
    "display" : "NAIBILI"
  },
  {
    "code" : "10513",
    "display" : "NAIBILI"
  },
  {
    "code" : "10516",
    "display" : "NAIBILI"
  },
  {
    "code" : "10654",
    "display" : "NAIBILI"
  },
  {
    "code" : "11138",
    "display" : "NAIBILI"
  },
  {
    "code" : "11150",
    "display" : "NAIBILI"
  },
  {
    "code" : "11320",
    "display" : "NAIBILI"
  },
  {
    "code" : "11336",
    "display" : "NAIBILI"
  },
  {
    "code" : "11423",
    "display" : "NAIBILI"
  },
  {
    "code" : "11451",
    "display" : "NAIBILI"
  },
  {
    "code" : "11600",
    "display" : "NAIBILI"
  },
  {
    "code" : "11811",
    "display" : "NAIBILI"
  },
  {
    "code" : "12546",
    "display" : "NAIBILI"
  },
  {
    "code" : "3336",
    "display" : "NAIBILI"
  },
  {
    "code" : "3498",
    "display" : "NAIBILI"
  },
  {
    "code" : "4191",
    "display" : "NAIBILI"
  },
  {
    "code" : "4433",
    "display" : "NAIBILI"
  },
  {
    "code" : "4833",
    "display" : "NAIBILI"
  },
  {
    "code" : "7128",
    "display" : "NAIBILIDA"
  },
  {
    "code" : "7059",
    "display" : "NAIBILIRUA"
  },
  {
    "code" : "7242",
    "display" : "NAIBILIRUA"
  },
  {
    "code" : "12640",
    "display" : "NAIBITUDUA"
  },
  {
    "code" : "5952",
    "display" : "NAIBIUYAGA"
  },
  {
    "code" : "5954",
    "display" : "NAIBONO"
  },
  {
    "code" : "9256",
    "display" : "NAIBOROBORO"
  },
  {
    "code" : "2318",
    "display" : "NAIBOSA"
  },
  {
    "code" : "2850",
    "display" : "NAIBOSA"
  },
  {
    "code" : "11875",
    "display" : "NAIBUKENI"
  },
  {
    "code" : "3854",
    "display" : "NAIBULIGA"
  },
  {
    "code" : "12279",
    "display" : "NAIBULU"
  },
  {
    "code" : "8560",
    "display" : "NAIBULUBULU"
  },
  {
    "code" : "7115",
    "display" : "NAIBUNI"
  },
  {
    "code" : "12254",
    "display" : "NAIBURELOA"
  },
  {
    "code" : "804",
    "display" : "NAIBURU"
  },
  {
    "code" : "4000",
    "display" : "NAICAMAKI"
  },
  {
    "code" : "9290",
    "display" : "NAICARA"
  },
  {
    "code" : "9440",
    "display" : "NAICARA"
  },
  {
    "code" : "3942",
    "display" : "NAICARACARA"
  },
  {
    "code" : "8335",
    "display" : "NAICAVACAVA"
  },
  {
    "code" : "11097",
    "display" : "NAICAVUDRAUDRAU"
  },
  {
    "code" : "7304",
    "display" : "NAICAVUKADAVU"
  },
  {
    "code" : "8050",
    "display" : "NAICAVUNIYACA"
  },
  {
    "code" : "5256",
    "display" : "NAICAVUWAGA"
  },
  {
    "code" : "5457",
    "display" : "NAICIBACIBA"
  },
  {
    "code" : "10564",
    "display" : "NAICIBAGA"
  },
  {
    "code" : "4737",
    "display" : "NAICIBAYAGA"
  },
  {
    "code" : "12547",
    "display" : "NAICOBA"
  },
  {
    "code" : "12217",
    "display" : "NAICOBO"
  },
  {
    "code" : "12361",
    "display" : "NAICOBO"
  },
  {
    "code" : "12460",
    "display" : "NAICOBO"
  },
  {
    "code" : "12536",
    "display" : "NAICOBO"
  },
  {
    "code" : "12714",
    "display" : "NAICOBO"
  },
  {
    "code" : "2324",
    "display" : "NAICOBO"
  },
  {
    "code" : "2708",
    "display" : "NAICOBO"
  },
  {
    "code" : "2806",
    "display" : "NAICOBO"
  },
  {
    "code" : "3122",
    "display" : "NAICOBO"
  },
  {
    "code" : "4776",
    "display" : "NAICOBO"
  },
  {
    "code" : "5777",
    "display" : "NAICOBO"
  },
  {
    "code" : "5900",
    "display" : "NAICOBO"
  },
  {
    "code" : "841",
    "display" : "NAICOBO"
  },
  {
    "code" : "11881",
    "display" : "NAICOBOCOBO"
  },
  {
    "code" : "4497",
    "display" : "NAICOBOCOBO"
  },
  {
    "code" : "349",
    "display" : "NAICOKONIBUKA"
  },
  {
    "code" : "9825",
    "display" : "NAICOLAMAVU"
  },
  {
    "code" : "7195",
    "display" : "NAICOLASAMA"
  },
  {
    "code" : "7482",
    "display" : "NAICOLAVESI"
  },
  {
    "code" : "7257",
    "display" : "NAICOLAYASI"
  },
  {
    "code" : "12515",
    "display" : "NAICOLONA"
  },
  {
    "code" : "7974",
    "display" : "NAICOLONA"
  },
  {
    "code" : "8084",
    "display" : "NAICOLONA"
  },
  {
    "code" : "12492",
    "display" : "NAICORINIKULA"
  },
  {
    "code" : "9727",
    "display" : "NAICOVU"
  },
  {
    "code" : "1567",
    "display" : "NAICOVUAKA(KAI WAI)"
  },
  {
    "code" : "4552",
    "display" : "NAICULACULANILACA"
  },
  {
    "code" : "4023",
    "display" : "NAICULAGA"
  },
  {
    "code" : "4421",
    "display" : "NAICULAGA"
  },
  {
    "code" : "4430",
    "display" : "NAICURUCURU"
  },
  {
    "code" : "10922",
    "display" : "NAICUVA"
  },
  {
    "code" : "10129",
    "display" : "NAIDABA"
  },
  {
    "code" : "10141",
    "display" : "NAIDABA"
  },
  {
    "code" : "9051",
    "display" : "NAIDABA"
  },
  {
    "code" : "9032",
    "display" : "NAIDADA"
  },
  {
    "code" : "8930",
    "display" : "NAIDADARA"
  },
  {
    "code" : "7565",
    "display" : "NAIDELANA"
  },
  {
    "code" : "12472",
    "display" : "NAIDI"
  },
  {
    "code" : "10727",
    "display" : "NAIDIKE"
  },
  {
    "code" : "6020",
    "display" : "NAIDIRI"
  },
  {
    "code" : "6547",
    "display" : "NAIDIRI"
  },
  {
    "code" : "718",
    "display" : "NAIDIRI"
  },
  {
    "code" : "8763",
    "display" : "NAIDIRI"
  },
  {
    "code" : "10108",
    "display" : "NAIDO"
  },
  {
    "code" : "5707",
    "display" : "NAIDOKOMAKITA"
  },
  {
    "code" : "12654",
    "display" : "NAIDOLE"
  },
  {
    "code" : "3897",
    "display" : "NAIDROMUA"
  },
  {
    "code" : "8834",
    "display" : "NAIDUDU"
  },
  {
    "code" : "3338",
    "display" : "NAIDUI"
  },
  {
    "code" : "12277",
    "display" : "NAIGANI"
  },
  {
    "code" : "2266",
    "display" : "NAIGANI"
  },
  {
    "code" : "3597",
    "display" : "NAIGANI"
  },
  {
    "code" : "7988",
    "display" : "NAIGANI"
  },
  {
    "code" : "4169",
    "display" : "NAIGAWALE"
  },
  {
    "code" : "5029",
    "display" : "NAIKADAKADA"
  },
  {
    "code" : "5866",
    "display" : "NAIKADRA"
  },
  {
    "code" : "11315",
    "display" : "NAIKASAGA"
  },
  {
    "code" : "7270",
    "display" : "NAIKASAKASA"
  },
  {
    "code" : "261",
    "display" : "NAIKASIKASI"
  },
  {
    "code" : "9063",
    "display" : "NAIKASO"
  },
  {
    "code" : "8298",
    "display" : "NAIKATASILA"
  },
  {
    "code" : "7377",
    "display" : "NAIKAUKAU"
  },
  {
    "code" : "274",
    "display" : "NAIKAUSA"
  },
  {
    "code" : "11786",
    "display" : "NAIKAWA"
  },
  {
    "code" : "10663",
    "display" : "NAIKAWAGA"
  },
  {
    "code" : "6971",
    "display" : "NAIKAWAGA"
  },
  {
    "code" : "7005",
    "display" : "NAIKAWAGA"
  },
  {
    "code" : "4017",
    "display" : "NAIKEKELI"
  },
  {
    "code" : "8867",
    "display" : "NAIKELEKELEVESI"
  },
  {
    "code" : "9181",
    "display" : "NAIKELI"
  },
  {
    "code" : "3147",
    "display" : "NAIKELIKELI"
  },
  {
    "code" : "3834",
    "display" : "NAIKELIKELI"
  },
  {
    "code" : "10347",
    "display" : "NAIKELINI"
  },
  {
    "code" : "11438",
    "display" : "NAIKERE"
  },
  {
    "code" : "11879",
    "display" : "NAIKERE"
  },
  {
    "code" : "4873",
    "display" : "NAIKINIKINI"
  },
  {
    "code" : "11193",
    "display" : "NAIKOROKORO"
  },
  {
    "code" : "11719",
    "display" : "NAIKOROKORO"
  },
  {
    "code" : "6032",
    "display" : "NAIKOROKORO"
  },
  {
    "code" : "7993",
    "display" : "NAIKOROKORO"
  },
  {
    "code" : "11779",
    "display" : "NAIKOVU"
  },
  {
    "code" : "3607",
    "display" : "NAIKUBEKUBELOA"
  },
  {
    "code" : "3133",
    "display" : "NAILAGA"
  },
  {
    "code" : "3208",
    "display" : "NAILAGA"
  },
  {
    "code" : "12177",
    "display" : "NAILAGO"
  },
  {
    "code" : "6918",
    "display" : "NAILAGO"
  },
  {
    "code" : "7971",
    "display" : "NAILAGO(KAI NADAKUNI)"
  },
  {
    "code" : "11501",
    "display" : "NAILAGOBOKOLA"
  },
  {
    "code" : "11573",
    "display" : "NAILAGOBOKOLA"
  },
  {
    "code" : "12196",
    "display" : "NAILAGOBOKOLA"
  },
  {
    "code" : "12255",
    "display" : "NAILAGOBOKOLA"
  },
  {
    "code" : "12263",
    "display" : "NAILAGOBOKOLA"
  },
  {
    "code" : "12457",
    "display" : "NAILAGOBOKOLA"
  },
  {
    "code" : "12525",
    "display" : "NAILAGOBOKOLA"
  },
  {
    "code" : "8070",
    "display" : "NAILAGOBOKOLA"
  },
  {
    "code" : "10721",
    "display" : "NAILAGODA"
  },
  {
    "code" : "10803",
    "display" : "NAILAGOKAVIKA"
  },
  {
    "code" : "7632",
    "display" : "NAILAGOMUSU"
  },
  {
    "code" : "4738",
    "display" : "NAILAGOSOSOU"
  },
  {
    "code" : "10875",
    "display" : "NAILAGOTABUA"
  },
  {
    "code" : "11925",
    "display" : "NAILAGOTABUA"
  },
  {
    "code" : "3269",
    "display" : "NAILAGOTABUA"
  },
  {
    "code" : "3372",
    "display" : "NAILAGOTABUA"
  },
  {
    "code" : "4355",
    "display" : "NAILAGOTABUA"
  },
  {
    "code" : "11802",
    "display" : "NAILAGOVATU"
  },
  {
    "code" : "12169",
    "display" : "NAILAGOVATU"
  },
  {
    "code" : "12467",
    "display" : "NAILAGOVATU"
  },
  {
    "code" : "9648",
    "display" : "NAILAGOVATU"
  },
  {
    "code" : "5729",
    "display" : "NAILAGOVUSO"
  },
  {
    "code" : "10911",
    "display" : "NAILAGOWAI"
  },
  {
    "code" : "11432",
    "display" : "NAILAGOWAI"
  },
  {
    "code" : "7290",
    "display" : "NAILAGOWAI"
  },
  {
    "code" : "8693",
    "display" : "NAILAKE"
  },
  {
    "code" : "5666",
    "display" : "NAILAMUDU"
  },
  {
    "code" : "10536",
    "display" : "NAILATI"
  },
  {
    "code" : "11310",
    "display" : "NAILATIVULA"
  },
  {
    "code" : "10191",
    "display" : "NAILAULAU"
  },
  {
    "code" : "9920",
    "display" : "NAILAULAU"
  },
  {
    "code" : "10237",
    "display" : "NAILAWA"
  },
  {
    "code" : "6511",
    "display" : "NAILAWA"
  },
  {
    "code" : "9288",
    "display" : "NAILAWA"
  },
  {
    "code" : "10560",
    "display" : "NAILAWADALI"
  },
  {
    "code" : "11729",
    "display" : "NAILAWADALI"
  },
  {
    "code" : "12297",
    "display" : "NAILAWADALI"
  },
  {
    "code" : "5481",
    "display" : "NAILAWADALI"
  },
  {
    "code" : "10316",
    "display" : "NAILEGA"
  },
  {
    "code" : "12401",
    "display" : "NAILEGA"
  },
  {
    "code" : "12869",
    "display" : "NAILEGA"
  },
  {
    "code" : "12904",
    "display" : "NAILEGA"
  },
  {
    "code" : "7349",
    "display" : "NAILEKO"
  },
  {
    "code" : "12521",
    "display" : "NAILEQEVATU"
  },
  {
    "code" : "3387",
    "display" : "NAILEVOGA"
  },
  {
    "code" : "8359",
    "display" : "NAILIBU"
  },
  {
    "code" : "12484",
    "display" : "NAILIKOWAI"
  },
  {
    "code" : "5527",
    "display" : "NAILIKOWAI"
  },
  {
    "code" : "7065",
    "display" : "NAILIKUBITU"
  },
  {
    "code" : "82",
    "display" : "NAILILILI"
  },
  {
    "code" : "8727",
    "display" : "NAILILILI"
  },
  {
    "code" : "3253",
    "display" : "NAILOA"
  },
  {
    "code" : "8054",
    "display" : "NAILOA"
  },
  {
    "code" : "11885",
    "display" : "NAILOCA"
  },
  {
    "code" : "6661",
    "display" : "NAILOILO"
  },
  {
    "code" : "9117",
    "display" : "NAILOILOWA"
  },
  {
    "code" : "4675",
    "display" : "NAILOLOQAI"
  },
  {
    "code" : "9950",
    "display" : "NAILOMANA"
  },
  {
    "code" : "2683",
    "display" : "NAILOU"
  },
  {
    "code" : "4277",
    "display" : "NAILOU"
  },
  {
    "code" : "12172",
    "display" : "NAILOVERUA"
  },
  {
    "code" : "2291",
    "display" : "NAILUSI"
  },
  {
    "code" : "9383",
    "display" : "NAILUTU"
  },
  {
    "code" : "12099",
    "display" : "NAILUTUYAGA"
  },
  {
    "code" : "9022",
    "display" : "NAILUVA"
  },
  {
    "code" : "10949",
    "display" : "NAIMALAVA"
  },
  {
    "code" : "6476",
    "display" : "NAIMASI"
  },
  {
    "code" : "11761",
    "display" : "NAIMATADAMU"
  },
  {
    "code" : "3522",
    "display" : "NAIMATADAMU"
  },
  {
    "code" : "4537",
    "display" : "NAIMATEYAGA"
  },
  {
    "code" : "10982",
    "display" : "NAIMELOMELO"
  },
  {
    "code" : "10824",
    "display" : "NAIMOCEMOCE"
  },
  {
    "code" : "11733",
    "display" : "NAIMOTOMOTO"
  },
  {
    "code" : "10754",
    "display" : "NAINANUCA"
  },
  {
    "code" : "1029",
    "display" : "NAINASOIRA"
  },
  {
    "code" : "1034",
    "display" : "NAINASOIYATA"
  },
  {
    "code" : "3380",
    "display" : "NAINIMAVESI"
  },
  {
    "code" : "11837",
    "display" : "NAINOKANIDUA"
  },
  {
    "code" : "2184",
    "display" : "NAIO"
  },
  {
    "code" : "10171",
    "display" : "NAIORE"
  },
  {
    "code" : "10319",
    "display" : "NAIORE"
  },
  {
    "code" : "4444",
    "display" : "NAIOREA"
  },
  {
    "code" : "10478",
    "display" : "NAIOREYA"
  },
  {
    "code" : "9345",
    "display" : "NAIOVA"
  },
  {
    "code" : "9379",
    "display" : "NAIOVA"
  },
  {
    "code" : "3466",
    "display" : "NAIQANI"
  },
  {
    "code" : "3488",
    "display" : "NAIQAVITINA"
  },
  {
    "code" : "139",
    "display" : "NAIQIRIQIRI"
  },
  {
    "code" : "19",
    "display" : "NAIQIRIQIRI"
  },
  {
    "code" : "1109",
    "display" : "NAIQORO"
  },
  {
    "code" : "12078",
    "display" : "NAIQORO"
  },
  {
    "code" : "3427",
    "display" : "NAIQORO"
  },
  {
    "code" : "4002",
    "display" : "NAIQORO"
  },
  {
    "code" : "235",
    "display" : "NAIQOROQORO"
  },
  {
    "code" : "1161",
    "display" : "NAIRAI"
  },
  {
    "code" : "11772",
    "display" : "NAIRAI"
  },
  {
    "code" : "509",
    "display" : "NAIRAI"
  },
  {
    "code" : "7409",
    "display" : "NAIRAI"
  },
  {
    "code" : "12579",
    "display" : "NAIRAIRAI"
  },
  {
    "code" : "6840",
    "display" : "NAIRAIRAI"
  },
  {
    "code" : "9069",
    "display" : "NAIRAIRAI"
  },
  {
    "code" : "9056",
    "display" : "NAIRARA"
  },
  {
    "code" : "10937",
    "display" : "NAIREVAGA"
  },
  {
    "code" : "11183",
    "display" : "NAIREVAREVA"
  },
  {
    "code" : "4849",
    "display" : "NAIREVE"
  },
  {
    "code" : "9638",
    "display" : "NAIREVO"
  },
  {
    "code" : "10664",
    "display" : "NAIREVODREU"
  },
  {
    "code" : "10551",
    "display" : "NAIREVONIIKABULA"
  },
  {
    "code" : "10622",
    "display" : "NAIREVONIVASILI"
  },
  {
    "code" : "9962",
    "display" : "NAIRIVULA"
  },
  {
    "code" : "10617",
    "display" : "NAIROKOMATA"
  },
  {
    "code" : "12857",
    "display" : "NAIROLETAKI"
  },
  {
    "code" : "11331",
    "display" : "NAIRORO"
  },
  {
    "code" : "12089",
    "display" : "NAIRORO"
  },
  {
    "code" : "182",
    "display" : "NAIROSO"
  },
  {
    "code" : "881",
    "display" : "NAIROSO"
  },
  {
    "code" : "5316",
    "display" : "NAIRUKU"
  },
  {
    "code" : "10501",
    "display" : "NAISA"
  },
  {
    "code" : "1354",
    "display" : "NAISA"
  },
  {
    "code" : "5424",
    "display" : "NAISABE"
  },
  {
    "code" : "5480",
    "display" : "NAISABE"
  },
  {
    "code" : "12116",
    "display" : "NAISABITU"
  },
  {
    "code" : "4984",
    "display" : "NAISABITU"
  },
  {
    "code" : "5267",
    "display" : "NAISABITU"
  },
  {
    "code" : "5270",
    "display" : "NAISABITU"
  },
  {
    "code" : "5390",
    "display" : "NAISABITU"
  },
  {
    "code" : "5932",
    "display" : "NAISABULI"
  },
  {
    "code" : "10502",
    "display" : "NAISADOGO"
  },
  {
    "code" : "2088",
    "display" : "NAISADOGO"
  },
  {
    "code" : "9157",
    "display" : "NAISADOGO"
  },
  {
    "code" : "8610",
    "display" : "NAISAGATAMATA"
  },
  {
    "code" : "6766",
    "display" : "NAISAGAVAKI"
  },
  {
    "code" : "6777",
    "display" : "NAISAKI"
  },
  {
    "code" : "6796",
    "display" : "NAISAKI"
  },
  {
    "code" : "7235",
    "display" : "NAISAKI"
  },
  {
    "code" : "7287",
    "display" : "NAISAKI"
  },
  {
    "code" : "12491",
    "display" : "NAISALISALINIWAI"
  },
  {
    "code" : "595",
    "display" : "NAISALIVOLILI"
  },
  {
    "code" : "2764",
    "display" : "NAISAMATUA"
  },
  {
    "code" : "7297",
    "display" : "NAISAMOKOSOI"
  },
  {
    "code" : "10859",
    "display" : "NAISAMOTO"
  },
  {
    "code" : "3508",
    "display" : "NAISAMUAGA"
  },
  {
    "code" : "6084",
    "display" : "NAISAMUAGA"
  },
  {
    "code" : "5715",
    "display" : "NAISAMUNI"
  },
  {
    "code" : "9390",
    "display" : "NAISAMUNIBETA"
  },
  {
    "code" : "12205",
    "display" : "NAISAMUTI"
  },
  {
    "code" : "3225",
    "display" : "NAISAMUWAGA"
  },
  {
    "code" : "6069",
    "display" : "NAISAMUWAGA"
  },
  {
    "code" : "12720",
    "display" : "NAISANI"
  },
  {
    "code" : "2655",
    "display" : "NAISARA"
  },
  {
    "code" : "12299",
    "display" : "NAISARO"
  },
  {
    "code" : "11983",
    "display" : "NAISASAVUTU"
  },
  {
    "code" : "2984",
    "display" : "NAISATITI"
  },
  {
    "code" : "3426",
    "display" : "NAISAUMAMA"
  },
  {
    "code" : "5368",
    "display" : "NAISAUMUA"
  },
  {
    "code" : "3961",
    "display" : "NAISAUMUALAILAI"
  },
  {
    "code" : "3962",
    "display" : "NAISAUMUALEVU"
  },
  {
    "code" : "11028",
    "display" : "NAISAUSAU"
  },
  {
    "code" : "2249",
    "display" : "NAISAUSAU"
  },
  {
    "code" : "7630",
    "display" : "NAISAUSAU"
  },
  {
    "code" : "7805",
    "display" : "NAISAUSAU"
  },
  {
    "code" : "7933",
    "display" : "NAISAUSAU"
  },
  {
    "code" : "11909",
    "display" : "NAISAUTO"
  },
  {
    "code" : "7262",
    "display" : "NAISAUTO"
  },
  {
    "code" : "9629",
    "display" : "NAISAUTO"
  },
  {
    "code" : "9799",
    "display" : "NAISAUTO"
  },
  {
    "code" : "9653",
    "display" : "NAISAUVUKI"
  },
  {
    "code" : "3048",
    "display" : "NAISAVAU"
  },
  {
    "code" : "6673",
    "display" : "NAISAVAU"
  },
  {
    "code" : "12059",
    "display" : "NAISAVENAKA"
  },
  {
    "code" : "6060",
    "display" : "NAISAVERE"
  },
  {
    "code" : "5635",
    "display" : "NAISAWALE"
  },
  {
    "code" : "2735",
    "display" : "NAISAWAQA"
  },
  {
    "code" : "5748",
    "display" : "NAISAWAQA"
  },
  {
    "code" : "9248",
    "display" : "NAISERAKIRAKI"
  },
  {
    "code" : "12048",
    "display" : "NAISERUCEBE"
  },
  {
    "code" : "11403",
    "display" : "NAISESENIBA"
  },
  {
    "code" : "1990",
    "display" : "NAISEVU"
  },
  {
    "code" : "10946",
    "display" : "NAISEVUKI"
  },
  {
    "code" : "7347",
    "display" : "NAISEVUSEVU"
  },
  {
    "code" : "5770",
    "display" : "NAISEYAGA"
  },
  {
    "code" : "5796",
    "display" : "NAISEYAGA"
  },
  {
    "code" : "11145",
    "display" : "NAISIGANI"
  },
  {
    "code" : "1818",
    "display" : "NAISIKA"
  },
  {
    "code" : "11349",
    "display" : "NAISILISILI"
  },
  {
    "code" : "11300",
    "display" : "NAISIRINI"
  },
  {
    "code" : "4441",
    "display" : "NAISISICI"
  },
  {
    "code" : "7339",
    "display" : "NAISIVI"
  },
  {
    "code" : "6939",
    "display" : "NAISIVILIGANA"
  },
  {
    "code" : "11913",
    "display" : "NAISOBASAGA"
  },
  {
    "code" : "12282",
    "display" : "NAISOBO"
  },
  {
    "code" : "12025",
    "display" : "NAISOBUSOBU"
  },
  {
    "code" : "11493",
    "display" : "NAISOGADI"
  },
  {
    "code" : "3711",
    "display" : "NAISOGO"
  },
  {
    "code" : "3750",
    "display" : "NAISOGO"
  },
  {
    "code" : "6528",
    "display" : "NAISOGO"
  },
  {
    "code" : "6805",
    "display" : "NAISOGO"
  },
  {
    "code" : "12935",
    "display" : "NAISOGO(EXTINCT)"
  },
  {
    "code" : "7709",
    "display" : "NAISOGOBENU"
  },
  {
    "code" : "10839",
    "display" : "NAISOGOBIAU"
  },
  {
    "code" : "5052",
    "display" : "NAISOGOBIYAU"
  },
  {
    "code" : "11487",
    "display" : "NAISOGOBOKOLA"
  },
  {
    "code" : "3327",
    "display" : "NAISOGOBUBU"
  },
  {
    "code" : "4495",
    "display" : "NAISOGOBULI"
  },
  {
    "code" : "10738",
    "display" : "NAISOGOCAGI"
  },
  {
    "code" : "12782",
    "display" : "NAISOGOCAGI"
  },
  {
    "code" : "2956",
    "display" : "NAISOGOCAUCAU"
  },
  {
    "code" : "12191",
    "display" : "NAISOGOCEVA"
  },
  {
    "code" : "12278",
    "display" : "NAISOGOCEVA"
  },
  {
    "code" : "12686",
    "display" : "NAISOGOCEVA"
  },
  {
    "code" : "9963",
    "display" : "NAISOGOCEVA"
  },
  {
    "code" : "7141",
    "display" : "NAISOGOCIVA"
  },
  {
    "code" : "10877",
    "display" : "NAISOGODAVETA"
  },
  {
    "code" : "7086",
    "display" : "NAISOGODAVETA"
  },
  {
    "code" : "6202",
    "display" : "NAISOGOLACA"
  },
  {
    "code" : "7027",
    "display" : "NAISOGOLACA"
  },
  {
    "code" : "6848",
    "display" : "NAISOGOLALA"
  },
  {
    "code" : "5964",
    "display" : "NAISOGOLASE"
  },
  {
    "code" : "1541",
    "display" : "NAISOGOLEBA"
  },
  {
    "code" : "8959",
    "display" : "NAISOGOLIKU"
  },
  {
    "code" : "9132",
    "display" : "NAISOGOLIKU"
  },
  {
    "code" : "6911",
    "display" : "NAISOGOLIVA"
  },
  {
    "code" : "7066",
    "display" : "NAISOGOLOKU"
  },
  {
    "code" : "7020",
    "display" : "NAISOGOLULU"
  },
  {
    "code" : "4607",
    "display" : "NAISOGOMASI"
  },
  {
    "code" : "6675",
    "display" : "NAISOGOMASI"
  },
  {
    "code" : "9317",
    "display" : "NAISOGOMASI"
  },
  {
    "code" : "5843",
    "display" : "NAISOGOMATE"
  },
  {
    "code" : "5854",
    "display" : "NAISOGOMATE"
  },
  {
    "code" : "6019",
    "display" : "NAISOGOMATE"
  },
  {
    "code" : "6556",
    "display" : "NAISOGOMENA"
  },
  {
    "code" : "6479",
    "display" : "NAISOGOMOLI"
  },
  {
    "code" : "2162",
    "display" : "NAISOGONUQANUQA"
  },
  {
    "code" : "12283",
    "display" : "NAISOGORUVE"
  },
  {
    "code" : "10138",
    "display" : "NAISOGOSALUSALU"
  },
  {
    "code" : "12829",
    "display" : "NAISOGOSALUSALU"
  },
  {
    "code" : "4068",
    "display" : "NAISOGOSIGA"
  },
  {
    "code" : "6135",
    "display" : "NAISOGOSINU"
  },
  {
    "code" : "10825",
    "display" : "NAISOGOTOKALAU"
  },
  {
    "code" : "11499",
    "display" : "NAISOGOTOKALAU"
  },
  {
    "code" : "12040",
    "display" : "NAISOGOTOKALAU"
  },
  {
    "code" : "3983",
    "display" : "NAISOGOTOKALAU"
  },
  {
    "code" : "5674",
    "display" : "NAISOGOTOKALAU"
  },
  {
    "code" : "8903",
    "display" : "NAISOGOTOKALAU"
  },
  {
    "code" : "9786",
    "display" : "NAISOGOTOKALAU"
  },
  {
    "code" : "3616",
    "display" : "NAISOGOTUBA"
  },
  {
    "code" : "232",
    "display" : "NAISOGOUA"
  },
  {
    "code" : "9787",
    "display" : "NAISOGOVATU"
  },
  {
    "code" : "2531",
    "display" : "NAISOGOVESI"
  },
  {
    "code" : "5352",
    "display" : "NAISOGOVONO"
  },
  {
    "code" : "5539",
    "display" : "NAISOGOVONO"
  },
  {
    "code" : "5324",
    "display" : "NAISOGOVOTUA"
  },
  {
    "code" : "4115",
    "display" : "NAISOGOVULA"
  },
  {
    "code" : "4926",
    "display" : "NAISOGOVULA"
  },
  {
    "code" : "6804",
    "display" : "NAISOGOVULA"
  },
  {
    "code" : "2593",
    "display" : "NAISOGOWAI"
  },
  {
    "code" : "9788",
    "display" : "NAISOGOWAQA"
  },
  {
    "code" : "11273",
    "display" : "NAISOGOWENI"
  },
  {
    "code" : "11114",
    "display" : "NAISOGOYAQONA"
  },
  {
    "code" : "6561",
    "display" : "NAISOGOYAQONA"
  },
  {
    "code" : "2652",
    "display" : "NAISOI"
  },
  {
    "code" : "6582",
    "display" : "NAISOI"
  },
  {
    "code" : "12192",
    "display" : "NAISOQIYAWA"
  },
  {
    "code" : "11687",
    "display" : "NAISOQOSOQO"
  },
  {
    "code" : "1091",
    "display" : "NAISOQOVULA"
  },
  {
    "code" : "12256",
    "display" : "NAISORITIBAU"
  },
  {
    "code" : "11513",
    "display" : "NAISORO"
  },
  {
    "code" : "11530",
    "display" : "NAISORO"
  },
  {
    "code" : "11531",
    "display" : "NAISORO"
  },
  {
    "code" : "11597",
    "display" : "NAISORO"
  },
  {
    "code" : "11611",
    "display" : "NAISORO"
  },
  {
    "code" : "11880",
    "display" : "NAISORO"
  },
  {
    "code" : "11948",
    "display" : "NAISORO"
  },
  {
    "code" : "11971",
    "display" : "NAISORO"
  },
  {
    "code" : "11995",
    "display" : "NAISORO"
  },
  {
    "code" : "12212",
    "display" : "NAISORO"
  },
  {
    "code" : "12218",
    "display" : "NAISORO"
  },
  {
    "code" : "12241",
    "display" : "NAISORO"
  },
  {
    "code" : "12249",
    "display" : "NAISORO"
  },
  {
    "code" : "12285",
    "display" : "NAISORO"
  },
  {
    "code" : "12311",
    "display" : "NAISORO"
  },
  {
    "code" : "12351",
    "display" : "NAISORO"
  },
  {
    "code" : "12371",
    "display" : "NAISORO"
  },
  {
    "code" : "12493",
    "display" : "NAISORO"
  },
  {
    "code" : "12673",
    "display" : "NAISORO"
  },
  {
    "code" : "12726",
    "display" : "NAISORO"
  },
  {
    "code" : "12744",
    "display" : "NAISORO"
  },
  {
    "code" : "12785",
    "display" : "NAISORO"
  },
  {
    "code" : "5645",
    "display" : "NAISORO"
  },
  {
    "code" : "6821",
    "display" : "NAISORO"
  },
  {
    "code" : "7227",
    "display" : "NAISORO"
  },
  {
    "code" : "12085",
    "display" : "NAISORO(KAI VINA)"
  },
  {
    "code" : "9187",
    "display" : "NAISOROI"
  },
  {
    "code" : "10665",
    "display" : "NAISOROLUKA"
  },
  {
    "code" : "12883",
    "display" : "NAISORONIBULA"
  },
  {
    "code" : "487",
    "display" : "NAISORONIBULA"
  },
  {
    "code" : "9121",
    "display" : "NAISORONIBULA"
  },
  {
    "code" : "11604",
    "display" : "NAISORONICIKA"
  },
  {
    "code" : "4504",
    "display" : "NAISORONICIKA"
  },
  {
    "code" : "5595",
    "display" : "NAISOROUTOUTO"
  },
  {
    "code" : "4296",
    "display" : "NAISOSO"
  },
  {
    "code" : "7512",
    "display" : "NAISOSO"
  },
  {
    "code" : "12029",
    "display" : "NAISOSOSO"
  },
  {
    "code" : "9094",
    "display" : "NAISOWALU"
  },
  {
    "code" : "4327",
    "display" : "NAISOWAQA"
  },
  {
    "code" : "11381",
    "display" : "NAISUQESUQE"
  },
  {
    "code" : "11393",
    "display" : "NAISUQESUQE"
  },
  {
    "code" : "1791",
    "display" : "NAITA"
  },
  {
    "code" : "10212",
    "display" : "NAITABALE"
  },
  {
    "code" : "11908",
    "display" : "NAITABALE"
  },
  {
    "code" : "3829",
    "display" : "NAITABALE"
  },
  {
    "code" : "3420",
    "display" : "NAITABANI"
  },
  {
    "code" : "12036",
    "display" : "NAITABUTABU"
  },
  {
    "code" : "5592",
    "display" : "NAITAGITAGINITALOKO"
  },
  {
    "code" : "5277",
    "display" : "NAITAGIWALE"
  },
  {
    "code" : "12693",
    "display" : "NAITAKA"
  },
  {
    "code" : "4968",
    "display" : "NAITAKA"
  },
  {
    "code" : "5001",
    "display" : "NAITAKA"
  },
  {
    "code" : "9650",
    "display" : "NAITAKITAKI"
  },
  {
    "code" : "1506",
    "display" : "NAITALACAGI"
  },
  {
    "code" : "1526",
    "display" : "NAITALACAGI"
  },
  {
    "code" : "2144",
    "display" : "NAITARA"
  },
  {
    "code" : "3933",
    "display" : "NAITARA"
  },
  {
    "code" : "5528",
    "display" : "NAITARAI"
  },
  {
    "code" : "3945",
    "display" : "NAITARATARA"
  },
  {
    "code" : "808",
    "display" : "NAITASI"
  },
  {
    "code" : "12430",
    "display" : "NAITASIRI"
  },
  {
    "code" : "12959",
    "display" : "NAITASIRI"
  },
  {
    "code" : "5451",
    "display" : "NAITASIRI"
  },
  {
    "code" : "6778",
    "display" : "NAITASIRI"
  },
  {
    "code" : "6790",
    "display" : "NAITASIRI"
  },
  {
    "code" : "7979",
    "display" : "NAITASIRI"
  },
  {
    "code" : "8245",
    "display" : "NAITASIRI"
  },
  {
    "code" : "4281",
    "display" : "NAITATANIWAI"
  },
  {
    "code" : "11788",
    "display" : "NAITAU"
  },
  {
    "code" : "11938",
    "display" : "NAITAU"
  },
  {
    "code" : "1360",
    "display" : "NAITAUBA"
  },
  {
    "code" : "1376",
    "display" : "NAITAUBA"
  },
  {
    "code" : "1381",
    "display" : "NAITAUBA"
  },
  {
    "code" : "1386",
    "display" : "NAITAUBA"
  },
  {
    "code" : "4493",
    "display" : "NAITAUBA"
  },
  {
    "code" : "6143",
    "display" : "NAITAUBA"
  },
  {
    "code" : "7837",
    "display" : "NAITAUTAUNIDRAWE"
  },
  {
    "code" : "7635",
    "display" : "NAITAUTUBA"
  },
  {
    "code" : "10941",
    "display" : "NAITAVAGA"
  },
  {
    "code" : "11382",
    "display" : "NAITAVAGA"
  },
  {
    "code" : "11394",
    "display" : "NAITAVAGA"
  },
  {
    "code" : "4964",
    "display" : "NAITAVAGA"
  },
  {
    "code" : "5325",
    "display" : "NAITAVAGA"
  },
  {
    "code" : "3543",
    "display" : "NAITAVOA"
  },
  {
    "code" : "4463",
    "display" : "NAITAVOLI"
  },
  {
    "code" : "11217",
    "display" : "NAITAVUNI"
  },
  {
    "code" : "3872",
    "display" : "NAITEKINI"
  },
  {
    "code" : "3447",
    "display" : "NAITENA"
  },
  {
    "code" : "4489",
    "display" : "NAITIBITIBI"
  },
  {
    "code" : "10184",
    "display" : "NAITIBITIBINIDAVUI"
  },
  {
    "code" : "10195",
    "display" : "NAITIBITIBINIDAVUI"
  },
  {
    "code" : "4812",
    "display" : "NAITIKOTIKO"
  },
  {
    "code" : "10632",
    "display" : "NAITINI"
  },
  {
    "code" : "10374",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "10388",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "10400",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "10417",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "10434",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "10448",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "10526",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "7260",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "3984",
    "display" : "NAITOBO"
  },
  {
    "code" : "4119",
    "display" : "NAITOGANIUCI"
  },
  {
    "code" : "4728",
    "display" : "NAITOKAKI"
  },
  {
    "code" : "11085",
    "display" : "NAITOKOI"
  },
  {
    "code" : "780",
    "display" : "NAITOKOTOKO"
  },
  {
    "code" : "6562",
    "display" : "NAITOLE"
  },
  {
    "code" : "4263",
    "display" : "NAITONI"
  },
  {
    "code" : "8231",
    "display" : "NAITONINISAU"
  },
  {
    "code" : "882",
    "display" : "NAITONITONI"
  },
  {
    "code" : "7228",
    "display" : "NAITOTOKAU"
  },
  {
    "code" : "7253",
    "display" : "NAITOTOKAU"
  },
  {
    "code" : "10162",
    "display" : "NAITOVO"
  },
  {
    "code" : "1362",
    "display" : "NAITOVO"
  },
  {
    "code" : "2239",
    "display" : "NAITUKU"
  },
  {
    "code" : "2443",
    "display" : "NAITUKU"
  },
  {
    "code" : "8621",
    "display" : "NAITUKU"
  },
  {
    "code" : "12193",
    "display" : "NAITUKUTUKU"
  },
  {
    "code" : "5698",
    "display" : "NAITUVAKACAWA"
  },
  {
    "code" : "6977",
    "display" : "NAITUVATUVA"
  },
  {
    "code" : "3198",
    "display" : "NAITUWAGA"
  },
  {
    "code" : "8629",
    "display" : "NAITUYAGA"
  },
  {
    "code" : "324",
    "display" : "NAIURUURU"
  },
  {
    "code" : "4890",
    "display" : "NAIVA"
  },
  {
    "code" : "10788",
    "display" : "NAIVACUNI"
  },
  {
    "code" : "10784",
    "display" : "NAIVAGALU"
  },
  {
    "code" : "2660",
    "display" : "NAIVAKA"
  },
  {
    "code" : "4261",
    "display" : "NAIVAKA"
  },
  {
    "code" : "10092",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "12208",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "12727",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "12778",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "4337",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "4612",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "5066",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "8961",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "9203",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "10345",
    "display" : "NAIVAKACAU"
  },
  {
    "code" : "10956",
    "display" : "NAIVAKACAU"
  },
  {
    "code" : "4362",
    "display" : "NAIVAKACOKO"
  },
  {
    "code" : "10735",
    "display" : "NAIVAKACURU"
  },
  {
    "code" : "11524",
    "display" : "NAIVAKACURU"
  },
  {
    "code" : "10009",
    "display" : "NAIVAKALUTUNIQELE"
  },
  {
    "code" : "10774",
    "display" : "NAIVAKARAU"
  },
  {
    "code" : "6992",
    "display" : "NAIVAKARAUNIQIO"
  },
  {
    "code" : "10085",
    "display" : "NAIVAKARUBE"
  },
  {
    "code" : "10180",
    "display" : "NAIVAKARUBE"
  },
  {
    "code" : "12771",
    "display" : "NAIVAKARUBE"
  },
  {
    "code" : "12242",
    "display" : "NAIVAKARURU"
  },
  {
    "code" : "11782",
    "display" : "NAIVAKASA"
  },
  {
    "code" : "11413",
    "display" : "NAIVAKASALI"
  },
  {
    "code" : "3361",
    "display" : "NAIVAKASALI"
  },
  {
    "code" : "10483",
    "display" : "NAIVAKASERE"
  },
  {
    "code" : "3512",
    "display" : "NAIVAKASESE"
  },
  {
    "code" : "3905",
    "display" : "NAIVAKASESE"
  },
  {
    "code" : "5154",
    "display" : "NAIVAKASIGANI"
  },
  {
    "code" : "12049",
    "display" : "NAIVAKASOQO"
  },
  {
    "code" : "12518",
    "display" : "NAIVAKAVAKACAWI"
  },
  {
    "code" : "3921",
    "display" : "NAIVAKAVI"
  },
  {
    "code" : "5343",
    "display" : "NAIVAKAVI"
  },
  {
    "code" : "4862",
    "display" : "NAIVAKAVUA"
  },
  {
    "code" : "10375",
    "display" : "NAIVAKAVUKU"
  },
  {
    "code" : "10389",
    "display" : "NAIVAKAVUKU"
  },
  {
    "code" : "10401",
    "display" : "NAIVAKAVUKU"
  },
  {
    "code" : "10418",
    "display" : "NAIVAKAVUKU"
  },
  {
    "code" : "10435",
    "display" : "NAIVAKAVUKU"
  },
  {
    "code" : "10449",
    "display" : "NAIVAKAVUKU"
  },
  {
    "code" : "10527",
    "display" : "NAIVAKAVUKU"
  },
  {
    "code" : "3908",
    "display" : "NAIVAKAWA"
  },
  {
    "code" : "3775",
    "display" : "NAIVAKERE"
  },
  {
    "code" : "11762",
    "display" : "NAIVAKUMU"
  },
  {
    "code" : "3407",
    "display" : "NAIVALALA"
  },
  {
    "code" : "3589",
    "display" : "NAIVALIVALI"
  },
  {
    "code" : "3664",
    "display" : "NAIVALIVALI"
  },
  {
    "code" : "4278",
    "display" : "NAIVALIVALI"
  },
  {
    "code" : "4282",
    "display" : "NAIVALIVALI"
  },
  {
    "code" : "12779",
    "display" : "NAIVANA"
  },
  {
    "code" : "12187",
    "display" : "NAIVANIDAVUI"
  },
  {
    "code" : "12260",
    "display" : "NAIVANIDAVUI"
  },
  {
    "code" : "4617",
    "display" : "NAIVARA"
  },
  {
    "code" : "7087",
    "display" : "NAIVARIVARI"
  },
  {
    "code" : "11939",
    "display" : "NAIVAVAMOYA"
  },
  {
    "code" : "5308",
    "display" : "NAIVESERE"
  },
  {
    "code" : "2560",
    "display" : "NAIVI"
  },
  {
    "code" : "3892",
    "display" : "NAIVI"
  },
  {
    "code" : "3972",
    "display" : "NAIVI"
  },
  {
    "code" : "4256",
    "display" : "NAIVI"
  },
  {
    "code" : "10883",
    "display" : "NAIVIBALE"
  },
  {
    "code" : "3690",
    "display" : "NAIVIBATI"
  },
  {
    "code" : "10796",
    "display" : "NAIVIBULI"
  },
  {
    "code" : "11435",
    "display" : "NAIVICAGO"
  },
  {
    "code" : "11339",
    "display" : "NAIVICAVAKI"
  },
  {
    "code" : "4747",
    "display" : "NAIVIDALADALA"
  },
  {
    "code" : "3575",
    "display" : "NAIVIDAMU"
  },
  {
    "code" : "5364",
    "display" : "NAIVIDAMU"
  },
  {
    "code" : "5590",
    "display" : "NAIVIDARAVA"
  },
  {
    "code" : "10599",
    "display" : "NAIVIDAWA"
  },
  {
    "code" : "5149",
    "display" : "NAIVIDAWA"
  },
  {
    "code" : "5609",
    "display" : "NAIVIDOGO"
  },
  {
    "code" : "4740",
    "display" : "NAIVIDOKONI"
  },
  {
    "code" : "4803",
    "display" : "NAIVIDRAWADRAWA"
  },
  {
    "code" : "4995",
    "display" : "NAIVIDREUDREU"
  },
  {
    "code" : "11824",
    "display" : "NAIVIDUGU"
  },
  {
    "code" : "4561",
    "display" : "NAIVIDUNA"
  },
  {
    "code" : "2813",
    "display" : "NAIVIIVI"
  },
  {
    "code" : "11809",
    "display" : "NAIVIKALAKALA"
  },
  {
    "code" : "3263",
    "display" : "NAIVIKARO"
  },
  {
    "code" : "4050",
    "display" : "NAIVIKATAVIA"
  },
  {
    "code" : "11311",
    "display" : "NAIVIKEIKAWA"
  },
  {
    "code" : "4466",
    "display" : "NAIVIKEILAMU"
  },
  {
    "code" : "5696",
    "display" : "NAIVIKEIMARIRI"
  },
  {
    "code" : "10362",
    "display" : "NAIVIKEIVAI"
  },
  {
    "code" : "10377",
    "display" : "NAIVIKEIVAI"
  },
  {
    "code" : "10391",
    "display" : "NAIVIKEIVAI"
  },
  {
    "code" : "10405",
    "display" : "NAIVIKEIVAI"
  },
  {
    "code" : "10425",
    "display" : "NAIVIKEIVAI"
  },
  {
    "code" : "10439",
    "display" : "NAIVIKEIVAI"
  },
  {
    "code" : "10517",
    "display" : "NAIVIKEIVAI"
  },
  {
    "code" : "10843",
    "display" : "NAIVIKINIKINI"
  },
  {
    "code" : "1274",
    "display" : "NAIVIKINIKINITI"
  },
  {
    "code" : "11894",
    "display" : "NAIVIKITUKAI"
  },
  {
    "code" : "11674",
    "display" : "NAIVIKOLI"
  },
  {
    "code" : "11795",
    "display" : "NAIVIKUTU"
  },
  {
    "code" : "3451",
    "display" : "NAIVILACA"
  },
  {
    "code" : "4384",
    "display" : "NAIVILACA"
  },
  {
    "code" : "7291",
    "display" : "NAIVILAGO"
  },
  {
    "code" : "11306",
    "display" : "NAIVILAKA"
  },
  {
    "code" : "3846",
    "display" : "NAIVILALAI"
  },
  {
    "code" : "10988",
    "display" : "NAIVILAQATA"
  },
  {
    "code" : "11010",
    "display" : "NAIVILAQATA"
  },
  {
    "code" : "11672",
    "display" : "NAIVILAUCI"
  },
  {
    "code" : "11927",
    "display" : "NAIVILAUCI"
  },
  {
    "code" : "4426",
    "display" : "NAIVILEKA"
  },
  {
    "code" : "5067",
    "display" : "NAIVILEKALEKA"
  },
  {
    "code" : "5163",
    "display" : "NAIVILEKALEKA"
  },
  {
    "code" : "11115",
    "display" : "NAIVILEWE"
  },
  {
    "code" : "10739",
    "display" : "NAIVILEWENI"
  },
  {
    "code" : "3417",
    "display" : "NAIVILIA"
  },
  {
    "code" : "12210",
    "display" : "NAIVILOA"
  },
  {
    "code" : "4810",
    "display" : "NAIVILOA"
  },
  {
    "code" : "5702",
    "display" : "NAIVILOA"
  },
  {
    "code" : "3987",
    "display" : "NAIVILOALOA"
  },
  {
    "code" : "4033",
    "display" : "NAIVILOALOA"
  },
  {
    "code" : "4484",
    "display" : "NAIVILOALOA"
  },
  {
    "code" : "11396",
    "display" : "NAIVILOCO"
  },
  {
    "code" : "10986",
    "display" : "NAIVILOLO"
  },
  {
    "code" : "3937",
    "display" : "NAIVIMACE"
  },
  {
    "code" : "11054",
    "display" : "NAIVIMASIA"
  },
  {
    "code" : "4411",
    "display" : "NAIVIMILA"
  },
  {
    "code" : "11910",
    "display" : "NAIVINATAVO"
  },
  {
    "code" : "4965",
    "display" : "NAIVINAWANAWA"
  },
  {
    "code" : "5318",
    "display" : "NAIVINI"
  },
  {
    "code" : "1546",
    "display" : "NAIVINIKOKO"
  },
  {
    "code" : "3301",
    "display" : "NAIVINIQIO"
  },
  {
    "code" : "6277",
    "display" : "NAIVINITEI"
  },
  {
    "code" : "3894",
    "display" : "NAIVINUMU"
  },
  {
    "code" : "11906",
    "display" : "NAIVINUMUNUMU"
  },
  {
    "code" : "4206",
    "display" : "NAIVIQA"
  },
  {
    "code" : "4883",
    "display" : "NAIVIQA"
  },
  {
    "code" : "6576",
    "display" : "NAIVIQA"
  },
  {
    "code" : "11436",
    "display" : "NAIVIQARANI"
  },
  {
    "code" : "11425",
    "display" : "NAIVIQILIQILI"
  },
  {
    "code" : "11444",
    "display" : "NAIVIQIO"
  },
  {
    "code" : "3148",
    "display" : "NAIVIQIO"
  },
  {
    "code" : "11414",
    "display" : "NAIVIQURA"
  },
  {
    "code" : "3979",
    "display" : "NAIVIRARA"
  },
  {
    "code" : "3304",
    "display" : "NAIVIRAURAU"
  },
  {
    "code" : "11415",
    "display" : "NAIVIRAVORAVO"
  },
  {
    "code" : "10562",
    "display" : "NAIVIREGUREGU"
  },
  {
    "code" : "6563",
    "display" : "NAIVIREREGA"
  },
  {
    "code" : "5075",
    "display" : "NAIVIREWAREWA"
  },
  {
    "code" : "5084",
    "display" : "NAIVIREWAREWA"
  },
  {
    "code" : "11808",
    "display" : "NAIVIRIVOSA"
  },
  {
    "code" : "10671",
    "display" : "NAIVIROGOROGO"
  },
  {
    "code" : "10732",
    "display" : "NAIVIROQO"
  },
  {
    "code" : "4052",
    "display" : "NAIVISALALA"
  },
  {
    "code" : "11643",
    "display" : "NAIVISERE"
  },
  {
    "code" : "12186",
    "display" : "NAIVISERE"
  },
  {
    "code" : "3925",
    "display" : "NAIVISERE"
  },
  {
    "code" : "4247",
    "display" : "NAIVISERE"
  },
  {
    "code" : "4781",
    "display" : "NAIVISERE"
  },
  {
    "code" : "4927",
    "display" : "NAIVISERE"
  },
  {
    "code" : "5570",
    "display" : "NAIVISERE"
  },
  {
    "code" : "5721",
    "display" : "NAIVISERE"
  },
  {
    "code" : "6749",
    "display" : "NAIVISERE"
  },
  {
    "code" : "1320",
    "display" : "NAIVISESEDAI"
  },
  {
    "code" : "4283",
    "display" : "NAIVISILASILA"
  },
  {
    "code" : "4498",
    "display" : "NAIVISOGONIWAI"
  },
  {
    "code" : "11996",
    "display" : "NAIVISOUIRA"
  },
  {
    "code" : "6186",
    "display" : "NAIVISOUSOU"
  },
  {
    "code" : "5545",
    "display" : "NAIVISOVADRAVU"
  },
  {
    "code" : "10961",
    "display" : "NAIVITABUA"
  },
  {
    "code" : "5546",
    "display" : "NAIVITALA"
  },
  {
    "code" : "3271",
    "display" : "NAIVITAQANI"
  },
  {
    "code" : "11835",
    "display" : "NAIVITEITEI"
  },
  {
    "code" : "3288",
    "display" : "NAIVITIKORIA"
  },
  {
    "code" : "5378",
    "display" : "NAIVITIROWAQA"
  },
  {
    "code" : "11754",
    "display" : "NAIVITOKALAU"
  },
  {
    "code" : "4076",
    "display" : "NAIVITOLO"
  },
  {
    "code" : "4949",
    "display" : "NAIVITOQE"
  },
  {
    "code" : "11456",
    "display" : "NAIVITU"
  },
  {
    "code" : "11799",
    "display" : "NAIVIVIRO"
  },
  {
    "code" : "11800",
    "display" : "NAIVIYAME"
  },
  {
    "code" : "4906",
    "display" : "NAIVIYARO"
  },
  {
    "code" : "10672",
    "display" : "NAIVIYATE"
  },
  {
    "code" : "10804",
    "display" : "NAIVIYATE"
  },
  {
    "code" : "10080",
    "display" : "NAIVOCO"
  },
  {
    "code" : "7363",
    "display" : "NAIVOCO"
  },
  {
    "code" : "6054",
    "display" : "NAIVOLITI"
  },
  {
    "code" : "3680",
    "display" : "NAIVOLIVOLI"
  },
  {
    "code" : "4253",
    "display" : "NAIVOLIVOLI"
  },
  {
    "code" : "12204",
    "display" : "NAIVONINI"
  },
  {
    "code" : "12144",
    "display" : "NAIVONOVONO"
  },
  {
    "code" : "10884",
    "display" : "NAIVORAKI"
  },
  {
    "code" : "7249",
    "display" : "NAIVORATI"
  },
  {
    "code" : "7039",
    "display" : "NAIVOSAVOSA"
  },
  {
    "code" : "7309",
    "display" : "NAIVOSAVOSA"
  },
  {
    "code" : "4104",
    "display" : "NAIVOTAVOTA"
  },
  {
    "code" : "1710",
    "display" : "NAIVUA"
  },
  {
    "code" : "1886",
    "display" : "NAIVUA"
  },
  {
    "code" : "8133",
    "display" : "NAIVUA"
  },
  {
    "code" : "8426",
    "display" : "NAIVUADOMO"
  },
  {
    "code" : "6165",
    "display" : "NAIVULU"
  },
  {
    "code" : "9683",
    "display" : "NAIVURU"
  },
  {
    "code" : "6822",
    "display" : "NAIVUTO"
  },
  {
    "code" : "11949",
    "display" : "NAIVUTUVUTU"
  },
  {
    "code" : "2486",
    "display" : "NAIWASE"
  },
  {
    "code" : "4961",
    "display" : "NAIWASEKURA"
  },
  {
    "code" : "4173",
    "display" : "NAIWASEWASE"
  },
  {
    "code" : "11770",
    "display" : "NAIWAU"
  },
  {
    "code" : "1122",
    "display" : "NAIWESIWESI"
  },
  {
    "code" : "1139",
    "display" : "NAIWESIWESI"
  },
  {
    "code" : "9657",
    "display" : "NAIYABEYALU"
  },
  {
    "code" : "4834",
    "display" : "NAIYACA"
  },
  {
    "code" : "6710",
    "display" : "NAIYACA"
  },
  {
    "code" : "11568",
    "display" : "NAIYALA"
  },
  {
    "code" : "12001",
    "display" : "NAIYALA"
  },
  {
    "code" : "3055",
    "display" : "NAIYALA"
  },
  {
    "code" : "7221",
    "display" : "NAIYALA"
  },
  {
    "code" : "822",
    "display" : "NAIYALA"
  },
  {
    "code" : "483",
    "display" : "NAIYALAVATU"
  },
  {
    "code" : "887",
    "display" : "NAIYALAVATU"
  },
  {
    "code" : "12189",
    "display" : "NAIYALAWAQA"
  },
  {
    "code" : "10563",
    "display" : "NAIYALAYALA"
  },
  {
    "code" : "5636",
    "display" : "NAIYALAYALA"
  },
  {
    "code" : "6466",
    "display" : "NAIYARATAVA"
  },
  {
    "code" : "12753",
    "display" : "NAIYAWA"
  },
  {
    "code" : "6121",
    "display" : "NAKABAKABA"
  },
  {
    "code" : "1686",
    "display" : "NAKABALEMAI"
  },
  {
    "code" : "1862",
    "display" : "NAKABALEMAI"
  },
  {
    "code" : "6695",
    "display" : "NAKABATI"
  },
  {
    "code" : "8214",
    "display" : "NAKABATI"
  },
  {
    "code" : "8330",
    "display" : "NAKABATI"
  },
  {
    "code" : "8530",
    "display" : "NAKABECAKE"
  },
  {
    "code" : "12478",
    "display" : "NAKABI"
  },
  {
    "code" : "11377",
    "display" : "NAKABILAU"
  },
  {
    "code" : "11389",
    "display" : "NAKABILAU"
  },
  {
    "code" : "11872",
    "display" : "NAKABIRAKI"
  },
  {
    "code" : "10733",
    "display" : "NAKABU"
  },
  {
    "code" : "2172",
    "display" : "NAKABU"
  },
  {
    "code" : "1110",
    "display" : "NAKABUTA"
  },
  {
    "code" : "4013",
    "display" : "NAKABUTA"
  },
  {
    "code" : "5864",
    "display" : "NAKABUTA"
  },
  {
    "code" : "8328",
    "display" : "NAKACOKAI"
  },
  {
    "code" : "7283",
    "display" : "NAKACUBALABALA"
  },
  {
    "code" : "11631",
    "display" : "NAKACUBITU"
  },
  {
    "code" : "6174",
    "display" : "NAKACUDOGO"
  },
  {
    "code" : "12884",
    "display" : "NAKACUMOTO(EXTINCT)"
  },
  {
    "code" : "6065",
    "display" : "NAKACUVESI"
  },
  {
    "code" : "6860",
    "display" : "NAKACUVICO"
  },
  {
    "code" : "6966",
    "display" : "NAKACUVICO"
  },
  {
    "code" : "7002",
    "display" : "NAKACUVICO"
  },
  {
    "code" : "5781",
    "display" : "NAKADAKADA"
  },
  {
    "code" : "2805",
    "display" : "NAKADAMAU"
  },
  {
    "code" : "3926",
    "display" : "NAKADI"
  },
  {
    "code" : "9088",
    "display" : "NAKADI"
  },
  {
    "code" : "9564",
    "display" : "NAKADI"
  },
  {
    "code" : "9972",
    "display" : "NAKADI"
  },
  {
    "code" : "10552",
    "display" : "NAKADIKADI"
  },
  {
    "code" : "11378",
    "display" : "NAKADIKADI"
  },
  {
    "code" : "11390",
    "display" : "NAKADIKADI"
  },
  {
    "code" : "8531",
    "display" : "NAKADREVATOTO"
  },
  {
    "code" : "11801",
    "display" : "NAKADRU"
  },
  {
    "code" : "2996",
    "display" : "NAKAGA"
  },
  {
    "code" : "11810",
    "display" : "NAKAIDRAU"
  },
  {
    "code" : "7828",
    "display" : "NAKAIDRAU"
  },
  {
    "code" : "5173",
    "display" : "NAKAIKAI"
  },
  {
    "code" : "4425",
    "display" : "NAKAIKI"
  },
  {
    "code" : "4157",
    "display" : "NAKAILOMAICAKE"
  },
  {
    "code" : "3315",
    "display" : "NAKAIVESI"
  },
  {
    "code" : "3604",
    "display" : "NAKAIVESI"
  },
  {
    "code" : "3848",
    "display" : "NAKAIVESI"
  },
  {
    "code" : "946",
    "display" : "NAKAIVESI"
  },
  {
    "code" : "4122",
    "display" : "NAKAKA"
  },
  {
    "code" : "9831",
    "display" : "NAKAKAUA"
  },
  {
    "code" : "1282",
    "display" : "NAKAKOSO"
  },
  {
    "code" : "10199",
    "display" : "NAKALAWA"
  },
  {
    "code" : "10947",
    "display" : "NAKALAWA"
  },
  {
    "code" : "1643",
    "display" : "NAKALAWACA"
  },
  {
    "code" : "5197",
    "display" : "NAKALEA"
  },
  {
    "code" : "5035",
    "display" : "NAKALESI"
  },
  {
    "code" : "7817",
    "display" : "NAKALI"
  },
  {
    "code" : "4606",
    "display" : "NAKALIMAKO"
  },
  {
    "code" : "12397",
    "display" : "NAKALOKALO"
  },
  {
    "code" : "10244",
    "display" : "NAKALOKO"
  },
  {
    "code" : "9660",
    "display" : "NAKALOKO"
  },
  {
    "code" : "2599",
    "display" : "NAKALOU"
  },
  {
    "code" : "4697",
    "display" : "NAKALOU"
  },
  {
    "code" : "7801",
    "display" : "NAKALOU"
  },
  {
    "code" : "5923",
    "display" : "NAKALOUNIMOKO"
  },
  {
    "code" : "10206",
    "display" : "NAKAMA"
  },
  {
    "code" : "12306",
    "display" : "NAKAMA"
  },
  {
    "code" : "2845",
    "display" : "NAKAMA"
  },
  {
    "code" : "3095",
    "display" : "NAKAMA"
  },
  {
    "code" : "7790",
    "display" : "NAKAMA"
  },
  {
    "code" : "9596",
    "display" : "NAKAMA"
  },
  {
    "code" : "10495",
    "display" : "NAKAMAKAMA"
  },
  {
    "code" : "12372",
    "display" : "NAKANABUTA"
  },
  {
    "code" : "11977",
    "display" : "NAKANACAGI"
  },
  {
    "code" : "3726",
    "display" : "NAKANACAGI"
  },
  {
    "code" : "9986",
    "display" : "NAKANAIVALU"
  },
  {
    "code" : "11091",
    "display" : "NAKANAIYALA"
  },
  {
    "code" : "7808",
    "display" : "NAKANASA"
  },
  {
    "code" : "3116",
    "display" : "NAKANIANACAVA"
  },
  {
    "code" : "7797",
    "display" : "NAKANIQIO"
  },
  {
    "code" : "7762",
    "display" : "NAKANIUTU"
  },
  {
    "code" : "8645",
    "display" : "NAKARACIA"
  },
  {
    "code" : "12636",
    "display" : "NAKARAKIA"
  },
  {
    "code" : "7774",
    "display" : "NAKARAWA"
  },
  {
    "code" : "10050",
    "display" : "NAKARAYAWA"
  },
  {
    "code" : "6642",
    "display" : "NAKARU"
  },
  {
    "code" : "445",
    "display" : "NAKARUKU"
  },
  {
    "code" : "301",
    "display" : "NAKARUKURUKU"
  },
  {
    "code" : "7193",
    "display" : "NAKARUKURUKU"
  },
  {
    "code" : "11350",
    "display" : "NAKASA"
  },
  {
    "code" : "1521",
    "display" : "NAKASA"
  },
  {
    "code" : "4586",
    "display" : "NAKASA"
  },
  {
    "code" : "6910",
    "display" : "NAKASA"
  },
  {
    "code" : "878",
    "display" : "NAKASA"
  },
  {
    "code" : "9552",
    "display" : "NAKASA"
  },
  {
    "code" : "6542",
    "display" : "NAKASABURU"
  },
  {
    "code" : "2061",
    "display" : "NAKASAIKE"
  },
  {
    "code" : "4804",
    "display" : "NAKASALEKA"
  },
  {
    "code" : "721",
    "display" : "NAKASAMAI"
  },
  {
    "code" : "7577",
    "display" : "NAKASAMAI"
  },
  {
    "code" : "3091",
    "display" : "NAKASANI"
  },
  {
    "code" : "5878",
    "display" : "NAKASANI"
  },
  {
    "code" : "11867",
    "display" : "NAKASAVA"
  },
  {
    "code" : "11730",
    "display" : "NAKASAWABU"
  },
  {
    "code" : "10047",
    "display" : "NAKASE"
  },
  {
    "code" : "10137",
    "display" : "NAKASE"
  },
  {
    "code" : "6175",
    "display" : "NAKASE"
  },
  {
    "code" : "9259",
    "display" : "NAKASE"
  },
  {
    "code" : "9916",
    "display" : "NAKASEGACI"
  },
  {
    "code" : "1267",
    "display" : "NAKASEI"
  },
  {
    "code" : "3027",
    "display" : "NAKASEKULA"
  },
  {
    "code" : "346",
    "display" : "NAKASEKULA"
  },
  {
    "code" : "630",
    "display" : "NAKASEKULA"
  },
  {
    "code" : "7818",
    "display" : "NAKASEKULA"
  },
  {
    "code" : "8433",
    "display" : "NAKASEKULA"
  },
  {
    "code" : "11891",
    "display" : "NAKASETA"
  },
  {
    "code" : "107",
    "display" : "NAKASI"
  },
  {
    "code" : "2684",
    "display" : "NAKASI"
  },
  {
    "code" : "7593",
    "display" : "NAKASI"
  },
  {
    "code" : "7267",
    "display" : "NAKASIA"
  },
  {
    "code" : "2908",
    "display" : "NAKASIKASI"
  },
  {
    "code" : "5806",
    "display" : "NAKASIKASIYAGA"
  },
  {
    "code" : "12864",
    "display" : "NAKASIMAI"
  },
  {
    "code" : "12946",
    "display" : "NAKASIMAI"
  },
  {
    "code" : "9299",
    "display" : "NAKASIMAI"
  },
  {
    "code" : "9951",
    "display" : "NAKASIMAI"
  },
  {
    "code" : "7924",
    "display" : "NAKASIVIA"
  },
  {
    "code" : "10364",
    "display" : "NAKATAALEWE"
  },
  {
    "code" : "10064",
    "display" : "NAKATABUA"
  },
  {
    "code" : "9993",
    "display" : "NAKATABUA"
  },
  {
    "code" : "12721",
    "display" : "NAKATALAUWAQA"
  },
  {
    "code" : "10379",
    "display" : "NAKATALEWE"
  },
  {
    "code" : "10393",
    "display" : "NAKATALEWE"
  },
  {
    "code" : "10407",
    "display" : "NAKATALEWE"
  },
  {
    "code" : "10427",
    "display" : "NAKATALEWE"
  },
  {
    "code" : "10441",
    "display" : "NAKATALEWE"
  },
  {
    "code" : "10519",
    "display" : "NAKATALEWE"
  },
  {
    "code" : "7320",
    "display" : "NAKATAUWAI"
  },
  {
    "code" : "11790",
    "display" : "NAKATIA"
  },
  {
    "code" : "4705",
    "display" : "NAKATOKA"
  },
  {
    "code" : "11457",
    "display" : "NAKATUBAIDUA"
  },
  {
    "code" : "12294",
    "display" : "NAKATUBARUA"
  },
  {
    "code" : "3128",
    "display" : "NAKATUDRAU"
  },
  {
    "code" : "10210",
    "display" : "NAKATUTU(KAI NAKATUTU)"
  },
  {
    "code" : "3220",
    "display" : "NAKATUWALU"
  },
  {
    "code" : "9921",
    "display" : "NAKAU"
  },
  {
    "code" : "7117",
    "display" : "NAKAUBASAGA"
  },
  {
    "code" : "11044",
    "display" : "NAKAUBEQA"
  },
  {
    "code" : "12367",
    "display" : "NAKAUBETATINA"
  },
  {
    "code" : "11680",
    "display" : "NAKAUDAMU"
  },
  {
    "code" : "8108",
    "display" : "NAKAUILAGI"
  },
  {
    "code" : "8527",
    "display" : "NAKAUILAGI"
  },
  {
    "code" : "3839",
    "display" : "NAKAUKAVALA"
  },
  {
    "code" : "5710",
    "display" : "NAKAUKENA"
  },
  {
    "code" : "4508",
    "display" : "NAKAUKETENA"
  },
  {
    "code" : "2039",
    "display" : "NAKAUKILAGI"
  },
  {
    "code" : "5782",
    "display" : "NAKAUKILAGI"
  },
  {
    "code" : "9165",
    "display" : "NAKAUKILAGI"
  },
  {
    "code" : "2894",
    "display" : "NAKAULAU"
  },
  {
    "code" : "11911",
    "display" : "NAKAULESI"
  },
  {
    "code" : "11334",
    "display" : "NAKAULEVU"
  },
  {
    "code" : "11833",
    "display" : "NAKAULEVU"
  },
  {
    "code" : "6952",
    "display" : "NAKAULEVU"
  },
  {
    "code" : "7655",
    "display" : "NAKAULEVU"
  },
  {
    "code" : "9939",
    "display" : "NAKAULEVU"
  },
  {
    "code" : "3800",
    "display" : "NAKAUNOCO"
  },
  {
    "code" : "3996",
    "display" : "NAKAUORU"
  },
  {
    "code" : "11264",
    "display" : "NAKAURAKI"
  },
  {
    "code" : "7501",
    "display" : "NAKAUROIROI"
  },
  {
    "code" : "4605",
    "display" : "NAKAUSA"
  },
  {
    "code" : "8014",
    "display" : "NAKAUSA"
  },
  {
    "code" : "4494",
    "display" : "NAKAUSA (TUNIMAKUBU)"
  },
  {
    "code" : "12573",
    "display" : "NAKAUSOLI"
  },
  {
    "code" : "10903",
    "display" : "NAKAUSOQO"
  },
  {
    "code" : "5652",
    "display" : "NAKAUTAKETENA"
  },
  {
    "code" : "4656",
    "display" : "NAKAUTOGA"
  },
  {
    "code" : "826",
    "display" : "NAKAUTOGA"
  },
  {
    "code" : "6995",
    "display" : "NAKAUTUKU"
  },
  {
    "code" : "11175",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "4365",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "469",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "5244",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "5551",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "677",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "8529",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "9124",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "3493",
    "display" : "NAKAUVATUBALA"
  },
  {
    "code" : "1701",
    "display" : "NAKAUVESI"
  },
  {
    "code" : "1877",
    "display" : "NAKAUVESI"
  },
  {
    "code" : "1985",
    "display" : "NAKAUVOTUNA"
  },
  {
    "code" : "3787",
    "display" : "NAKAUVUNA"
  },
  {
    "code" : "10742",
    "display" : "NAKAUWARU"
  },
  {
    "code" : "3751",
    "display" : "NAKAUYA"
  },
  {
    "code" : "4360",
    "display" : "NAKAUYA"
  },
  {
    "code" : "1119",
    "display" : "NAKAUYALI"
  },
  {
    "code" : "3494",
    "display" : "NAKAUYAWE"
  },
  {
    "code" : "4514",
    "display" : "NAKAUYAWE"
  },
  {
    "code" : "1616",
    "display" : "NAKAVAI"
  },
  {
    "code" : "2586",
    "display" : "NAKAVAI"
  },
  {
    "code" : "4576",
    "display" : "NAKAVAI"
  },
  {
    "code" : "10736",
    "display" : "NAKAVAKADUA"
  },
  {
    "code" : "11345",
    "display" : "NAKAVAKADUA"
  },
  {
    "code" : "10284",
    "display" : "NAKAVATU"
  },
  {
    "code" : "1470",
    "display" : "NAKAVEKAVEWA"
  },
  {
    "code" : "1747",
    "display" : "NAKAVEKAVEWA"
  },
  {
    "code" : "1783",
    "display" : "NAKAVEKAVEWA"
  },
  {
    "code" : "11838",
    "display" : "NAKAVIKA"
  },
  {
    "code" : "12092",
    "display" : "NAKAVIKA"
  },
  {
    "code" : "4480",
    "display" : "NAKAVIKA"
  },
  {
    "code" : "4682",
    "display" : "NAKAVIKA"
  },
  {
    "code" : "5272",
    "display" : "NAKAVIKA"
  },
  {
    "code" : "7833",
    "display" : "NAKAVIKANITACI"
  },
  {
    "code" : "9318",
    "display" : "NAKAVO"
  },
  {
    "code" : "11161",
    "display" : "NAKAVU"
  },
  {
    "code" : "12952",
    "display" : "NAKAVU"
  },
  {
    "code" : "2020",
    "display" : "NAKAVU"
  },
  {
    "code" : "2024",
    "display" : "NAKAVU"
  },
  {
    "code" : "7784",
    "display" : "NAKAVUKAVU"
  },
  {
    "code" : "12599",
    "display" : "NAKAVUKI"
  },
  {
    "code" : "10236",
    "display" : "NAKAWAGA"
  },
  {
    "code" : "2528",
    "display" : "NAKAWAKAWA"
  },
  {
    "code" : "9362",
    "display" : "NAKAWAKAWA"
  },
  {
    "code" : "6655",
    "display" : "NAKAWAKAWADOGO"
  },
  {
    "code" : "3030",
    "display" : "NAKAWAKAWATAVO"
  },
  {
    "code" : "10139",
    "display" : "NAKAWAKAWAVESI"
  },
  {
    "code" : "9036",
    "display" : "NAKAWAKAWAVESI"
  },
  {
    "code" : "6088",
    "display" : "NAKAWARA"
  },
  {
    "code" : "11232",
    "display" : "NAKAYA"
  },
  {
    "code" : "2794",
    "display" : "NAKAYA"
  },
  {
    "code" : "2959",
    "display" : "NAKAYA"
  },
  {
    "code" : "4143",
    "display" : "NAKAYA"
  },
  {
    "code" : "4158",
    "display" : "NAKAYA"
  },
  {
    "code" : "1123",
    "display" : "NAKAYAVU"
  },
  {
    "code" : "11542",
    "display" : "NAKAYAWA"
  },
  {
    "code" : "11554",
    "display" : "NAKAYAWA"
  },
  {
    "code" : "7378",
    "display" : "NAKAYAWA"
  },
  {
    "code" : "7863",
    "display" : "NAKAYAWA"
  },
  {
    "code" : "1009",
    "display" : "NAKEAKULU"
  },
  {
    "code" : "6083",
    "display" : "NAKEDE"
  },
  {
    "code" : "6118",
    "display" : "NAKEDE"
  },
  {
    "code" : "858",
    "display" : "NAKEITO"
  },
  {
    "code" : "10342",
    "display" : "NAKELI"
  },
  {
    "code" : "10565",
    "display" : "NAKELI"
  },
  {
    "code" : "11620",
    "display" : "NAKELI"
  },
  {
    "code" : "11758",
    "display" : "NAKELI"
  },
  {
    "code" : "4207",
    "display" : "NAKELI"
  },
  {
    "code" : "4659",
    "display" : "NAKELI"
  },
  {
    "code" : "4750",
    "display" : "NAKELI"
  },
  {
    "code" : "6499",
    "display" : "NAKELI"
  },
  {
    "code" : "6650",
    "display" : "NAKELI"
  },
  {
    "code" : "7274",
    "display" : "NAKELI"
  },
  {
    "code" : "8501",
    "display" : "NAKELI"
  },
  {
    "code" : "11860",
    "display" : "NAKELIMACAVA"
  },
  {
    "code" : "9503",
    "display" : "NAKELIQERE"
  },
  {
    "code" : "12461",
    "display" : "NAKELITOKA"
  },
  {
    "code" : "11302",
    "display" : "NAKELO"
  },
  {
    "code" : "12416",
    "display" : "NAKELO"
  },
  {
    "code" : "197",
    "display" : "NAKELO"
  },
  {
    "code" : "227",
    "display" : "NAKELO"
  },
  {
    "code" : "8586",
    "display" : "NAKELO"
  },
  {
    "code" : "8702",
    "display" : "NAKELO"
  },
  {
    "code" : "10612",
    "display" : "NAKERE"
  },
  {
    "code" : "5461",
    "display" : "NAKEREA"
  },
  {
    "code" : "9101",
    "display" : "NAKEREIWASA"
  },
  {
    "code" : "5602",
    "display" : "NAKEREKAWA"
  },
  {
    "code" : "1475",
    "display" : "NAKEREKEREDOVU"
  },
  {
    "code" : "1786",
    "display" : "NAKEREKEREDOVU"
  },
  {
    "code" : "5240",
    "display" : "NAKEREKEREIWASA"
  },
  {
    "code" : "549",
    "display" : "NAKESE"
  },
  {
    "code" : "11693",
    "display" : "NAKESUKESU"
  },
  {
    "code" : "12012",
    "display" : "NAKESUKESU"
  },
  {
    "code" : "8498",
    "display" : "NAKETEWAI"
  },
  {
    "code" : "9",
    "display" : "NAKI"
  },
  {
    "code" : "7775",
    "display" : "NAKIADUA"
  },
  {
    "code" : "8368",
    "display" : "NAKICAVU"
  },
  {
    "code" : "1852",
    "display" : "NAKICU"
  },
  {
    "code" : "1907",
    "display" : "NAKICU"
  },
  {
    "code" : "3230",
    "display" : "NAKICU"
  },
  {
    "code" : "5756",
    "display" : "NAKICU"
  },
  {
    "code" : "6665",
    "display" : "NAKICU"
  },
  {
    "code" : "11219",
    "display" : "NAKIDRO"
  },
  {
    "code" : "1124",
    "display" : "NAKIDRO"
  },
  {
    "code" : "12930",
    "display" : "NAKIDRO"
  },
  {
    "code" : "8080",
    "display" : "NAKIDRO"
  },
  {
    "code" : "8463",
    "display" : "NAKIDRO"
  },
  {
    "code" : "7",
    "display" : "NAKIDROTO(LOBIA)"
  },
  {
    "code" : "2114",
    "display" : "NAKIE"
  },
  {
    "code" : "2159",
    "display" : "NAKIE"
  },
  {
    "code" : "1679",
    "display" : "NAKIKITA"
  },
  {
    "code" : "3125",
    "display" : "NAKIKO"
  },
  {
    "code" : "5759",
    "display" : "NAKIKO"
  },
  {
    "code" : "5865",
    "display" : "NAKIKO"
  },
  {
    "code" : "11418",
    "display" : "NAKILA"
  },
  {
    "code" : "10833",
    "display" : "NAKILAKILAYAVUSA"
  },
  {
    "code" : "2889",
    "display" : "NAKILINI"
  },
  {
    "code" : "6728",
    "display" : "NAKILO"
  },
  {
    "code" : "6286",
    "display" : "NAKILOKILO"
  },
  {
    "code" : "633",
    "display" : "NAKINIWAI"
  },
  {
    "code" : "11841",
    "display" : "NAKIOVA"
  },
  {
    "code" : "11656",
    "display" : "NAKIROKOTOGA"
  },
  {
    "code" : "6235",
    "display" : "NAKIVEKIVEA"
  },
  {
    "code" : "4557",
    "display" : "NAKIWAQA"
  },
  {
    "code" : "3089",
    "display" : "NAKOBAKOBA"
  },
  {
    "code" : "1707",
    "display" : "NAKOBO"
  },
  {
    "code" : "1883",
    "display" : "NAKOBO"
  },
  {
    "code" : "968",
    "display" : "NAKODROIYAWA"
  },
  {
    "code" : "8081",
    "display" : "NAKODUA"
  },
  {
    "code" : "2991",
    "display" : "NAKOKA"
  },
  {
    "code" : "4642",
    "display" : "NAKOLAGA"
  },
  {
    "code" : "11842",
    "display" : "NAKOLATA"
  },
  {
    "code" : "9862",
    "display" : "NAKOLOTAKI"
  },
  {
    "code" : "8884",
    "display" : "NAKOMA"
  },
  {
    "code" : "4364",
    "display" : "NAKOMUSU"
  },
  {
    "code" : "5228",
    "display" : "NAKOQO"
  },
  {
    "code" : "5496",
    "display" : "NAKOQO"
  },
  {
    "code" : "10070",
    "display" : "NAKORO"
  },
  {
    "code" : "10484",
    "display" : "NAKORO"
  },
  {
    "code" : "10503",
    "display" : "NAKORO"
  },
  {
    "code" : "10545",
    "display" : "NAKORO"
  },
  {
    "code" : "10561",
    "display" : "NAKORO"
  },
  {
    "code" : "10717",
    "display" : "NAKORO"
  },
  {
    "code" : "10819",
    "display" : "NAKORO"
  },
  {
    "code" : "10851",
    "display" : "NAKORO"
  },
  {
    "code" : "11299",
    "display" : "NAKORO"
  },
  {
    "code" : "11419",
    "display" : "NAKORO"
  },
  {
    "code" : "11484",
    "display" : "NAKORO"
  },
  {
    "code" : "11657",
    "display" : "NAKORO"
  },
  {
    "code" : "11775",
    "display" : "NAKORO"
  },
  {
    "code" : "11853",
    "display" : "NAKORO"
  },
  {
    "code" : "12093",
    "display" : "NAKORO"
  },
  {
    "code" : "12119",
    "display" : "NAKORO"
  },
  {
    "code" : "12274",
    "display" : "NAKORO"
  },
  {
    "code" : "12897",
    "display" : "NAKORO"
  },
  {
    "code" : "1404",
    "display" : "NAKORO"
  },
  {
    "code" : "1407",
    "display" : "NAKORO"
  },
  {
    "code" : "1819",
    "display" : "NAKORO"
  },
  {
    "code" : "1831",
    "display" : "NAKORO"
  },
  {
    "code" : "1975",
    "display" : "NAKORO"
  },
  {
    "code" : "2728",
    "display" : "NAKORO"
  },
  {
    "code" : "3561",
    "display" : "NAKORO"
  },
  {
    "code" : "3869",
    "display" : "NAKORO"
  },
  {
    "code" : "4069",
    "display" : "NAKORO"
  },
  {
    "code" : "4289",
    "display" : "NAKORO"
  },
  {
    "code" : "4312",
    "display" : "NAKORO"
  },
  {
    "code" : "4865",
    "display" : "NAKORO"
  },
  {
    "code" : "4899",
    "display" : "NAKORO"
  },
  {
    "code" : "4914",
    "display" : "NAKORO"
  },
  {
    "code" : "5144",
    "display" : "NAKORO"
  },
  {
    "code" : "5155",
    "display" : "NAKORO"
  },
  {
    "code" : "5157",
    "display" : "NAKORO"
  },
  {
    "code" : "5190",
    "display" : "NAKORO"
  },
  {
    "code" : "5211",
    "display" : "NAKORO"
  },
  {
    "code" : "5237",
    "display" : "NAKORO"
  },
  {
    "code" : "5310",
    "display" : "NAKORO"
  },
  {
    "code" : "5697",
    "display" : "NAKORO"
  },
  {
    "code" : "5894",
    "display" : "NAKORO"
  },
  {
    "code" : "5897",
    "display" : "NAKORO"
  },
  {
    "code" : "5965",
    "display" : "NAKORO"
  },
  {
    "code" : "6519",
    "display" : "NAKORO"
  },
  {
    "code" : "7675",
    "display" : "NAKORO"
  },
  {
    "code" : "8830",
    "display" : "NAKORO"
  },
  {
    "code" : "9034",
    "display" : "NAKORO"
  },
  {
    "code" : "9421",
    "display" : "NAKORO"
  },
  {
    "code" : "11735",
    "display" : "NAKOROBABA"
  },
  {
    "code" : "12540",
    "display" : "NAKOROBABA"
  },
  {
    "code" : "8093",
    "display" : "NAKOROBABA"
  },
  {
    "code" : "9905",
    "display" : "NAKOROBABA"
  },
  {
    "code" : "7224",
    "display" : "NAKOROBAUBAU"
  },
  {
    "code" : "10053",
    "display" : "NAKOROBIAU"
  },
  {
    "code" : "7803",
    "display" : "NAKOROBULI"
  },
  {
    "code" : "5867",
    "display" : "NAKOROCAU"
  },
  {
    "code" : "8750",
    "display" : "NAKOROCIBI"
  },
  {
    "code" : "9900",
    "display" : "NAKOROCIRI"
  },
  {
    "code" : "1066",
    "display" : "NAKORODAMU"
  },
  {
    "code" : "10291",
    "display" : "NAKORODOMEDOME"
  },
  {
    "code" : "7746",
    "display" : "NAKORODUADUA"
  },
  {
    "code" : "7798",
    "display" : "NAKORODUADUA"
  },
  {
    "code" : "2000",
    "display" : "NAKORODURIDURI"
  },
  {
    "code" : "12992",
    "display" : "NAKOROGATA"
  },
  {
    "code" : "9283",
    "display" : "NAKOROGATAGATA"
  },
  {
    "code" : "9210",
    "display" : "NAKOROIBANUVE"
  },
  {
    "code" : "6545",
    "display" : "NAKOROICAKE"
  },
  {
    "code" : "1798",
    "display" : "NAKOROIDOLE"
  },
  {
    "code" : "7791",
    "display" : "NAKOROIDUAVESI"
  },
  {
    "code" : "9990",
    "display" : "NAKOROIGETI"
  },
  {
    "code" : "10310",
    "display" : "NAKOROIKELI"
  },
  {
    "code" : "9371",
    "display" : "NAKOROIKELI"
  },
  {
    "code" : "11371",
    "display" : "NAKOROIKETE"
  },
  {
    "code" : "1535",
    "display" : "NAKOROILEKA"
  },
  {
    "code" : "12672",
    "display" : "NAKOROILEQE"
  },
  {
    "code" : "4357",
    "display" : "NAKOROIRA"
  },
  {
    "code" : "9840",
    "display" : "NAKOROIRA"
  },
  {
    "code" : "8606",
    "display" : "NAKOROITOGA"
  },
  {
    "code" : "3591",
    "display" : "NAKOROIWAI"
  },
  {
    "code" : "5898",
    "display" : "NAKOROIWAI"
  },
  {
    "code" : "9705",
    "display" : "NAKOROKACIKACI"
  },
  {
    "code" : "9966",
    "display" : "NAKOROKAI"
  },
  {
    "code" : "12835",
    "display" : "NAKOROKILAGI"
  },
  {
    "code" : "11658",
    "display" : "NAKOROKIUVA"
  },
  {
    "code" : "10706",
    "display" : "NAKOROKOBA"
  },
  {
    "code" : "3108",
    "display" : "NAKOROKOMOLI"
  },
  {
    "code" : "12257",
    "display" : "NAKOROKORO"
  },
  {
    "code" : "5047",
    "display" : "NAKOROKORO"
  },
  {
    "code" : "1608",
    "display" : "NAKOROKOROICAKE"
  },
  {
    "code" : "1024",
    "display" : "NAKOROKULA"
  },
  {
    "code" : "11069",
    "display" : "NAKOROLA"
  },
  {
    "code" : "12712",
    "display" : "NAKOROLA"
  },
  {
    "code" : "7029",
    "display" : "NAKOROLA"
  },
  {
    "code" : "7691",
    "display" : "NAKOROLA"
  },
  {
    "code" : "11732",
    "display" : "NAKOROLAILAI"
  },
  {
    "code" : "11845",
    "display" : "NAKOROLAILAI"
  },
  {
    "code" : "1482",
    "display" : "NAKOROLAILAI"
  },
  {
    "code" : "2005",
    "display" : "NAKOROLAILAI"
  },
  {
    "code" : "2672",
    "display" : "NAKOROLAILAI"
  },
  {
    "code" : "4056",
    "display" : "NAKOROLAILAI"
  },
  {
    "code" : "8835",
    "display" : "NAKOROLAKALAKA"
  },
  {
    "code" : "9280",
    "display" : "NAKOROLAKALAKA"
  },
  {
    "code" : "8732",
    "display" : "NAKOROLEBAWAI"
  },
  {
    "code" : "10301",
    "display" : "NAKOROLEKA"
  },
  {
    "code" : "9830",
    "display" : "NAKOROLEKALEKA"
  },
  {
    "code" : "10133",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "10357",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "11233",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "1318",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "1336",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "1418",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "1483",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "1846",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "2077",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "2555",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "5266",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "5504",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "6162",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "9728",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "7584",
    "display" : "NAKOROLO"
  },
  {
    "code" : "6302",
    "display" : "NAKOROLUMI"
  },
  {
    "code" : "5238",
    "display" : "NAKOROMACA"
  },
  {
    "code" : "7337",
    "display" : "NAKOROMALAWI"
  },
  {
    "code" : "10033",
    "display" : "NAKOROMARO"
  },
  {
    "code" : "2047",
    "display" : "NAKOROMATUA"
  },
  {
    "code" : "5857",
    "display" : "NAKOROMATUA"
  },
  {
    "code" : "7372",
    "display" : "NAKOROMATUA"
  },
  {
    "code" : "1222",
    "display" : "NAKOROMOTO"
  },
  {
    "code" : "7690",
    "display" : "NAKORONAWA"
  },
  {
    "code" : "11763",
    "display" : "NAKORONAWENAWE"
  },
  {
    "code" : "5387",
    "display" : "NAKORONAYALI"
  },
  {
    "code" : "5410",
    "display" : "NAKORONAYALI"
  },
  {
    "code" : "7454",
    "display" : "NAKORONIBALEI"
  },
  {
    "code" : "7575",
    "display" : "NAKORONIBIA"
  },
  {
    "code" : "8100",
    "display" : "NAKORONIBIA"
  },
  {
    "code" : "9485",
    "display" : "NAKORONIBOLO"
  },
  {
    "code" : "7413",
    "display" : "NAKORONIDIBI"
  },
  {
    "code" : "10277",
    "display" : "NAKORONIDITI"
  },
  {
    "code" : "12708",
    "display" : "NAKORONIGATA"
  },
  {
    "code" : "851",
    "display" : "NAKORONIGOGO"
  },
  {
    "code" : "7364",
    "display" : "NAKORONIKARO"
  },
  {
    "code" : "7527",
    "display" : "NAKORONIKARO"
  },
  {
    "code" : "7710",
    "display" : "NAKORONILAWE"
  },
  {
    "code" : "10332",
    "display" : "NAKORONIMOTO"
  },
  {
    "code" : "8728",
    "display" : "NAKORONITA"
  },
  {
    "code" : "7899",
    "display" : "NAKORONITERI"
  },
  {
    "code" : "9624",
    "display" : "NAKORONITERI"
  },
  {
    "code" : "9776",
    "display" : "NAKORONITERI"
  },
  {
    "code" : "1510",
    "display" : "NAKORONITIDO"
  },
  {
    "code" : "11993",
    "display" : "NAKORONIVAUCAGI"
  },
  {
    "code" : "2972",
    "display" : "NAKOROQAIVINI"
  },
  {
    "code" : "10983",
    "display" : "NAKOROQAQA"
  },
  {
    "code" : "11008",
    "display" : "NAKOROQAQA"
  },
  {
    "code" : "11012",
    "display" : "NAKOROQAQA"
  },
  {
    "code" : "6310",
    "display" : "NAKOROQARA"
  },
  {
    "code" : "6709",
    "display" : "NAKOROQARA"
  },
  {
    "code" : "10743",
    "display" : "NAKOROQELE"
  },
  {
    "code" : "9287",
    "display" : "NAKOROQELE"
  },
  {
    "code" : "9171",
    "display" : "NAKOROQELE (KAI NAKOROQELE)"
  },
  {
    "code" : "7736",
    "display" : "NAKOROQIQI"
  },
  {
    "code" : "7312",
    "display" : "NAKORORVOU"
  },
  {
    "code" : "10282",
    "display" : "NAKOROSAGO"
  },
  {
    "code" : "7496",
    "display" : "NAKOROSAGO"
  },
  {
    "code" : "7519",
    "display" : "NAKOROSAITAVA"
  },
  {
    "code" : "4962",
    "display" : "NAKOROSANA"
  },
  {
    "code" : "12926",
    "display" : "NAKOROSEA"
  },
  {
    "code" : "1125",
    "display" : "NAKOROSEWA"
  },
  {
    "code" : "8516",
    "display" : "NAKOROSOI"
  },
  {
    "code" : "8848",
    "display" : "NAKOROSOI"
  },
  {
    "code" : "9415",
    "display" : "NAKOROSOMI"
  },
  {
    "code" : "7161",
    "display" : "NAKOROSULI"
  },
  {
    "code" : "10281",
    "display" : "NAKOROSUVI"
  },
  {
    "code" : "9932",
    "display" : "NAKOROTABANIVAU"
  },
  {
    "code" : "10296",
    "display" : "NAKOROTABU"
  },
  {
    "code" : "7788",
    "display" : "NAKOROTABU"
  },
  {
    "code" : "9500",
    "display" : "NAKOROTABU"
  },
  {
    "code" : "9361",
    "display" : "NAKOROTALA"
  },
  {
    "code" : "1904",
    "display" : "NAKOROTIKI"
  },
  {
    "code" : "2016",
    "display" : "NAKOROTIKI"
  },
  {
    "code" : "9311",
    "display" : "NAKOROTOA"
  },
  {
    "code" : "10619",
    "display" : "NAKOROTOKA"
  },
  {
    "code" : "4538",
    "display" : "NAKOROTU"
  },
  {
    "code" : "6011",
    "display" : "NAKOROTUBU"
  },
  {
    "code" : "9919",
    "display" : "NAKOROTUBU"
  },
  {
    "code" : "10271",
    "display" : "NAKOROTUIDAKU"
  },
  {
    "code" : "2661",
    "display" : "NAKOROTUVA"
  },
  {
    "code" : "3106",
    "display" : "NAKOROTUWA"
  },
  {
    "code" : "12665",
    "display" : "NAKOROULUQA"
  },
  {
    "code" : "10311",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "10840",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "12183",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "12270",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "12932",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "3119",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "6012",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "7599",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "7780",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "7853",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "7879",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "8035",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "9619",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "9983",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "7954",
    "display" : "NAKOROVATU(KAI NAVITILEVU)"
  },
  {
    "code" : "7965",
    "display" : "NAKOROVATU(KAI NAVITILEVU)"
  },
  {
    "code" : "9261",
    "display" : "NAKOROVERE"
  },
  {
    "code" : "9372",
    "display" : "NAKOROVERE"
  },
  {
    "code" : "10072",
    "display" : "NAKOROVIA"
  },
  {
    "code" : "6518",
    "display" : "NAKOROVOCIA"
  },
  {
    "code" : "12295",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "12411",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "12465",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "1392",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "1411",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "1448",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "1750",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "1754",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "1760",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "2120",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "2150",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "2326",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "2749",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "2807",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "2919",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "2968",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "3093",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "3188",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "5624",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "6594",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "7999",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "9281",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "9532",
    "display" : "NAKOROVUASE"
  },
  {
    "code" : "10749",
    "display" : "NAKOROVUAVUA"
  },
  {
    "code" : "3107",
    "display" : "NAKOROVUCUQA"
  },
  {
    "code" : "10065",
    "display" : "NAKOROVUNIGASAU"
  },
  {
    "code" : "7615",
    "display" : "NAKOROVUSO"
  },
  {
    "code" : "5341",
    "display" : "NAKOROWAITAKI"
  },
  {
    "code" : "1186",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "12272",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "2861",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "3350",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "3651",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "4238",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "4532",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "4632",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "6784",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "7380",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "7641",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "7721",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "7760",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "8002",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "8464",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "8833",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "9894",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "12901",
    "display" : "NAKOROWAQA"
  },
  {
    "code" : "7365",
    "display" : "NAKOROWAQA"
  },
  {
    "code" : "9392",
    "display" : "NAKOROWATALOA"
  },
  {
    "code" : "4284",
    "display" : "NAKOROWIRI"
  },
  {
    "code" : "8018",
    "display" : "NAKOROYANITU"
  },
  {
    "code" : "2998",
    "display" : "NAKOSO"
  },
  {
    "code" : "3612",
    "display" : "NAKOTANIYAQONA"
  },
  {
    "code" : "10100",
    "display" : "NAKOUWACA"
  },
  {
    "code" : "11337",
    "display" : "NAKOVE"
  },
  {
    "code" : "7084",
    "display" : "NAKOVEISAU"
  },
  {
    "code" : "11918",
    "display" : "NAKOVEISIGA"
  },
  {
    "code" : "10034",
    "display" : "NAKOVESA"
  },
  {
    "code" : "7083",
    "display" : "NAKOVESA"
  },
  {
    "code" : "9079",
    "display" : "NAKOVU"
  },
  {
    "code" : "2416",
    "display" : "NAKOVURUA"
  },
  {
    "code" : "7440",
    "display" : "NAKOVUTE"
  },
  {
    "code" : "318",
    "display" : "NAKOVUYALAGI"
  },
  {
    "code" : "9497",
    "display" : "NAKOWALU"
  },
  {
    "code" : "9753",
    "display" : "NAKOWALU"
  },
  {
    "code" : "541",
    "display" : "NAKOYO"
  },
  {
    "code" : "639",
    "display" : "NAKOYO"
  },
  {
    "code" : "10475",
    "display" : "NAKUA"
  },
  {
    "code" : "12449",
    "display" : "NAKUA"
  },
  {
    "code" : "7054",
    "display" : "NAKUA"
  },
  {
    "code" : "7880",
    "display" : "NAKUA"
  },
  {
    "code" : "9756",
    "display" : "NAKUA"
  },
  {
    "code" : "8243",
    "display" : "NAKUAIKA"
  },
  {
    "code" : "9909",
    "display" : "NAKUAILAVA"
  },
  {
    "code" : "9996",
    "display" : "NAKUAILAVA"
  },
  {
    "code" : "6908",
    "display" : "NAKUAVI"
  },
  {
    "code" : "11178",
    "display" : "NAKUBU"
  },
  {
    "code" : "1910",
    "display" : "NAKUBUKUNIVANUA"
  },
  {
    "code" : "3190",
    "display" : "NAKUBULOUNIDOGO"
  },
  {
    "code" : "3418",
    "display" : "NAKUBURAVI"
  },
  {
    "code" : "11269",
    "display" : "NAKUBUWAI"
  },
  {
    "code" : "10691",
    "display" : "NAKUCUIWASA"
  },
  {
    "code" : "10578",
    "display" : "NAKUCUIWASE"
  },
  {
    "code" : "3248",
    "display" : "NAKUCUVE"
  },
  {
    "code" : "11506",
    "display" : "NAKUITA"
  },
  {
    "code" : "4241",
    "display" : "NAKUITA"
  },
  {
    "code" : "6630",
    "display" : "NAKUKA"
  },
  {
    "code" : "12041",
    "display" : "NAKULA"
  },
  {
    "code" : "1794",
    "display" : "NAKULA"
  },
  {
    "code" : "1984",
    "display" : "NAKULA"
  },
  {
    "code" : "2451",
    "display" : "NAKULA"
  },
  {
    "code" : "2843",
    "display" : "NAKULA"
  },
  {
    "code" : "3855",
    "display" : "NAKULA"
  },
  {
    "code" : "554",
    "display" : "NAKULA"
  },
  {
    "code" : "5882",
    "display" : "NAKULA"
  },
  {
    "code" : "8782",
    "display" : "NAKULA"
  },
  {
    "code" : "9221",
    "display" : "NAKULA"
  },
  {
    "code" : "939",
    "display" : "NAKULA"
  },
  {
    "code" : "6954",
    "display" : "NAKULASA"
  },
  {
    "code" : "7792",
    "display" : "NAKULASA"
  },
  {
    "code" : "1393",
    "display" : "NAKULAVOTU"
  },
  {
    "code" : "11426",
    "display" : "NAKULEKULE"
  },
  {
    "code" : "100",
    "display" : "NAKULIKULITIA"
  },
  {
    "code" : "571",
    "display" : "NAKULUKORO"
  },
  {
    "code" : "1126",
    "display" : "NAKULUNITEI"
  },
  {
    "code" : "300",
    "display" : "NAKULUVALU"
  },
  {
    "code" : "3143",
    "display" : "NAKUMUKUMU"
  },
  {
    "code" : "3720",
    "display" : "NAKURA"
  },
  {
    "code" : "5705",
    "display" : "NAKURA"
  },
  {
    "code" : "7110",
    "display" : "NAKURA"
  },
  {
    "code" : "405",
    "display" : "NAKURASIGA"
  },
  {
    "code" : "7437",
    "display" : "NAKURUA"
  },
  {
    "code" : "8517",
    "display" : "NAKURUILAGI"
  },
  {
    "code" : "11286",
    "display" : "NAKURUILEA"
  },
  {
    "code" : "11289",
    "display" : "NAKURUILEA"
  },
  {
    "code" : "8793",
    "display" : "NAKURUKILAGI"
  },
  {
    "code" : "11292",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "12975",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "6076",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "6894",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "8703",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "9141",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "108",
    "display" : "NAKURUKURUVAKATINI"
  },
  {
    "code" : "10857",
    "display" : "NAKURUKURUVAKATINI"
  },
  {
    "code" : "11",
    "display" : "NAKURUKURUVAKATINI"
  },
  {
    "code" : "11274",
    "display" : "NAKURUKURUVAKATINI"
  },
  {
    "code" : "7571",
    "display" : "NAKURUKURUVAKATINI"
  },
  {
    "code" : "7585",
    "display" : "NAKURUKURUVAKATINI"
  },
  {
    "code" : "8094",
    "display" : "NAKURUKURUVAKATINI"
  },
  {
    "code" : "8096",
    "display" : "NAKURUKURUVAKATINI"
  },
  {
    "code" : "566",
    "display" : "NAKURULAGI"
  },
  {
    "code" : "7064",
    "display" : "NAKURUNISIGA"
  },
  {
    "code" : "631",
    "display" : "NAKURUVAKARUA"
  },
  {
    "code" : "8215",
    "display" : "NAKURUVAKARUA"
  },
  {
    "code" : "9125",
    "display" : "NAKURUVARARA"
  },
  {
    "code" : "9431",
    "display" : "NAKURUVERAU"
  },
  {
    "code" : "11238",
    "display" : "NAKURUWABU"
  },
  {
    "code" : "695",
    "display" : "NAKURUYAWA"
  },
  {
    "code" : "7934",
    "display" : "NAKURUYAWA"
  },
  {
    "code" : "8598",
    "display" : "NAKURUYAWA"
  },
  {
    "code" : "8305",
    "display" : "NAKUSA"
  },
  {
    "code" : "6586",
    "display" : "NAKUSIMA"
  },
  {
    "code" : "6900",
    "display" : "NAKUTA"
  },
  {
    "code" : "7718",
    "display" : "NAKUTA"
  },
  {
    "code" : "1432",
    "display" : "NAKUTU"
  },
  {
    "code" : "11519",
    "display" : "NAKUVUISIGA"
  },
  {
    "code" : "10904",
    "display" : "NAKUVUKUVU"
  },
  {
    "code" : "6960",
    "display" : "NAKUVUKUVU"
  },
  {
    "code" : "9690",
    "display" : "NAKUVUYA"
  },
  {
    "code" : "10951",
    "display" : "NAKUVUYALAGI"
  },
  {
    "code" : "12373",
    "display" : "NAKUVUYALAGI"
  },
  {
    "code" : "11900",
    "display" : "NAKUWATI"
  },
  {
    "code" : "2331",
    "display" : "NAKUWATI"
  },
  {
    "code" : "9397",
    "display" : "NAKUWEKA"
  },
  {
    "code" : "4891",
    "display" : "NALA"
  },
  {
    "code" : "5383",
    "display" : "NALA"
  },
  {
    "code" : "9595",
    "display" : "NALA"
  },
  {
    "code" : "8503",
    "display" : "NALABA"
  },
  {
    "code" : "8607",
    "display" : "NALABA"
  },
  {
    "code" : "9327",
    "display" : "NALABA"
  },
  {
    "code" : "3115",
    "display" : "NALACA"
  },
  {
    "code" : "3723",
    "display" : "NALAGA"
  },
  {
    "code" : "8674",
    "display" : "NALAGAVAKATINI"
  },
  {
    "code" : "8492",
    "display" : "NALAGAYAU"
  },
  {
    "code" : "1450",
    "display" : "NALAGI"
  },
  {
    "code" : "1461",
    "display" : "NALAGI"
  },
  {
    "code" : "1756",
    "display" : "NALAGI"
  },
  {
    "code" : "1762",
    "display" : "NALAGI"
  },
  {
    "code" : "1636",
    "display" : "NALAILAI"
  },
  {
    "code" : "11902",
    "display" : "NALAKAUCOVU"
  },
  {
    "code" : "1653",
    "display" : "NALAKE"
  },
  {
    "code" : "4700",
    "display" : "NALAKE"
  },
  {
    "code" : "4701",
    "display" : "NALAKE"
  },
  {
    "code" : "5839",
    "display" : "NALALAU"
  },
  {
    "code" : "6358",
    "display" : "NALALI"
  },
  {
    "code" : "1612",
    "display" : "NALALO"
  },
  {
    "code" : "1803",
    "display" : "NALALO"
  },
  {
    "code" : "1921",
    "display" : "NALALO"
  },
  {
    "code" : "1922",
    "display" : "NALALOICAKE"
  },
  {
    "code" : "7118",
    "display" : "NALAQA"
  },
  {
    "code" : "6923",
    "display" : "NALAQERE"
  },
  {
    "code" : "3236",
    "display" : "NALASE"
  },
  {
    "code" : "1569",
    "display" : "NALASELASE"
  },
  {
    "code" : "7143",
    "display" : "NALATAU"
  },
  {
    "code" : "1582",
    "display" : "NALATEKI"
  },
  {
    "code" : "9759",
    "display" : "NALAUBU"
  },
  {
    "code" : "4613",
    "display" : "NALAUCI"
  },
  {
    "code" : "3323",
    "display" : "NALAULAU"
  },
  {
    "code" : "10669",
    "display" : "NALAURUBE"
  },
  {
    "code" : "2890",
    "display" : "NALAUTUVA"
  },
  {
    "code" : "7920",
    "display" : "NALAUVUGA"
  },
  {
    "code" : "10794",
    "display" : "NALAUWA"
  },
  {
    "code" : "1916",
    "display" : "NALAUWAGA"
  },
  {
    "code" : "1584",
    "display" : "NALAVAI"
  },
  {
    "code" : "2437",
    "display" : "NALAWA"
  },
  {
    "code" : "9291",
    "display" : "NALAWA"
  },
  {
    "code" : "8772",
    "display" : "NALAWADOKO"
  },
  {
    "code" : "5657",
    "display" : "NALAWANIVONU"
  },
  {
    "code" : "5495",
    "display" : "NALAWATU"
  },
  {
    "code" : "7058",
    "display" : "NALAWE"
  },
  {
    "code" : "3200",
    "display" : "NALAWEKULA"
  },
  {
    "code" : "9330",
    "display" : "NALAWELEVU"
  },
  {
    "code" : "1699",
    "display" : "NALEBA"
  },
  {
    "code" : "1875",
    "display" : "NALEBA"
  },
  {
    "code" : "6679",
    "display" : "NALEBA"
  },
  {
    "code" : "9843",
    "display" : "NALEBA"
  },
  {
    "code" : "4723",
    "display" : "NALECA"
  },
  {
    "code" : "6756",
    "display" : "NALECA"
  },
  {
    "code" : "11839",
    "display" : "NALECAVA"
  },
  {
    "code" : "8646",
    "display" : "NALEKA"
  },
  {
    "code" : "9264",
    "display" : "NALEKABOKOLA"
  },
  {
    "code" : "6242",
    "display" : "NALELE"
  },
  {
    "code" : "8290",
    "display" : "NALELE"
  },
  {
    "code" : "8611",
    "display" : "NALELENIVORE"
  },
  {
    "code" : "7176",
    "display" : "NALESE"
  },
  {
    "code" : "4608",
    "display" : "NALESI"
  },
  {
    "code" : "10190",
    "display" : "NALESIA"
  },
  {
    "code" : "10250",
    "display" : "NALESIA"
  },
  {
    "code" : "9964",
    "display" : "NALESIA"
  },
  {
    "code" : "3541",
    "display" : "NALEVA"
  },
  {
    "code" : "4711",
    "display" : "NALEVA"
  },
  {
    "code" : "6743",
    "display" : "NALEVA"
  },
  {
    "code" : "56",
    "display" : "NALEVAKA"
  },
  {
    "code" : "743",
    "display" : "NALEVAKA"
  },
  {
    "code" : "1032",
    "display" : "NALEVUKAYA"
  },
  {
    "code" : "4746",
    "display" : "NALEVULEVU"
  },
  {
    "code" : "12027",
    "display" : "NALEWADINA"
  },
  {
    "code" : "12129",
    "display" : "NALEWADINA"
  },
  {
    "code" : "12019",
    "display" : "NALEWALE"
  },
  {
    "code" : "12087",
    "display" : "NALEWARUA"
  },
  {
    "code" : "10595",
    "display" : "NALEYA"
  },
  {
    "code" : "7601",
    "display" : "NALEYA"
  },
  {
    "code" : "12922",
    "display" : "NALIA"
  },
  {
    "code" : "8175",
    "display" : "NALIBU"
  },
  {
    "code" : "8274",
    "display" : "NALIBU"
  },
  {
    "code" : "8647",
    "display" : "NALIBU"
  },
  {
    "code" : "8900",
    "display" : "NALIBUVATU"
  },
  {
    "code" : "2153",
    "display" : "NALIGILIGI"
  },
  {
    "code" : "1514",
    "display" : "NALIKUKURA"
  },
  {
    "code" : "5558",
    "display" : "NALILIKACOKA"
  },
  {
    "code" : "12060",
    "display" : "NALILIWALE"
  },
  {
    "code" : "12076",
    "display" : "NALILIWALE(KAI VALE)"
  },
  {
    "code" : "11854",
    "display" : "NALILO"
  },
  {
    "code" : "3160",
    "display" : "NALILOLILO"
  },
  {
    "code" : "1015",
    "display" : "NALIMAI"
  },
  {
    "code" : "2977",
    "display" : "NALIMAI"
  },
  {
    "code" : "8658",
    "display" : "NALIMOLEVU"
  },
  {
    "code" : "8773",
    "display" : "NALIMOULEVU"
  },
  {
    "code" : "11383",
    "display" : "NALIU"
  },
  {
    "code" : "11395",
    "display" : "NALIU"
  },
  {
    "code" : "4313",
    "display" : "NALIVASIGA"
  },
  {
    "code" : "7542",
    "display" : "NALIWA"
  },
  {
    "code" : "5845",
    "display" : "NALIWALIWA"
  },
  {
    "code" : "6006",
    "display" : "NALIWALIWA"
  },
  {
    "code" : "11895",
    "display" : "NALIWALOMA"
  },
  {
    "code" : "4626",
    "display" : "NALIWANA"
  },
  {
    "code" : "9192",
    "display" : "NALIWANI"
  },
  {
    "code" : "9023",
    "display" : "NALOALOANIGASAU"
  },
  {
    "code" : "4944",
    "display" : "NALOARUA"
  },
  {
    "code" : "10217",
    "display" : "NALOBONI"
  },
  {
    "code" : "11986",
    "display" : "NALOKALOKA"
  },
  {
    "code" : "8933",
    "display" : "NALOKELI"
  },
  {
    "code" : "10868",
    "display" : "NALOLO"
  },
  {
    "code" : "11247",
    "display" : "NALOLO"
  },
  {
    "code" : "12808",
    "display" : "NALOLO"
  },
  {
    "code" : "3085",
    "display" : "NALOLO"
  },
  {
    "code" : "964",
    "display" : "NALOLO"
  },
  {
    "code" : "214",
    "display" : "NALOQI"
  },
  {
    "code" : "550",
    "display" : "NALOSI"
  },
  {
    "code" : "11599",
    "display" : "NALOTA"
  },
  {
    "code" : "11682",
    "display" : "NALOTA"
  },
  {
    "code" : "12022",
    "display" : "NALOTA"
  },
  {
    "code" : "12247",
    "display" : "NALOTA"
  },
  {
    "code" : "12385",
    "display" : "NALOTA"
  },
  {
    "code" : "3264",
    "display" : "NALOTA"
  },
  {
    "code" : "3388",
    "display" : "NALOTA"
  },
  {
    "code" : "4314",
    "display" : "NALOTA"
  },
  {
    "code" : "4710",
    "display" : "NALOTA"
  },
  {
    "code" : "8881",
    "display" : "NALOTA"
  },
  {
    "code" : "1087",
    "display" : "NALOTAWA"
  },
  {
    "code" : "454",
    "display" : "NALOTAWA"
  },
  {
    "code" : "8840",
    "display" : "NALOTAWA"
  },
  {
    "code" : "12335",
    "display" : "NALOTO"
  },
  {
    "code" : "4161",
    "display" : "NALOTO"
  },
  {
    "code" : "4851",
    "display" : "NALOTO"
  },
  {
    "code" : "4976",
    "display" : "NALOTO"
  },
  {
    "code" : "5453",
    "display" : "NALOTO"
  },
  {
    "code" : "7658",
    "display" : "NALOTO"
  },
  {
    "code" : "8911",
    "display" : "NALOTO"
  },
  {
    "code" : "2620",
    "display" : "NALOTU"
  },
  {
    "code" : "5467",
    "display" : "NALOTU"
  },
  {
    "code" : "5571",
    "display" : "NALOTU"
  },
  {
    "code" : "5603",
    "display" : "NALOTU"
  },
  {
    "code" : "6192",
    "display" : "NALOTU"
  },
  {
    "code" : "6841",
    "display" : "NALOTU"
  },
  {
    "code" : "8371",
    "display" : "NALOTU"
  },
  {
    "code" : "897",
    "display" : "NALOTU"
  },
  {
    "code" : "8725",
    "display" : "NALOTULEVU"
  },
  {
    "code" : "2089",
    "display" : "NALOTULOTU"
  },
  {
    "code" : "9997",
    "display" : "NALOVELOVE"
  },
  {
    "code" : "7460",
    "display" : "NALOVIA"
  },
  {
    "code" : "11723",
    "display" : "NALOVO"
  },
  {
    "code" : "12107",
    "display" : "NALOVO"
  },
  {
    "code" : "12132",
    "display" : "NALOVO"
  },
  {
    "code" : "1485",
    "display" : "NALOVO"
  },
  {
    "code" : "2048",
    "display" : "NALOVO"
  },
  {
    "code" : "2540",
    "display" : "NALOVO"
  },
  {
    "code" : "5115",
    "display" : "NALOVO"
  },
  {
    "code" : "5556",
    "display" : "NALOVO"
  },
  {
    "code" : "5576",
    "display" : "NALOVO"
  },
  {
    "code" : "5596",
    "display" : "NALOVO"
  },
  {
    "code" : "5605",
    "display" : "NALOVO"
  },
  {
    "code" : "5861",
    "display" : "NALOVO"
  },
  {
    "code" : "940",
    "display" : "NALOVO"
  },
  {
    "code" : "9135",
    "display" : "NALOVOLOVO"
  },
  {
    "code" : "8887",
    "display" : "NALOVOSA"
  },
  {
    "code" : "2145",
    "display" : "NALOVOTU"
  },
  {
    "code" : "4209",
    "display" : "NALOVOTU"
  },
  {
    "code" : "5090",
    "display" : "NALOVOTU"
  },
  {
    "code" : "5091",
    "display" : "NALOVOTU"
  },
  {
    "code" : "2937",
    "display" : "NALOVU"
  },
  {
    "code" : "5284",
    "display" : "NALOWAVINI"
  },
  {
    "code" : "769",
    "display" : "NALUBATI"
  },
  {
    "code" : "7375",
    "display" : "NALUKALUKA"
  },
  {
    "code" : "1350",
    "display" : "NALULU"
  },
  {
    "code" : "1358",
    "display" : "NALULU"
  },
  {
    "code" : "1427",
    "display" : "NALULU"
  },
  {
    "code" : "1438",
    "display" : "NALULU"
  },
  {
    "code" : "1442",
    "display" : "NALULU"
  },
  {
    "code" : "5136",
    "display" : "NALULU"
  },
  {
    "code" : "6557",
    "display" : "NALULU"
  },
  {
    "code" : "8022",
    "display" : "NALULU"
  },
  {
    "code" : "8086",
    "display" : "NALULU"
  },
  {
    "code" : "9293",
    "display" : "NALULU"
  },
  {
    "code" : "9977",
    "display" : "NALUMA"
  },
  {
    "code" : "11720",
    "display" : "NALUNA"
  },
  {
    "code" : "10266",
    "display" : "NALUTU"
  },
  {
    "code" : "1241",
    "display" : "NALUTU"
  },
  {
    "code" : "1307",
    "display" : "NALUTU"
  },
  {
    "code" : "1711",
    "display" : "NALUTU"
  },
  {
    "code" : "1795",
    "display" : "NALUTU"
  },
  {
    "code" : "1857",
    "display" : "NALUTU"
  },
  {
    "code" : "1887",
    "display" : "NALUTU"
  },
  {
    "code" : "1911",
    "display" : "NALUTU"
  },
  {
    "code" : "5750",
    "display" : "NALUTU"
  },
  {
    "code" : "5945",
    "display" : "NALUTU"
  },
  {
    "code" : "5995",
    "display" : "NALUTU"
  },
  {
    "code" : "6246",
    "display" : "NALUTU"
  },
  {
    "code" : "6956",
    "display" : "NALUTU"
  },
  {
    "code" : "9272",
    "display" : "NALUTU"
  },
  {
    "code" : "6890",
    "display" : "NALUTULOA"
  },
  {
    "code" : "6967",
    "display" : "NALUTULOA"
  },
  {
    "code" : "7673",
    "display" : "NALUTUMAILAGI"
  },
  {
    "code" : "12709",
    "display" : "NALUTUNIQELE"
  },
  {
    "code" : "12747",
    "display" : "NALUTUNIQELE"
  },
  {
    "code" : "11496",
    "display" : "NALUVEGUSU"
  },
  {
    "code" : "7097",
    "display" : "NALUWAI"
  },
  {
    "code" : "741",
    "display" : "NALUYA"
  },
  {
    "code" : "10247",
    "display" : "NAMABUTUKUNIA"
  },
  {
    "code" : "3381",
    "display" : "NAMACAVA"
  },
  {
    "code" : "4724",
    "display" : "NAMACAVA"
  },
  {
    "code" : "1810",
    "display" : "NAMACIBI"
  },
  {
    "code" : "1190",
    "display" : "NAMACUKU"
  },
  {
    "code" : "9837",
    "display" : "NAMACUKU"
  },
  {
    "code" : "10789",
    "display" : "NAMADAVOKA"
  },
  {
    "code" : "1434",
    "display" : "NAMADRA"
  },
  {
    "code" : "9616",
    "display" : "NAMADRA"
  },
  {
    "code" : "9713",
    "display" : "NAMADRA"
  },
  {
    "code" : "1232",
    "display" : "NAMAGUTU"
  },
  {
    "code" : "883",
    "display" : "NAMAGUTU"
  },
  {
    "code" : "12979",
    "display" : "NAMAKADRE"
  },
  {
    "code" : "8365",
    "display" : "NAMAKADUDU"
  },
  {
    "code" : "8023",
    "display" : "NAMAKALA"
  },
  {
    "code" : "7666",
    "display" : "NAMAKITA"
  },
  {
    "code" : "8940",
    "display" : "NAMAKITA"
  },
  {
    "code" : "11065",
    "display" : "NAMAKO"
  },
  {
    "code" : "11724",
    "display" : "NAMAKO"
  },
  {
    "code" : "2663",
    "display" : "NAMAKO"
  },
  {
    "code" : "5969",
    "display" : "NAMAKO"
  },
  {
    "code" : "6205",
    "display" : "NAMAKO"
  },
  {
    "code" : "1397",
    "display" : "NAMAKUTA"
  },
  {
    "code" : "10095",
    "display" : "NAMALA"
  },
  {
    "code" : "2630",
    "display" : "NAMALA"
  },
  {
    "code" : "3205",
    "display" : "NAMALA"
  },
  {
    "code" : "11083",
    "display" : "NAMALAIVO"
  },
  {
    "code" : "6250",
    "display" : "NAMALAMALA"
  },
  {
    "code" : "11036",
    "display" : "NAMALATA"
  },
  {
    "code" : "2123",
    "display" : "NAMALATA"
  },
  {
    "code" : "4901",
    "display" : "NAMALATA"
  },
  {
    "code" : "5660",
    "display" : "NAMALATA"
  },
  {
    "code" : "5662",
    "display" : "NAMALATA"
  },
  {
    "code" : "7289",
    "display" : "NAMALATA"
  },
  {
    "code" : "8718",
    "display" : "NAMALATA"
  },
  {
    "code" : "116",
    "display" : "NAMALAWAI"
  },
  {
    "code" : "5427",
    "display" : "NAMALI"
  },
  {
    "code" : "6095",
    "display" : "NAMALIVA"
  },
  {
    "code" : "6375",
    "display" : "NAMALIVA"
  },
  {
    "code" : "3704",
    "display" : "NAMALONI"
  },
  {
    "code" : "6382",
    "display" : "NAMALUMU"
  },
  {
    "code" : "2704",
    "display" : "NAMAMA"
  },
  {
    "code" : "4038",
    "display" : "NAMAMA"
  },
  {
    "code" : "3550",
    "display" : "NAMANAIRA"
  },
  {
    "code" : "3536",
    "display" : "NAMANAIRAICAKE"
  },
  {
    "code" : "3537",
    "display" : "NAMANAIRAIRA"
  },
  {
    "code" : "11608",
    "display" : "NAMANAKILAGI"
  },
  {
    "code" : "11615",
    "display" : "NAMANAKILAGI"
  },
  {
    "code" : "5414",
    "display" : "NAMANAKILAGI"
  },
  {
    "code" : "2128",
    "display" : "NAMANI"
  },
  {
    "code" : "3383",
    "display" : "NAMANUSA"
  },
  {
    "code" : "303",
    "display" : "NAMAQALEVU"
  },
  {
    "code" : "11476",
    "display" : "NAMAQOSA"
  },
  {
    "code" : "10062",
    "display" : "NAMARA"
  },
  {
    "code" : "10110",
    "display" : "NAMARA"
  },
  {
    "code" : "10486",
    "display" : "NAMARA"
  },
  {
    "code" : "1063",
    "display" : "NAMARA"
  },
  {
    "code" : "10661",
    "display" : "NAMARA"
  },
  {
    "code" : "10709",
    "display" : "NAMARA"
  },
  {
    "code" : "1127",
    "display" : "NAMARA"
  },
  {
    "code" : "1140",
    "display" : "NAMARA"
  },
  {
    "code" : "11500",
    "display" : "NAMARA"
  },
  {
    "code" : "11753",
    "display" : "NAMARA"
  },
  {
    "code" : "11764",
    "display" : "NAMARA"
  },
  {
    "code" : "11898",
    "display" : "NAMARA"
  },
  {
    "code" : "11978",
    "display" : "NAMARA"
  },
  {
    "code" : "12695",
    "display" : "NAMARA"
  },
  {
    "code" : "12816",
    "display" : "NAMARA"
  },
  {
    "code" : "12858",
    "display" : "NAMARA"
  },
  {
    "code" : "149",
    "display" : "NAMARA"
  },
  {
    "code" : "3516",
    "display" : "NAMARA"
  },
  {
    "code" : "3587",
    "display" : "NAMARA"
  },
  {
    "code" : "3832",
    "display" : "NAMARA"
  },
  {
    "code" : "3835",
    "display" : "NAMARA"
  },
  {
    "code" : "3898",
    "display" : "NAMARA"
  },
  {
    "code" : "4233",
    "display" : "NAMARA"
  },
  {
    "code" : "4885",
    "display" : "NAMARA"
  },
  {
    "code" : "5690",
    "display" : "NAMARA"
  },
  {
    "code" : "5731",
    "display" : "NAMARA"
  },
  {
    "code" : "7096",
    "display" : "NAMARA"
  },
  {
    "code" : "759",
    "display" : "NAMARA"
  },
  {
    "code" : "7716",
    "display" : "NAMARA"
  },
  {
    "code" : "7916",
    "display" : "NAMARA"
  },
  {
    "code" : "794",
    "display" : "NAMARA"
  },
  {
    "code" : "8040",
    "display" : "NAMARA"
  },
  {
    "code" : "8218",
    "display" : "NAMARA"
  },
  {
    "code" : "8265",
    "display" : "NAMARA"
  },
  {
    "code" : "8347",
    "display" : "NAMARA"
  },
  {
    "code" : "8545",
    "display" : "NAMARA"
  },
  {
    "code" : "7813",
    "display" : "NAMARABOGIWA"
  },
  {
    "code" : "9927",
    "display" : "NAMARABURASIKI"
  },
  {
    "code" : "10240",
    "display" : "NAMARAI"
  },
  {
    "code" : "10321",
    "display" : "NAMARAKI"
  },
  {
    "code" : "12616",
    "display" : "NAMARALADA"
  },
  {
    "code" : "10173",
    "display" : "NAMARALEVU"
  },
  {
    "code" : "12800",
    "display" : "NAMARALEVU"
  },
  {
    "code" : "8844",
    "display" : "NAMARAMA"
  },
  {
    "code" : "7549",
    "display" : "NAMARANIBALEI"
  },
  {
    "code" : "7626",
    "display" : "NAMARANIKALAVO"
  },
  {
    "code" : "7921",
    "display" : "NAMARANIKALAVO"
  },
  {
    "code" : "7014",
    "display" : "NAMARANIKUTU"
  },
  {
    "code" : "7190",
    "display" : "NAMARANIKUTU"
  },
  {
    "code" : "7493",
    "display" : "NAMARANIQALAVULA"
  },
  {
    "code" : "10189",
    "display" : "NAMARASAKUKA"
  },
  {
    "code" : "1963",
    "display" : "NAMARAVULEVU"
  },
  {
    "code" : "375",
    "display" : "NAMARAVULEVU"
  },
  {
    "code" : "5986",
    "display" : "NAMARAVULEVU"
  },
  {
    "code" : "3577",
    "display" : "NAMARAWALEVU"
  },
  {
    "code" : "3626",
    "display" : "NAMARAWALEVU"
  },
  {
    "code" : "3840",
    "display" : "NAMARAWALEVU"
  },
  {
    "code" : "6716",
    "display" : "NAMARU"
  },
  {
    "code" : "8889",
    "display" : "NAMARU"
  },
  {
    "code" : "10730",
    "display" : "NAMASA"
  },
  {
    "code" : "7624",
    "display" : "NAMASA"
  },
  {
    "code" : "9249",
    "display" : "NAMASAGA"
  },
  {
    "code" : "9279",
    "display" : "NAMASAGA"
  },
  {
    "code" : "9567",
    "display" : "NAMASAGA"
  },
  {
    "code" : "9647",
    "display" : "NAMASAGA"
  },
  {
    "code" : "2022",
    "display" : "NAMASALA"
  },
  {
    "code" : "8949",
    "display" : "NAMASASA"
  },
  {
    "code" : "9137",
    "display" : "NAMASASA"
  },
  {
    "code" : "11684",
    "display" : "NAMASI"
  },
  {
    "code" : "3767",
    "display" : "NAMASI"
  },
  {
    "code" : "4471",
    "display" : "NAMASI"
  },
  {
    "code" : "5743",
    "display" : "NAMASI"
  },
  {
    "code" : "5924",
    "display" : "NAMASI"
  },
  {
    "code" : "6001",
    "display" : "NAMASI"
  },
  {
    "code" : "6745",
    "display" : "NAMASI"
  },
  {
    "code" : "7013",
    "display" : "NAMASI"
  },
  {
    "code" : "7186",
    "display" : "NAMASI"
  },
  {
    "code" : "912",
    "display" : "NAMASI"
  },
  {
    "code" : "6313",
    "display" : "NAMASI(KAI NAMASI"
  },
  {
    "code" : "6497",
    "display" : "NAMASIDAMU"
  },
  {
    "code" : "9929",
    "display" : "NAMASILECA"
  },
  {
    "code" : "10312",
    "display" : "NAMASILEKA"
  },
  {
    "code" : "9670",
    "display" : "NAMASIMASI"
  },
  {
    "code" : "9847",
    "display" : "NAMASIMASI"
  },
  {
    "code" : "10647",
    "display" : "NAMASIRA"
  },
  {
    "code" : "11084",
    "display" : "NAMASIRA"
  },
  {
    "code" : "4452",
    "display" : "NAMASOKI-I-CAKE"
  },
  {
    "code" : "4449",
    "display" : "NAMASOKI-I-RA"
  },
  {
    "code" : "12823",
    "display" : "NAMASOLI"
  },
  {
    "code" : "1804",
    "display" : "NAMASUSU"
  },
  {
    "code" : "2340",
    "display" : "NAMASUSU"
  },
  {
    "code" : "6299",
    "display" : "NAMASUSU"
  },
  {
    "code" : "1370",
    "display" : "NAMATA"
  },
  {
    "code" : "4324",
    "display" : "NAMATA"
  },
  {
    "code" : "4539",
    "display" : "NAMATA"
  },
  {
    "code" : "4618",
    "display" : "NAMATA"
  },
  {
    "code" : "4645",
    "display" : "NAMATA"
  },
  {
    "code" : "4771",
    "display" : "NAMATA"
  },
  {
    "code" : "5754",
    "display" : "NAMATA"
  },
  {
    "code" : "12621",
    "display" : "NAMATABALEI"
  },
  {
    "code" : "546",
    "display" : "NAMATABUCO"
  },
  {
    "code" : "1453",
    "display" : "NAMATADAMU"
  },
  {
    "code" : "4959",
    "display" : "NAMATADOGO"
  },
  {
    "code" : "7313",
    "display" : "NAMATADOWA"
  },
  {
    "code" : "9901",
    "display" : "NAMATAGAI"
  },
  {
    "code" : "1573",
    "display" : "NAMATAKALE"
  },
  {
    "code" : "2930",
    "display" : "NAMATAKARO"
  },
  {
    "code" : "9258",
    "display" : "NAMATAKILAWA"
  },
  {
    "code" : "83",
    "display" : "NAMATAKORIRI"
  },
  {
    "code" : "11156",
    "display" : "NAMATAKULA"
  },
  {
    "code" : "10178",
    "display" : "NAMATALEVELEVE"
  },
  {
    "code" : "2899",
    "display" : "NAMATALOA"
  },
  {
    "code" : "9225",
    "display" : "NAMATALUBA"
  },
  {
    "code" : "9582",
    "display" : "NAMATALUBA"
  },
  {
    "code" : "5501",
    "display" : "NAMATAMATA"
  },
  {
    "code" : "5092",
    "display" : "NAMATAMATAWALE"
  },
  {
    "code" : "5116",
    "display" : "NAMATAMATAWALE"
  },
  {
    "code" : "11515",
    "display" : "NAMATANADONU"
  },
  {
    "code" : "7859",
    "display" : "NAMATANICARACARA"
  },
  {
    "code" : "7870",
    "display" : "NAMATANICARACARA"
  },
  {
    "code" : "6972",
    "display" : "NAMATANICIRICIRI"
  },
  {
    "code" : "7694",
    "display" : "NAMATANICIRICIRI"
  },
  {
    "code" : "5478",
    "display" : "NAMATANIDUBA"
  },
  {
    "code" : "4570",
    "display" : "NAMATANIIKA"
  },
  {
    "code" : "7555",
    "display" : "NAMATANIMOTO"
  },
  {
    "code" : "6957",
    "display" : "NAMATANIQAVI"
  },
  {
    "code" : "7590",
    "display" : "NAMATANIQAVI"
  },
  {
    "code" : "8095",
    "display" : "NAMATANIQAVI"
  },
  {
    "code" : "12501",
    "display" : "NAMATANISA"
  },
  {
    "code" : "12348",
    "display" : "NAMATANITA"
  },
  {
    "code" : "7871",
    "display" : "NAMATANITAQALA"
  },
  {
    "code" : "5473",
    "display" : "NAMATANITUBA"
  },
  {
    "code" : "7912",
    "display" : "NAMATANITUBA"
  },
  {
    "code" : "6983",
    "display" : "NAMATANIVERE"
  },
  {
    "code" : "12704",
    "display" : "NAMATANIVUGA"
  },
  {
    "code" : "3250",
    "display" : "NAMATARI"
  },
  {
    "code" : "6936",
    "display" : "NAMATASIVARO"
  },
  {
    "code" : "1304",
    "display" : "NAMATAUVATU"
  },
  {
    "code" : "1861",
    "display" : "NAMATAUVATU"
  },
  {
    "code" : "2706",
    "display" : "NAMATAVU"
  },
  {
    "code" : "7779",
    "display" : "NAMATAVURAI"
  },
  {
    "code" : "7553",
    "display" : "NAMATAWAITIKAI"
  },
  {
    "code" : "989",
    "display" : "NAMATAYA"
  },
  {
    "code" : "8846",
    "display" : "NAMATEMATE"
  },
  {
    "code" : "262",
    "display" : "NAMATENI"
  },
  {
    "code" : "3856",
    "display" : "NAMATI"
  },
  {
    "code" : "6874",
    "display" : "NAMATILA"
  },
  {
    "code" : "2466",
    "display" : "NAMATIU"
  },
  {
    "code" : "3353",
    "display" : "NAMATIU"
  },
  {
    "code" : "3700",
    "display" : "NAMATIU"
  },
  {
    "code" : "1085",
    "display" : "NAMATOKA"
  },
  {
    "code" : "11803",
    "display" : "NAMATOMATA"
  },
  {
    "code" : "744",
    "display" : "NAMATUA"
  },
  {
    "code" : "8751",
    "display" : "NAMATUA"
  },
  {
    "code" : "681",
    "display" : "NAMATUKU"
  },
  {
    "code" : "9277",
    "display" : "NAMAVA"
  },
  {
    "code" : "2119",
    "display" : "NAMAWA"
  },
  {
    "code" : "8573",
    "display" : "NAMAWESILA"
  },
  {
    "code" : "9803",
    "display" : "NAMAYA"
  },
  {
    "code" : "12885",
    "display" : "NAME"
  },
  {
    "code" : "6273",
    "display" : "NAME NOT KNOWN"
  },
  {
    "code" : "6315",
    "display" : "NAME NOT KNOWN"
  },
  {
    "code" : "6355",
    "display" : "NAME NOT KNOWN"
  },
  {
    "code" : "6454",
    "display" : "NAME NOT KNOWN"
  },
  {
    "code" : "6458",
    "display" : "NAME NOT KNOWN"
  },
  {
    "code" : "6488",
    "display" : "NAME NOT KNOWN"
  },
  {
    "code" : "6490",
    "display" : "NAME NOT KNOWN"
  },
  {
    "code" : "6554",
    "display" : "NAME NOT KNOWN"
  },
  {
    "code" : "6359",
    "display" : "NAME NOT KNOWN(KAI VATUROVA)"
  },
  {
    "code" : "12606",
    "display" : "NAMEDAMU"
  },
  {
    "code" : "7787",
    "display" : "NAMEDAMU"
  },
  {
    "code" : "8547",
    "display" : "NAMEDRE"
  },
  {
    "code" : "2595",
    "display" : "NAMEDRO"
  },
  {
    "code" : "9826",
    "display" : "NAMEGAI"
  },
  {
    "code" : "2255",
    "display" : "NAMELOBU"
  },
  {
    "code" : "7844",
    "display" : "NAMEMENA"
  },
  {
    "code" : "10841",
    "display" : "NAMENA"
  },
  {
    "code" : "12441",
    "display" : "NAMENA"
  },
  {
    "code" : "4286",
    "display" : "NAMENA"
  },
  {
    "code" : "4894",
    "display" : "NAMENA"
  },
  {
    "code" : "5450",
    "display" : "NAMENA"
  },
  {
    "code" : "6050",
    "display" : "NAMENA"
  },
  {
    "code" : "1547",
    "display" : "NAMENAWAI"
  },
  {
    "code" : "6431",
    "display" : "NAMENI"
  },
  {
    "code" : "2322",
    "display" : "NAMERAU"
  },
  {
    "code" : "11825",
    "display" : "NAMEREMERE"
  },
  {
    "code" : "2121",
    "display" : "NAMESA"
  },
  {
    "code" : "5925",
    "display" : "NAMIDRAMATA"
  },
  {
    "code" : "1047",
    "display" : "NAMIKAWA"
  },
  {
    "code" : "1564",
    "display" : "NAMILAMADRAI(KAI WAI)"
  },
  {
    "code" : "1366",
    "display" : "NAMILAMILA"
  },
  {
    "code" : "12843",
    "display" : "NAMILAU"
  },
  {
    "code" : "1258",
    "display" : "NAMIQA"
  },
  {
    "code" : "9633",
    "display" : "NAMIQA"
  },
  {
    "code" : "9723",
    "display" : "NAMIQA"
  },
  {
    "code" : "5422",
    "display" : "NAMIRA"
  },
  {
    "code" : "12298",
    "display" : "NAMIRIMIRI"
  },
  {
    "code" : "12312",
    "display" : "NAMIRIMIRI"
  },
  {
    "code" : "12346",
    "display" : "NAMIRIMIRI"
  },
  {
    "code" : "6982",
    "display" : "NAMISIMISI"
  },
  {
    "code" : "12229",
    "display" : "NAMOA"
  },
  {
    "code" : "12607",
    "display" : "NAMOA"
  },
  {
    "code" : "5213",
    "display" : "NAMOALA"
  },
  {
    "code" : "6442",
    "display" : "NAMOCELEVA"
  },
  {
    "code" : "535",
    "display" : "NAMOCEMOCE"
  },
  {
    "code" : "10934",
    "display" : "NAMOCI"
  },
  {
    "code" : "1838",
    "display" : "NAMOI"
  },
  {
    "code" : "11045",
    "display" : "NAMOKA"
  },
  {
    "code" : "11520",
    "display" : "NAMOKA"
  },
  {
    "code" : "2214",
    "display" : "NAMOKA"
  },
  {
    "code" : "4895",
    "display" : "NAMOKA"
  },
  {
    "code" : "6294",
    "display" : "NAMOKA"
  },
  {
    "code" : "7076",
    "display" : "NAMOKA"
  },
  {
    "code" : "7569",
    "display" : "NAMOKA"
  },
  {
    "code" : "8483",
    "display" : "NAMOKA"
  },
  {
    "code" : "9486",
    "display" : "NAMOKA"
  },
  {
    "code" : "212",
    "display" : "NAMOKO"
  },
  {
    "code" : "8372",
    "display" : "NAMOKOMAKO"
  },
  {
    "code" : "10307",
    "display" : "NAMOLAU"
  },
  {
    "code" : "4649",
    "display" : "NAMOLAU"
  },
  {
    "code" : "5314",
    "display" : "NAMOLAU"
  },
  {
    "code" : "5871",
    "display" : "NAMOLEVU"
  },
  {
    "code" : "10231",
    "display" : "NAMOLI"
  },
  {
    "code" : "1025",
    "display" : "NAMOLI"
  },
  {
    "code" : "1059",
    "display" : "NAMOLI"
  },
  {
    "code" : "1824",
    "display" : "NAMOLI"
  },
  {
    "code" : "2170",
    "display" : "NAMOLI"
  },
  {
    "code" : "3007",
    "display" : "NAMOLI"
  },
  {
    "code" : "4162",
    "display" : "NAMOLI"
  },
  {
    "code" : "5095",
    "display" : "NAMOLI"
  },
  {
    "code" : "5848",
    "display" : "NAMOLI"
  },
  {
    "code" : "9658",
    "display" : "NAMOLI"
  },
  {
    "code" : "10010",
    "display" : "NAMOLIBALE"
  },
  {
    "code" : "6703",
    "display" : "NAMOLICAKE"
  },
  {
    "code" : "505",
    "display" : "NAMOLIDA"
  },
  {
    "code" : "7219",
    "display" : "NAMOLIKURU"
  },
  {
    "code" : "9495",
    "display" : "NAMOLILAULAU"
  },
  {
    "code" : "8220",
    "display" : "NAMOLILEVU"
  },
  {
    "code" : "8533",
    "display" : "NAMOLILEVU"
  },
  {
    "code" : "873",
    "display" : "NAMOLILEVU"
  },
  {
    "code" : "6704",
    "display" : "NAMOLIRA"
  },
  {
    "code" : "5198",
    "display" : "NAMOLISAWANA"
  },
  {
    "code" : "3193",
    "display" : "NAMOLIVERE"
  },
  {
    "code" : "9133",
    "display" : "NAMOLIYAMA"
  },
  {
    "code" : "4041",
    "display" : "NAMOLUTU"
  },
  {
    "code" : "10579",
    "display" : "NAMOMONI"
  },
  {
    "code" : "10692",
    "display" : "NAMOMONI"
  },
  {
    "code" : "12083",
    "display" : "NAMOMONI"
  },
  {
    "code" : "11888",
    "display" : "NAMOMORAKA"
  },
  {
    "code" : "1155",
    "display" : "NAMONA"
  },
  {
    "code" : "2947",
    "display" : "NAMONI"
  },
  {
    "code" : "1010",
    "display" : "NAMONO"
  },
  {
    "code" : "1016",
    "display" : "NAMONO"
  },
  {
    "code" : "3028",
    "display" : "NAMONO"
  },
  {
    "code" : "852",
    "display" : "NAMORITI"
  },
  {
    "code" : "917",
    "display" : "NAMOROMORO"
  },
  {
    "code" : "6929",
    "display" : "NAMOSI"
  },
  {
    "code" : "7890",
    "display" : "NAMOSI"
  },
  {
    "code" : "7622",
    "display" : "NAMOSIDI"
  },
  {
    "code" : "2981",
    "display" : "NAMOSINIBATI"
  },
  {
    "code" : "12423",
    "display" : "NAMOTO"
  },
  {
    "code" : "1996",
    "display" : "NAMOTO"
  },
  {
    "code" : "7848",
    "display" : "NAMOTO"
  },
  {
    "code" : "9030",
    "display" : "NAMOTO"
  },
  {
    "code" : "12877",
    "display" : "NAMOTO(EXTINCT)"
  },
  {
    "code" : "6651",
    "display" : "NAMOTOCAU"
  },
  {
    "code" : "9869",
    "display" : "NAMOTOI"
  },
  {
    "code" : "7321",
    "display" : "NAMOTOIBANI"
  },
  {
    "code" : "12403",
    "display" : "NAMOTOISUI"
  },
  {
    "code" : "10800",
    "display" : "NAMOTU"
  },
  {
    "code" : "3968",
    "display" : "NAMOTU"
  },
  {
    "code" : "4908",
    "display" : "NAMOTU"
  },
  {
    "code" : "6243",
    "display" : "NAMOTUAGA"
  },
  {
    "code" : "8729",
    "display" : "NAMOTUKILAYA"
  },
  {
    "code" : "8150",
    "display" : "NAMOTULEVU"
  },
  {
    "code" : "997",
    "display" : "NAMOTULEVU"
  },
  {
    "code" : "12541",
    "display" : "NAMOTUNIDUBA"
  },
  {
    "code" : "12948",
    "display" : "NAMOTUTU"
  },
  {
    "code" : "2970",
    "display" : "NAMOUMOU"
  },
  {
    "code" : "6950",
    "display" : "NAMOUVULA"
  },
  {
    "code" : "5682",
    "display" : "NAMOVI"
  },
  {
    "code" : "7957",
    "display" : "NAMOWA"
  },
  {
    "code" : "7820",
    "display" : "NAMUAKIVEI"
  },
  {
    "code" : "12303",
    "display" : "NAMUAMUA"
  },
  {
    "code" : "5601",
    "display" : "NAMUAMUA"
  },
  {
    "code" : "10938",
    "display" : "NAMUANA"
  },
  {
    "code" : "12434",
    "display" : "NAMUANA"
  },
  {
    "code" : "12503",
    "display" : "NAMUANA"
  },
  {
    "code" : "12716",
    "display" : "NAMUANA"
  },
  {
    "code" : "7166",
    "display" : "NAMUANA"
  },
  {
    "code" : "9396",
    "display" : "NAMUANA"
  },
  {
    "code" : "9557",
    "display" : "NAMUANA"
  },
  {
    "code" : "9607",
    "display" : "NAMUANA"
  },
  {
    "code" : "7322",
    "display" : "NAMUANADUA"
  },
  {
    "code" : "6111",
    "display" : "NAMUANAICOLO"
  },
  {
    "code" : "1669",
    "display" : "NAMUANI"
  },
  {
    "code" : "2548",
    "display" : "NAMUANI"
  },
  {
    "code" : "2909",
    "display" : "NAMUANI"
  },
  {
    "code" : "4670",
    "display" : "NAMUANI"
  },
  {
    "code" : "5637",
    "display" : "NAMUANI"
  },
  {
    "code" : "9160",
    "display" : "NAMUATABU"
  },
  {
    "code" : "3117",
    "display" : "NAMUATAITAI"
  },
  {
    "code" : "8393",
    "display" : "NAMUAWAQA"
  },
  {
    "code" : "8520",
    "display" : "NAMUDU"
  },
  {
    "code" : "10634",
    "display" : "NAMUKA"
  },
  {
    "code" : "12030",
    "display" : "NAMUKA"
  },
  {
    "code" : "5966",
    "display" : "NAMUKA"
  },
  {
    "code" : "6919",
    "display" : "NAMUKA"
  },
  {
    "code" : "5160",
    "display" : "NAMULO"
  },
  {
    "code" : "2069",
    "display" : "NAMULOMULO"
  },
  {
    "code" : "2664",
    "display" : "NAMULOMULO"
  },
  {
    "code" : "5096",
    "display" : "NAMULOMULO"
  },
  {
    "code" : "10657",
    "display" : "NAMUMU"
  },
  {
    "code" : "3946",
    "display" : "NAMUMU"
  },
  {
    "code" : "12175",
    "display" : "NAMUMUSARA"
  },
  {
    "code" : "5684",
    "display" : "NAMUMUSARA"
  },
  {
    "code" : "3566",
    "display" : "NAMUNA"
  },
  {
    "code" : "3102",
    "display" : "NAMUNAWAI"
  },
  {
    "code" : "9473",
    "display" : "NAMURE"
  },
  {
    "code" : "1811",
    "display" : "NAMUREKA"
  },
  {
    "code" : "7410",
    "display" : "NAMUREMURETALE"
  },
  {
    "code" : "12644",
    "display" : "NAMURIBA"
  },
  {
    "code" : "10797",
    "display" : "NAMURIMURI"
  },
  {
    "code" : "9013",
    "display" : "NAMURITUBALEVU"
  },
  {
    "code" : "9028",
    "display" : "NAMURITUBALEVU"
  },
  {
    "code" : "2325",
    "display" : "NANANU"
  },
  {
    "code" : "1631",
    "display" : "NANENE"
  },
  {
    "code" : "1613",
    "display" : "NANIDO"
  },
  {
    "code" : "9083",
    "display" : "NANIMA"
  },
  {
    "code" : "11936",
    "display" : "NANINISAU"
  },
  {
    "code" : "9127",
    "display" : "NANINOTU"
  },
  {
    "code" : "11640",
    "display" : "NANIQIVA"
  },
  {
    "code" : "10354",
    "display" : "NANIU"
  },
  {
    "code" : "2731",
    "display" : "NANIU"
  },
  {
    "code" : "3648",
    "display" : "NANIU"
  },
  {
    "code" : "6590",
    "display" : "NANIU"
  },
  {
    "code" : "8351",
    "display" : "NANIUBILO"
  },
  {
    "code" : "4884",
    "display" : "NANIUBOILA"
  },
  {
    "code" : "8352",
    "display" : "NANIUKALELE"
  },
  {
    "code" : "7789",
    "display" : "NANIUSA"
  },
  {
    "code" : "7804",
    "display" : "NANIUTU"
  },
  {
    "code" : "9482",
    "display" : "NANIUTU"
  },
  {
    "code" : "5872",
    "display" : "NANIVUDA"
  },
  {
    "code" : "8850",
    "display" : "NANOKO"
  },
  {
    "code" : "10700",
    "display" : "NANOKONOKO"
  },
  {
    "code" : "10750",
    "display" : "NANOKONOKO"
  },
  {
    "code" : "12913",
    "display" : "NANOKONOKO"
  },
  {
    "code" : "6980",
    "display" : "NANOKONOKO"
  },
  {
    "code" : "1731",
    "display" : "NANONO"
  },
  {
    "code" : "1739",
    "display" : "NANONO"
  },
  {
    "code" : "1771",
    "display" : "NANONO"
  },
  {
    "code" : "12043",
    "display" : "NANUCA"
  },
  {
    "code" : "1156",
    "display" : "NANUKU"
  },
  {
    "code" : "12894",
    "display" : "NANUKU"
  },
  {
    "code" : "4448",
    "display" : "NANUKU"
  },
  {
    "code" : "471",
    "display" : "NANUKU"
  },
  {
    "code" : "6482",
    "display" : "NANUKU"
  },
  {
    "code" : "6583",
    "display" : "NANUKU"
  },
  {
    "code" : "6901",
    "display" : "NANUKU"
  },
  {
    "code" : "7474",
    "display" : "NANUKU"
  },
  {
    "code" : "7877",
    "display" : "NANUKU"
  },
  {
    "code" : "913",
    "display" : "NANUKU"
  },
  {
    "code" : "9424",
    "display" : "NANUKU"
  },
  {
    "code" : "2086",
    "display" : "NANUKULOA"
  },
  {
    "code" : "5810",
    "display" : "NANUKUNAWA"
  },
  {
    "code" : "9432",
    "display" : "NANUKUNUKU"
  },
  {
    "code" : "11947",
    "display" : "NANUKURUA"
  },
  {
    "code" : "2062",
    "display" : "NANUKURUA"
  },
  {
    "code" : "8614",
    "display" : "NANUKUTABUA"
  },
  {
    "code" : "10957",
    "display" : "NANUME"
  },
  {
    "code" : "10031",
    "display" : "NANUQA"
  },
  {
    "code" : "6991",
    "display" : "NANUQA"
  },
  {
    "code" : "11165",
    "display" : "NANUYA"
  },
  {
    "code" : "7997",
    "display" : "NANUYA"
  },
  {
    "code" : "198",
    "display" : "NANUYAMAI"
  },
  {
    "code" : "11744",
    "display" : "NAO"
  },
  {
    "code" : "2029",
    "display" : "NAOCOBOKOLA"
  },
  {
    "code" : "12020",
    "display" : "NAOCOCAVA"
  },
  {
    "code" : "10860",
    "display" : "NAOCODOGO"
  },
  {
    "code" : "11136",
    "display" : "NAOCODOGO"
  },
  {
    "code" : "11466",
    "display" : "NAOCODOGO"
  },
  {
    "code" : "10371",
    "display" : "NAOCODROSE"
  },
  {
    "code" : "10385",
    "display" : "NAOCODROSE"
  },
  {
    "code" : "10414",
    "display" : "NAOCODROSE"
  },
  {
    "code" : "10431",
    "display" : "NAOCODROSE"
  },
  {
    "code" : "10445",
    "display" : "NAOCODROSE"
  },
  {
    "code" : "5463",
    "display" : "NAOCODUGU"
  },
  {
    "code" : "10549",
    "display" : "NAOCOIVALU"
  },
  {
    "code" : "7144",
    "display" : "NAOCOIVALU"
  },
  {
    "code" : "8307",
    "display" : "NAOCOIVI"
  },
  {
    "code" : "6917",
    "display" : "NAOCOKAVIKA"
  },
  {
    "code" : "7015",
    "display" : "NAOCOKAVIKA"
  },
  {
    "code" : "8057",
    "display" : "NAOCOKAVIKA"
  },
  {
    "code" : "12050",
    "display" : "NAOCOKOLI"
  },
  {
    "code" : "12374",
    "display" : "NAOCOKOLI"
  },
  {
    "code" : "9081",
    "display" : "NAOCOKULA"
  },
  {
    "code" : "12985",
    "display" : "NAOCOMAREVA"
  },
  {
    "code" : "5339",
    "display" : "NAOCOMATANA"
  },
  {
    "code" : "7106",
    "display" : "NAOCOQIO"
  },
  {
    "code" : "412",
    "display" : "NAOCOQO"
  },
  {
    "code" : "347",
    "display" : "NAOCOTABUA"
  },
  {
    "code" : "581",
    "display" : "NAOCOTABUA"
  },
  {
    "code" : "8466",
    "display" : "NAOCOTABUA"
  },
  {
    "code" : "190",
    "display" : "NAOCOTO"
  },
  {
    "code" : "8299",
    "display" : "NAOCOVADRA"
  },
  {
    "code" : "7540",
    "display" : "NAOCOVASILI"
  },
  {
    "code" : "3613",
    "display" : "NAOCOVEIROQO"
  },
  {
    "code" : "10854",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "11420",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "11460",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "11511",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "2126",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "3257",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "4344",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "6222",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "6469",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "6603",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "7431",
    "display" : "NAOCOVONU"
  },
  {
    "code" : "10011",
    "display" : "NAOCOVUAKA"
  },
  {
    "code" : "7461",
    "display" : "NAOCOVUAKA"
  },
  {
    "code" : "6275",
    "display" : "NAOCOWAI"
  },
  {
    "code" : "7331",
    "display" : "NAOCOWAI"
  },
  {
    "code" : "8608",
    "display" : "NAOCOWAI"
  },
  {
    "code" : "6600",
    "display" : "NAODAMU"
  },
  {
    "code" : "6692",
    "display" : "NAODREGAQ"
  },
  {
    "code" : "5581",
    "display" : "NAOKA"
  },
  {
    "code" : "10114",
    "display" : "NAOKO"
  },
  {
    "code" : "11127",
    "display" : "NAOLEYASI"
  },
  {
    "code" : "11179",
    "display" : "NAOLEYASI"
  },
  {
    "code" : "8172",
    "display" : "NAOLEYASI"
  },
  {
    "code" : "12754",
    "display" : "NAOMISI"
  },
  {
    "code" : "9863",
    "display" : "NAOO"
  },
  {
    "code" : "6572",
    "display" : "NAORABE"
  },
  {
    "code" : "1230",
    "display" : "NAORARA"
  },
  {
    "code" : "2013",
    "display" : "NAOREA"
  },
  {
    "code" : "12751",
    "display" : "NAOSOKINAVULA"
  },
  {
    "code" : "7278",
    "display" : "NAOSONISIGA"
  },
  {
    "code" : "118",
    "display" : "NAOTE"
  },
  {
    "code" : "7670",
    "display" : "NAOTE"
  },
  {
    "code" : "6643",
    "display" : "NAOTEKE"
  },
  {
    "code" : "5142",
    "display" : "NAOVAOVA"
  },
  {
    "code" : "8964",
    "display" : "NAOVATU"
  },
  {
    "code" : "2267",
    "display" : "NAPOTU"
  },
  {
    "code" : "2115",
    "display" : "NAPUKA"
  },
  {
    "code" : "1687",
    "display" : "NAQA"
  },
  {
    "code" : "1863",
    "display" : "NAQA"
  },
  {
    "code" : "6555",
    "display" : "NAQAI"
  },
  {
    "code" : "8538",
    "display" : "NAQAILA"
  },
  {
    "code" : "2154",
    "display" : "NAQAIQAI"
  },
  {
    "code" : "2516",
    "display" : "NAQAKEI"
  },
  {
    "code" : "1372",
    "display" : "NAQAKEILAU"
  },
  {
    "code" : "5852",
    "display" : "NAQAKU"
  },
  {
    "code" : "9553",
    "display" : "NAQALADUA"
  },
  {
    "code" : "5273",
    "display" : "NAQALAKA"
  },
  {
    "code" : "4754",
    "display" : "NAQALAU"
  },
  {
    "code" : "9297",
    "display" : "NAQALAUNIA"
  },
  {
    "code" : "10658",
    "display" : "NAQALI"
  },
  {
    "code" : "10942",
    "display" : "NAQALI"
  },
  {
    "code" : "11224",
    "display" : "NAQALI"
  },
  {
    "code" : "11260",
    "display" : "NAQALI"
  },
  {
    "code" : "11859",
    "display" : "NAQALI"
  },
  {
    "code" : "6786",
    "display" : "NAQALI"
  },
  {
    "code" : "6979",
    "display" : "NAQALI"
  },
  {
    "code" : "4011",
    "display" : "NAQALIA"
  },
  {
    "code" : "11819",
    "display" : "NAQALIKIBAU"
  },
  {
    "code" : "7069",
    "display" : "NAQALIMODRE"
  },
  {
    "code" : "561",
    "display" : "NAQALIQALICAKE"
  },
  {
    "code" : "7554",
    "display" : "NAQALITA"
  },
  {
    "code" : "252",
    "display" : "NAQALITALA"
  },
  {
    "code" : "4125",
    "display" : "NAQALITOKA"
  },
  {
    "code" : "7276",
    "display" : "NAQALITURAGA"
  },
  {
    "code" : "3437",
    "display" : "NAQALIVANUA"
  },
  {
    "code" : "9953",
    "display" : "NAQALIVEILAU"
  },
  {
    "code" : "1663",
    "display" : "NAQALO"
  },
  {
    "code" : "5950",
    "display" : "NAQALO"
  },
  {
    "code" : "947",
    "display" : "NAQALOMAI"
  },
  {
    "code" : "4222",
    "display" : "NAQALU"
  },
  {
    "code" : "5970",
    "display" : "NAQALULU"
  },
  {
    "code" : "10320",
    "display" : "NAQAMULAGI"
  },
  {
    "code" : "4665",
    "display" : "NAQAMULAGI"
  },
  {
    "code" : "10688",
    "display" : "NAQANIKUKA"
  },
  {
    "code" : "3641",
    "display" : "NAQAQA"
  },
  {
    "code" : "8927",
    "display" : "NAQAQA"
  },
  {
    "code" : "5367",
    "display" : "NAQAQALITA"
  },
  {
    "code" : "11932",
    "display" : "NAQAQAWALE"
  },
  {
    "code" : "10826",
    "display" : "NAQARA"
  },
  {
    "code" : "10987",
    "display" : "NAQARA"
  },
  {
    "code" : "10996",
    "display" : "NAQARA"
  },
  {
    "code" : "11815",
    "display" : "NAQARA"
  },
  {
    "code" : "1331",
    "display" : "NAQARA"
  },
  {
    "code" : "2569",
    "display" : "NAQARA"
  },
  {
    "code" : "4510",
    "display" : "NAQARA"
  },
  {
    "code" : "4577",
    "display" : "NAQARA"
  },
  {
    "code" : "555",
    "display" : "NAQARA"
  },
  {
    "code" : "5947",
    "display" : "NAQARA"
  },
  {
    "code" : "6112",
    "display" : "NAQARA"
  },
  {
    "code" : "6206",
    "display" : "NAQARA"
  },
  {
    "code" : "6341",
    "display" : "NAQARA"
  },
  {
    "code" : "6406",
    "display" : "NAQARA"
  },
  {
    "code" : "6947",
    "display" : "NAQARA"
  },
  {
    "code" : "7134",
    "display" : "NAQARA"
  },
  {
    "code" : "728",
    "display" : "NAQARA"
  },
  {
    "code" : "7450",
    "display" : "NAQARA"
  },
  {
    "code" : "7653",
    "display" : "NAQARA"
  },
  {
    "code" : "7763",
    "display" : "NAQARA"
  },
  {
    "code" : "8073",
    "display" : "NAQARA"
  },
  {
    "code" : "348",
    "display" : "NAQARADAMU"
  },
  {
    "code" : "9511",
    "display" : "NAQARADIGO"
  },
  {
    "code" : "1712",
    "display" : "NAQARAICAKE"
  },
  {
    "code" : "1888",
    "display" : "NAQARAICAKE"
  },
  {
    "code" : "9757",
    "display" : "NAQARAIMACA"
  },
  {
    "code" : "8109",
    "display" : "NAQARAIWAI"
  },
  {
    "code" : "4713",
    "display" : "NAQARAKALOU"
  },
  {
    "code" : "11046",
    "display" : "NAQARAKIRA"
  },
  {
    "code" : "12994",
    "display" : "NAQARAKOKA"
  },
  {
    "code" : "1175",
    "display" : "NAQARAKOSO"
  },
  {
    "code" : "9441",
    "display" : "NAQARALEVU"
  },
  {
    "code" : "11569",
    "display" : "NAQARALISA"
  },
  {
    "code" : "1367",
    "display" : "NAQARANI"
  },
  {
    "code" : "1378",
    "display" : "NAQARANI"
  },
  {
    "code" : "1383",
    "display" : "NAQARANI"
  },
  {
    "code" : "1388",
    "display" : "NAQARANI"
  },
  {
    "code" : "5979",
    "display" : "NAQARANICEVA"
  },
  {
    "code" : "5384",
    "display" : "NAQARANIDUNA"
  },
  {
    "code" : "1445",
    "display" : "NAQARANIIKA"
  },
  {
    "code" : "1733",
    "display" : "NAQARANIIKA"
  },
  {
    "code" : "1741",
    "display" : "NAQARANIIKA"
  },
  {
    "code" : "1774",
    "display" : "NAQARANIIKA"
  },
  {
    "code" : "7203",
    "display" : "NAQARANIKAI"
  },
  {
    "code" : "5385",
    "display" : "NAQARANIKALOU"
  },
  {
    "code" : "5396",
    "display" : "NAQARANIKALOU"
  },
  {
    "code" : "10635",
    "display" : "NAQARANIKUKA"
  },
  {
    "code" : "1568",
    "display" : "NAQARANIKUKA(KAI WAI)"
  },
  {
    "code" : "6906",
    "display" : "NAQARANIKULA"
  },
  {
    "code" : "7167",
    "display" : "NAQARANIKULA"
  },
  {
    "code" : "7676",
    "display" : "NAQARANIKULA"
  },
  {
    "code" : "7683",
    "display" : "NAQARANIKULA"
  },
  {
    "code" : "9214",
    "display" : "NAQARANIKULA"
  },
  {
    "code" : "11614",
    "display" : "NAQARANILESI"
  },
  {
    "code" : "10538",
    "display" : "NAQARANINIU"
  },
  {
    "code" : "191",
    "display" : "NAQARANIQIO"
  },
  {
    "code" : "3096",
    "display" : "NAQARANIQOLI"
  },
  {
    "code" : "5875",
    "display" : "NAQARANIQOLI"
  },
  {
    "code" : "7411",
    "display" : "NAQARANISEUSEU"
  },
  {
    "code" : "10889",
    "display" : "NAQARANITOKALAU"
  },
  {
    "code" : "9368",
    "display" : "NAQARANITU"
  },
  {
    "code" : "355",
    "display" : "NAQARANIVUALIKU"
  },
  {
    "code" : "757",
    "display" : "NAQARANIVUALIKU"
  },
  {
    "code" : "12091",
    "display" : "NAQARAQARA"
  },
  {
    "code" : "2420",
    "display" : "NAQARAQARA"
  },
  {
    "code" : "9643",
    "display" : "NAQARASENICO"
  },
  {
    "code" : "9708",
    "display" : "NAQARASENICO"
  },
  {
    "code" : "9750",
    "display" : "NAQARASENICO"
  },
  {
    "code" : "3156",
    "display" : "NAQARASOMO"
  },
  {
    "code" : "4549",
    "display" : "NAQARATAKALA"
  },
  {
    "code" : "6376",
    "display" : "NAQARATOKA"
  },
  {
    "code" : "6487",
    "display" : "NAQARATURU"
  },
  {
    "code" : "21",
    "display" : "NAQARAVATA"
  },
  {
    "code" : "3113",
    "display" : "NAQARAVATU"
  },
  {
    "code" : "6907",
    "display" : "NAQARAVATU"
  },
  {
    "code" : "4026",
    "display" : "NAQARAVEA"
  },
  {
    "code" : "2260",
    "display" : "NAQARAVI"
  },
  {
    "code" : "4761",
    "display" : "NAQARAVUTU"
  },
  {
    "code" : "11659",
    "display" : "NAQARAWAI"
  },
  {
    "code" : "528",
    "display" : "NAQAROKOSO"
  },
  {
    "code" : "8765",
    "display" : "NAQARU"
  },
  {
    "code" : "7616",
    "display" : "NAQARUA"
  },
  {
    "code" : "49",
    "display" : "NAQASEVAKATINI"
  },
  {
    "code" : "8505",
    "display" : "NAQASEVAKATINI"
  },
  {
    "code" : "2215",
    "display" : "NAQASIA"
  },
  {
    "code" : "10746",
    "display" : "NAQASIMAI"
  },
  {
    "code" : "10914",
    "display" : "NAQASIVATA"
  },
  {
    "code" : "1227",
    "display" : "NAQATA"
  },
  {
    "code" : "66",
    "display" : "NAQATA"
  },
  {
    "code" : "242",
    "display" : "NAQAUCIA"
  },
  {
    "code" : "787",
    "display" : "NAQAUCIA"
  },
  {
    "code" : "11427",
    "display" : "NAQAUKAWALE"
  },
  {
    "code" : "3384",
    "display" : "NAQAUMAI"
  },
  {
    "code" : "9722",
    "display" : "NAQAUMAI"
  },
  {
    "code" : "7208",
    "display" : "NAQAUQAUMOTO"
  },
  {
    "code" : "802",
    "display" : "NAQAVINI"
  },
  {
    "code" : "3163",
    "display" : "NAQAVOTA"
  },
  {
    "code" : "393",
    "display" : "NAQAVU"
  },
  {
    "code" : "8734",
    "display" : "NAQAVULA"
  },
  {
    "code" : "645",
    "display" : "NAQAYA"
  },
  {
    "code" : "8627",
    "display" : "NAQAYAQAYA"
  },
  {
    "code" : "8654",
    "display" : "NAQAYAQAYA"
  },
  {
    "code" : "1422",
    "display" : "NAQE"
  },
  {
    "code" : "1614",
    "display" : "NAQELE"
  },
  {
    "code" : "2368",
    "display" : "NAQELE"
  },
  {
    "code" : "3721",
    "display" : "NAQELE"
  },
  {
    "code" : "6303",
    "display" : "NAQELE"
  },
  {
    "code" : "12300",
    "display" : "NAQELECOLATA"
  },
  {
    "code" : "10185",
    "display" : "NAQELEDAMU"
  },
  {
    "code" : "7812",
    "display" : "NAQELEDAMU"
  },
  {
    "code" : "7866",
    "display" : "NAQELEDAMU"
  },
  {
    "code" : "7529",
    "display" : "NAQELEDAMUDAMU"
  },
  {
    "code" : "12729",
    "display" : "NAQELEDINA"
  },
  {
    "code" : "6935",
    "display" : "NAQELEDINA"
  },
  {
    "code" : "7745",
    "display" : "NAQELEDINA"
  },
  {
    "code" : "7910",
    "display" : "NAQELEDINA"
  },
  {
    "code" : "12386",
    "display" : "NAQELEDRETAKI"
  },
  {
    "code" : "12317",
    "display" : "NAQELEDREU"
  },
  {
    "code" : "12738",
    "display" : "NAQELEICOLO"
  },
  {
    "code" : "12739",
    "display" : "NAQELEIRA"
  },
  {
    "code" : "10002",
    "display" : "NAQELEKANIA"
  },
  {
    "code" : "7951",
    "display" : "NAQELEKAUTIA"
  },
  {
    "code" : "7969",
    "display" : "NAQELEKAUTIA"
  },
  {
    "code" : "7976",
    "display" : "NAQELEKAUTIA"
  },
  {
    "code" : "8025",
    "display" : "NAQELEKAUTIA"
  },
  {
    "code" : "8071",
    "display" : "NAQELEKAUTIA"
  },
  {
    "code" : "8088",
    "display" : "NAQELEKAUTIA"
  },
  {
    "code" : "8532",
    "display" : "NAQELEKUGA"
  },
  {
    "code" : "12362",
    "display" : "NAQELEKULA"
  },
  {
    "code" : "6077",
    "display" : "NAQELEKULA"
  },
  {
    "code" : "8839",
    "display" : "NAQELEKURU"
  },
  {
    "code" : "9789",
    "display" : "NAQELEKURU"
  },
  {
    "code" : "12275",
    "display" : "NAQELEKURUKURU"
  },
  {
    "code" : "5607",
    "display" : "NAQELERAGIA"
  },
  {
    "code" : "960",
    "display" : "NAQELERAVU"
  },
  {
    "code" : "7487",
    "display" : "NAQELESOCAKE"
  },
  {
    "code" : "8969",
    "display" : "NAQELETAMA"
  },
  {
    "code" : "7914",
    "display" : "NAQELEUSA"
  },
  {
    "code" : "9446",
    "display" : "NAQELEUSA"
  },
  {
    "code" : "7756",
    "display" : "NAQELEVINIVINI"
  },
  {
    "code" : "10269",
    "display" : "NAQELEVU"
  },
  {
    "code" : "10298",
    "display" : "NAQELEYABIA"
  },
  {
    "code" : "1216",
    "display" : "NAQERA"
  },
  {
    "code" : "5143",
    "display" : "NAQERASUI"
  },
  {
    "code" : "3216",
    "display" : "NAQERE"
  },
  {
    "code" : "909",
    "display" : "NAQERE"
  },
  {
    "code" : "9604",
    "display" : "NAQERE"
  },
  {
    "code" : "9764",
    "display" : "NAQERE"
  },
  {
    "code" : "9885",
    "display" : "NAQERE"
  },
  {
    "code" : "3714",
    "display" : "NAQEREICAKE"
  },
  {
    "code" : "3716",
    "display" : "NAQEREIRA"
  },
  {
    "code" : "7631",
    "display" : "NAQERELEVU"
  },
  {
    "code" : "11901",
    "display" : "NAQEREQERE"
  },
  {
    "code" : "3593",
    "display" : "NAQEREQERE"
  },
  {
    "code" : "7509",
    "display" : "NAQEREQERE"
  },
  {
    "code" : "9468",
    "display" : "NAQEREQERE"
  },
  {
    "code" : "9751",
    "display" : "NAQEREQERE"
  },
  {
    "code" : "9244",
    "display" : "NAQERETERA"
  },
  {
    "code" : "11072",
    "display" : "NAQEREWALE"
  },
  {
    "code" : "6961",
    "display" : "NAQEREWALE"
  },
  {
    "code" : "378",
    "display" : "NAQEVOLI"
  },
  {
    "code" : "12655",
    "display" : "NAQIA"
  },
  {
    "code" : "9312",
    "display" : "NAQIA"
  },
  {
    "code" : "1713",
    "display" : "NAQILAI"
  },
  {
    "code" : "1825",
    "display" : "NAQILAI"
  },
  {
    "code" : "1889",
    "display" : "NAQILAI"
  },
  {
    "code" : "12882",
    "display" : "NAQILAITIA"
  },
  {
    "code" : "9833",
    "display" : "NAQILAQILA"
  },
  {
    "code" : "1275",
    "display" : "NAQILI"
  },
  {
    "code" : "6007",
    "display" : "NAQILONIGA"
  },
  {
    "code" : "188",
    "display" : "NAQILOVATU"
  },
  {
    "code" : "5248",
    "display" : "NAQIQI"
  },
  {
    "code" : "7743",
    "display" : "NAQIRIA"
  },
  {
    "code" : "1507",
    "display" : "NAQIRIQIRINILALI"
  },
  {
    "code" : "1531",
    "display" : "NAQIRIQIRINILALI"
  },
  {
    "code" : "11848",
    "display" : "NAQISIQISI"
  },
  {
    "code" : "6223",
    "display" : "NAQIWA"
  },
  {
    "code" : "2506",
    "display" : "NAQIWADAMU"
  },
  {
    "code" : "5791",
    "display" : "NAQIWADAMU"
  },
  {
    "code" : "6530",
    "display" : "NAQIWADAMU"
  },
  {
    "code" : "948",
    "display" : "NAQO"
  },
  {
    "code" : "10655",
    "display" : "NAQOLITOKA"
  },
  {
    "code" : "1317",
    "display" : "NAQOLOKOTILIVA"
  },
  {
    "code" : "1335",
    "display" : "NAQOLOKOTILIVA"
  },
  {
    "code" : "3771",
    "display" : "NAQOLOTINI"
  },
  {
    "code" : "5470",
    "display" : "NAQOLOWALU"
  },
  {
    "code" : "5542",
    "display" : "NAQOLOWALU"
  },
  {
    "code" : "9047",
    "display" : "NAQONIA"
  },
  {
    "code" : "5208",
    "display" : "NAQORI"
  },
  {
    "code" : "2388",
    "display" : "NAQORIYA"
  },
  {
    "code" : "2101",
    "display" : "NAQORO"
  },
  {
    "code" : "4563",
    "display" : "NAQOROI"
  },
  {
    "code" : "8134",
    "display" : "NAQOROQOROVAKATINI"
  },
  {
    "code" : "10763",
    "display" : "NAQOROVAKARUA"
  },
  {
    "code" : "611",
    "display" : "NAQOROVAKARUA"
  },
  {
    "code" : "8361",
    "display" : "NAQOROVAKARUA"
  },
  {
    "code" : "8650",
    "display" : "NAQOROWALE"
  },
  {
    "code" : "6262",
    "display" : "NAQOVA"
  },
  {
    "code" : "10026",
    "display" : "NAQOVOUVOU"
  },
  {
    "code" : "11129",
    "display" : "NAQOVU"
  },
  {
    "code" : "9018",
    "display" : "NAQOVUQOVU"
  },
  {
    "code" : "9928",
    "display" : "NAQOWA"
  },
  {
    "code" : "11050",
    "display" : "NAQUMU"
  },
  {
    "code" : "11295",
    "display" : "NAQUMU"
  },
  {
    "code" : "2596",
    "display" : "NAQUMUYAGA"
  },
  {
    "code" : "7210",
    "display" : "NAQURUTABUA"
  },
  {
    "code" : "443",
    "display" : "NAQUTOYARAYARA"
  },
  {
    "code" : "11896",
    "display" : "NAQUVA"
  },
  {
    "code" : "135",
    "display" : "NARABARABA"
  },
  {
    "code" : "222",
    "display" : "NARABARABA"
  },
  {
    "code" : "11463",
    "display" : "NARABETA"
  },
  {
    "code" : "9232",
    "display" : "NARABO"
  },
  {
    "code" : "6347",
    "display" : "NARAGA"
  },
  {
    "code" : "1002",
    "display" : "NARAI"
  },
  {
    "code" : "10656",
    "display" : "NARAI"
  },
  {
    "code" : "6989",
    "display" : "NARAICEGAUNA"
  },
  {
    "code" : "10680",
    "display" : "NARAIDEI"
  },
  {
    "code" : "4663",
    "display" : "NARAIKILAGI"
  },
  {
    "code" : "10090",
    "display" : "NARAILOTO"
  },
  {
    "code" : "11606",
    "display" : "NARAIRAIVANUA"
  },
  {
    "code" : "11616",
    "display" : "NARAIRAIVANUA"
  },
  {
    "code" : "4640",
    "display" : "NARAISEKE"
  },
  {
    "code" : "10849",
    "display" : "NARAIWAQA"
  },
  {
    "code" : "2860",
    "display" : "NARAIWAQA"
  },
  {
    "code" : "11121",
    "display" : "NARAIYAWA"
  },
  {
    "code" : "7649",
    "display" : "NARAIYAWA"
  },
  {
    "code" : "7823",
    "display" : "NARAIYAWA"
  },
  {
    "code" : "8074",
    "display" : "NARAIYAWA"
  },
  {
    "code" : "8183",
    "display" : "NARAIYAWA"
  },
  {
    "code" : "8811",
    "display" : "NARAIYAWA"
  },
  {
    "code" : "8824",
    "display" : "NARAIYAWA"
  },
  {
    "code" : "11128",
    "display" : "NARAKURA"
  },
  {
    "code" : "10056",
    "display" : "NARANI"
  },
  {
    "code" : "9586",
    "display" : "NARAQARAQA"
  },
  {
    "code" : "2310",
    "display" : "NARARA"
  },
  {
    "code" : "4176",
    "display" : "NARARA"
  },
  {
    "code" : "8373",
    "display" : "NARARA"
  },
  {
    "code" : "8973",
    "display" : "NARARA"
  },
  {
    "code" : "9430",
    "display" : "NARARABOTI"
  },
  {
    "code" : "6537",
    "display" : "NARARAGA"
  },
  {
    "code" : "5981",
    "display" : "NARARAKETE"
  },
  {
    "code" : "9219",
    "display" : "NARARALEKA"
  },
  {
    "code" : "9944",
    "display" : "NARARALEKA"
  },
  {
    "code" : "10676",
    "display" : "NARARANIMASI"
  },
  {
    "code" : "10333",
    "display" : "NARARANIVIA"
  },
  {
    "code" : "7246",
    "display" : "NARARARUA"
  },
  {
    "code" : "10847",
    "display" : "NARARASIGA"
  },
  {
    "code" : "6866",
    "display" : "NARARATABUA"
  },
  {
    "code" : "7695",
    "display" : "NARARATABUA"
  },
  {
    "code" : "6889",
    "display" : "NARARATUBUA"
  },
  {
    "code" : "9406",
    "display" : "NARARAVOU"
  },
  {
    "code" : "2036",
    "display" : "NARARAWAI"
  },
  {
    "code" : "840",
    "display" : "NARATA"
  },
  {
    "code" : "11755",
    "display" : "NARAU"
  },
  {
    "code" : "3471",
    "display" : "NARAU"
  },
  {
    "code" : "3628",
    "display" : "NARAU"
  },
  {
    "code" : "2837",
    "display" : "NARAUCO"
  },
  {
    "code" : "5776",
    "display" : "NARAUDAMU"
  },
  {
    "code" : "3170",
    "display" : "NARAULOWA"
  },
  {
    "code" : "1503",
    "display" : "NARAUTUKI"
  },
  {
    "code" : "1529",
    "display" : "NARAUTUKI"
  },
  {
    "code" : "1839",
    "display" : "NARAVI"
  },
  {
    "code" : "3032",
    "display" : "NARAVI"
  },
  {
    "code" : "3169",
    "display" : "NARAVI"
  },
  {
    "code" : "6579",
    "display" : "NARAVI"
  },
  {
    "code" : "6668",
    "display" : "NARAVI"
  },
  {
    "code" : "11212",
    "display" : "NARAVICAKE"
  },
  {
    "code" : "11249",
    "display" : "NARAVICAKE"
  },
  {
    "code" : "11284",
    "display" : "NARAVICAKE"
  },
  {
    "code" : "11290",
    "display" : "NARAVICAKE"
  },
  {
    "code" : "6040",
    "display" : "NARAVIMACA"
  },
  {
    "code" : "12871",
    "display" : "NARAVIRAVI"
  },
  {
    "code" : "7940",
    "display" : "NARAVIRAVI"
  },
  {
    "code" : "286",
    "display" : "NARAVIYAWA"
  },
  {
    "code" : "342",
    "display" : "NARAVIYAWA"
  },
  {
    "code" : "481",
    "display" : "NARAVIYAWA"
  },
  {
    "code" : "2536",
    "display" : "NARAVU"
  },
  {
    "code" : "1454",
    "display" : "NARAVUKA"
  },
  {
    "code" : "1755",
    "display" : "NARAVUKA"
  },
  {
    "code" : "1761",
    "display" : "NARAVUKA"
  },
  {
    "code" : "1767",
    "display" : "NARAVUKA"
  },
  {
    "code" : "3887",
    "display" : "NARAWA"
  },
  {
    "code" : "10618",
    "display" : "NAREACOKO"
  },
  {
    "code" : "6948",
    "display" : "NAREBA"
  },
  {
    "code" : "7945",
    "display" : "NAREBA"
  },
  {
    "code" : "8528",
    "display" : "NAREBA"
  },
  {
    "code" : "11485",
    "display" : "NAREBEI"
  },
  {
    "code" : "2163",
    "display" : "NAREBU"
  },
  {
    "code" : "2879",
    "display" : "NAREBU"
  },
  {
    "code" : "6352",
    "display" : "NAREMATA"
  },
  {
    "code" : "7400",
    "display" : "NAREREGA"
  },
  {
    "code" : "9859",
    "display" : "NAREUTAKIA"
  },
  {
    "code" : "10018",
    "display" : "NAREUTOKA"
  },
  {
    "code" : "12656",
    "display" : "NAREUTOKA"
  },
  {
    "code" : "7256",
    "display" : "NAREVA"
  },
  {
    "code" : "1554",
    "display" : "NAREVULA"
  },
  {
    "code" : "11090",
    "display" : "NAREWA"
  },
  {
    "code" : "11718",
    "display" : "NAREWA"
  },
  {
    "code" : "1405",
    "display" : "NAREWA"
  },
  {
    "code" : "2216",
    "display" : "NAREWA"
  },
  {
    "code" : "2513",
    "display" : "NAREWA"
  },
  {
    "code" : "3903",
    "display" : "NAREWA"
  },
  {
    "code" : "4139",
    "display" : "NAREWA"
  },
  {
    "code" : "4599",
    "display" : "NAREWA"
  },
  {
    "code" : "5886",
    "display" : "NAREWA"
  },
  {
    "code" : "6198",
    "display" : "NAREWA"
  },
  {
    "code" : "8785",
    "display" : "NAREWA"
  },
  {
    "code" : "933",
    "display" : "NAREWA"
  },
  {
    "code" : "9912",
    "display" : "NAREWADAI"
  },
  {
    "code" : "5760",
    "display" : "NAREYAWA"
  },
  {
    "code" : "8151",
    "display" : "NARIA"
  },
  {
    "code" : "11111",
    "display" : "NARIKOSO"
  },
  {
    "code" : "1702",
    "display" : "NARIKOSO"
  },
  {
    "code" : "1878",
    "display" : "NARIKOSO"
  },
  {
    "code" : "3631",
    "display" : "NARIKOSO"
  },
  {
    "code" : "3849",
    "display" : "NARIKOSO"
  },
  {
    "code" : "3910",
    "display" : "NARIKOSO"
  },
  {
    "code" : "4375",
    "display" : "NARIKOSO"
  },
  {
    "code" : "7319",
    "display" : "NARIMATE"
  },
  {
    "code" : "7452",
    "display" : "NARIMATE"
  },
  {
    "code" : "9289",
    "display" : "NARIQA"
  },
  {
    "code" : "5380",
    "display" : "NARIRI"
  },
  {
    "code" : "6881",
    "display" : "NARIVARIVA"
  },
  {
    "code" : "3237",
    "display" : "NARIVULA"
  },
  {
    "code" : "10127",
    "display" : "NARO"
  },
  {
    "code" : "1515",
    "display" : "NAROBEKA"
  },
  {
    "code" : "12553",
    "display" : "NAROCAKE"
  },
  {
    "code" : "2273",
    "display" : "NAROCAKE"
  },
  {
    "code" : "2639",
    "display" : "NAROCAKE"
  },
  {
    "code" : "5779",
    "display" : "NAROCAKE"
  },
  {
    "code" : "4992",
    "display" : "NAROCIVO"
  },
  {
    "code" : "8456",
    "display" : "NAROGAIRUA"
  },
  {
    "code" : "11244",
    "display" : "NAROGI"
  },
  {
    "code" : "8704",
    "display" : "NAROGI"
  },
  {
    "code" : "8815",
    "display" : "NAROGI"
  },
  {
    "code" : "8820",
    "display" : "NAROGI"
  },
  {
    "code" : "1721",
    "display" : "NAROGO"
  },
  {
    "code" : "1897",
    "display" : "NAROGO"
  },
  {
    "code" : "2545",
    "display" : "NAROGO"
  },
  {
    "code" : "12766",
    "display" : "NAROGOCEGU"
  },
  {
    "code" : "12740",
    "display" : "NAROGOIVALU"
  },
  {
    "code" : "12978",
    "display" : "NAROGOIVOCE"
  },
  {
    "code" : "7391",
    "display" : "NAROGOIVOCE"
  },
  {
    "code" : "700",
    "display" : "NAROGONABOGINIVALU"
  },
  {
    "code" : "17",
    "display" : "NAROGOROGOKIBULU"
  },
  {
    "code" : "760",
    "display" : "NAROGOROGOLEVU"
  },
  {
    "code" : "466",
    "display" : "NAROGOROGOSAU"
  },
  {
    "code" : "331",
    "display" : "NAROGOROGOUA"
  },
  {
    "code" : "5012",
    "display" : "NAROGORUA"
  },
  {
    "code" : "1019",
    "display" : "NAROGOUA"
  },
  {
    "code" : "608",
    "display" : "NAROGOUA"
  },
  {
    "code" : "3433",
    "display" : "NAROI"
  },
  {
    "code" : "4591",
    "display" : "NAROICOLO"
  },
  {
    "code" : "9240",
    "display" : "NAROIROI"
  },
  {
    "code" : "5792",
    "display" : "NAROKALAVO"
  },
  {
    "code" : "1600",
    "display" : "NAROKO"
  },
  {
    "code" : "4144",
    "display" : "NAROKO"
  },
  {
    "code" : "7824",
    "display" : "NAROKO"
  },
  {
    "code" : "8972",
    "display" : "NAROKO"
  },
  {
    "code" : "7918",
    "display" : "NAROKOMAI"
  },
  {
    "code" : "8828",
    "display" : "NAROKOMAI"
  },
  {
    "code" : "9349",
    "display" : "NAROKOMAI"
  },
  {
    "code" : "9305",
    "display" : "NAROKOMIA"
  },
  {
    "code" : "9037",
    "display" : "NAROKOROKOSENI"
  },
  {
    "code" : "9189",
    "display" : "NAROKOROKOSENI"
  },
  {
    "code" : "9092",
    "display" : "NAROKOROKOYAWA"
  },
  {
    "code" : "585",
    "display" : "NARONITOGA"
  },
  {
    "code" : "3316",
    "display" : "NARORO"
  },
  {
    "code" : "3339",
    "display" : "NARORO"
  },
  {
    "code" : "542",
    "display" : "NARORO"
  },
  {
    "code" : "12679",
    "display" : "NAROROKOLI"
  },
  {
    "code" : "3583",
    "display" : "NAROSA"
  },
  {
    "code" : "8402",
    "display" : "NAROSAQA"
  },
  {
    "code" : "4588",
    "display" : "NAROSASA"
  },
  {
    "code" : "3794",
    "display" : "NAROVA"
  },
  {
    "code" : "3807",
    "display" : "NAROVA"
  },
  {
    "code" : "3815",
    "display" : "NAROVA"
  },
  {
    "code" : "3820",
    "display" : "NAROVA"
  },
  {
    "code" : "4714",
    "display" : "NAROWAI"
  },
  {
    "code" : "5125",
    "display" : "NAROYASI"
  },
  {
    "code" : "3931",
    "display" : "NARUA"
  },
  {
    "code" : "6081",
    "display" : "NARUA"
  },
  {
    "code" : "12318",
    "display" : "NARUARUA"
  },
  {
    "code" : "12745",
    "display" : "NARUARUA"
  },
  {
    "code" : "1396",
    "display" : "NARUARUA"
  },
  {
    "code" : "4633",
    "display" : "NARUARUA"
  },
  {
    "code" : "5271",
    "display" : "NARUARUA"
  },
  {
    "code" : "5638",
    "display" : "NARUARUA"
  },
  {
    "code" : "2002",
    "display" : "NARUKA"
  },
  {
    "code" : "413",
    "display" : "NARUKU"
  },
  {
    "code" : "8124",
    "display" : "NARUKU"
  },
  {
    "code" : "10039",
    "display" : "NARUKUBOKOLA"
  },
  {
    "code" : "84",
    "display" : "NARUKUNIKULU"
  },
  {
    "code" : "157",
    "display" : "NARUKUNIVUTU"
  },
  {
    "code" : "7526",
    "display" : "NARUKUNIWAVUDI"
  },
  {
    "code" : "11653",
    "display" : "NARUKURUKU"
  },
  {
    "code" : "1684",
    "display" : "NARUKURUKU"
  },
  {
    "code" : "167",
    "display" : "NARUKUSARA"
  },
  {
    "code" : "55",
    "display" : "NARUKUSARA"
  },
  {
    "code" : "9073",
    "display" : "NARUKUSARA"
  },
  {
    "code" : "8733",
    "display" : "NARUKUSARA(KAI WAI)"
  },
  {
    "code" : "7759",
    "display" : "NARUKUSIGA"
  },
  {
    "code" : "494",
    "display" : "NARUKUTABUA"
  },
  {
    "code" : "8003",
    "display" : "NARUKUTABUA"
  },
  {
    "code" : "8457",
    "display" : "NARUKUTABUA"
  },
  {
    "code" : "8478",
    "display" : "NARUKUTABUA"
  },
  {
    "code" : "8677",
    "display" : "NARUKUTABUA"
  },
  {
    "code" : "884",
    "display" : "NARUKUTABUA"
  },
  {
    "code" : "11220",
    "display" : "NARUKUTABUA (KAI NAKOROWAIWAI)"
  },
  {
    "code" : "11255",
    "display" : "NARUKUTABUA (KAI NAKOROWAIWAI)"
  },
  {
    "code" : "11702",
    "display" : "NARUKUTAUSARA"
  },
  {
    "code" : "8800",
    "display" : "NARUKUWALE"
  },
  {
    "code" : "239",
    "display" : "NARUSA"
  },
  {
    "code" : "3707",
    "display" : "NARUSA"
  },
  {
    "code" : "7263",
    "display" : "NARUSA"
  },
  {
    "code" : "8469",
    "display" : "NARUSA"
  },
  {
    "code" : "8705",
    "display" : "NARUSA(NUKUMEKE)"
  },
  {
    "code" : "3104",
    "display" : "NARUWAI"
  },
  {
    "code" : "5147",
    "display" : "NARUWAI"
  },
  {
    "code" : "6026",
    "display" : "NARUWAI"
  },
  {
    "code" : "5846",
    "display" : "NARUWASA"
  },
  {
    "code" : "10351",
    "display" : "NASA"
  },
  {
    "code" : "10641",
    "display" : "NASA"
  },
  {
    "code" : "6656",
    "display" : "NASA"
  },
  {
    "code" : "8087",
    "display" : "NASA"
  },
  {
    "code" : "7891",
    "display" : "NASABITA"
  },
  {
    "code" : "10365",
    "display" : "NASACAU"
  },
  {
    "code" : "10380",
    "display" : "NASACAU"
  },
  {
    "code" : "10394",
    "display" : "NASACAU"
  },
  {
    "code" : "10408",
    "display" : "NASACAU"
  },
  {
    "code" : "10428",
    "display" : "NASACAU"
  },
  {
    "code" : "10442",
    "display" : "NASACAU"
  },
  {
    "code" : "10520",
    "display" : "NASACAU"
  },
  {
    "code" : "7507",
    "display" : "NASACAU"
  },
  {
    "code" : "605",
    "display" : "NASADIGI"
  },
  {
    "code" : "10111",
    "display" : "NASAGA"
  },
  {
    "code" : "11352",
    "display" : "NASAGA"
  },
  {
    "code" : "7642",
    "display" : "NASAGA"
  },
  {
    "code" : "8965",
    "display" : "NASAGA"
  },
  {
    "code" : "8992",
    "display" : "NASAGA"
  },
  {
    "code" : "202",
    "display" : "NASAGABUA"
  },
  {
    "code" : "8182",
    "display" : "NASAGASAGA"
  },
  {
    "code" : "6443",
    "display" : "NASAGOSAGO"
  },
  {
    "code" : "12194",
    "display" : "NASAIBITU"
  },
  {
    "code" : "7922",
    "display" : "NASAIBITU"
  },
  {
    "code" : "859",
    "display" : "NASAIBITU"
  },
  {
    "code" : "1587",
    "display" : "NASAICAKE"
  },
  {
    "code" : "690",
    "display" : "NASAKA"
  },
  {
    "code" : "8020",
    "display" : "NASAKA"
  },
  {
    "code" : "8882",
    "display" : "NASAKA"
  },
  {
    "code" : "2989",
    "display" : "NASAKEYA"
  },
  {
    "code" : "3023",
    "display" : "NASAKEYA"
  },
  {
    "code" : "2565",
    "display" : "NASAKI"
  },
  {
    "code" : "874",
    "display" : "NASAKIKI"
  },
  {
    "code" : "11727",
    "display" : "NASAKORA"
  },
  {
    "code" : "664",
    "display" : "NASAKUBU"
  },
  {
    "code" : "9015",
    "display" : "NASAKURAU"
  },
  {
    "code" : "9191",
    "display" : "NASALAKITACI"
  },
  {
    "code" : "3879",
    "display" : "NASALASALATO"
  },
  {
    "code" : "10081",
    "display" : "NASALATO"
  },
  {
    "code" : "3324",
    "display" : "NASALATO"
  },
  {
    "code" : "507",
    "display" : "NASALAULU"
  },
  {
    "code" : "526",
    "display" : "NASALAULU"
  },
  {
    "code" : "2335",
    "display" : "NASALI"
  },
  {
    "code" : "4311",
    "display" : "NASALIA"
  },
  {
    "code" : "8781",
    "display" : "NASALIA"
  },
  {
    "code" : "2707",
    "display" : "NASALISALI"
  },
  {
    "code" : "7984",
    "display" : "NASALISALI"
  },
  {
    "code" : "233",
    "display" : "NASALIVAKARUA"
  },
  {
    "code" : "12603",
    "display" : "NASALUMIA"
  },
  {
    "code" : "10248",
    "display" : "NASALUSALU"
  },
  {
    "code" : "4609",
    "display" : "NASAMA"
  },
  {
    "code" : "6224",
    "display" : "NASAMA"
  },
  {
    "code" : "7079",
    "display" : "NASAMA"
  },
  {
    "code" : "7103",
    "display" : "NASAMA"
  },
  {
    "code" : "7209",
    "display" : "NASAMA"
  },
  {
    "code" : "7393",
    "display" : "NASAMA"
  },
  {
    "code" : "1484",
    "display" : "NASAMATUA"
  },
  {
    "code" : "1729",
    "display" : "NASAMATUA"
  },
  {
    "code" : "1746",
    "display" : "NASAMATUA"
  },
  {
    "code" : "1770",
    "display" : "NASAMATUA"
  },
  {
    "code" : "11198",
    "display" : "NASAMITA"
  },
  {
    "code" : "9386",
    "display" : "NASAMUNIBETA"
  },
  {
    "code" : "6930",
    "display" : "NASANITA"
  },
  {
    "code" : "2111",
    "display" : "NASAQA"
  },
  {
    "code" : "4541",
    "display" : "NASAQA"
  },
  {
    "code" : "10677",
    "display" : "NASAQAGANI"
  },
  {
    "code" : "11252",
    "display" : "NASAQARUKU"
  },
  {
    "code" : "8281",
    "display" : "NASAQARUKU"
  },
  {
    "code" : "3158",
    "display" : "NASAQASAQA"
  },
  {
    "code" : "1352",
    "display" : "NASAQATA"
  },
  {
    "code" : "10220",
    "display" : "NASAQIWA"
  },
  {
    "code" : "12794",
    "display" : "NASAQIWA"
  },
  {
    "code" : "2854",
    "display" : "NASAQIWA"
  },
  {
    "code" : "4579",
    "display" : "NASAQIWA"
  },
  {
    "code" : "5618",
    "display" : "NASAQIWA"
  },
  {
    "code" : "6799",
    "display" : "NASARABIAU"
  },
  {
    "code" : "1096",
    "display" : "NASARAGA"
  },
  {
    "code" : "12969",
    "display" : "NASARAGA"
  },
  {
    "code" : "11450",
    "display" : "NASARAILOLO"
  },
  {
    "code" : "11716",
    "display" : "NASARAILOLO"
  },
  {
    "code" : "11577",
    "display" : "NASARAIYAU"
  },
  {
    "code" : "12950",
    "display" : "NASARAMAI"
  },
  {
    "code" : "3652",
    "display" : "NASARAQACOQACO"
  },
  {
    "code" : "5623",
    "display" : "NASARAQETEQETE"
  },
  {
    "code" : "7698",
    "display" : "NASARAQIO"
  },
  {
    "code" : "3242",
    "display" : "NASARASARA"
  },
  {
    "code" : "2653",
    "display" : "NASARAVI"
  },
  {
    "code" : "4755",
    "display" : "NASARAVI"
  },
  {
    "code" : "4902",
    "display" : "NASARAVI"
  },
  {
    "code" : "6230",
    "display" : "NASARAVI"
  },
  {
    "code" : "842",
    "display" : "NASARAVI"
  },
  {
    "code" : "2601",
    "display" : "NASARO"
  },
  {
    "code" : "5379",
    "display" : "NASARO"
  },
  {
    "code" : "9450",
    "display" : "NASARO"
  },
  {
    "code" : "401",
    "display" : "NASARU"
  },
  {
    "code" : "647",
    "display" : "NASARU"
  },
  {
    "code" : "6387",
    "display" : "NASASA"
  },
  {
    "code" : "3149",
    "display" : "NASASATIRI"
  },
  {
    "code" : "1026",
    "display" : "NASASAU"
  },
  {
    "code" : "1433",
    "display" : "NASASI"
  },
  {
    "code" : "8962",
    "display" : "NASASI"
  },
  {
    "code" : "8861",
    "display" : "NASATIWAI"
  },
  {
    "code" : "8806",
    "display" : "NASATOGO"
  },
  {
    "code" : "8821",
    "display" : "NASATOGO"
  },
  {
    "code" : "8994",
    "display" : "NASATUIWAI"
  },
  {
    "code" : "10094",
    "display" : "NASAU"
  },
  {
    "code" : "10487",
    "display" : "NASAU"
  },
  {
    "code" : "11088",
    "display" : "NASAU"
  },
  {
    "code" : "12574",
    "display" : "NASAU"
  },
  {
    "code" : "12576",
    "display" : "NASAU"
  },
  {
    "code" : "12862",
    "display" : "NASAU"
  },
  {
    "code" : "2165",
    "display" : "NASAU"
  },
  {
    "code" : "2279",
    "display" : "NASAU"
  },
  {
    "code" : "3719",
    "display" : "NASAU"
  },
  {
    "code" : "3922",
    "display" : "NASAU"
  },
  {
    "code" : "4081",
    "display" : "NASAU"
  },
  {
    "code" : "4131",
    "display" : "NASAU"
  },
  {
    "code" : "4137",
    "display" : "NASAU"
  },
  {
    "code" : "4782",
    "display" : "NASAU"
  },
  {
    "code" : "4870",
    "display" : "NASAU"
  },
  {
    "code" : "4876",
    "display" : "NASAU"
  },
  {
    "code" : "4881",
    "display" : "NASAU"
  },
  {
    "code" : "4918",
    "display" : "NASAU"
  },
  {
    "code" : "497",
    "display" : "NASAU"
  },
  {
    "code" : "6356",
    "display" : "NASAU"
  },
  {
    "code" : "6746",
    "display" : "NASAU"
  },
  {
    "code" : "7767",
    "display" : "NASAU"
  },
  {
    "code" : "7769",
    "display" : "NASAU"
  },
  {
    "code" : "8380",
    "display" : "NASAU"
  },
  {
    "code" : "8759",
    "display" : "NASAU"
  },
  {
    "code" : "9520",
    "display" : "NASAU"
  },
  {
    "code" : "9613",
    "display" : "NASAU (KAI NASAU)"
  },
  {
    "code" : "1194",
    "display" : "NASAUCOKO"
  },
  {
    "code" : "464",
    "display" : "NASAUCOKO"
  },
  {
    "code" : "9491",
    "display" : "NASAUCOKO"
  },
  {
    "code" : "3919",
    "display" : "NASAUIRA"
  },
  {
    "code" : "7574",
    "display" : "NASAUKARAQA"
  },
  {
    "code" : "8099",
    "display" : "NASAUKARAQA"
  },
  {
    "code" : "4545",
    "display" : "NASAUKENA"
  },
  {
    "code" : "243",
    "display" : "NASAULAKITUA"
  },
  {
    "code" : "3022",
    "display" : "NASAULEVU"
  },
  {
    "code" : "4556",
    "display" : "NASAULEVU"
  },
  {
    "code" : "11886",
    "display" : "NASAUMADA"
  },
  {
    "code" : "11234",
    "display" : "NASAUMAIVAI"
  },
  {
    "code" : "10192",
    "display" : "NASAUMAKI"
  },
  {
    "code" : "9662",
    "display" : "NASAUMAKI"
  },
  {
    "code" : "9908",
    "display" : "NASAUMAKI"
  },
  {
    "code" : "9758",
    "display" : "NASAUMAKI (KAI NASAUMAKI)"
  },
  {
    "code" : "6940",
    "display" : "NASAUMAKIA"
  },
  {
    "code" : "3642",
    "display" : "NASAUMAKICIRI"
  },
  {
    "code" : "7062",
    "display" : "NASAUMAKIDONU"
  },
  {
    "code" : "10751",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "1468",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "4558",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "4597",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "7671",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "4680",
    "display" : "NASAUMATUICOLO"
  },
  {
    "code" : "3656",
    "display" : "NASAUMI"
  },
  {
    "code" : "12073",
    "display" : "NASAUNICEVA"
  },
  {
    "code" : "8587",
    "display" : "NASAUNIVALU"
  },
  {
    "code" : "7672",
    "display" : "NASAUNOKONOKO"
  },
  {
    "code" : "860",
    "display" : "NASAUNOKONOKO"
  },
  {
    "code" : "11226",
    "display" : "NASAUQAQA"
  },
  {
    "code" : "5014",
    "display" : "NASAURA"
  },
  {
    "code" : "7373",
    "display" : "NASAURABO"
  },
  {
    "code" : "7834",
    "display" : "NASAURAVUA"
  },
  {
    "code" : "7849",
    "display" : "NASAUSA"
  },
  {
    "code" : "10059",
    "display" : "NASAUSAU"
  },
  {
    "code" : "2924",
    "display" : "NASAUSAU"
  },
  {
    "code" : "6138",
    "display" : "NASAUSAU"
  },
  {
    "code" : "6663",
    "display" : "NASAUSAU"
  },
  {
    "code" : "10259",
    "display" : "NASAUSAUWAI"
  },
  {
    "code" : "285",
    "display" : "NASAUTABU"
  },
  {
    "code" : "625",
    "display" : "NASAUTAMATA"
  },
  {
    "code" : "2609",
    "display" : "NASAUTO"
  },
  {
    "code" : "7357",
    "display" : "NASAUTOKA"
  },
  {
    "code" : "7567",
    "display" : "NASAUTOKA"
  },
  {
    "code" : "7418",
    "display" : "NASAUTU"
  },
  {
    "code" : "7927",
    "display" : "NASAUTU"
  },
  {
    "code" : "8841",
    "display" : "NASAUTU"
  },
  {
    "code" : "201",
    "display" : "NASAUVAKARUA"
  },
  {
    "code" : "8829",
    "display" : "NASAUVAKARUA"
  },
  {
    "code" : "8809",
    "display" : "NASAUVAKOLI"
  },
  {
    "code" : "8822",
    "display" : "NASAUVAKOLI"
  },
  {
    "code" : "4672",
    "display" : "NASAUVOU"
  },
  {
    "code" : "4972",
    "display" : "NASAUVOU"
  },
  {
    "code" : "6184",
    "display" : "NASAUVOU"
  },
  {
    "code" : "6348",
    "display" : "NASAUVOU"
  },
  {
    "code" : "7594",
    "display" : "NASAUVOUVOU"
  },
  {
    "code" : "1104",
    "display" : "NASAVA"
  },
  {
    "code" : "111",
    "display" : "NASAVA"
  },
  {
    "code" : "11766",
    "display" : "NASAVA"
  },
  {
    "code" : "11903",
    "display" : "NASAVA"
  },
  {
    "code" : "12676",
    "display" : "NASAVA"
  },
  {
    "code" : "1942",
    "display" : "NASAVA"
  },
  {
    "code" : "1951",
    "display" : "NASAVA"
  },
  {
    "code" : "1960",
    "display" : "NASAVA"
  },
  {
    "code" : "2980",
    "display" : "NASAVA"
  },
  {
    "code" : "3165",
    "display" : "NASAVA"
  },
  {
    "code" : "3277",
    "display" : "NASAVA"
  },
  {
    "code" : "3434",
    "display" : "NASAVA"
  },
  {
    "code" : "4403",
    "display" : "NASAVA"
  },
  {
    "code" : "657",
    "display" : "NASAVA"
  },
  {
    "code" : "6958",
    "display" : "NASAVA"
  },
  {
    "code" : "9009",
    "display" : "NASAVA"
  },
  {
    "code" : "9019",
    "display" : "NASAVA"
  },
  {
    "code" : "4166",
    "display" : "NASAVAICAKE"
  },
  {
    "code" : "4210",
    "display" : "NASAVAICAKE"
  },
  {
    "code" : "4167",
    "display" : "NASAVAILOMA"
  },
  {
    "code" : "4168",
    "display" : "NASAVAIRA"
  },
  {
    "code" : "4211",
    "display" : "NASAVAIRA"
  },
  {
    "code" : "12722",
    "display" : "NASAVALA"
  },
  {
    "code" : "1565",
    "display" : "NASAVALAILAI(KAI WAI)"
  },
  {
    "code" : "4553",
    "display" : "NASAVALEKA"
  },
  {
    "code" : "11360",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "11512",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "11602",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "11612",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "11621",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "11625",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "11941",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "12287",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "12329",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "12332",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "12336",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "12496",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "12527",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "3438",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "5166",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "5610",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "6817",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "7293",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "4666",
    "display" : "NASAVANI"
  },
  {
    "code" : "12834",
    "display" : "NASAVANIBULA"
  },
  {
    "code" : "1639",
    "display" : "NASAVANIGASAU"
  },
  {
    "code" : "10718",
    "display" : "NASAVANIIVI"
  },
  {
    "code" : "845",
    "display" : "NASAVANIKALAVO"
  },
  {
    "code" : "775",
    "display" : "NASAVANIKUTU"
  },
  {
    "code" : "12723",
    "display" : "NASAVANIMATAIKARA"
  },
  {
    "code" : "12005",
    "display" : "NASAVANIQARI"
  },
  {
    "code" : "10786",
    "display" : "NASAVANIUTO"
  },
  {
    "code" : "2716",
    "display" : "NASAVANIVONU"
  },
  {
    "code" : "3595",
    "display" : "NASAVATU"
  },
  {
    "code" : "5862",
    "display" : "NASAVATU"
  },
  {
    "code" : "10997",
    "display" : "NASAVU"
  },
  {
    "code" : "1814",
    "display" : "NASAVU"
  },
  {
    "code" : "2520",
    "display" : "NASAVU"
  },
  {
    "code" : "2634",
    "display" : "NASAVU"
  },
  {
    "code" : "3702",
    "display" : "NASAVU"
  },
  {
    "code" : "10918",
    "display" : "NASAVUGA"
  },
  {
    "code" : "10928",
    "display" : "NASAVUGA"
  },
  {
    "code" : "5161",
    "display" : "NASAVULAWEDUA"
  },
  {
    "code" : "2040",
    "display" : "NASAVUMACA"
  },
  {
    "code" : "5188",
    "display" : "NASAVUSAVU"
  },
  {
    "code" : "5194",
    "display" : "NASAVUSAVU"
  },
  {
    "code" : "6066",
    "display" : "NASAVUSAVU"
  },
  {
    "code" : "9313",
    "display" : "NASAVUSAVU"
  },
  {
    "code" : "6005",
    "display" : "NASAVUTAGANE"
  },
  {
    "code" : "2376",
    "display" : "NASAWA"
  },
  {
    "code" : "2431",
    "display" : "NASAWA"
  },
  {
    "code" : "4196",
    "display" : "NASAWA"
  },
  {
    "code" : "3010",
    "display" : "NASAWAIRA"
  },
  {
    "code" : "10338",
    "display" : "NASAWANA"
  },
  {
    "code" : "2422",
    "display" : "NASAWANA"
  },
  {
    "code" : "2960",
    "display" : "NASAWANA"
  },
  {
    "code" : "5191",
    "display" : "NASAYA"
  },
  {
    "code" : "8549",
    "display" : "NASAYADRA"
  },
  {
    "code" : "220",
    "display" : "NASE"
  },
  {
    "code" : "282",
    "display" : "NASE"
  },
  {
    "code" : "8831",
    "display" : "NASE"
  },
  {
    "code" : "10015",
    "display" : "NASEA"
  },
  {
    "code" : "2146",
    "display" : "NASEA"
  },
  {
    "code" : "3636",
    "display" : "NASEA"
  },
  {
    "code" : "4734",
    "display" : "NASEA"
  },
  {
    "code" : "5150",
    "display" : "NASEA"
  },
  {
    "code" : "6185",
    "display" : "NASEA"
  },
  {
    "code" : "6305",
    "display" : "NASEA"
  },
  {
    "code" : "6495",
    "display" : "NASEA"
  },
  {
    "code" : "6306",
    "display" : "NASEAICAKE"
  },
  {
    "code" : "5930",
    "display" : "NASEALEVU"
  },
  {
    "code" : "6187",
    "display" : "NASEAVULA"
  },
  {
    "code" : "7611",
    "display" : "NASEBALE"
  },
  {
    "code" : "10971",
    "display" : "NASECAKE"
  },
  {
    "code" : "7370",
    "display" : "NASECAKE"
  },
  {
    "code" : "10227",
    "display" : "NASEDREVATU"
  },
  {
    "code" : "11431",
    "display" : "NASEGA"
  },
  {
    "code" : "11037",
    "display" : "NASEI"
  },
  {
    "code" : "3166",
    "display" : "NASEI"
  },
  {
    "code" : "5167",
    "display" : "NASEI"
  },
  {
    "code" : "7835",
    "display" : "NASEI"
  },
  {
    "code" : "9875",
    "display" : "NASEIBITU"
  },
  {
    "code" : "2166",
    "display" : "NASEICAKE"
  },
  {
    "code" : "4271",
    "display" : "NASEISEI"
  },
  {
    "code" : "2827",
    "display" : "NASEITAVA"
  },
  {
    "code" : "12604",
    "display" : "NASEKAVO"
  },
  {
    "code" : "3061",
    "display" : "NASEKAWA"
  },
  {
    "code" : "2366",
    "display" : "NASELALA"
  },
  {
    "code" : "4989",
    "display" : "NASELALA"
  },
  {
    "code" : "12887",
    "display" : "NASELE"
  },
  {
    "code" : "12700",
    "display" : "NASELEVAKARUA"
  },
  {
    "code" : "10278",
    "display" : "NASENIKAULALA"
  },
  {
    "code" : "5985",
    "display" : "NASENIKAULALA"
  },
  {
    "code" : "9893",
    "display" : "NASENIMASALA"
  },
  {
    "code" : "3858",
    "display" : "NASENITOA"
  },
  {
    "code" : "11208",
    "display" : "NASERE"
  },
  {
    "code" : "7600",
    "display" : "NASERE"
  },
  {
    "code" : "3109",
    "display" : "NASEREA"
  },
  {
    "code" : "4911",
    "display" : "NASEREA"
  },
  {
    "code" : "2058",
    "display" : "NASERUA"
  },
  {
    "code" : "6343",
    "display" : "NASESE"
  },
  {
    "code" : "642",
    "display" : "NASESE"
  },
  {
    "code" : "6654",
    "display" : "NASESE"
  },
  {
    "code" : "8951",
    "display" : "NASESE"
  },
  {
    "code" : "8928",
    "display" : "NASESENIBUA"
  },
  {
    "code" : "8180",
    "display" : "NASETUBA"
  },
  {
    "code" : "7268",
    "display" : "NASEU"
  },
  {
    "code" : "4748",
    "display" : "NASEUKILAGI"
  },
  {
    "code" : "10675",
    "display" : "NASEUVOU"
  },
  {
    "code" : "11789",
    "display" : "NASEUVOU"
  },
  {
    "code" : "1355",
    "display" : "NASEUVOU"
  },
  {
    "code" : "4470",
    "display" : "NASEUVOU"
  },
  {
    "code" : "4942",
    "display" : "NASEUVOU"
  },
  {
    "code" : "6779",
    "display" : "NASEUVOU"
  },
  {
    "code" : "6785",
    "display" : "NASEUVOU"
  },
  {
    "code" : "11112",
    "display" : "NASEUVOUIVANUA"
  },
  {
    "code" : "1543",
    "display" : "NASEVA"
  },
  {
    "code" : "2083",
    "display" : "NASEVA"
  },
  {
    "code" : "2478",
    "display" : "NASEVA"
  },
  {
    "code" : "5951",
    "display" : "NASEVA"
  },
  {
    "code" : "7225",
    "display" : "NASEVA"
  },
  {
    "code" : "3258",
    "display" : "NASEVARAVARA"
  },
  {
    "code" : "5487",
    "display" : "NASEVAUA"
  },
  {
    "code" : "5686",
    "display" : "NASEVAUA"
  },
  {
    "code" : "1536",
    "display" : "NASEVOLI"
  },
  {
    "code" : "3268",
    "display" : "NASEVOU"
  },
  {
    "code" : "8467",
    "display" : "NASEVOU"
  },
  {
    "code" : "2770",
    "display" : "NASEVUBOKOLA"
  },
  {
    "code" : "1670",
    "display" : "NASEVUDAKAI"
  },
  {
    "code" : "12563",
    "display" : "NASEVUGA"
  },
  {
    "code" : "4454",
    "display" : "NASEVUYAQONA"
  },
  {
    "code" : "9128",
    "display" : "NASEVUYAQONA"
  },
  {
    "code" : "10071",
    "display" : "NASEWA"
  },
  {
    "code" : "11933",
    "display" : "NASEYAWA"
  },
  {
    "code" : "12951",
    "display" : "NASEYAWA"
  },
  {
    "code" : "7433",
    "display" : "NASI"
  },
  {
    "code" : "3159",
    "display" : "NASIBI"
  },
  {
    "code" : "4226",
    "display" : "NASICI"
  },
  {
    "code" : "10242",
    "display" : "NASIGA"
  },
  {
    "code" : "6870",
    "display" : "NASIGADUA"
  },
  {
    "code" : "7072",
    "display" : "NASIGADUA"
  },
  {
    "code" : "7651",
    "display" : "NASIGAIMATA"
  },
  {
    "code" : "9512",
    "display" : "NASIGAIMATA"
  },
  {
    "code" : "11025",
    "display" : "NASIGANA"
  },
  {
    "code" : "11856",
    "display" : "NASIGANARUA"
  },
  {
    "code" : "3900",
    "display" : "NASIGANIA"
  },
  {
    "code" : "9231",
    "display" : "NASIGANIYAVULA"
  },
  {
    "code" : "583",
    "display" : "NASIGARIA"
  },
  {
    "code" : "10097",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "1325",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "1522",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "2319",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "3329",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "3455",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "3769",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "3788",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "4279",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "4991",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "6182",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "10016",
    "display" : "NASIGASIGA)"
  },
  {
    "code" : "47",
    "display" : "NASIGATOKA"
  },
  {
    "code" : "336",
    "display" : "NASIKALI"
  },
  {
    "code" : "4035",
    "display" : "NASIKECI"
  },
  {
    "code" : "5158",
    "display" : "NASIKECILEKA"
  },
  {
    "code" : "3448",
    "display" : "NASIKEI"
  },
  {
    "code" : "10136",
    "display" : "NASIKELU"
  },
  {
    "code" : "2761",
    "display" : "NASIKESIKECI"
  },
  {
    "code" : "2375",
    "display" : "NASIKOWAI"
  },
  {
    "code" : "3139",
    "display" : "NASILA"
  },
  {
    "code" : "893",
    "display" : "NASILA"
  },
  {
    "code" : "11937",
    "display" : "NASILAI"
  },
  {
    "code" : "5443",
    "display" : "NASILAI"
  },
  {
    "code" : "6390",
    "display" : "NASILAI"
  },
  {
    "code" : "9538",
    "display" : "NASILIMAI"
  },
  {
    "code" : "8024",
    "display" : "NASILIMI"
  },
  {
    "code" : "8078",
    "display" : "NASILIMI"
  },
  {
    "code" : "7947",
    "display" : "NASILIMI(KAI NASILIMI)"
  },
  {
    "code" : "2729",
    "display" : "NASILIYAGA"
  },
  {
    "code" : "7815",
    "display" : "NASIMA"
  },
  {
    "code" : "1737",
    "display" : "NASINU"
  },
  {
    "code" : "1778",
    "display" : "NASINU"
  },
  {
    "code" : "3138",
    "display" : "NASINU"
  },
  {
    "code" : "9010",
    "display" : "NASINUKALAKALA"
  },
  {
    "code" : "6098",
    "display" : "NASIO"
  },
  {
    "code" : "8254",
    "display" : "NASIO"
  },
  {
    "code" : "2358",
    "display" : "NASIRI"
  },
  {
    "code" : "7982",
    "display" : "NASIRIDEVO"
  },
  {
    "code" : "781",
    "display" : "NASIRITI"
  },
  {
    "code" : "7909",
    "display" : "NASIRITI"
  },
  {
    "code" : "8195",
    "display" : "NASIRO"
  },
  {
    "code" : "8379",
    "display" : "NASITAMUDU"
  },
  {
    "code" : "463",
    "display" : "NASITI"
  },
  {
    "code" : "10533",
    "display" : "NASITIVITIVI"
  },
  {
    "code" : "3040",
    "display" : "NASIVA"
  },
  {
    "code" : "3050",
    "display" : "NASIVA"
  },
  {
    "code" : "431",
    "display" : "NASIVI"
  },
  {
    "code" : "984",
    "display" : "NASIVI"
  },
  {
    "code" : "1165",
    "display" : "NASIVITU"
  },
  {
    "code" : "8534",
    "display" : "NASIVIYAWALU"
  },
  {
    "code" : "8712",
    "display" : "NASIVIYAWALU"
  },
  {
    "code" : "4564",
    "display" : "NASIVO"
  },
  {
    "code" : "10142",
    "display" : "NASIWA"
  },
  {
    "code" : "9074",
    "display" : "NASIWA"
  },
  {
    "code" : "4386",
    "display" : "NASOA"
  },
  {
    "code" : "12694",
    "display" : "NASOBA"
  },
  {
    "code" : "2990",
    "display" : "NASOBUSIKA"
  },
  {
    "code" : "10166",
    "display" : "NASOCIRI"
  },
  {
    "code" : "11930",
    "display" : "NASOCIRI"
  },
  {
    "code" : "5381",
    "display" : "NASOGA"
  },
  {
    "code" : "12902",
    "display" : "NASOGANA"
  },
  {
    "code" : "7948",
    "display" : "NASOGODAI"
  },
  {
    "code" : "4559",
    "display" : "NASOGONIDAWA"
  },
  {
    "code" : "4129",
    "display" : "NASOIA"
  },
  {
    "code" : "10003",
    "display" : "NASOKI"
  },
  {
    "code" : "11194",
    "display" : "NASOKI"
  },
  {
    "code" : "89",
    "display" : "NASOKITAMATA"
  },
  {
    "code" : "9045",
    "display" : "NASOLE"
  },
  {
    "code" : "9265",
    "display" : "NASOLE"
  },
  {
    "code" : "2334",
    "display" : "NASOLEYA"
  },
  {
    "code" : "11358",
    "display" : "NASOLI"
  },
  {
    "code" : "1111",
    "display" : "NASOLO"
  },
  {
    "code" : "1606",
    "display" : "NASOLO"
  },
  {
    "code" : "2246",
    "display" : "NASOLO"
  },
  {
    "code" : "3318",
    "display" : "NASOLO"
  },
  {
    "code" : "3389",
    "display" : "NASOLO"
  },
  {
    "code" : "4657",
    "display" : "NASOLO"
  },
  {
    "code" : "4955",
    "display" : "NASOLO"
  },
  {
    "code" : "5547",
    "display" : "NASOLO"
  },
  {
    "code" : "9105",
    "display" : "NASOLO"
  },
  {
    "code" : "9563",
    "display" : "NASOLO"
  },
  {
    "code" : "961",
    "display" : "NASOLO"
  },
  {
    "code" : "1408",
    "display" : "NASOLOVATU"
  },
  {
    "code" : "9346",
    "display" : "NASOMA"
  },
  {
    "code" : "722",
    "display" : "NASOMILO"
  },
  {
    "code" : "3313",
    "display" : "NASOMO"
  },
  {
    "code" : "3489",
    "display" : "NASOMO"
  },
  {
    "code" : "459",
    "display" : "NASOMO"
  },
  {
    "code" : "5087",
    "display" : "NASOMO"
  },
  {
    "code" : "6595",
    "display" : "NASOMOI"
  },
  {
    "code" : "4338",
    "display" : "NASOMOILOMA"
  },
  {
    "code" : "12949",
    "display" : "NASOMOMACA"
  },
  {
    "code" : "4982",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "7061",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "7240",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "9974",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "12627",
    "display" : "NASOMOSOMO(KAI ULUINAVULA)"
  },
  {
    "code" : "11535",
    "display" : "NASONI"
  },
  {
    "code" : "12077",
    "display" : "NASONI"
  },
  {
    "code" : "414",
    "display" : "NASONI"
  },
  {
    "code" : "8263",
    "display" : "NASONI"
  },
  {
    "code" : "8579",
    "display" : "NASONI"
  },
  {
    "code" : "7915",
    "display" : "NASONINI"
  },
  {
    "code" : "792",
    "display" : "NASONINI"
  },
  {
    "code" : "8766",
    "display" : "NASONINI"
  },
  {
    "code" : "8845",
    "display" : "NASONINI"
  },
  {
    "code" : "5425",
    "display" : "NASONISIGA"
  },
  {
    "code" : "9326",
    "display" : "NASOQAQA"
  },
  {
    "code" : "1487",
    "display" : "NASOQO"
  },
  {
    "code" : "2709",
    "display" : "NASOQO"
  },
  {
    "code" : "2925",
    "display" : "NASOQO"
  },
  {
    "code" : "4339",
    "display" : "NASOQO"
  },
  {
    "code" : "5942",
    "display" : "NASOQO"
  },
  {
    "code" : "7154",
    "display" : "NASOQO"
  },
  {
    "code" : "7668",
    "display" : "NASOQO"
  },
  {
    "code" : "7928",
    "display" : "NASOQO"
  },
  {
    "code" : "8007",
    "display" : "NASOQO"
  },
  {
    "code" : "8985",
    "display" : "NASOQO"
  },
  {
    "code" : "1410",
    "display" : "NASOQONI"
  },
  {
    "code" : "3015",
    "display" : "NASOQOYAGA"
  },
  {
    "code" : "2221",
    "display" : "NASORI"
  },
  {
    "code" : "2720",
    "display" : "NASORI"
  },
  {
    "code" : "5783",
    "display" : "NASORI"
  },
  {
    "code" : "10770",
    "display" : "NASORIWACA"
  },
  {
    "code" : "8082",
    "display" : "NASORIWACA"
  },
  {
    "code" : "12023",
    "display" : "NASORO"
  },
  {
    "code" : "11748",
    "display" : "NASOROABATI"
  },
  {
    "code" : "12100",
    "display" : "NASOROBOKOLA"
  },
  {
    "code" : "3145",
    "display" : "NASOROBULI"
  },
  {
    "code" : "9167",
    "display" : "NASOROI (KAI NAROKO)"
  },
  {
    "code" : "7025",
    "display" : "NASOROIMATA"
  },
  {
    "code" : "11225",
    "display" : "NASOROIWACA"
  },
  {
    "code" : "11261",
    "display" : "NASOROIWACA"
  },
  {
    "code" : "6714",
    "display" : "NASOROKONUBU"
  },
  {
    "code" : "8810",
    "display" : "NASOROVAKARUA"
  },
  {
    "code" : "12911",
    "display" : "NASOROVAKATINI"
  },
  {
    "code" : "287",
    "display" : "NASOROVAKATINI"
  },
  {
    "code" : "846",
    "display" : "NASOROVAKATINI"
  },
  {
    "code" : "8823",
    "display" : "NASOROVARUA"
  },
  {
    "code" : "2342",
    "display" : "NASOROWA"
  },
  {
    "code" : "2034",
    "display" : "NASOROWAQA"
  },
  {
    "code" : "4796",
    "display" : "NASOROWAQA"
  },
  {
    "code" : "6597",
    "display" : "NASOROWAQA"
  },
  {
    "code" : "10537",
    "display" : "NASOROWAQALIQALI"
  },
  {
    "code" : "11745",
    "display" : "NASOROWAQALIQALI"
  },
  {
    "code" : "11759",
    "display" : "NASOROWAQALIQALI"
  },
  {
    "code" : "2771",
    "display" : "NASORUA"
  },
  {
    "code" : "12832",
    "display" : "NASOSICI"
  },
  {
    "code" : "10035",
    "display" : "NASOSO"
  },
  {
    "code" : "3503",
    "display" : "NASOSO"
  },
  {
    "code" : "5967",
    "display" : "NASOSO"
  },
  {
    "code" : "666",
    "display" : "NASOSO"
  },
  {
    "code" : "8120",
    "display" : "NASOSO"
  },
  {
    "code" : "875",
    "display" : "NASOSO"
  },
  {
    "code" : "8774",
    "display" : "NASOSO"
  },
  {
    "code" : "9733",
    "display" : "NASOSOBU"
  },
  {
    "code" : "11776",
    "display" : "NASOSOSO"
  },
  {
    "code" : "12250",
    "display" : "NASOSOSO"
  },
  {
    "code" : "8277",
    "display" : "NASOSOWAQA"
  },
  {
    "code" : "9448",
    "display" : "NASOTO"
  },
  {
    "code" : "4542",
    "display" : "NASOTUIWAI"
  },
  {
    "code" : "12666",
    "display" : "NASOVA"
  },
  {
    "code" : "7865",
    "display" : "NASOVADRAU"
  },
  {
    "code" : "3120",
    "display" : "NASOVAGA"
  },
  {
    "code" : "1210",
    "display" : "NASOVAKURUKURU"
  },
  {
    "code" : "11354",
    "display" : "NASOVATA"
  },
  {
    "code" : "11857",
    "display" : "NASOVATA"
  },
  {
    "code" : "4828",
    "display" : "NASOVATU"
  },
  {
    "code" : "2833",
    "display" : "NASOVAVAKABICI"
  },
  {
    "code" : "3340",
    "display" : "NASOVI"
  },
  {
    "code" : "8427",
    "display" : "NASOVUSOVU"
  },
  {
    "code" : "870",
    "display" : "NASOVUTAWABU"
  },
  {
    "code" : "11695",
    "display" : "NASOWALE"
  },
  {
    "code" : "2199",
    "display" : "NASOWASOWATA"
  },
  {
    "code" : "1621",
    "display" : "NASOWAWA"
  },
  {
    "code" : "918",
    "display" : "NASOYAWA"
  },
  {
    "code" : "4042",
    "display" : "NASUCU"
  },
  {
    "code" : "3146",
    "display" : "NASUCUWAQA"
  },
  {
    "code" : "4082",
    "display" : "NASUGU"
  },
  {
    "code" : "5209",
    "display" : "NASUILAU"
  },
  {
    "code" : "953",
    "display" : "NASUKAMOCE"
  },
  {
    "code" : "12719",
    "display" : "NASUKU"
  },
  {
    "code" : "2316",
    "display" : "NASUSULEKA"
  },
  {
    "code" : "12147",
    "display" : "NASUVA"
  },
  {
    "code" : "6052",
    "display" : "NASUVA"
  },
  {
    "code" : "10203",
    "display" : "NASUVASUVA"
  },
  {
    "code" : "2508",
    "display" : "NASUWAGA"
  },
  {
    "code" : "7545",
    "display" : "NASUWEDUA"
  },
  {
    "code" : "935",
    "display" : "NATABALE"
  },
  {
    "code" : "12914",
    "display" : "NATABALESIRA"
  },
  {
    "code" : "1853",
    "display" : "NATABANI"
  },
  {
    "code" : "1593",
    "display" : "NATABANILACI"
  },
  {
    "code" : "1834",
    "display" : "NATABANIMACA"
  },
  {
    "code" : "2939",
    "display" : "NATABANIVUTU"
  },
  {
    "code" : "7854",
    "display" : "NATABARAKI"
  },
  {
    "code" : "936",
    "display" : "NATABATAKA"
  },
  {
    "code" : "12399",
    "display" : "NATABAUROUROU"
  },
  {
    "code" : "385",
    "display" : "NATABE"
  },
  {
    "code" : "6346",
    "display" : "NATABE"
  },
  {
    "code" : "3782",
    "display" : "NATABIA"
  },
  {
    "code" : "8630",
    "display" : "NATABIA"
  },
  {
    "code" : "7104",
    "display" : "NATABISA"
  },
  {
    "code" : "7302",
    "display" : "NATABISA"
  },
  {
    "code" : "11836",
    "display" : "NATABU"
  },
  {
    "code" : "455",
    "display" : "NATABU"
  },
  {
    "code" : "9860",
    "display" : "NATABU"
  },
  {
    "code" : "7544",
    "display" : "NATABUAKANA"
  },
  {
    "code" : "9480",
    "display" : "NATABUANIU"
  },
  {
    "code" : "7173",
    "display" : "NATABUBAI"
  },
  {
    "code" : "7415",
    "display" : "NATABUCAURAVOU"
  },
  {
    "code" : "536",
    "display" : "NATABUDROYA"
  },
  {
    "code" : "562",
    "display" : "NATABUDROYA"
  },
  {
    "code" : "144",
    "display" : "NATABUGANO"
  },
  {
    "code" : "5276",
    "display" : "NATABUIBE"
  },
  {
    "code" : "10363",
    "display" : "NATABUICA"
  },
  {
    "code" : "10378",
    "display" : "NATABUICA"
  },
  {
    "code" : "10392",
    "display" : "NATABUICA"
  },
  {
    "code" : "10406",
    "display" : "NATABUICA"
  },
  {
    "code" : "10426",
    "display" : "NATABUICA"
  },
  {
    "code" : "10440",
    "display" : "NATABUICA"
  },
  {
    "code" : "10518",
    "display" : "NATABUICA"
  },
  {
    "code" : "4053",
    "display" : "NATABUIKA"
  },
  {
    "code" : "3649",
    "display" : "NATABUILAVA"
  },
  {
    "code" : "10652",
    "display" : "NATABUITAKA"
  },
  {
    "code" : "11035",
    "display" : "NATABUIVALU"
  },
  {
    "code" : "11058",
    "display" : "NATABUIVALU"
  },
  {
    "code" : "11603",
    "display" : "NATABUIVALU"
  },
  {
    "code" : "12966",
    "display" : "NATABUIVALU"
  },
  {
    "code" : "7355",
    "display" : "NATABUIVALU"
  },
  {
    "code" : "8131",
    "display" : "NATABUIVALU"
  },
  {
    "code" : "9050",
    "display" : "NATABUIVALU"
  },
  {
    "code" : "2025",
    "display" : "NATABUIVAU"
  },
  {
    "code" : "7883",
    "display" : "NATABUKAILE"
  },
  {
    "code" : "8033",
    "display" : "NATABUKAILE"
  },
  {
    "code" : "864",
    "display" : "NATABUKANIKANI"
  },
  {
    "code" : "9851",
    "display" : "NATABUKARA"
  },
  {
    "code" : "7191",
    "display" : "NATABUKARAWA"
  },
  {
    "code" : "7522",
    "display" : "NATABUKURO"
  },
  {
    "code" : "9111",
    "display" : "NATABULALE"
  },
  {
    "code" : "7950",
    "display" : "NATABULOLOMA"
  },
  {
    "code" : "7967",
    "display" : "NATABULOLOMA"
  },
  {
    "code" : "590",
    "display" : "NATABUMAGITI"
  },
  {
    "code" : "868",
    "display" : "NATABUMAGITI"
  },
  {
    "code" : "6383",
    "display" : "NATABUMASEI"
  },
  {
    "code" : "22",
    "display" : "NATABUNIVULAGI"
  },
  {
    "code" : "12891",
    "display" : "NATABUQAU"
  },
  {
    "code" : "7591",
    "display" : "NATABUQAU"
  },
  {
    "code" : "9302",
    "display" : "NATABUQAU"
  },
  {
    "code" : "9384",
    "display" : "NATABUQAU"
  },
  {
    "code" : "9439",
    "display" : "NATABUQAU"
  },
  {
    "code" : "9898",
    "display" : "NATABUQAU"
  },
  {
    "code" : "12402",
    "display" : "NATABUQOLI"
  },
  {
    "code" : "3354",
    "display" : "NATABURITI"
  },
  {
    "code" : "18",
    "display" : "NATABUROGO"
  },
  {
    "code" : "11461",
    "display" : "NATABUROKOROKO"
  },
  {
    "code" : "3697",
    "display" : "NATABURUA"
  },
  {
    "code" : "10775",
    "display" : "NATABUSERU"
  },
  {
    "code" : "869",
    "display" : "NATABUSOSO"
  },
  {
    "code" : "3209",
    "display" : "NATABUTADUGU"
  },
  {
    "code" : "12473",
    "display" : "NATABUTALE"
  },
  {
    "code" : "12522",
    "display" : "NATABUTALE"
  },
  {
    "code" : "12622",
    "display" : "NATABUTALE"
  },
  {
    "code" : "7351",
    "display" : "NATABUTALE"
  },
  {
    "code" : "7395",
    "display" : "NATABUTALE"
  },
  {
    "code" : "9103",
    "display" : "NATABUTALE"
  },
  {
    "code" : "9176",
    "display" : "NATABUTALE"
  },
  {
    "code" : "476",
    "display" : "NATABUTOGO"
  },
  {
    "code" : "1792",
    "display" : "NATABUTU"
  },
  {
    "code" : "9151",
    "display" : "NATABUUVI"
  },
  {
    "code" : "8990",
    "display" : "NATABUVUTO"
  },
  {
    "code" : "12548",
    "display" : "NATABUWAI"
  },
  {
    "code" : "2966",
    "display" : "NATABUYALEWA"
  },
  {
    "code" : "7714",
    "display" : "NATABUYALEWA"
  },
  {
    "code" : "11379",
    "display" : "NATABUYAQONA"
  },
  {
    "code" : "11391",
    "display" : "NATABUYAQONA"
  },
  {
    "code" : "2541",
    "display" : "NATADRA"
  },
  {
    "code" : "7535",
    "display" : "NATADRAIVOCE"
  },
  {
    "code" : "12872",
    "display" : "NATAGINI"
  },
  {
    "code" : "2713",
    "display" : "NATAIVEI"
  },
  {
    "code" : "10154",
    "display" : "NATAKALA"
  },
  {
    "code" : "12322",
    "display" : "NATAKALA"
  },
  {
    "code" : "3105",
    "display" : "NATAKALA"
  },
  {
    "code" : "795",
    "display" : "NATAKALA"
  },
  {
    "code" : "12308",
    "display" : "NATAKALI"
  },
  {
    "code" : "11151",
    "display" : "NATAKANIA"
  },
  {
    "code" : "6857",
    "display" : "NATAKATAKA"
  },
  {
    "code" : "10681",
    "display" : "NATAKI"
  },
  {
    "code" : "9146",
    "display" : "NATAKITAKI"
  },
  {
    "code" : "11421",
    "display" : "NATALA"
  },
  {
    "code" : "186",
    "display" : "NATALADRAU"
  },
  {
    "code" : "8079",
    "display" : "NATALATALA"
  },
  {
    "code" : "8092",
    "display" : "NATALATALA"
  },
  {
    "code" : "6048",
    "display" : "NATALAU"
  },
  {
    "code" : "9518",
    "display" : "NATALAU"
  },
  {
    "code" : "4720",
    "display" : "NATALAVUTU"
  },
  {
    "code" : "8386",
    "display" : "NATALAWA"
  },
  {
    "code" : "4043",
    "display" : "NATALE"
  },
  {
    "code" : "8324",
    "display" : "NATALE"
  },
  {
    "code" : "236",
    "display" : "NATALECAKE"
  },
  {
    "code" : "279",
    "display" : "NATALECAKE"
  },
  {
    "code" : "9850",
    "display" : "NATALECAKE"
  },
  {
    "code" : "12769",
    "display" : "NATALEKOTO"
  },
  {
    "code" : "12153",
    "display" : "NATALEVA"
  },
  {
    "code" : "7913",
    "display" : "NATALEYA"
  },
  {
    "code" : "650",
    "display" : "NATAMABULU"
  },
  {
    "code" : "5337",
    "display" : "NATAMALECA"
  },
  {
    "code" : "288",
    "display" : "NATAMASIRI"
  },
  {
    "code" : "648",
    "display" : "NATAMAVAKARUA"
  },
  {
    "code" : "8479",
    "display" : "NATAMAYAWA"
  },
  {
    "code" : "11417",
    "display" : "NATAQASIQASI"
  },
  {
    "code" : "1088",
    "display" : "NATAQIRI"
  },
  {
    "code" : "11633",
    "display" : "NATAQIRI"
  },
  {
    "code" : "7436",
    "display" : "NATAQIRITAWA"
  },
  {
    "code" : "1162",
    "display" : "NATARA"
  },
  {
    "code" : "1288",
    "display" : "NATARA"
  },
  {
    "code" : "1344",
    "display" : "NATARA"
  },
  {
    "code" : "3608",
    "display" : "NATARAGANIU"
  },
  {
    "code" : "11307",
    "display" : "NATARAIROVU"
  },
  {
    "code" : "5488",
    "display" : "NATARAIVOLO"
  },
  {
    "code" : "12182",
    "display" : "NATARAKEIBAU"
  },
  {
    "code" : "3870",
    "display" : "NATARAQELEQELE"
  },
  {
    "code" : "4458",
    "display" : "NATARATARAWAU"
  },
  {
    "code" : "11851",
    "display" : "NATARATURAGA"
  },
  {
    "code" : "10593",
    "display" : "NATARAWA"
  },
  {
    "code" : "2481",
    "display" : "NATARAWAU"
  },
  {
    "code" : "472",
    "display" : "NATARUTARU"
  },
  {
    "code" : "2355",
    "display" : "NATASARA"
  },
  {
    "code" : "7719",
    "display" : "NATASARA"
  },
  {
    "code" : "1472",
    "display" : "NATATAGIA"
  },
  {
    "code" : "1748",
    "display" : "NATATAGIA"
  },
  {
    "code" : "1782",
    "display" : "NATATAGIA"
  },
  {
    "code" : "5529",
    "display" : "NATATAVUBOKOLA"
  },
  {
    "code" : "11399",
    "display" : "NATATAWALE"
  },
  {
    "code" : "669",
    "display" : "NATATOKA"
  },
  {
    "code" : "10623",
    "display" : "NATAU"
  },
  {
    "code" : "8113",
    "display" : "NATAUBULA"
  },
  {
    "code" : "12844",
    "display" : "NATAUCAKE"
  },
  {
    "code" : "9393",
    "display" : "NATAUCAKE"
  },
  {
    "code" : "11169",
    "display" : "NATAUKALELE"
  },
  {
    "code" : "7825",
    "display" : "NATAULAWA"
  },
  {
    "code" : "547",
    "display" : "NATAULU"
  },
  {
    "code" : "9260",
    "display" : "NATAUNAKI"
  },
  {
    "code" : "3332",
    "display" : "NATAUSAKE"
  },
  {
    "code" : "8912",
    "display" : "NATAUVAKARUA"
  },
  {
    "code" : "729",
    "display" : "NATAUVESI"
  },
  {
    "code" : "1134",
    "display" : "NATAUVIA"
  },
  {
    "code" : "1145",
    "display" : "NATAUVIA"
  },
  {
    "code" : "8574",
    "display" : "NATAUVOCO"
  },
  {
    "code" : "6540",
    "display" : "NATAUVOLI"
  },
  {
    "code" : "12900",
    "display" : "NATAUYA"
  },
  {
    "code" : "467",
    "display" : "NATAVACAKE"
  },
  {
    "code" : "11785",
    "display" : "NATAVAGA"
  },
  {
    "code" : "4673",
    "display" : "NATAVAGA"
  },
  {
    "code" : "8485",
    "display" : "NATAVAIYATA"
  },
  {
    "code" : "9487",
    "display" : "NATAVALILI"
  },
  {
    "code" : "6038",
    "display" : "NATAVASARA"
  },
  {
    "code" : "4499",
    "display" : "NATAVEA"
  },
  {
    "code" : "4505",
    "display" : "NATAVEA"
  },
  {
    "code" : "4530",
    "display" : "NATAVEA"
  },
  {
    "code" : "4794",
    "display" : "NATAVEA"
  },
  {
    "code" : "5619",
    "display" : "NATAVEA"
  },
  {
    "code" : "11467",
    "display" : "NATAVEYA"
  },
  {
    "code" : "1135",
    "display" : "NATAVINI"
  },
  {
    "code" : "5540",
    "display" : "NATAVISA"
  },
  {
    "code" : "5049",
    "display" : "NATAVO"
  },
  {
    "code" : "9547",
    "display" : "NATAVO"
  },
  {
    "code" : "12657",
    "display" : "NATAVORA"
  },
  {
    "code" : "11227",
    "display" : "NATAVOTAVO"
  },
  {
    "code" : "5524",
    "display" : "NATAVOTAVO"
  },
  {
    "code" : "495",
    "display" : "NATAVOTO"
  },
  {
    "code" : "4047",
    "display" : "NATAVUA"
  },
  {
    "code" : "1268",
    "display" : "NATAVUKI"
  },
  {
    "code" : "9300",
    "display" : "NATAVURANI"
  },
  {
    "code" : "5641",
    "display" : "NATAVURUSI"
  },
  {
    "code" : "3527",
    "display" : "NATAVUTO"
  },
  {
    "code" : "1646",
    "display" : "NATAWA"
  },
  {
    "code" : "5151",
    "display" : "NATAWAKE"
  },
  {
    "code" : "11433",
    "display" : "NATAWAKEDRAU"
  },
  {
    "code" : "3345",
    "display" : "NATAWALEKA"
  },
  {
    "code" : "3650",
    "display" : "NATAWALEVU"
  },
  {
    "code" : "8678",
    "display" : "NATAWALODRAU"
  },
  {
    "code" : "8319",
    "display" : "NATAWASERE"
  },
  {
    "code" : "488",
    "display" : "NATAWATAWADI"
  },
  {
    "code" : "567",
    "display" : "NATAWATAWADI"
  },
  {
    "code" : "8974",
    "display" : "NATAYANO"
  },
  {
    "code" : "7476",
    "display" : "NATEDRETEDRE"
  },
  {
    "code" : "5295",
    "display" : "NATEI"
  },
  {
    "code" : "5693",
    "display" : "NATEI"
  },
  {
    "code" : "4756",
    "display" : "NATEIKAWA"
  },
  {
    "code" : "9389",
    "display" : "NATEKATEKACA"
  },
  {
    "code" : "3841",
    "display" : "NATEKINI"
  },
  {
    "code" : "7538",
    "display" : "NATEKIVEIMATANA"
  },
  {
    "code" : "12154",
    "display" : "NATEKURU"
  },
  {
    "code" : "10769",
    "display" : "NATERUMAI"
  },
  {
    "code" : "7523",
    "display" : "NATERUMAI"
  },
  {
    "code" : "2275",
    "display" : "NATETE"
  },
  {
    "code" : "4374",
    "display" : "NATEVA"
  },
  {
    "code" : "2591",
    "display" : "NATEWA"
  },
  {
    "code" : "1082",
    "display" : "NATIA"
  },
  {
    "code" : "1120",
    "display" : "NATIA"
  },
  {
    "code" : "12702",
    "display" : "NATIBITIBI"
  },
  {
    "code" : "3134",
    "display" : "NATIGARU"
  },
  {
    "code" : "11410",
    "display" : "NATIKAI"
  },
  {
    "code" : "3842",
    "display" : "NATIKO"
  },
  {
    "code" : "3873",
    "display" : "NATIKO"
  },
  {
    "code" : "10885",
    "display" : "NATIKODAKILI"
  },
  {
    "code" : "10909",
    "display" : "NATIKORIWACA"
  },
  {
    "code" : "12637",
    "display" : "NATIKOTIKO"
  },
  {
    "code" : "9508",
    "display" : "NATIKOVAKASAKEA"
  },
  {
    "code" : "10678",
    "display" : "NATIKOVINAKA"
  },
  {
    "code" : "3368",
    "display" : "NATIKOYADUA"
  },
  {
    "code" : "3479",
    "display" : "NATIKOYADUA"
  },
  {
    "code" : "3674",
    "display" : "NATIKOYADUA"
  },
  {
    "code" : "3687",
    "display" : "NATIKOYADUA"
  },
  {
    "code" : "3733",
    "display" : "NATIKOYADUA"
  },
  {
    "code" : "3752",
    "display" : "NATIKOYADUA"
  },
  {
    "code" : "1187",
    "display" : "NATIRAULEVU"
  },
  {
    "code" : "5289",
    "display" : "NATIRISOBETA"
  },
  {
    "code" : "1590",
    "display" : "NATIRIWACI"
  },
  {
    "code" : "2646",
    "display" : "NATIRO"
  },
  {
    "code" : "10367",
    "display" : "NATIROVA"
  },
  {
    "code" : "10382",
    "display" : "NATIROVA"
  },
  {
    "code" : "10396",
    "display" : "NATIROVA"
  },
  {
    "code" : "10410",
    "display" : "NATIROVA"
  },
  {
    "code" : "10522",
    "display" : "NATIROVA"
  },
  {
    "code" : "7116",
    "display" : "NATIROVE"
  },
  {
    "code" : "10299",
    "display" : "NATITIRO"
  },
  {
    "code" : "5053",
    "display" : "NATIVA"
  },
  {
    "code" : "9243",
    "display" : "NATIVI"
  },
  {
    "code" : "9329",
    "display" : "NATIVI"
  },
  {
    "code" : "11861",
    "display" : "NATIVILI"
  },
  {
    "code" : "584",
    "display" : "NATIVODI"
  },
  {
    "code" : "5802",
    "display" : "NATO"
  },
  {
    "code" : "8742",
    "display" : "NATO"
  },
  {
    "code" : "9461",
    "display" : "NATO"
  },
  {
    "code" : "7296",
    "display" : "NATOA"
  },
  {
    "code" : "2982",
    "display" : "NATOAIKA"
  },
  {
    "code" : "7480",
    "display" : "NATOAIKA"
  },
  {
    "code" : "2961",
    "display" : "NATOARAU"
  },
  {
    "code" : "1697",
    "display" : "NATOBATINI"
  },
  {
    "code" : "1873",
    "display" : "NATOBATINI"
  },
  {
    "code" : "6021",
    "display" : "NATOBIMA"
  },
  {
    "code" : "2345",
    "display" : "NATOBU"
  },
  {
    "code" : "6473",
    "display" : "NATOBU"
  },
  {
    "code" : "7082",
    "display" : "NATOBUA"
  },
  {
    "code" : "7344",
    "display" : "NATOBUA"
  },
  {
    "code" : "9173",
    "display" : "NATOBUNIUCA(KAI BUA)"
  },
  {
    "code" : "10174",
    "display" : "NATODAMU"
  },
  {
    "code" : "9914",
    "display" : "NATODAMU"
  },
  {
    "code" : "5859",
    "display" : "NATODO"
  },
  {
    "code" : "11051",
    "display" : "NATODRE"
  },
  {
    "code" : "1292",
    "display" : "NATODROU"
  },
  {
    "code" : "5452",
    "display" : "NATOEOVU"
  },
  {
    "code" : "5678",
    "display" : "NATOEOVU"
  },
  {
    "code" : "4018",
    "display" : "NATOGA"
  },
  {
    "code" : "6682",
    "display" : "NATOGA"
  },
  {
    "code" : "11459",
    "display" : "NATOGADRAVU"
  },
  {
    "code" : "484",
    "display" : "NATOGO"
  },
  {
    "code" : "670",
    "display" : "NATOGO"
  },
  {
    "code" : "799",
    "display" : "NATOGO"
  },
  {
    "code" : "990",
    "display" : "NATOGO"
  },
  {
    "code" : "11248",
    "display" : "NATOKA (KAI NASATOGO)"
  },
  {
    "code" : "12544",
    "display" : "NATOKABONA"
  },
  {
    "code" : "9443",
    "display" : "NATOKAIBURE"
  },
  {
    "code" : "6492",
    "display" : "NATOKAIKA"
  },
  {
    "code" : "10935",
    "display" : "NATOKALAU"
  },
  {
    "code" : "11055",
    "display" : "NATOKALAU"
  },
  {
    "code" : "12481",
    "display" : "NATOKALAU"
  },
  {
    "code" : "3487",
    "display" : "NATOKALAU"
  },
  {
    "code" : "7177",
    "display" : "NATOKALAU"
  },
  {
    "code" : "9828",
    "display" : "NATOKALAU"
  },
  {
    "code" : "10924",
    "display" : "NATOKANI"
  },
  {
    "code" : "782",
    "display" : "NATOKARAKI"
  },
  {
    "code" : "3973",
    "display" : "NATOKATOKA"
  },
  {
    "code" : "5054",
    "display" : "NATOKATOKAICAKE"
  },
  {
    "code" : "9488",
    "display" : "NATOKATUBU"
  },
  {
    "code" : "8114",
    "display" : "NATOKELE"
  },
  {
    "code" : "6934",
    "display" : "NATOKONA"
  },
  {
    "code" : "9544",
    "display" : "NATOKORIRI"
  },
  {
    "code" : "3601",
    "display" : "NATOKOSO"
  },
  {
    "code" : "544",
    "display" : "NATOKULU"
  },
  {
    "code" : "335",
    "display" : "NATOLA"
  },
  {
    "code" : "9129",
    "display" : "NATOLEVU"
  },
  {
    "code" : "5441",
    "display" : "NATONI"
  },
  {
    "code" : "9639",
    "display" : "NATONILOBA"
  },
  {
    "code" : "5763",
    "display" : "NATOQI"
  },
  {
    "code" : "4565",
    "display" : "NATORA"
  },
  {
    "code" : "4726",
    "display" : "NATORA"
  },
  {
    "code" : "4795",
    "display" : "NATORAGA"
  },
  {
    "code" : "6276",
    "display" : "NATORAU"
  },
  {
    "code" : "7077",
    "display" : "NATORAU"
  },
  {
    "code" : "797",
    "display" : "NATOREDAMU"
  },
  {
    "code" : "8917",
    "display" : "NATOREDAMU (KAI NADOKANA)"
  },
  {
    "code" : "5640",
    "display" : "NATOROKIDAKUNA"
  },
  {
    "code" : "2011",
    "display" : "NATOROTORO"
  },
  {
    "code" : "1557",
    "display" : "NATOSIA"
  },
  {
    "code" : "1640",
    "display" : "NATOSUI"
  },
  {
    "code" : "12703",
    "display" : "NATOTO"
  },
  {
    "code" : "12780",
    "display" : "NATOTO"
  },
  {
    "code" : "12789",
    "display" : "NATOTO"
  },
  {
    "code" : "6327",
    "display" : "NATOTO"
  },
  {
    "code" : "8890",
    "display" : "NATOTOTO"
  },
  {
    "code" : "8909",
    "display" : "NATOTOTO"
  },
  {
    "code" : "8967",
    "display" : "NATOTOTO"
  },
  {
    "code" : "10776",
    "display" : "NATOVA"
  },
  {
    "code" : "4741",
    "display" : "NATOVA"
  },
  {
    "code" : "4743",
    "display" : "NATOVA"
  },
  {
    "code" : "1055",
    "display" : "NATOVATU"
  },
  {
    "code" : "3135",
    "display" : "NATOVATU"
  },
  {
    "code" : "3501",
    "display" : "NATOVI"
  },
  {
    "code" : "7578",
    "display" : "NATOVOKASI"
  },
  {
    "code" : "8101",
    "display" : "NATOVOKASI"
  },
  {
    "code" : "12417",
    "display" : "NATOVOLA"
  },
  {
    "code" : "12498",
    "display" : "NATOVOLA"
  },
  {
    "code" : "1690",
    "display" : "NATOVOLI"
  },
  {
    "code" : "1866",
    "display" : "NATOVOLI"
  },
  {
    "code" : "1987",
    "display" : "NATOVOLI"
  },
  {
    "code" : "930",
    "display" : "NATOVUKA"
  },
  {
    "code" : "3547",
    "display" : "NATOVUMAI"
  },
  {
    "code" : "9001",
    "display" : "NATOVUTIVUTI"
  },
  {
    "code" : "9678",
    "display" : "NATOWA"
  },
  {
    "code" : "2963",
    "display" : "NATOWARAU"
  },
  {
    "code" : "12138",
    "display" : "NATOYOVU"
  },
  {
    "code" : "4269",
    "display" : "NATOYOVU"
  },
  {
    "code" : "12910",
    "display" : "NATUA"
  },
  {
    "code" : "2971",
    "display" : "NATUA"
  },
  {
    "code" : "8293",
    "display" : "NATUA"
  },
  {
    "code" : "696",
    "display" : "NATUAMUDU"
  },
  {
    "code" : "429",
    "display" : "NATUANIYARAWA"
  },
  {
    "code" : "10086",
    "display" : "NATUASALA"
  },
  {
    "code" : "667",
    "display" : "NATUATAMATA"
  },
  {
    "code" : "5893",
    "display" : "NATUATUA"
  },
  {
    "code" : "1349",
    "display" : "NATUBA"
  },
  {
    "code" : "8046",
    "display" : "NATUBACAGI"
  },
  {
    "code" : "701",
    "display" : "NATUBACULE"
  },
  {
    "code" : "11135",
    "display" : "NATUBAILAGI"
  },
  {
    "code" : "923",
    "display" : "NATUBAIMALOLO"
  },
  {
    "code" : "655",
    "display" : "NATUBAKINAVITI"
  },
  {
    "code" : "1808",
    "display" : "NATUBALETA"
  },
  {
    "code" : "7681",
    "display" : "NATUBANIKULA"
  },
  {
    "code" : "1400",
    "display" : "NATUBARA"
  },
  {
    "code" : "1293",
    "display" : "NATUBAREWA"
  },
  {
    "code" : "634",
    "display" : "NATUBASA"
  },
  {
    "code" : "8758",
    "display" : "NATUBASA(KAI NAVATULEVU)"
  },
  {
    "code" : "208",
    "display" : "NATUBASALATO"
  },
  {
    "code" : "12566",
    "display" : "NATUBATUBA"
  },
  {
    "code" : "847",
    "display" : "NATUBATUBATO"
  },
  {
    "code" : "3847",
    "display" : "NATUBAVAKOLI"
  },
  {
    "code" : "3876",
    "display" : "NATUBAVAKOLI"
  },
  {
    "code" : "277",
    "display" : "NATUBAWAI"
  },
  {
    "code" : "376",
    "display" : "NATUBAWAI"
  },
  {
    "code" : "853",
    "display" : "NATUBEKITOGA"
  },
  {
    "code" : "4182",
    "display" : "NATUBESARA"
  },
  {
    "code" : "3395",
    "display" : "NATUBEVUTU"
  },
  {
    "code" : "1905",
    "display" : "NATUBUCO"
  },
  {
    "code" : "1937",
    "display" : "NATUBUCO"
  },
  {
    "code" : "7533",
    "display" : "NATUCA"
  },
  {
    "code" : "7602",
    "display" : "NATUDRU"
  },
  {
    "code" : "7179",
    "display" : "NATUDRUKU"
  },
  {
    "code" : "11705",
    "display" : "NATUGOLE"
  },
  {
    "code" : "1100",
    "display" : "NATUICAKE"
  },
  {
    "code" : "8366",
    "display" : "NATUIDAKU"
  },
  {
    "code" : "8939",
    "display" : "NATUITATA"
  },
  {
    "code" : "11429",
    "display" : "NATUKACORO"
  },
  {
    "code" : "10923",
    "display" : "NATUKAI"
  },
  {
    "code" : "10927",
    "display" : "NATUKAI"
  },
  {
    "code" : "12037",
    "display" : "NATUKAI"
  },
  {
    "code" : "8260",
    "display" : "NATUKAMOCE"
  },
  {
    "code" : "1071",
    "display" : "NATUKANI"
  },
  {
    "code" : "12051",
    "display" : "NATUKAUMATE"
  },
  {
    "code" : "3049",
    "display" : "NATUKIQELE"
  },
  {
    "code" : "1632",
    "display" : "NATUKITA"
  },
  {
    "code" : "7730",
    "display" : "NATUKITUKI"
  },
  {
    "code" : "11228",
    "display" : "NATUKOLOKOLO"
  },
  {
    "code" : "11245",
    "display" : "NATUKOLOKOLO"
  },
  {
    "code" : "8486",
    "display" : "NATUKOLOKOLO"
  },
  {
    "code" : "10723",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "11483",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "11899",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "12079",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "12506",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "12533",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "1478",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "5649",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "9070",
    "display" : "NATUKOSOKOSO"
  },
  {
    "code" : "12938",
    "display" : "NATUKOSOKOSO(EXTINCT)"
  },
  {
    "code" : "3792",
    "display" : "NATUKOSOVA"
  },
  {
    "code" : "3805",
    "display" : "NATUKOSOVA"
  },
  {
    "code" : "3813",
    "display" : "NATUKOSOVA"
  },
  {
    "code" : "3819",
    "display" : "NATUKOSOVA"
  },
  {
    "code" : "7620",
    "display" : "NATUKUA"
  },
  {
    "code" : "11363",
    "display" : "NATUKUTA"
  },
  {
    "code" : "1398",
    "display" : "NATUKUTA"
  },
  {
    "code" : "237",
    "display" : "NATULA"
  },
  {
    "code" : "1136",
    "display" : "NATULEDELEDE"
  },
  {
    "code" : "11321",
    "display" : "NATULOA"
  },
  {
    "code" : "10221",
    "display" : "NATUMAI"
  },
  {
    "code" : "10285",
    "display" : "NATUMAI"
  },
  {
    "code" : "11583",
    "display" : "NATUNI"
  },
  {
    "code" : "5444",
    "display" : "NATUNIMATA"
  },
  {
    "code" : "3355",
    "display" : "NATUNUTU"
  },
  {
    "code" : "3110",
    "display" : "NATUNUWA"
  },
  {
    "code" : "5699",
    "display" : "NATURI"
  },
  {
    "code" : "10844",
    "display" : "NATURU"
  },
  {
    "code" : "11066",
    "display" : "NATURU"
  },
  {
    "code" : "11102",
    "display" : "NATURU"
  },
  {
    "code" : "11400",
    "display" : "NATURU"
  },
  {
    "code" : "11712",
    "display" : "NATURU"
  },
  {
    "code" : "11882",
    "display" : "NATURU"
  },
  {
    "code" : "3569",
    "display" : "NATURU"
  },
  {
    "code" : "2974",
    "display" : "NATURUA"
  },
  {
    "code" : "2566",
    "display" : "NATURUBU"
  },
  {
    "code" : "9380",
    "display" : "NATURUNIU"
  },
  {
    "code" : "11797",
    "display" : "NATURUTURUKULA"
  },
  {
    "code" : "10827",
    "display" : "NATUSARA"
  },
  {
    "code" : "7725",
    "display" : "NATUSARA"
  },
  {
    "code" : "6893",
    "display" : "NATUSASA"
  },
  {
    "code" : "7071",
    "display" : "NATUSASA"
  },
  {
    "code" : "11152",
    "display" : "NATUTALEA"
  },
  {
    "code" : "11416",
    "display" : "NATUTALEVA"
  },
  {
    "code" : "5663",
    "display" : "NATUTALIA"
  },
  {
    "code" : "11563",
    "display" : "NATUTORO"
  },
  {
    "code" : "1938",
    "display" : "NATUTU"
  },
  {
    "code" : "10798",
    "display" : "NATUTUNI"
  },
  {
    "code" : "2191",
    "display" : "NATUVA"
  },
  {
    "code" : "4006",
    "display" : "NATUVA"
  },
  {
    "code" : "6255",
    "display" : "NATUVAKACA"
  },
  {
    "code" : "5347",
    "display" : "NATUVAKASUKA"
  },
  {
    "code" : "5402",
    "display" : "NATUVAKASUKA"
  },
  {
    "code" : "3528",
    "display" : "NATUVALEVU"
  },
  {
    "code" : "1826",
    "display" : "NATUVATU"
  },
  {
    "code" : "9304",
    "display" : "NATUVATUVA"
  },
  {
    "code" : "9933",
    "display" : "NATUVATUVA"
  },
  {
    "code" : "9838",
    "display" : "NATUVEIKOSO"
  },
  {
    "code" : "1580",
    "display" : "NATUVISAKORO"
  },
  {
    "code" : "603",
    "display" : "NATUVIYALALA"
  },
  {
    "code" : "7952",
    "display" : "NATUVORA"
  },
  {
    "code" : "8029",
    "display" : "NATUVORA"
  },
  {
    "code" : "12724",
    "display" : "NATUVU"
  },
  {
    "code" : "1297",
    "display" : "NATUVU"
  },
  {
    "code" : "2682",
    "display" : "NATUVU"
  },
  {
    "code" : "2849",
    "display" : "NATUVU"
  },
  {
    "code" : "4392",
    "display" : "NATUVU"
  },
  {
    "code" : "5212",
    "display" : "NATUVU"
  },
  {
    "code" : "5788",
    "display" : "NATUVU"
  },
  {
    "code" : "6580",
    "display" : "NATUVU"
  },
  {
    "code" : "724",
    "display" : "NATUVULEVU"
  },
  {
    "code" : "158",
    "display" : "NATUWAI"
  },
  {
    "code" : "5286",
    "display" : "NATUWAI"
  },
  {
    "code" : "7958",
    "display" : "NAU"
  },
  {
    "code" : "2636",
    "display" : "NAUA"
  },
  {
    "code" : "6139",
    "display" : "NAUA"
  },
  {
    "code" : "11146",
    "display" : "NAUABALE"
  },
  {
    "code" : "577",
    "display" : "NAUABALE"
  },
  {
    "code" : "7358",
    "display" : "NAUACALA"
  },
  {
    "code" : "6086",
    "display" : "NAUAICOLO"
  },
  {
    "code" : "3678",
    "display" : "NAUAUA"
  },
  {
    "code" : "1280",
    "display" : "NAUAVA"
  },
  {
    "code" : "4535",
    "display" : "NAUCIA"
  },
  {
    "code" : "7846",
    "display" : "NAUCIWAIRUA"
  },
  {
    "code" : "8262",
    "display" : "NAUDEUDE"
  },
  {
    "code" : "2429",
    "display" : "NAUDRAU"
  },
  {
    "code" : "3103",
    "display" : "NAUDUI"
  },
  {
    "code" : "417",
    "display" : "NAUGACOKO"
  },
  {
    "code" : "10419",
    "display" : "NAUIKILINI"
  },
  {
    "code" : "532",
    "display" : "NAUKU"
  },
  {
    "code" : "3533",
    "display" : "NAULAGOLALI"
  },
  {
    "code" : "11004",
    "display" : "NAULANA"
  },
  {
    "code" : "1259",
    "display" : "NAULANA"
  },
  {
    "code" : "1685",
    "display" : "NAULANA"
  },
  {
    "code" : "9725",
    "display" : "NAULANA"
  },
  {
    "code" : "9102",
    "display" : "NAULAVAKARAU"
  },
  {
    "code" : "6102",
    "display" : "NAULAVOLI"
  },
  {
    "code" : "1603",
    "display" : "NAULI"
  },
  {
    "code" : "5798",
    "display" : "NAULI"
  },
  {
    "code" : "10553",
    "display" : "NAULIASI"
  },
  {
    "code" : "10894",
    "display" : "NAULU"
  },
  {
    "code" : "7052",
    "display" : "NAULU"
  },
  {
    "code" : "7465",
    "display" : "NAULUBOKOLA"
  },
  {
    "code" : "7738",
    "display" : "NAULUCAVU"
  },
  {
    "code" : "6771",
    "display" : "NAULUKAROWA"
  },
  {
    "code" : "6635",
    "display" : "NAULULU"
  },
  {
    "code" : "4353",
    "display" : "NAULUNI"
  },
  {
    "code" : "5458",
    "display" : "NAULUNI"
  },
  {
    "code" : "10157",
    "display" : "NAULUNIBOKOLA"
  },
  {
    "code" : "11574",
    "display" : "NAULUNIKOLI"
  },
  {
    "code" : "8944",
    "display" : "NAULUNIKORO"
  },
  {
    "code" : "468",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "5737",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "6507",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "6693",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "7707",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "9082",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "9096",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "9122",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "9143",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "8897",
    "display" : "NAULUNIVUAKA (KAI NACOLO)"
  },
  {
    "code" : "3421",
    "display" : "NAULUSOLO"
  },
  {
    "code" : "6340",
    "display" : "NAULUULU"
  },
  {
    "code" : "10372",
    "display" : "NAULUVATU"
  },
  {
    "code" : "10386",
    "display" : "NAULUVATU"
  },
  {
    "code" : "10415",
    "display" : "NAULUVATU"
  },
  {
    "code" : "10432",
    "display" : "NAULUVATU"
  },
  {
    "code" : "10446",
    "display" : "NAULUVATU"
  },
  {
    "code" : "10636",
    "display" : "NAULUVATU"
  },
  {
    "code" : "10755",
    "display" : "NAULUVATU"
  },
  {
    "code" : "11235",
    "display" : "NAULUVATU"
  },
  {
    "code" : "11514",
    "display" : "NAULUVATU"
  },
  {
    "code" : "11536",
    "display" : "NAULUVATU"
  },
  {
    "code" : "11683",
    "display" : "NAULUVATU"
  },
  {
    "code" : "11750",
    "display" : "NAULUVATU"
  },
  {
    "code" : "11914",
    "display" : "NAULUVATU"
  },
  {
    "code" : "11926",
    "display" : "NAULUVATU"
  },
  {
    "code" : "12032",
    "display" : "NAULUVATU"
  },
  {
    "code" : "12061",
    "display" : "NAULUVATU"
  },
  {
    "code" : "12156",
    "display" : "NAULUVATU"
  },
  {
    "code" : "12398",
    "display" : "NAULUVATU"
  },
  {
    "code" : "3373",
    "display" : "NAULUVATU"
  },
  {
    "code" : "3657",
    "display" : "NAULUVATU"
  },
  {
    "code" : "3682",
    "display" : "NAULUVATU"
  },
  {
    "code" : "3785",
    "display" : "NAULUVATU"
  },
  {
    "code" : "3801",
    "display" : "NAULUVATU"
  },
  {
    "code" : "4227",
    "display" : "NAULUVATU"
  },
  {
    "code" : "4239",
    "display" : "NAULUVATU"
  },
  {
    "code" : "4334",
    "display" : "NAULUVATU"
  },
  {
    "code" : "5005",
    "display" : "NAULUVATU"
  },
  {
    "code" : "5021",
    "display" : "NAULUVATU"
  },
  {
    "code" : "5511",
    "display" : "NAULUVATU"
  },
  {
    "code" : "5631",
    "display" : "NAULUVATU"
  },
  {
    "code" : "6802",
    "display" : "NAULUVATU"
  },
  {
    "code" : "7033",
    "display" : "NAULUVATU"
  },
  {
    "code" : "7165",
    "display" : "NAULUVATU"
  },
  {
    "code" : "7275",
    "display" : "NAULUVATU"
  },
  {
    "code" : "7607",
    "display" : "NAULUVATU"
  },
  {
    "code" : "7821",
    "display" : "NAULUVATU"
  },
  {
    "code" : "7985",
    "display" : "NAULUVATU"
  },
  {
    "code" : "8090",
    "display" : "NAULUVATU"
  },
  {
    "code" : "11081",
    "display" : "NAULUVATUIWAI"
  },
  {
    "code" : "8270",
    "display" : "NAULUVEVEWA"
  },
  {
    "code" : "1113",
    "display" : "NAUMAGALEVU"
  },
  {
    "code" : "11215",
    "display" : "NAUMI"
  },
  {
    "code" : "12203",
    "display" : "NAUMI"
  },
  {
    "code" : "2252",
    "display" : "NAUMURUA"
  },
  {
    "code" : "5817",
    "display" : "NAUMUUMU"
  },
  {
    "code" : "11805",
    "display" : "NAUMUUNU"
  },
  {
    "code" : "2136",
    "display" : "NAURA"
  },
  {
    "code" : "11915",
    "display" : "NAURANIBULI"
  },
  {
    "code" : "2874",
    "display" : "NAURUURU"
  },
  {
    "code" : "2835",
    "display" : "NAUSA"
  },
  {
    "code" : "10098",
    "display" : "NAUSANA"
  },
  {
    "code" : "5255",
    "display" : "NAUSE"
  },
  {
    "code" : "12251",
    "display" : "NAUSI"
  },
  {
    "code" : "2603",
    "display" : "NAUSI"
  },
  {
    "code" : "11575",
    "display" : "NAUSONISIGA"
  },
  {
    "code" : "11697",
    "display" : "NAUSONISIGA"
  },
  {
    "code" : "3328",
    "display" : "NAUSORI"
  },
  {
    "code" : "4044",
    "display" : "NAUTAVA"
  },
  {
    "code" : "5214",
    "display" : "NAUTO"
  },
  {
    "code" : "9958",
    "display" : "NAUTO"
  },
  {
    "code" : "2105",
    "display" : "NAUTOBUCO"
  },
  {
    "code" : "12223",
    "display" : "NAUTOCAGO"
  },
  {
    "code" : "6408",
    "display" : "NAUTODAMU"
  },
  {
    "code" : "12033",
    "display" : "NAUTODOROU"
  },
  {
    "code" : "1457",
    "display" : "NAUTODROKA"
  },
  {
    "code" : "5348",
    "display" : "NAUTODUA"
  },
  {
    "code" : "3086",
    "display" : "NAUTOKARAKARAWA"
  },
  {
    "code" : "3111",
    "display" : "NAUTOKARAKARAWA"
  },
  {
    "code" : "12103",
    "display" : "NAUTOKAVUKAVU"
  },
  {
    "code" : "2205",
    "display" : "NAUTOKEIVUYA"
  },
  {
    "code" : "10943",
    "display" : "NAUTOKURO"
  },
  {
    "code" : "5145",
    "display" : "NAUTOLEKA"
  },
  {
    "code" : "4170",
    "display" : "NAUTOLOA"
  },
  {
    "code" : "10863",
    "display" : "NAUTOLOLO"
  },
  {
    "code" : "6705",
    "display" : "NAUTOLOLO"
  },
  {
    "code" : "9202",
    "display" : "NAUTONA"
  },
  {
    "code" : "10576",
    "display" : "NAUTONABO"
  },
  {
    "code" : "10689",
    "display" : "NAUTONABO"
  },
  {
    "code" : "5015",
    "display" : "NAUTONI"
  },
  {
    "code" : "5174",
    "display" : "NAUTONI"
  },
  {
    "code" : "1933",
    "display" : "NAUTONIBULU"
  },
  {
    "code" : "1954",
    "display" : "NAUTONIBULU"
  },
  {
    "code" : "3629",
    "display" : "NAUTONITEI"
  },
  {
    "code" : "3693",
    "display" : "NAUTONITEI"
  },
  {
    "code" : "2222",
    "display" : "NAUTOPUAKA"
  },
  {
    "code" : "2261",
    "display" : "NAUTOQAQA"
  },
  {
    "code" : "2570",
    "display" : "NAUTOSOLO"
  },
  {
    "code" : "6677",
    "display" : "NAUTOSONI"
  },
  {
    "code" : "5694",
    "display" : "NAUTOVATU"
  },
  {
    "code" : "12296",
    "display" : "NAUTOVERATA"
  },
  {
    "code" : "5625",
    "display" : "NAUTOVERATA"
  },
  {
    "code" : "4034",
    "display" : "NAUTOVOLA"
  },
  {
    "code" : "5533",
    "display" : "NAUTOVULA"
  },
  {
    "code" : "2880",
    "display" : "NAUTOVUSO"
  },
  {
    "code" : "12486",
    "display" : "NAUTU"
  },
  {
    "code" : "12759",
    "display" : "NAUTU"
  },
  {
    "code" : "4393",
    "display" : "NAUTU"
  },
  {
    "code" : "6251",
    "display" : "NAUTU"
  },
  {
    "code" : "7475",
    "display" : "NAUTU"
  },
  {
    "code" : "4048",
    "display" : "NAUTU-UTU"
  },
  {
    "code" : "4194",
    "display" : "NAUTU-UTU"
  },
  {
    "code" : "10953",
    "display" : "NAUTULOA"
  },
  {
    "code" : "4861",
    "display" : "NAUTUTU"
  },
  {
    "code" : "965",
    "display" : "NAUTUTU"
  },
  {
    "code" : "12286",
    "display" : "NAUTUUTU"
  },
  {
    "code" : "2026",
    "display" : "NAUTUUTU"
  },
  {
    "code" : "6183",
    "display" : "NAUTUUTU"
  },
  {
    "code" : "7265",
    "display" : "NAUTUWALE"
  },
  {
    "code" : "7605",
    "display" : "NAUVIDRA"
  },
  {
    "code" : "10633",
    "display" : "NAUVIUVI"
  },
  {
    "code" : "11437",
    "display" : "NAUVOLE"
  },
  {
    "code" : "6460",
    "display" : "NAUVU"
  },
  {
    "code" : "6741",
    "display" : "NAUWA"
  },
  {
    "code" : "11783",
    "display" : "NAUWAUWA"
  },
  {
    "code" : "11473",
    "display" : "NAUWE"
  },
  {
    "code" : "12863",
    "display" : "NAUWE"
  },
  {
    "code" : "8898",
    "display" : "NAUWE (KAI SAIVOU)"
  },
  {
    "code" : "6526",
    "display" : "NAUWEA"
  },
  {
    "code" : "6260",
    "display" : "NAUWEYA"
  },
  {
    "code" : "2176",
    "display" : "NAVACA"
  },
  {
    "code" : "1809",
    "display" : "NAVACAKE"
  },
  {
    "code" : "12928",
    "display" : "NAVACIA"
  },
  {
    "code" : "148",
    "display" : "NAVACIDRAVI"
  },
  {
    "code" : "574",
    "display" : "NAVADALILI"
  },
  {
    "code" : "1215",
    "display" : "NAVADAMU"
  },
  {
    "code" : "7843",
    "display" : "NAVADIGA"
  },
  {
    "code" : "12413",
    "display" : "NAVADRA"
  },
  {
    "code" : "3683",
    "display" : "NAVADRA"
  },
  {
    "code" : "4003",
    "display" : "NAVADRA"
  },
  {
    "code" : "4868",
    "display" : "NAVADRA"
  },
  {
    "code" : "6171",
    "display" : "NAVADRA"
  },
  {
    "code" : "836",
    "display" : "NAVADRA"
  },
  {
    "code" : "11324",
    "display" : "NAVADUGU"
  },
  {
    "code" : "8798",
    "display" : "NAVADUGU"
  },
  {
    "code" : "9453",
    "display" : "NAVADUGU"
  },
  {
    "code" : "5019",
    "display" : "NAVAGA"
  },
  {
    "code" : "6680",
    "display" : "NAVAGA"
  },
  {
    "code" : "3830",
    "display" : "NAVAGASAVOSA"
  },
  {
    "code" : "4014",
    "display" : "NAVAI"
  },
  {
    "code" : "754",
    "display" : "NAVAILEA"
  },
  {
    "code" : "9987",
    "display" : "NAVAIVAI"
  },
  {
    "code" : "5420",
    "display" : "NAVAIWAI"
  },
  {
    "code" : "1735",
    "display" : "NAVAKA"
  },
  {
    "code" : "1776",
    "display" : "NAVAKA"
  },
  {
    "code" : "2240",
    "display" : "NAVAKA"
  },
  {
    "code" : "2946",
    "display" : "NAVAKA"
  },
  {
    "code" : "5873",
    "display" : "NAVAKABAVATU"
  },
  {
    "code" : "886",
    "display" : "NAVAKABOJIYAVU"
  },
  {
    "code" : "59",
    "display" : "NAVAKABOTEYAVU"
  },
  {
    "code" : "10146",
    "display" : "NAVAKABOTIYAVU"
  },
  {
    "code" : "12444",
    "display" : "NAVAKABOTIYAVU"
  },
  {
    "code" : "7168",
    "display" : "NAVAKABOTIYAVU"
  },
  {
    "code" : "7269",
    "display" : "NAVAKABOTIYAVU"
  },
  {
    "code" : "7772",
    "display" : "NAVAKABOTIYAVU"
  },
  {
    "code" : "9027",
    "display" : "NAVAKABOTIYAVU"
  },
  {
    "code" : "812",
    "display" : "NAVAKACAKETIA"
  },
  {
    "code" : "12990",
    "display" : "NAVAKACAVATAKI"
  },
  {
    "code" : "1251",
    "display" : "NAVAKACAVUSAI"
  },
  {
    "code" : "12120",
    "display" : "NAVAKACAWIRIWIRI"
  },
  {
    "code" : "4758",
    "display" : "NAVAKACEKOKO"
  },
  {
    "code" : "3802",
    "display" : "NAVAKACOKO"
  },
  {
    "code" : "4629",
    "display" : "NAVAKACURU"
  },
  {
    "code" : "11713",
    "display" : "NAVAKADAKUSIGA"
  },
  {
    "code" : "499",
    "display" : "NAVAKADALILI"
  },
  {
    "code" : "919",
    "display" : "NAVAKADALILI"
  },
  {
    "code" : "10781",
    "display" : "NAVAKADAWA"
  },
  {
    "code" : "833",
    "display" : "NAVAKADEVO"
  },
  {
    "code" : "12866",
    "display" : "NAVAKADINADINA"
  },
  {
    "code" : "12741",
    "display" : "NAVAKADIWAIWAI"
  },
  {
    "code" : "3062",
    "display" : "NAVAKADRANU"
  },
  {
    "code" : "5181",
    "display" : "NAVAKADRELIKU"
  },
  {
    "code" : "3034",
    "display" : "NAVAKADRUGU"
  },
  {
    "code" : "1812",
    "display" : "NAVAKAI"
  },
  {
    "code" : "3753",
    "display" : "NAVAKAI"
  },
  {
    "code" : "3265",
    "display" : "NAVAKAILEWA"
  },
  {
    "code" : "3296",
    "display" : "NAVAKAILEWA"
  },
  {
    "code" : "4315",
    "display" : "NAVAKAILEWA"
  },
  {
    "code" : "7917",
    "display" : "NAVAKAISAI"
  },
  {
    "code" : "12197",
    "display" : "NAVAKAISAISA"
  },
  {
    "code" : "12261",
    "display" : "NAVAKALAICIBI"
  },
  {
    "code" : "5884",
    "display" : "NAVAKALAMA"
  },
  {
    "code" : "12233",
    "display" : "NAVAKALEBA"
  },
  {
    "code" : "11116",
    "display" : "NAVAKALECALECA"
  },
  {
    "code" : "5582",
    "display" : "NAVAKALEMOA"
  },
  {
    "code" : "5433",
    "display" : "NAVAKALEMOLEMO"
  },
  {
    "code" : "6614",
    "display" : "NAVAKALEVA"
  },
  {
    "code" : "12705",
    "display" : "NAVAKALEWA"
  },
  {
    "code" : "7271",
    "display" : "NAVAKALEWA"
  },
  {
    "code" : "12674",
    "display" : "NAVAKALEWA(BETE)"
  },
  {
    "code" : "11942",
    "display" : "NAVAKALOTOYA"
  },
  {
    "code" : "9525",
    "display" : "NAVAKALUTUNIQELE"
  },
  {
    "code" : "2610",
    "display" : "NAVAKAMADATU"
  },
  {
    "code" : "10006",
    "display" : "NAVAKAMALUTUNABULA"
  },
  {
    "code" : "10121",
    "display" : "NAVAKAMALUTUNABULA"
  },
  {
    "code" : "3189",
    "display" : "NAVAKAMAWAKA"
  },
  {
    "code" : "6022",
    "display" : "NAVAKARABU"
  },
  {
    "code" : "12912",
    "display" : "NAVAKARAIVALU"
  },
  {
    "code" : "9934",
    "display" : "NAVAKARAKARA"
  },
  {
    "code" : "6434",
    "display" : "NAVAKARAKIRAKI"
  },
  {
    "code" : "4619",
    "display" : "NAVAKARATA"
  },
  {
    "code" : "10093",
    "display" : "NAVAKARAVI"
  },
  {
    "code" : "9533",
    "display" : "NAVAKARAVI"
  },
  {
    "code" : "3619",
    "display" : "NAVAKAREVUREVU"
  },
  {
    "code" : "5327",
    "display" : "NAVAKAREWAREWA"
  },
  {
    "code" : "10479",
    "display" : "NAVAKAROSA"
  },
  {
    "code" : "3890",
    "display" : "NAVAKARUKU"
  },
  {
    "code" : "5626",
    "display" : "NAVAKARUSAIVALU"
  },
  {
    "code" : "6684",
    "display" : "NAVAKASA"
  },
  {
    "code" : "5933",
    "display" : "NAVAKASAGOGO"
  },
  {
    "code" : "10627",
    "display" : "NAVAKASERE"
  },
  {
    "code" : "10845",
    "display" : "NAVAKASERE"
  },
  {
    "code" : "12706",
    "display" : "NAVAKASEVASEVA"
  },
  {
    "code" : "7254",
    "display" : "NAVAKASIBIVANUA"
  },
  {
    "code" : "7229",
    "display" : "NAVAKASIBIWAI"
  },
  {
    "code" : "5911",
    "display" : "NAVAKASIGA"
  },
  {
    "code" : "6501",
    "display" : "NAVAKASIGA"
  },
  {
    "code" : "12801",
    "display" : "NAVAKASIGALAWA"
  },
  {
    "code" : "3346",
    "display" : "NAVAKASIGANI"
  },
  {
    "code" : "9671",
    "display" : "NAVAKASIGANILAWA"
  },
  {
    "code" : "4797",
    "display" : "NAVAKASIRIBUSA"
  },
  {
    "code" : "5906",
    "display" : "NAVAKASOBU"
  },
  {
    "code" : "8289",
    "display" : "NAVAKATALESAU"
  },
  {
    "code" : "8417",
    "display" : "NAVAKATALESAU"
  },
  {
    "code" : "5186",
    "display" : "NAVAKATANIULIA"
  },
  {
    "code" : "12728",
    "display" : "NAVAKATOBEYAVU"
  },
  {
    "code" : "12803",
    "display" : "NAVAKATOVONIDUNA"
  },
  {
    "code" : "4875",
    "display" : "NAVAKATURAGA"
  },
  {
    "code" : "4871",
    "display" : "NAVAKATURGA"
  },
  {
    "code" : "3523",
    "display" : "NAVAKAUNU"
  },
  {
    "code" : "4574",
    "display" : "NAVAKAVANUA"
  },
  {
    "code" : "8667",
    "display" : "NAVAKAVIWAI"
  },
  {
    "code" : "9138",
    "display" : "NAVAKAVOLI"
  },
  {
    "code" : "1703",
    "display" : "NAVAKAVOTUWAQA"
  },
  {
    "code" : "1879",
    "display" : "NAVAKAVOTUWAQA"
  },
  {
    "code" : "9363",
    "display" : "NAVAKAVUA"
  },
  {
    "code" : "1003",
    "display" : "NAVAKAVUKUYA"
  },
  {
    "code" : "8878",
    "display" : "NAVAKAVUNAVATA"
  },
  {
    "code" : "12890",
    "display" : "NAVAKAVUTI"
  },
  {
    "code" : "7428",
    "display" : "NAVAKAVUTI"
  },
  {
    "code" : "40",
    "display" : "NAVAKAVUTO"
  },
  {
    "code" : "3087",
    "display" : "NAVAKAYARUSUKI"
  },
  {
    "code" : "11213",
    "display" : "NAVAKAYAVUTABUA"
  },
  {
    "code" : "11250",
    "display" : "NAVAKAYAVUTABUA"
  },
  {
    "code" : "6559",
    "display" : "NAVAKOCA"
  },
  {
    "code" : "3360",
    "display" : "NAVAKUBU"
  },
  {
    "code" : "3416",
    "display" : "NAVAKUBU"
  },
  {
    "code" : "8615",
    "display" : "NAVAKURUIVALU"
  },
  {
    "code" : "8804",
    "display" : "NAVAKURUIVALU"
  },
  {
    "code" : "2891",
    "display" : "NAVALA"
  },
  {
    "code" : "3880",
    "display" : "NAVALA"
  },
  {
    "code" : "4422",
    "display" : "NAVALA"
  },
  {
    "code" : "8488",
    "display" : "NAVALA"
  },
  {
    "code" : "9134",
    "display" : "NAVALECAVA"
  },
  {
    "code" : "5975",
    "display" : "NAVALEDRAVU"
  },
  {
    "code" : "9881",
    "display" : "NAVALEKAU"
  },
  {
    "code" : "1508",
    "display" : "NAVALEKULA"
  },
  {
    "code" : "1532",
    "display" : "NAVALEKULA"
  },
  {
    "code" : "9536",
    "display" : "NAVALEKUTU"
  },
  {
    "code" : "9004",
    "display" : "NAVALELAWA"
  },
  {
    "code" : "9016",
    "display" : "NAVALELAWA"
  },
  {
    "code" : "1516",
    "display" : "NAVALEVAKALOLO"
  },
  {
    "code" : "8326",
    "display" : "NAVALEVALE"
  },
  {
    "code" : "9131",
    "display" : "NAVALEVATU"
  },
  {
    "code" : "12435",
    "display" : "NAVALEYAWA"
  },
  {
    "code" : "7230",
    "display" : "NAVALI"
  },
  {
    "code" : "11209",
    "display" : "NAVALILI"
  },
  {
    "code" : "6792",
    "display" : "NAVALIVALI"
  },
  {
    "code" : "12983",
    "display" : "NAVALULU"
  },
  {
    "code" : "10179",
    "display" : "NAVAMALUA"
  },
  {
    "code" : "651",
    "display" : "NAVANI"
  },
  {
    "code" : "7135",
    "display" : "NAVANIQA"
  },
  {
    "code" : "10187",
    "display" : "NAVANUACA"
  },
  {
    "code" : "10198",
    "display" : "NAVANUACA"
  },
  {
    "code" : "10211",
    "display" : "NAVANUACA"
  },
  {
    "code" : "9407",
    "display" : "NAVANUACA"
  },
  {
    "code" : "9398",
    "display" : "NAVANUALEVU"
  },
  {
    "code" : "406",
    "display" : "NAVARAKIEKUBU"
  },
  {
    "code" : "11632",
    "display" : "NAVARANIU"
  },
  {
    "code" : "12068",
    "display" : "NAVARANIU"
  },
  {
    "code" : "407",
    "display" : "NAVARO"
  },
  {
    "code" : "444",
    "display" : "NAVAROGO"
  },
  {
    "code" : "3157",
    "display" : "NAVARORO"
  },
  {
    "code" : "12209",
    "display" : "NAVAROVARO"
  },
  {
    "code" : "10204",
    "display" : "NAVASA"
  },
  {
    "code" : "10604",
    "display" : "NAVASA"
  },
  {
    "code" : "11504",
    "display" : "NAVASA"
  },
  {
    "code" : "12688",
    "display" : "NAVASA"
  },
  {
    "code" : "2669",
    "display" : "NAVASA"
  },
  {
    "code" : "2743",
    "display" : "NAVASA"
  },
  {
    "code" : "4600",
    "display" : "NAVASA"
  },
  {
    "code" : "7334",
    "display" : "NAVASA"
  },
  {
    "code" : "9296",
    "display" : "NAVASA"
  },
  {
    "code" : "11821",
    "display" : "NAVASA(KAI TOGANAQAVOKA)"
  },
  {
    "code" : "761",
    "display" : "NAVASALI"
  },
  {
    "code" : "8013",
    "display" : "NAVASARA"
  },
  {
    "code" : "9148",
    "display" : "NAVASAVASA"
  },
  {
    "code" : "9630",
    "display" : "NAVASAVASA"
  },
  {
    "code" : "6899",
    "display" : "NAVASIA"
  },
  {
    "code" : "7728",
    "display" : "NAVASIA"
  },
  {
    "code" : "9734",
    "display" : "NAVASIA"
  },
  {
    "code" : "1917",
    "display" : "NAVASUA"
  },
  {
    "code" : "4837",
    "display" : "NAVATA"
  },
  {
    "code" : "8216",
    "display" : "NAVATANITAWAKE"
  },
  {
    "code" : "90",
    "display" : "NAVATANITAWAKE"
  },
  {
    "code" : "10724",
    "display" : "NAVATANIYAQONA"
  },
  {
    "code" : "8000",
    "display" : "NAVATASI"
  },
  {
    "code" : "12273",
    "display" : "NAVATAVATA"
  },
  {
    "code" : "2594",
    "display" : "NAVATAVATA"
  },
  {
    "code" : "8364",
    "display" : "NAVATILAMA"
  },
  {
    "code" : "87",
    "display" : "NAVATNIMARAVU"
  },
  {
    "code" : "10263",
    "display" : "NAVATU"
  },
  {
    "code" : "10493",
    "display" : "NAVATU"
  },
  {
    "code" : "1067",
    "display" : "NAVATU"
  },
  {
    "code" : "1105",
    "display" : "NAVATU"
  },
  {
    "code" : "1766",
    "display" : "NAVATU"
  },
  {
    "code" : "1967",
    "display" : "NAVATU"
  },
  {
    "code" : "2156",
    "display" : "NAVATU"
  },
  {
    "code" : "2432",
    "display" : "NAVATU"
  },
  {
    "code" : "5490",
    "display" : "NAVATU"
  },
  {
    "code" : "7557",
    "display" : "NAVATU"
  },
  {
    "code" : "7911",
    "display" : "NAVATU"
  },
  {
    "code" : "8234",
    "display" : "NAVATU"
  },
  {
    "code" : "9995",
    "display" : "NAVATU"
  },
  {
    "code" : "9923",
    "display" : "NAVATU (KAI NAKUALAVA)"
  },
  {
    "code" : "1549",
    "display" : "NAVATUDADABILA"
  },
  {
    "code" : "11610",
    "display" : "NAVATUDAMU"
  },
  {
    "code" : "11624",
    "display" : "NAVATUDAMU"
  },
  {
    "code" : "7518",
    "display" : "NAVATUDAMU"
  },
  {
    "code" : "5764",
    "display" : "NAVATUDUA"
  },
  {
    "code" : "7089",
    "display" : "NAVATUDUA"
  },
  {
    "code" : "6986",
    "display" : "NAVATUKACA"
  },
  {
    "code" : "7366",
    "display" : "NAVATUKADI"
  },
  {
    "code" : "7692",
    "display" : "NAVATUKIA"
  },
  {
    "code" : "11056",
    "display" : "NAVATULEVU"
  },
  {
    "code" : "6051",
    "display" : "NAVATULEVU"
  },
  {
    "code" : "12086",
    "display" : "NAVATULEVU(KAI VINA)"
  },
  {
    "code" : "6878",
    "display" : "NAVATULOBA"
  },
  {
    "code" : "6938",
    "display" : "NAVATULOLO"
  },
  {
    "code" : "2816",
    "display" : "NAVATUMA"
  },
  {
    "code" : "2858",
    "display" : "NAVATUMA"
  },
  {
    "code" : "2830",
    "display" : "NAVATUMAICAKE"
  },
  {
    "code" : "5833",
    "display" : "NAVATUMULO"
  },
  {
    "code" : "4525",
    "display" : "NAVATUNI"
  },
  {
    "code" : "9845",
    "display" : "NAVATUNIKUTU"
  },
  {
    "code" : "1465",
    "display" : "NAVATUNIMARAVU"
  },
  {
    "code" : "5608",
    "display" : "NAVATUNIMARAVU"
  },
  {
    "code" : "7561",
    "display" : "NAVATUNIMOKA"
  },
  {
    "code" : "8999",
    "display" : "NAVATUNISALA"
  },
  {
    "code" : "10159",
    "display" : "NAVATUNISIQILE)"
  },
  {
    "code" : "10027",
    "display" : "NAVATUNITABUA"
  },
  {
    "code" : "10087",
    "display" : "NAVATUNITU"
  },
  {
    "code" : "10303",
    "display" : "NAVATUNIUCA"
  },
  {
    "code" : "9007",
    "display" : "NAVATUNIVAKASO"
  },
  {
    "code" : "11157",
    "display" : "NAVATUSA"
  },
  {
    "code" : "9303",
    "display" : "NAVATUSARA"
  },
  {
    "code" : "7404",
    "display" : "NAVATUSERE"
  },
  {
    "code" : "5778",
    "display" : "NAVATUTOKA"
  },
  {
    "code" : "10186",
    "display" : "NAVATUVA"
  },
  {
    "code" : "10196",
    "display" : "NAVATUVA"
  },
  {
    "code" : "132",
    "display" : "NAVATUVIWADRAVI"
  },
  {
    "code" : "5621",
    "display" : "NAVATUVULA"
  },
  {
    "code" : "4639",
    "display" : "NAVATUWARU"
  },
  {
    "code" : "4800",
    "display" : "NAVATUWIRI"
  },
  {
    "code" : "8241",
    "display" : "NAVATUYAQONA"
  },
  {
    "code" : "11584",
    "display" : "NAVAU"
  },
  {
    "code" : "1298",
    "display" : "NAVAU"
  },
  {
    "code" : "3778",
    "display" : "NAVAU"
  },
  {
    "code" : "4292",
    "display" : "NAVAU"
  },
  {
    "code" : "5363",
    "display" : "NAVAU"
  },
  {
    "code" : "5393",
    "display" : "NAVAU"
  },
  {
    "code" : "5399",
    "display" : "NAVAU"
  },
  {
    "code" : "5465",
    "display" : "NAVAU"
  },
  {
    "code" : "5502",
    "display" : "NAVAU"
  },
  {
    "code" : "7217",
    "display" : "NAVAU"
  },
  {
    "code" : "9338",
    "display" : "NAVAUCAGA"
  },
  {
    "code" : "7376",
    "display" : "NAVAULELE"
  },
  {
    "code" : "5048",
    "display" : "NAVAULOLO"
  },
  {
    "code" : "11740",
    "display" : "NAVAURAVO"
  },
  {
    "code" : "1319",
    "display" : "NAVAUSARO"
  },
  {
    "code" : "1337",
    "display" : "NAVAUSARO"
  },
  {
    "code" : "4412",
    "display" : "NAVAUVAU"
  },
  {
    "code" : "8941",
    "display" : "NAVAUVAU"
  },
  {
    "code" : "9769",
    "display" : "NAVAUVAU"
  },
  {
    "code" : "2773",
    "display" : "NAVAVA"
  },
  {
    "code" : "4518",
    "display" : "NAVAVA"
  },
  {
    "code" : "6978",
    "display" : "NAVAVA"
  },
  {
    "code" : "10890",
    "display" : "NAVAVADI"
  },
  {
    "code" : "662",
    "display" : "NAVAWAGUSU"
  },
  {
    "code" : "7596",
    "display" : "NAVDRA"
  },
  {
    "code" : "10613",
    "display" : "NAVECEICAKE"
  },
  {
    "code" : "7794",
    "display" : "NAVEIBALABALA"
  },
  {
    "code" : "9686",
    "display" : "NAVEIBALEYAKI"
  },
  {
    "code" : "2009",
    "display" : "NAVEIBOTO"
  },
  {
    "code" : "7286",
    "display" : "NAVEICOLEI"
  },
  {
    "code" : "12976",
    "display" : "NAVEIDAWAKE"
  },
  {
    "code" : "5199",
    "display" : "NAVEIDOVI"
  },
  {
    "code" : "10045",
    "display" : "NAVEIDRAVO"
  },
  {
    "code" : "6140",
    "display" : "NAVEIDREDRE"
  },
  {
    "code" : "12101",
    "display" : "NAVEIKILAIMATE"
  },
  {
    "code" : "5329",
    "display" : "NAVEIKILAIMATE"
  },
  {
    "code" : "12469",
    "display" : "NAVEIKILAISAUTU"
  },
  {
    "code" : "1323",
    "display" : "NAVEILEVULEVUYAKI"
  },
  {
    "code" : "1428",
    "display" : "NAVEILEVULEVUYAKI"
  },
  {
    "code" : "1439",
    "display" : "NAVEILEVULEVUYAKI"
  },
  {
    "code" : "1443",
    "display" : "NAVEILEVULEVUYAKI"
  },
  {
    "code" : "945",
    "display" : "NAVEIMOMO"
  },
  {
    "code" : "1560",
    "display" : "NAVEINIUYAKI(KAI WAI)"
  },
  {
    "code" : "9846",
    "display" : "NAVEIQALI"
  },
  {
    "code" : "5408",
    "display" : "NAVEIQARAVI"
  },
  {
    "code" : "7284",
    "display" : "NAVEIRAIVAKAMOKA"
  },
  {
    "code" : "5491",
    "display" : "NAVEIRAIYAKI"
  },
  {
    "code" : "4345",
    "display" : "NAVEISAVUI"
  },
  {
    "code" : "5858",
    "display" : "NAVEISOKI"
  },
  {
    "code" : "9959",
    "display" : "NAVEITALI"
  },
  {
    "code" : "9072",
    "display" : "NAVEITIMO"
  },
  {
    "code" : "12391",
    "display" : "NAVEIVEIRAVU"
  },
  {
    "code" : "7722",
    "display" : "NAVEIVICO"
  },
  {
    "code" : "12973",
    "display" : "NAVEIVOLA"
  },
  {
    "code" : "5455",
    "display" : "NAVEIVORATI"
  },
  {
    "code" : "10258",
    "display" : "NAVEIWAVUKA"
  },
  {
    "code" : "10279",
    "display" : "NAVEIWAVUKA"
  },
  {
    "code" : "7559",
    "display" : "NAVEIWAVUKA"
  },
  {
    "code" : "5996",
    "display" : "NAVEIYALA"
  },
  {
    "code" : "7998",
    "display" : "NAVEIYARAKI"
  },
  {
    "code" : "9377",
    "display" : "NAVEIYARAKI"
  },
  {
    "code" : "6747",
    "display" : "NAVEKAUSA"
  },
  {
    "code" : "11270",
    "display" : "NAVEKUCI (KAI BURENITU)"
  },
  {
    "code" : "500",
    "display" : "NAVELAU"
  },
  {
    "code" : "465",
    "display" : "NAVELEYA"
  },
  {
    "code" : "2844",
    "display" : "NAVENU"
  },
  {
    "code" : "3862",
    "display" : "NAVERAULEVU"
  },
  {
    "code" : "1270",
    "display" : "NAVERE"
  },
  {
    "code" : "1466",
    "display" : "NAVERE"
  },
  {
    "code" : "1745",
    "display" : "NAVERE"
  },
  {
    "code" : "1780",
    "display" : "NAVERE"
  },
  {
    "code" : "2736",
    "display" : "NAVERE"
  },
  {
    "code" : "5869",
    "display" : "NAVERE"
  },
  {
    "code" : "5993",
    "display" : "NAVERE"
  },
  {
    "code" : "6944",
    "display" : "NAVERE"
  },
  {
    "code" : "7781",
    "display" : "NAVERE"
  },
  {
    "code" : "7895",
    "display" : "NAVERE"
  },
  {
    "code" : "11751",
    "display" : "NAVEREILAGI"
  },
  {
    "code" : "10079",
    "display" : "NAVESI"
  },
  {
    "code" : "12102",
    "display" : "NAVESI"
  },
  {
    "code" : "12326",
    "display" : "NAVESI"
  },
  {
    "code" : "12895",
    "display" : "NAVESI"
  },
  {
    "code" : "2092",
    "display" : "NAVESI"
  },
  {
    "code" : "2177",
    "display" : "NAVESI"
  },
  {
    "code" : "2404",
    "display" : "NAVESI"
  },
  {
    "code" : "2895",
    "display" : "NAVESI"
  },
  {
    "code" : "2926",
    "display" : "NAVESI"
  },
  {
    "code" : "3517",
    "display" : "NAVESI"
  },
  {
    "code" : "5264",
    "display" : "NAVESI"
  },
  {
    "code" : "6353",
    "display" : "NAVESI"
  },
  {
    "code" : "7462",
    "display" : "NAVESI"
  },
  {
    "code" : "9335",
    "display" : "NAVESI"
  },
  {
    "code" : "9417",
    "display" : "NAVESI"
  },
  {
    "code" : "9985",
    "display" : "NAVESI"
  },
  {
    "code" : "2673",
    "display" : "NAVESIBASAGA"
  },
  {
    "code" : "7520",
    "display" : "NAVESIKALOU"
  },
  {
    "code" : "8468",
    "display" : "NAVESIQIANI"
  },
  {
    "code" : "5505",
    "display" : "NAVESITAYACA"
  },
  {
    "code" : "2940",
    "display" : "NAVESULUKA"
  },
  {
    "code" : "6729",
    "display" : "NAVETABUA"
  },
  {
    "code" : "10771",
    "display" : "NAVETAU"
  },
  {
    "code" : "11502",
    "display" : "NAVETAU"
  },
  {
    "code" : "3347",
    "display" : "NAVETAU"
  },
  {
    "code" : "3857",
    "display" : "NAVETAU"
  },
  {
    "code" : "4299",
    "display" : "NAVETAU"
  },
  {
    "code" : "7133",
    "display" : "NAVETAU"
  },
  {
    "code" : "7405",
    "display" : "NAVETAU"
  },
  {
    "code" : "1664",
    "display" : "NAVETOKAKI"
  },
  {
    "code" : "1768",
    "display" : "NAVEWA"
  },
  {
    "code" : "1486",
    "display" : "NAVIAVIA"
  },
  {
    "code" : "2336",
    "display" : "NAVIAVIA"
  },
  {
    "code" : "5041",
    "display" : "NAVIAVIA"
  },
  {
    "code" : "5687",
    "display" : "NAVIAVIA"
  },
  {
    "code" : "3000",
    "display" : "NAVIBALO"
  },
  {
    "code" : "11285",
    "display" : "NAVICABEI"
  },
  {
    "code" : "11291",
    "display" : "NAVICABEI"
  },
  {
    "code" : "5955",
    "display" : "NAVICACA"
  },
  {
    "code" : "136",
    "display" : "NAVICAVAKI"
  },
  {
    "code" : "224",
    "display" : "NAVICAVAKI"
  },
  {
    "code" : "362",
    "display" : "NAVICAVAKI"
  },
  {
    "code" : "6195",
    "display" : "NAVICIKO"
  },
  {
    "code" : "8198",
    "display" : "NAVICILAGI"
  },
  {
    "code" : "8691",
    "display" : "NAVICILAGI"
  },
  {
    "code" : "1976",
    "display" : "NAVICINI"
  },
  {
    "code" : "11791",
    "display" : "NAVICO"
  },
  {
    "code" : "4829",
    "display" : "NAVICO"
  },
  {
    "code" : "7809",
    "display" : "NAVICO"
  },
  {
    "code" : "7717",
    "display" : "NAVICOVATU"
  },
  {
    "code" : "11172",
    "display" : "NAVICOYAKI"
  },
  {
    "code" : "12761",
    "display" : "NAVIDAMU"
  },
  {
    "code" : "2941",
    "display" : "NAVIDAMU"
  },
  {
    "code" : "4634",
    "display" : "NAVIDAMU"
  },
  {
    "code" : "11406",
    "display" : "NAVIDIKA"
  },
  {
    "code" : "4643",
    "display" : "NAVIDUA"
  },
  {
    "code" : "7872",
    "display" : "NAVIILEVU"
  },
  {
    "code" : "1805",
    "display" : "NAVIKA"
  },
  {
    "code" : "426",
    "display" : "NAVIKABANI"
  },
  {
    "code" : "4974",
    "display" : "NAVIKAIVONO"
  },
  {
    "code" : "10747",
    "display" : "NAVIKAWAGO"
  },
  {
    "code" : "1832",
    "display" : "NAVIKEI"
  },
  {
    "code" : "4575",
    "display" : "NAVIKILOA"
  },
  {
    "code" : "4655",
    "display" : "NAVIKOLI"
  },
  {
    "code" : "3297",
    "display" : "NAVIKONAKONA"
  },
  {
    "code" : "1451",
    "display" : "NAVIKOROI"
  },
  {
    "code" : "11401",
    "display" : "NAVIKUNE"
  },
  {
    "code" : "2783",
    "display" : "NAVILACA"
  },
  {
    "code" : "3251",
    "display" : "NAVILACA"
  },
  {
    "code" : "6535",
    "display" : "NAVILEU"
  },
  {
    "code" : "1908",
    "display" : "NAVILEVU"
  },
  {
    "code" : "11846",
    "display" : "NAVILOA"
  },
  {
    "code" : "5210",
    "display" : "NAVILOA"
  },
  {
    "code" : "1473",
    "display" : "NAVILOBO"
  },
  {
    "code" : "9766",
    "display" : "NAVILOLO"
  },
  {
    "code" : "4630",
    "display" : "NAVIMONE"
  },
  {
    "code" : "9513",
    "display" : "NAVIMOQE"
  },
  {
    "code" : "12414",
    "display" : "NAVINAKA"
  },
  {
    "code" : "12918",
    "display" : "NAVINAKA"
  },
  {
    "code" : "7604",
    "display" : "NAVINATI"
  },
  {
    "code" : "12772",
    "display" : "NAVINUIYAKI"
  },
  {
    "code" : "1248",
    "display" : "NAVIQA"
  },
  {
    "code" : "673",
    "display" : "NAVIQA"
  },
  {
    "code" : "2007",
    "display" : "NAVIQIRI"
  },
  {
    "code" : "11057",
    "display" : "NAVIRAI"
  },
  {
    "code" : "6604",
    "display" : "NAVIREA"
  },
  {
    "code" : "1373",
    "display" : "NAVIRERE"
  },
  {
    "code" : "1027",
    "display" : "NAVIREWA"
  },
  {
    "code" : "2846",
    "display" : "NAVIREYA"
  },
  {
    "code" : "6126",
    "display" : "NAVIRI"
  },
  {
    "code" : "6942",
    "display" : "NAVIRIBALE"
  },
  {
    "code" : "7897",
    "display" : "NAVIRIBALE"
  },
  {
    "code" : "11696",
    "display" : "NAVIRIKOVU"
  },
  {
    "code" : "1601",
    "display" : "NAVIRIKOVU"
  },
  {
    "code" : "7514",
    "display" : "NAVIRIKOVU"
  },
  {
    "code" : "8178",
    "display" : "NAVIRIKOVU"
  },
  {
    "code" : "12069",
    "display" : "NAVIRILALA"
  },
  {
    "code" : "458",
    "display" : "NAVIRILIBU"
  },
  {
    "code" : "7810",
    "display" : "NAVIRITU"
  },
  {
    "code" : "6461",
    "display" : "NAVIRIWALE"
  },
  {
    "code" : "1374",
    "display" : "NAVIRO"
  },
  {
    "code" : "3153",
    "display" : "NAVIRO"
  },
  {
    "code" : "7907",
    "display" : "NAVIRO"
  },
  {
    "code" : "3893",
    "display" : "NAVIROBA"
  },
  {
    "code" : "1914",
    "display" : "NAVIROVIRO"
  },
  {
    "code" : "4265",
    "display" : "NAVISAKOCI"
  },
  {
    "code" : "5849",
    "display" : "NAVISALALA"
  },
  {
    "code" : "9115",
    "display" : "NAVISAMA"
  },
  {
    "code" : "3734",
    "display" : "NAVISAU"
  },
  {
    "code" : "1939",
    "display" : "NAVISEA"
  },
  {
    "code" : "1948",
    "display" : "NAVISEA"
  },
  {
    "code" : "1957",
    "display" : "NAVISEA"
  },
  {
    "code" : "6292",
    "display" : "NAVISEI"
  },
  {
    "code" : "6297",
    "display" : "NAVISEI"
  },
  {
    "code" : "6270",
    "display" : "NAVISENI"
  },
  {
    "code" : "1000",
    "display" : "NAVISERE"
  },
  {
    "code" : "10790",
    "display" : "NAVISERE"
  },
  {
    "code" : "3229",
    "display" : "NAVISERE"
  },
  {
    "code" : "4546",
    "display" : "NAVISERE"
  },
  {
    "code" : "987",
    "display" : "NAVISERE"
  },
  {
    "code" : "1338",
    "display" : "NAVISESEDAI"
  },
  {
    "code" : "11852",
    "display" : "NAVISILA"
  },
  {
    "code" : "3123",
    "display" : "NAVISINU"
  },
  {
    "code" : "3217",
    "display" : "NAVISOI"
  },
  {
    "code" : "1574",
    "display" : "NAVISOQO"
  },
  {
    "code" : "5834",
    "display" : "NAVISOQO"
  },
  {
    "code" : "5658",
    "display" : "NAVITA"
  },
  {
    "code" : "1106",
    "display" : "NAVITABUA"
  },
  {
    "code" : "1128",
    "display" : "NAVITABUA"
  },
  {
    "code" : "1141",
    "display" : "NAVITABUA"
  },
  {
    "code" : "1129",
    "display" : "NAVITABUA-I-RA"
  },
  {
    "code" : "290",
    "display" : "NAVITARUTARU"
  },
  {
    "code" : "384",
    "display" : "NAVITAVANI"
  },
  {
    "code" : "1313",
    "display" : "NAVITEMA"
  },
  {
    "code" : "1332",
    "display" : "NAVITEMO"
  },
  {
    "code" : "4845",
    "display" : "NAVITI"
  },
  {
    "code" : "12998",
    "display" : "NAVITIKOYA"
  },
  {
    "code" : "10304",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "10933",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "12442",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "12577",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "12906",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "7181",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "7342",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "7851",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "8036",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "9814",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "9834",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "9835",
    "display" : "NAVITILEVU"
  },
  {
    "code" : "12790",
    "display" : "NAVITIMAIWAI"
  },
  {
    "code" : "11954",
    "display" : "NAVITIMAIWAQA"
  },
  {
    "code" : "12056",
    "display" : "NAVITIMAIWAQA"
  },
  {
    "code" : "5259",
    "display" : "NAVITIMAIWAQA"
  },
  {
    "code" : "879",
    "display" : "NAVITINI"
  },
  {
    "code" : "9106",
    "display" : "NAVITINI"
  },
  {
    "code" : "10795",
    "display" : "NAVITIREGU"
  },
  {
    "code" : "9738",
    "display" : "NAVITIVANUA"
  },
  {
    "code" : "1840",
    "display" : "NAVITOKA"
  },
  {
    "code" : "5117",
    "display" : "NAVITOKONI"
  },
  {
    "code" : "1114",
    "display" : "NAVITOKOYA"
  },
  {
    "code" : "12999",
    "display" : "NAVITOKOYA"
  },
  {
    "code" : "13000",
    "display" : "NAVITOKOYA"
  },
  {
    "code" : "365",
    "display" : "NAVITUA"
  },
  {
    "code" : "10581",
    "display" : "NAVITURUARUA"
  },
  {
    "code" : "2253",
    "display" : "NAVIU"
  },
  {
    "code" : "2461",
    "display" : "NAVIU"
  },
  {
    "code" : "6218",
    "display" : "NAVIU"
  },
  {
    "code" : "6541",
    "display" : "NAVIURA"
  },
  {
    "code" : "10764",
    "display" : "NAVIVI"
  },
  {
    "code" : "11777",
    "display" : "NAVIYABAKI"
  },
  {
    "code" : "8849",
    "display" : "NAVIYARAKI"
  },
  {
    "code" : "11296",
    "display" : "NAVIYARAKI (KAI NAIVALUVUKA)"
  },
  {
    "code" : "8767",
    "display" : "NAVO"
  },
  {
    "code" : "1926",
    "display" : "NAVOA"
  },
  {
    "code" : "4601",
    "display" : "NAVOA"
  },
  {
    "code" : "5831",
    "display" : "NAVOA"
  },
  {
    "code" : "6161",
    "display" : "NAVOA"
  },
  {
    "code" : "6272",
    "display" : "NAVOA"
  },
  {
    "code" : "1719",
    "display" : "NAVOALEVU"
  },
  {
    "code" : "1895",
    "display" : "NAVOALEVU"
  },
  {
    "code" : "6337",
    "display" : "NAVOAVOA"
  },
  {
    "code" : "2975",
    "display" : "NAVOAWAKA"
  },
  {
    "code" : "9554",
    "display" : "NAVOBO"
  },
  {
    "code" : "941",
    "display" : "NAVOCA"
  },
  {
    "code" : "973",
    "display" : "NAVOCA"
  },
  {
    "code" : "8694",
    "display" : "NAVOCAGI"
  },
  {
    "code" : "12840",
    "display" : "NAVODA"
  },
  {
    "code" : "12658",
    "display" : "NAVOKA"
  },
  {
    "code" : "12907",
    "display" : "NAVOKA"
  },
  {
    "code" : "4543",
    "display" : "NAVOKA"
  },
  {
    "code" : "4571",
    "display" : "NAVOKA"
  },
  {
    "code" : "4622",
    "display" : "NAVOKA"
  },
  {
    "code" : "4818",
    "display" : "NAVOKA"
  },
  {
    "code" : "6522",
    "display" : "NAVOKA"
  },
  {
    "code" : "7352",
    "display" : "NAVOKA"
  },
  {
    "code" : "7421",
    "display" : "NAVOKA"
  },
  {
    "code" : "9043",
    "display" : "NAVOKA"
  },
  {
    "code" : "9077",
    "display" : "NAVOKA"
  },
  {
    "code" : "9523",
    "display" : "NAVOKA"
  },
  {
    "code" : "10895",
    "display" : "NAVOKAI"
  },
  {
    "code" : "7422",
    "display" : "NAVOKAIWAI"
  },
  {
    "code" : "8278",
    "display" : "NAVOKOVOKO"
  },
  {
    "code" : "970",
    "display" : "NAVOLA"
  },
  {
    "code" : "9978",
    "display" : "NAVOLA"
  },
  {
    "code" : "10348",
    "display" : "NAVOLAU"
  },
  {
    "code" : "10420",
    "display" : "NAVOLAU"
  },
  {
    "code" : "10637",
    "display" : "NAVOLAU"
  },
  {
    "code" : "11593",
    "display" : "NAVOLAU"
  },
  {
    "code" : "11668",
    "display" : "NAVOLAU"
  },
  {
    "code" : "12314",
    "display" : "NAVOLAU"
  },
  {
    "code" : "12934",
    "display" : "NAVOLAU"
  },
  {
    "code" : "228",
    "display" : "NAVOLAU"
  },
  {
    "code" : "3453",
    "display" : "NAVOLAU"
  },
  {
    "code" : "3514",
    "display" : "NAVOLAU"
  },
  {
    "code" : "3833",
    "display" : "NAVOLAU"
  },
  {
    "code" : "3877",
    "display" : "NAVOLAU"
  },
  {
    "code" : "5226",
    "display" : "NAVOLAU"
  },
  {
    "code" : "3928",
    "display" : "NAVOLAUTOKA"
  },
  {
    "code" : "995",
    "display" : "NAVOLAWARA"
  },
  {
    "code" : "1401",
    "display" : "NAVOLISERE"
  },
  {
    "code" : "5895",
    "display" : "NAVOLITIGI"
  },
  {
    "code" : "2337",
    "display" : "NAVOLITIWAI"
  },
  {
    "code" : "10235",
    "display" : "NAVOLIVOLI"
  },
  {
    "code" : "12880",
    "display" : "NAVOLIVOLI"
  },
  {
    "code" : "8320",
    "display" : "NAVOLIVOLI"
  },
  {
    "code" : "9740",
    "display" : "NAVOLIVOLI"
  },
  {
    "code" : "8387",
    "display" : "NAVOLORUA"
  },
  {
    "code" : "10193",
    "display" : "NAVONO"
  },
  {
    "code" : "10261",
    "display" : "NAVONO"
  },
  {
    "code" : "193",
    "display" : "NAVONO"
  },
  {
    "code" : "7925",
    "display" : "NAVONO"
  },
  {
    "code" : "9436",
    "display" : "NAVONO"
  },
  {
    "code" : "2320",
    "display" : "NAVONOI"
  },
  {
    "code" : "5642",
    "display" : "NAVONORUSA"
  },
  {
    "code" : "314",
    "display" : "NAVONOTA"
  },
  {
    "code" : "4414",
    "display" : "NAVONOVONO"
  },
  {
    "code" : "6328",
    "display" : "NAVONOVONO"
  },
  {
    "code" : "2157",
    "display" : "NAVONU"
  },
  {
    "code" : "2343",
    "display" : "NAVONU"
  },
  {
    "code" : "2386",
    "display" : "NAVONU"
  },
  {
    "code" : "12980",
    "display" : "NAVONUBU"
  },
  {
    "code" : "564",
    "display" : "NAVORA"
  },
  {
    "code" : "7822",
    "display" : "NAVORA"
  },
  {
    "code" : "9783",
    "display" : "NAVORA"
  },
  {
    "code" : "11317",
    "display" : "NAVORARA"
  },
  {
    "code" : "169",
    "display" : "NAVORAU"
  },
  {
    "code" : "6196",
    "display" : "NAVOROGA"
  },
  {
    "code" : "3056",
    "display" : "NAVOROKA"
  },
  {
    "code" : "7068",
    "display" : "NAVOROKOSIKO"
  },
  {
    "code" : "7139",
    "display" : "NAVOROKOSIKO"
  },
  {
    "code" : "3001",
    "display" : "NAVOSA"
  },
  {
    "code" : "6389",
    "display" : "NAVOSA"
  },
  {
    "code" : "12124",
    "display" : "NAVOSAKOLEKOLE"
  },
  {
    "code" : "9178",
    "display" : "NAVOSAMARAVU"
  },
  {
    "code" : "9182",
    "display" : "NAVOSAMARAVU"
  },
  {
    "code" : "5907",
    "display" : "NAVOSANISIGA"
  },
  {
    "code" : "10666",
    "display" : "NAVOSANIYACO"
  },
  {
    "code" : "5664",
    "display" : "NAVOSATUICAKE"
  },
  {
    "code" : "9489",
    "display" : "NAVOSAVOSAWAI"
  },
  {
    "code" : "11505",
    "display" : "NAVOSAWAKANI"
  },
  {
    "code" : "5632",
    "display" : "NAVOSAYALEWA"
  },
  {
    "code" : "2737",
    "display" : "NAVOTA"
  },
  {
    "code" : "2765",
    "display" : "NAVOTA"
  },
  {
    "code" : "12485",
    "display" : "NAVOTAVOTA"
  },
  {
    "code" : "10570",
    "display" : "NAVOTOVOTO"
  },
  {
    "code" : "10682",
    "display" : "NAVOTOVOTO"
  },
  {
    "code" : "10697",
    "display" : "NAVOTOVOTO"
  },
  {
    "code" : "11229",
    "display" : "NAVOTU"
  },
  {
    "code" : "3144",
    "display" : "NAVOTU"
  },
  {
    "code" : "7802",
    "display" : "NAVOTU"
  },
  {
    "code" : "12820",
    "display" : "NAVOTUA"
  },
  {
    "code" : "1523",
    "display" : "NAVOTUA"
  },
  {
    "code" : "211",
    "display" : "NAVOTUA"
  },
  {
    "code" : "2587",
    "display" : "NAVOTUA"
  },
  {
    "code" : "5860",
    "display" : "NAVOTUA"
  },
  {
    "code" : "9060",
    "display" : "NAVOTUA"
  },
  {
    "code" : "1693",
    "display" : "NAVOTUVOTU"
  },
  {
    "code" : "1869",
    "display" : "NAVOTUVOTU"
  },
  {
    "code" : "3195",
    "display" : "NAVOTUVOTU"
  },
  {
    "code" : "3221",
    "display" : "NAVOTUVOTU"
  },
  {
    "code" : "7030",
    "display" : "NAVOTUVOTU"
  },
  {
    "code" : "854",
    "display" : "NAVOVOSIGA"
  },
  {
    "code" : "3757",
    "display" : "NAVU"
  },
  {
    "code" : "6132",
    "display" : "NAVUA"
  },
  {
    "code" : "9937",
    "display" : "NAVUACOLO"
  },
  {
    "code" : "3574",
    "display" : "NAVUADRALA"
  },
  {
    "code" : "7448",
    "display" : "NAVUAKARUA"
  },
  {
    "code" : "8041",
    "display" : "NAVUAKECE"
  },
  {
    "code" : "2014",
    "display" : "NAVUAKOSO"
  },
  {
    "code" : "1249",
    "display" : "NAVUAMOLI"
  },
  {
    "code" : "1309",
    "display" : "NAVUAMOLI"
  },
  {
    "code" : "10188",
    "display" : "NAVUANI"
  },
  {
    "code" : "10200",
    "display" : "NAVUANI"
  },
  {
    "code" : "12689",
    "display" : "NAVUANI"
  },
  {
    "code" : "1403",
    "display" : "NAVUANI"
  },
  {
    "code" : "9623",
    "display" : "NAVUANI"
  },
  {
    "code" : "7983",
    "display" : "NAVUANIIVI"
  },
  {
    "code" : "11464",
    "display" : "NAVUANILOKA"
  },
  {
    "code" : "9598",
    "display" : "NAVUANIU"
  },
  {
    "code" : "11099",
    "display" : "NAVUANIWI"
  },
  {
    "code" : "6078",
    "display" : "NAVUAONO"
  },
  {
    "code" : "10218",
    "display" : "NAVUAREWA"
  },
  {
    "code" : "5137",
    "display" : "NAVUATA"
  },
  {
    "code" : "3454",
    "display" : "NAVUATU"
  },
  {
    "code" : "1936",
    "display" : "NAVUAVAU"
  },
  {
    "code" : "1947",
    "display" : "NAVUAVAU"
  },
  {
    "code" : "1956",
    "display" : "NAVUAVAU"
  },
  {
    "code" : "1830",
    "display" : "NAVUAVEI"
  },
  {
    "code" : "1250",
    "display" : "NAVUAVUA"
  },
  {
    "code" : "1310",
    "display" : "NAVUAVUA"
  },
  {
    "code" : "3031",
    "display" : "NAVUAVUA"
  },
  {
    "code" : "4742",
    "display" : "NAVUAVUA"
  },
  {
    "code" : "5971",
    "display" : "NAVUAVUA"
  },
  {
    "code" : "6451",
    "display" : "NAVUAVUA"
  },
  {
    "code" : "5032",
    "display" : "NAVUCERE"
  },
  {
    "code" : "6659",
    "display" : "NAVUCI"
  },
  {
    "code" : "12650",
    "display" : "NAVUCIMACA"
  },
  {
    "code" : "1469",
    "display" : "NAVUCIVUCI"
  },
  {
    "code" : "1785",
    "display" : "NAVUCIVUCI"
  },
  {
    "code" : "12537",
    "display" : "NAVUCU"
  },
  {
    "code" : "7457",
    "display" : "NAVUCU"
  },
  {
    "code" : "9118",
    "display" : "NAVUCU"
  },
  {
    "code" : "9365",
    "display" : "NAVUCU"
  },
  {
    "code" : "9116",
    "display" : "NAVUDEI"
  },
  {
    "code" : "1979",
    "display" : "NAVUDI"
  },
  {
    "code" : "8986",
    "display" : "NAVUDIVOU"
  },
  {
    "code" : "9506",
    "display" : "NAVUDRALA"
  },
  {
    "code" : "9061",
    "display" : "NAVUDRAU"
  },
  {
    "code" : "10275",
    "display" : "NAVUGA"
  },
  {
    "code" : "12238",
    "display" : "NAVUGA"
  },
  {
    "code" : "12713",
    "display" : "NAVUGA"
  },
  {
    "code" : "7536",
    "display" : "NAVUGA"
  },
  {
    "code" : "12015",
    "display" : "NAVUGAIVOTA"
  },
  {
    "code" : "10057",
    "display" : "NAVUGAVUGA"
  },
  {
    "code" : "7980",
    "display" : "NAVUGAYAGO"
  },
  {
    "code" : "10748",
    "display" : "NAVUI"
  },
  {
    "code" : "11943",
    "display" : "NAVUI"
  },
  {
    "code" : "5936",
    "display" : "NAVUILAGI"
  },
  {
    "code" : "4671",
    "display" : "NAVUIVULAICOLO"
  },
  {
    "code" : "2072",
    "display" : "NAVUKAGA"
  },
  {
    "code" : "4254",
    "display" : "NAVUKAJIA"
  },
  {
    "code" : "10806",
    "display" : "NAVUKAMAI"
  },
  {
    "code" : "11454",
    "display" : "NAVUKAMAI"
  },
  {
    "code" : "9848",
    "display" : "NAVUKAMAI"
  },
  {
    "code" : "3369",
    "display" : "NAVUKATIA"
  },
  {
    "code" : "1654",
    "display" : "NAVUKE"
  },
  {
    "code" : "5853",
    "display" : "NAVUKE"
  },
  {
    "code" : "2778",
    "display" : "NAVUKEYA"
  },
  {
    "code" : "11047",
    "display" : "NAVUKIVAKAWALU"
  },
  {
    "code" : "11130",
    "display" : "NAVUKIVUKI"
  },
  {
    "code" : "2090",
    "display" : "NAVUKO"
  },
  {
    "code" : "10546",
    "display" : "NAVUKOYAKOYA"
  },
  {
    "code" : "12600",
    "display" : "NAVUKUTA"
  },
  {
    "code" : "280",
    "display" : "NAVULA"
  },
  {
    "code" : "4646",
    "display" : "NAVULA"
  },
  {
    "code" : "6904",
    "display" : "NAVULA"
  },
  {
    "code" : "1806",
    "display" : "NAVULAI"
  },
  {
    "code" : "697",
    "display" : "NAVULAI"
  },
  {
    "code" : "2964",
    "display" : "NAVULAKISIGA"
  },
  {
    "code" : "10147",
    "display" : "NAVULAWALU"
  },
  {
    "code" : "10113",
    "display" : "NAVULEKUTU"
  },
  {
    "code" : "12908",
    "display" : "NAVULEKUTU(EXTINCT)"
  },
  {
    "code" : "3534",
    "display" : "NAVULEVU"
  },
  {
    "code" : "10962",
    "display" : "NAVULI"
  },
  {
    "code" : "4234",
    "display" : "NAVULI"
  },
  {
    "code" : "7606",
    "display" : "NAVULI"
  },
  {
    "code" : "1835",
    "display" : "NAVULOA"
  },
  {
    "code" : "1980",
    "display" : "NAVULOA"
  },
  {
    "code" : "9008",
    "display" : "NAVULOA"
  },
  {
    "code" : "521",
    "display" : "NAVULOLO"
  },
  {
    "code" : "2551",
    "display" : "NAVUMAI"
  },
  {
    "code" : "7625",
    "display" : "NAVUNABAU"
  },
  {
    "code" : "9394",
    "display" : "NAVUNAKESA"
  },
  {
    "code" : "10134",
    "display" : "NAVUNASI"
  },
  {
    "code" : "10160",
    "display" : "NAVUNASI"
  },
  {
    "code" : "7941",
    "display" : "NAVUNAYAROKALOU"
  },
  {
    "code" : "2059",
    "display" : "NAVUNI"
  },
  {
    "code" : "12396",
    "display" : "NAVUNIBAI"
  },
  {
    "code" : "41",
    "display" : "NAVUNIBAKA"
  },
  {
    "code" : "12497",
    "display" : "NAVUNIBALAWA"
  },
  {
    "code" : "7018",
    "display" : "NAVUNIBALAWA"
  },
  {
    "code" : "8988",
    "display" : "NAVUNIBAQA"
  },
  {
    "code" : "4604",
    "display" : "NAVUNIBAU"
  },
  {
    "code" : "7524",
    "display" : "NAVUNIBAU"
  },
  {
    "code" : "9294",
    "display" : "NAVUNIBAU"
  },
  {
    "code" : "9528",
    "display" : "NAVUNIBAU"
  },
  {
    "code" : "9836",
    "display" : "NAVUNIBAU"
  },
  {
    "code" : "12578",
    "display" : "NAVUNIBAWA"
  },
  {
    "code" : "12404",
    "display" : "NAVUNIBAWADAMU"
  },
  {
    "code" : "12642",
    "display" : "NAVUNIBELE"
  },
  {
    "code" : "9796",
    "display" : "NAVUNIBELE"
  },
  {
    "code" : "12972",
    "display" : "NAVUNIBITU"
  },
  {
    "code" : "9741",
    "display" : "NAVUNIBITU"
  },
  {
    "code" : "6879",
    "display" : "NAVUNIBITUKAU"
  },
  {
    "code" : "10149",
    "display" : "NAVUNIBOKOI"
  },
  {
    "code" : "9634",
    "display" : "NAVUNIBOKOI"
  },
  {
    "code" : "9687",
    "display" : "NAVUNIBOKOI"
  },
  {
    "code" : "7510",
    "display" : "NAVUNIBOSE"
  },
  {
    "code" : "12626",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "1277",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "1594",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "1833",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "216",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "7250",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "7258",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "7481",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "7705",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "7827",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "9656",
    "display" : "NAVUNIBUA"
  },
  {
    "code" : "11607",
    "display" : "NAVUNIBUCO"
  },
  {
    "code" : "11617",
    "display" : "NAVUNIBUCO"
  },
  {
    "code" : "7478",
    "display" : "NAVUNIBULUMAU"
  },
  {
    "code" : "42",
    "display" : "NAVUNICACA"
  },
  {
    "code" : "1296",
    "display" : "NAVUNICAU"
  },
  {
    "code" : "12523",
    "display" : "NAVUNIDAMANU"
  },
  {
    "code" : "7340",
    "display" : "NAVUNIDANIDANI"
  },
  {
    "code" : "10272",
    "display" : "NAVUNIDAWA"
  },
  {
    "code" : "8888",
    "display" : "NAVUNIDAWAICAKE"
  },
  {
    "code" : "9295",
    "display" : "NAVUNIDERUA"
  },
  {
    "code" : "9979",
    "display" : "NAVUNIDIGILO"
  },
  {
    "code" : "7174",
    "display" : "NAVUNIDILO"
  },
  {
    "code" : "12499",
    "display" : "NAVUNIDOGO"
  },
  {
    "code" : "6882",
    "display" : "NAVUNIDRALA"
  },
  {
    "code" : "10346",
    "display" : "NAVUNIDRALAKAKA"
  },
  {
    "code" : "1968",
    "display" : "NAVUNIDROU"
  },
  {
    "code" : "7814",
    "display" : "NAVUNIDROU"
  },
  {
    "code" : "12327",
    "display" : "NAVUNIIVI"
  },
  {
    "code" : "12482",
    "display" : "NAVUNIIVI"
  },
  {
    "code" : "12500",
    "display" : "NAVUNIIVI"
  },
  {
    "code" : "7776",
    "display" : "NAVUNIIVI"
  },
  {
    "code" : "1943",
    "display" : "NAVUNIKASIGA"
  },
  {
    "code" : "1952",
    "display" : "NAVUNIKASIGA"
  },
  {
    "code" : "1961",
    "display" : "NAVUNIKASIGA"
  },
  {
    "code" : "6876",
    "display" : "NAVUNIKAUTABUA"
  },
  {
    "code" : "1115",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "11205",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "12384",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "12445",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "12453",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "12462",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "12742",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "1300",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "7080",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "7328",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "7497",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "7816",
    "display" : "NAVUNIKAVIKA"
  },
  {
    "code" : "7449",
    "display" : "NAVUNIKEDRAVILI"
  },
  {
    "code" : "7534",
    "display" : "NAVUNIKESA"
  },
  {
    "code" : "10008",
    "display" : "NAVUNIKOKA"
  },
  {
    "code" : "10283",
    "display" : "NAVUNIKOKA"
  },
  {
    "code" : "12502",
    "display" : "NAVUNIKOKA"
  },
  {
    "code" : "7451",
    "display" : "NAVUNIKOLESUVISUVI"
  },
  {
    "code" : "12504",
    "display" : "NAVUNIKORA"
  },
  {
    "code" : "7765",
    "display" : "NAVUNIKORO"
  },
  {
    "code" : "9548",
    "display" : "NAVUNIKORO"
  },
  {
    "code" : "9714",
    "display" : "NAVUNIKORO"
  },
  {
    "code" : "352",
    "display" : "NAVUNIKOYAKOYA"
  },
  {
    "code" : "8922",
    "display" : "NAVUNIKULU"
  },
  {
    "code" : "11332",
    "display" : "NAVUNIKULUVA"
  },
  {
    "code" : "7273",
    "display" : "NAVUNIKULUVA"
  },
  {
    "code" : "7434",
    "display" : "NAVUNIKULUVA"
  },
  {
    "code" : "11452",
    "display" : "NAVUNIKUMA"
  },
  {
    "code" : "1017",
    "display" : "NAVUNIKURA"
  },
  {
    "code" : "12458",
    "display" : "NAVUNIKURA"
  },
  {
    "code" : "776",
    "display" : "NAVUNIKURA"
  },
  {
    "code" : "1644",
    "display" : "NAVUNIKUSIMA"
  },
  {
    "code" : "7500",
    "display" : "NAVUNILAGALEKA"
  },
  {
    "code" : "8937",
    "display" : "NAVUNILAKE"
  },
  {
    "code" : "12986",
    "display" : "NAVUNILAUBU"
  },
  {
    "code" : "12830",
    "display" : "NAVUNILEBA"
  },
  {
    "code" : "7467",
    "display" : "NAVUNILEBA"
  },
  {
    "code" : "9085",
    "display" : "NAVUNILEBA"
  },
  {
    "code" : "9177",
    "display" : "NAVUNILEBA"
  },
  {
    "code" : "9238",
    "display" : "NAVUNILEBA"
  },
  {
    "code" : "9162",
    "display" : "NAVUNILEBA (KAI NAROKO)"
  },
  {
    "code" : "7517",
    "display" : "NAVUNILEKUTU"
  },
  {
    "code" : "9285",
    "display" : "NAVUNILEKUTU"
  },
  {
    "code" : "7761",
    "display" : "NAVUNILIDI"
  },
  {
    "code" : "9331",
    "display" : "NAVUNILOCI"
  },
  {
    "code" : "8982",
    "display" : "NAVUNIMAKADRE"
  },
  {
    "code" : "9765",
    "display" : "NAVUNIMAKITA"
  },
  {
    "code" : "12974",
    "display" : "NAVUNIMAKO"
  },
  {
    "code" : "7711",
    "display" : "NAVUNIMAKO"
  },
  {
    "code" : "9784",
    "display" : "NAVUNIMAKO"
  },
  {
    "code" : "10255",
    "display" : "NAVUNIMASEI"
  },
  {
    "code" : "9195",
    "display" : "NAVUNIMASEI"
  },
  {
    "code" : "9462",
    "display" : "NAVUNIMASEI"
  },
  {
    "code" : "12953",
    "display" : "NAVUNIMASIMASI"
  },
  {
    "code" : "1351",
    "display" : "NAVUNIMATOLU"
  },
  {
    "code" : "1246",
    "display" : "NAVUNIMAVULE"
  },
  {
    "code" : "1308",
    "display" : "NAVUNIMAVULE"
  },
  {
    "code" : "12420",
    "display" : "NAVUNIMAWAMAWA"
  },
  {
    "code" : "12494",
    "display" : "NAVUNIMOKOSOI"
  },
  {
    "code" : "12564",
    "display" : "NAVUNIMULOMULO"
  },
  {
    "code" : "12451",
    "display" : "NAVUNINIU"
  },
  {
    "code" : "5483",
    "display" : "NAVUNINIU"
  },
  {
    "code" : "7022",
    "display" : "NAVUNINIU"
  },
  {
    "code" : "7251",
    "display" : "NAVUNINIU"
  },
  {
    "code" : "7306",
    "display" : "NAVUNINIU"
  },
  {
    "code" : "9275",
    "display" : "NAVUNINIULEVU"
  },
  {
    "code" : "6913",
    "display" : "NAVUNINIUSAWA"
  },
  {
    "code" : "7099",
    "display" : "NAVUNINOKONOKO"
  },
  {
    "code" : "7187",
    "display" : "NAVUNINUQA"
  },
  {
    "code" : "7392",
    "display" : "NAVUNINUQA"
  },
  {
    "code" : "1147",
    "display" : "NAVUNIQA"
  },
  {
    "code" : "11122",
    "display" : "NAVUNIQARO"
  },
  {
    "code" : "8914",
    "display" : "NAVUNIRARA"
  },
  {
    "code" : "9025",
    "display" : "NAVUNIRARA"
  },
  {
    "code" : "9107",
    "display" : "NAVUNIREWA"
  },
  {
    "code" : "9307",
    "display" : "NAVUNIREWA"
  },
  {
    "code" : "9352",
    "display" : "NAVUNIREWA"
  },
  {
    "code" : "9573",
    "display" : "NAVUNIREWA"
  },
  {
    "code" : "9761",
    "display" : "NAVUNIREWA"
  },
  {
    "code" : "6853",
    "display" : "NAVUNISA"
  },
  {
    "code" : "7010",
    "display" : "NAVUNISA"
  },
  {
    "code" : "7345",
    "display" : "NAVUNISA"
  },
  {
    "code" : "7445",
    "display" : "NAVUNISACIRIMAI"
  },
  {
    "code" : "9250",
    "display" : "NAVUNISAGA"
  },
  {
    "code" : "12495",
    "display" : "NAVUNISALATO"
  },
  {
    "code" : "12715",
    "display" : "NAVUNISALATO"
  },
  {
    "code" : "8920",
    "display" : "NAVUNISALATO"
  },
  {
    "code" : "9011",
    "display" : "NAVUNISALATO"
  },
  {
    "code" : "9594",
    "display" : "NAVUNISALATO"
  },
  {
    "code" : "7785",
    "display" : "NAVUNISAMA"
  },
  {
    "code" : "10229",
    "display" : "NAVUNISAQIWA(KAI VUNISAQIWA)"
  },
  {
    "code" : "10267",
    "display" : "NAVUNISAWANA"
  },
  {
    "code" : "10032",
    "display" : "NAVUNISEA"
  },
  {
    "code" : "7491",
    "display" : "NAVUNISEA"
  },
  {
    "code" : "7962",
    "display" : "NAVUNISEI"
  },
  {
    "code" : "8061",
    "display" : "NAVUNISEI"
  },
  {
    "code" : "9541",
    "display" : "NAVUNISEI"
  },
  {
    "code" : "1294",
    "display" : "NAVUNISIKECI"
  },
  {
    "code" : "6253",
    "display" : "NAVUNISIKECI"
  },
  {
    "code" : "12276",
    "display" : "NAVUNISINU"
  },
  {
    "code" : "12468",
    "display" : "NAVUNISINU"
  },
  {
    "code" : "12474",
    "display" : "NAVUNISINU"
  },
  {
    "code" : "12487",
    "display" : "NAVUNISINU"
  },
  {
    "code" : "6955",
    "display" : "NAVUNISOCO"
  },
  {
    "code" : "7734",
    "display" : "NAVUNISOCO"
  },
  {
    "code" : "7281",
    "display" : "NAVUNISOLE"
  },
  {
    "code" : "7453",
    "display" : "NAVUNISOLE"
  },
  {
    "code" : "7531",
    "display" : "NAVUNISOLE"
  },
  {
    "code" : "9882",
    "display" : "NAVUNISOLE"
  },
  {
    "code" : "9542",
    "display" : "NAVUNITAVOLA"
  },
  {
    "code" : "10078",
    "display" : "NAVUNITIVI"
  },
  {
    "code" : "1552",
    "display" : "NAVUNITIVI"
  },
  {
    "code" : "3024",
    "display" : "NAVUNITIVI"
  },
  {
    "code" : "6921",
    "display" : "NAVUNITIVI"
  },
  {
    "code" : "11073",
    "display" : "NAVUNITO"
  },
  {
    "code" : "38",
    "display" : "NAVUNITO"
  },
  {
    "code" : "26",
    "display" : "NAVUNITOARAU"
  },
  {
    "code" : "843",
    "display" : "NAVUNITOTO"
  },
  {
    "code" : "1007",
    "display" : "NAVUNITOUTOU"
  },
  {
    "code" : "11301",
    "display" : "NAVUNITUNI"
  },
  {
    "code" : "12539",
    "display" : "NAVUNIUCI"
  },
  {
    "code" : "7294",
    "display" : "NAVUNIUTO"
  },
  {
    "code" : "7156",
    "display" : "NAVUNIVASA"
  },
  {
    "code" : "7407",
    "display" : "NAVUNIVASA"
  },
  {
    "code" : "12248",
    "display" : "NAVUNIVASAVASA"
  },
  {
    "code" : "4664",
    "display" : "NAVUNIVASAVASA"
  },
  {
    "code" : "12528",
    "display" : "NAVUNIVAU"
  },
  {
    "code" : "6887",
    "display" : "NAVUNIVAU"
  },
  {
    "code" : "9089",
    "display" : "NAVUNIVAU"
  },
  {
    "code" : "8978",
    "display" : "NAVUNIVAUVAU"
  },
  {
    "code" : "9308",
    "display" : "NAVUNIVAUVAU"
  },
  {
    "code" : "1694",
    "display" : "NAVUNIVESI"
  },
  {
    "code" : "1870",
    "display" : "NAVUNIVESI"
  },
  {
    "code" : "7329",
    "display" : "NAVUNIVESI"
  },
  {
    "code" : "7394",
    "display" : "NAVUNIVESI"
  },
  {
    "code" : "9537",
    "display" : "NAVUNIVESI"
  },
  {
    "code" : "9772",
    "display" : "NAVUNIVESI"
  },
  {
    "code" : "2001",
    "display" : "NAVUNIVETAU"
  },
  {
    "code" : "3246",
    "display" : "NAVUNIVETAU"
  },
  {
    "code" : "12443",
    "display" : "NAVUNIVIA"
  },
  {
    "code" : "3439",
    "display" : "NAVUNIVIA"
  },
  {
    "code" : "5070",
    "display" : "NAVUNIVIA"
  },
  {
    "code" : "9046",
    "display" : "NAVUNIVIAVIA"
  },
  {
    "code" : "9529",
    "display" : "NAVUNIVOLA"
  },
  {
    "code" : "9664",
    "display" : "NAVUNIVONO"
  },
  {
    "code" : "7386",
    "display" : "NAVUNIVORA"
  },
  {
    "code" : "7477",
    "display" : "NAVUNIVOTOVOTO"
  },
  {
    "code" : "11434",
    "display" : "NAVUNIVUGA"
  },
  {
    "code" : "12734",
    "display" : "NAVUNIVUGA"
  },
  {
    "code" : "4998",
    "display" : "NAVUNIVUGA"
  },
  {
    "code" : "9119",
    "display" : "NAVUNIVUGA"
  },
  {
    "code" : "6027",
    "display" : "NAVUNIVUNI"
  },
  {
    "code" : "1303",
    "display" : "NAVUNIVURASA"
  },
  {
    "code" : "1860",
    "display" : "NAVUNIVURASA"
  },
  {
    "code" : "7335",
    "display" : "NAVUNIVUTORO"
  },
  {
    "code" : "10241",
    "display" : "NAVUNIVUTU"
  },
  {
    "code" : "12479",
    "display" : "NAVUNIVUTU"
  },
  {
    "code" : "12786",
    "display" : "NAVUNIVUTU"
  },
  {
    "code" : "1986",
    "display" : "NAVUNIVUVUDI"
  },
  {
    "code" : "7356",
    "display" : "NAVUNIWAIWAI"
  },
  {
    "code" : "7682",
    "display" : "NAVUNIWALAILEKA"
  },
  {
    "code" : "12710",
    "display" : "NAVUNIWAVUDI"
  },
  {
    "code" : "10539",
    "display" : "NAVUNIWI"
  },
  {
    "code" : "12387",
    "display" : "NAVUNIWI"
  },
  {
    "code" : "1287",
    "display" : "NAVUNIWI"
  },
  {
    "code" : "1343",
    "display" : "NAVUNIWI"
  },
  {
    "code" : "9351",
    "display" : "NAVUNIWI"
  },
  {
    "code" : "9447",
    "display" : "NAVUNIWI"
  },
  {
    "code" : "9559",
    "display" : "NAVUNIWI"
  },
  {
    "code" : "12459",
    "display" : "NAVUNIYARO"
  },
  {
    "code" : "3187",
    "display" : "NAVUNIYARO"
  },
  {
    "code" : "7198",
    "display" : "NAVUNIYARO"
  },
  {
    "code" : "9918",
    "display" : "NAVUNIYARO"
  },
  {
    "code" : "10",
    "display" : "NAVUNIYASA"
  },
  {
    "code" : "322",
    "display" : "NAVUNIYASA"
  },
  {
    "code" : "2797",
    "display" : "NAVUNIYASAWA"
  },
  {
    "code" : "3249",
    "display" : "NAVUNIYASAWA"
  },
  {
    "code" : "10897",
    "display" : "NAVUNIYASI"
  },
  {
    "code" : "12809",
    "display" : "NAVUNIYASI"
  },
  {
    "code" : "7107",
    "display" : "NAVUNIYASI"
  },
  {
    "code" : "9469",
    "display" : "NAVUNIYASI"
  },
  {
    "code" : "8595",
    "display" : "NAVUNUMA"
  },
  {
    "code" : "8682",
    "display" : "NAVUNUMA"
  },
  {
    "code" : "1726",
    "display" : "NAVUOKORO"
  },
  {
    "code" : "1902",
    "display" : "NAVUOKURO"
  },
  {
    "code" : "5474",
    "display" : "NAVUQAIWA"
  },
  {
    "code" : "5479",
    "display" : "NAVUQAIWA"
  },
  {
    "code" : "6437",
    "display" : "NAVURAGA"
  },
  {
    "code" : "6707",
    "display" : "NAVURAGA"
  },
  {
    "code" : "2738",
    "display" : "NAVURAI"
  },
  {
    "code" : "283",
    "display" : "NAVURATU"
  },
  {
    "code" : "771",
    "display" : "NAVURATU"
  },
  {
    "code" : "814",
    "display" : "NAVURATU"
  },
  {
    "code" : "12412",
    "display" : "NAVURAYAQONA"
  },
  {
    "code" : "1481",
    "display" : "NAVURE"
  },
  {
    "code" : "1524",
    "display" : "NAVURE"
  },
  {
    "code" : "2349",
    "display" : "NAVURE"
  },
  {
    "code" : "2433",
    "display" : "NAVURE"
  },
  {
    "code" : "2933",
    "display" : "NAVURE"
  },
  {
    "code" : "8628",
    "display" : "NAVURE"
  },
  {
    "code" : "6281",
    "display" : "NAVUREDAMU"
  },
  {
    "code" : "1306",
    "display" : "NAVUREVURE"
  },
  {
    "code" : "6527",
    "display" : "NAVUREVURE"
  },
  {
    "code" : "6760",
    "display" : "NAVUREVURE"
  },
  {
    "code" : "7757",
    "display" : "NAVUREVURE"
  },
  {
    "code" : "1244",
    "display" : "NAVUREVUREICAKE"
  },
  {
    "code" : "1252",
    "display" : "NAVUREVUREIRA"
  },
  {
    "code" : "5138",
    "display" : "NAVUREWA"
  },
  {
    "code" : "5207",
    "display" : "NAVUREWA"
  },
  {
    "code" : "4610",
    "display" : "NAVURUA"
  },
  {
    "code" : "3298",
    "display" : "NAVUSA"
  },
  {
    "code" : "4872",
    "display" : "NAVUSA"
  },
  {
    "code" : "5685",
    "display" : "NAVUSA"
  },
  {
    "code" : "6124",
    "display" : "NAVUSA"
  },
  {
    "code" : "805",
    "display" : "NAVUSABALAVU"
  },
  {
    "code" : "129",
    "display" : "NAVUSAI"
  },
  {
    "code" : "434",
    "display" : "NAVUSAI"
  },
  {
    "code" : "7243",
    "display" : "NAVUSAKACIKACI"
  },
  {
    "code" : "10991",
    "display" : "NAVUSALEVU"
  },
  {
    "code" : "11078",
    "display" : "NAVUSALEVU"
  },
  {
    "code" : "3909",
    "display" : "NAVUSALEVU"
  },
  {
    "code" : "4394",
    "display" : "NAVUSAQA"
  },
  {
    "code" : "7930",
    "display" : "NAVUSATABUA"
  },
  {
    "code" : "3441",
    "display" : "NAVUSATAKALA"
  },
  {
    "code" : "3442",
    "display" : "NAVUSATU"
  },
  {
    "code" : "3443",
    "display" : "NAVUSATUNIVONO"
  },
  {
    "code" : "871",
    "display" : "NAVUSELEVU"
  },
  {
    "code" : "888",
    "display" : "NAVUSELEVU"
  },
  {
    "code" : "3051",
    "display" : "NAVUSIVI"
  },
  {
    "code" : "4650",
    "display" : "NAVUSO"
  },
  {
    "code" : "7383",
    "display" : "NAVUSONIBIAU"
  },
  {
    "code" : "1101",
    "display" : "NAVUTA"
  },
  {
    "code" : "9403",
    "display" : "NAVUTA"
  },
  {
    "code" : "9481",
    "display" : "NAVUTA"
  },
  {
    "code" : "7127",
    "display" : "NAVUTALAKISE"
  },
  {
    "code" : "3207",
    "display" : "NAVUTASA"
  },
  {
    "code" : "189",
    "display" : "NAVUTI"
  },
  {
    "code" : "4054",
    "display" : "NAVUTI"
  },
  {
    "code" : "4867",
    "display" : "NAVUTI"
  },
  {
    "code" : "4878",
    "display" : "NAVUTI"
  },
  {
    "code" : "5139",
    "display" : "NAVUTI"
  },
  {
    "code" : "5159",
    "display" : "NAVUTI"
  },
  {
    "code" : "6922",
    "display" : "NAVUTI"
  },
  {
    "code" : "8058",
    "display" : "NAVUTI"
  },
  {
    "code" : "974",
    "display" : "NAVUTI"
  },
  {
    "code" : "7972",
    "display" : "NAVUTI(KAI NADAKUNI)"
  },
  {
    "code" : "8603",
    "display" : "NAVUTIKAWELIWELI"
  },
  {
    "code" : "5086",
    "display" : "NAVUTIVANUA"
  },
  {
    "code" : "9267",
    "display" : "NAVUTOCIA"
  },
  {
    "code" : "3428",
    "display" : "NAVUTOKA"
  },
  {
    "code" : "3911",
    "display" : "NAVUTOKA"
  },
  {
    "code" : "5400",
    "display" : "NAVUTOKA"
  },
  {
    "code" : "5429",
    "display" : "NAVUTOKA"
  },
  {
    "code" : "5639",
    "display" : "NAVUTOKA"
  },
  {
    "code" : "6167",
    "display" : "NAVUTOKA"
  },
  {
    "code" : "834",
    "display" : "NAVUTONIDOI"
  },
  {
    "code" : "3676",
    "display" : "NAVUTONO"
  },
  {
    "code" : "7919",
    "display" : "NAVUTOSARA"
  },
  {
    "code" : "3272",
    "display" : "NAVUTOVUTO"
  },
  {
    "code" : "10068",
    "display" : "NAVUTU"
  },
  {
    "code" : "10170",
    "display" : "NAVUTU"
  },
  {
    "code" : "10222",
    "display" : "NAVUTU"
  },
  {
    "code" : "10286",
    "display" : "NAVUTU"
  },
  {
    "code" : "10315",
    "display" : "NAVUTU"
  },
  {
    "code" : "11641",
    "display" : "NAVUTU"
  },
  {
    "code" : "12873",
    "display" : "NAVUTU"
  },
  {
    "code" : "1970",
    "display" : "NAVUTU"
  },
  {
    "code" : "2276",
    "display" : "NAVUTU"
  },
  {
    "code" : "3637",
    "display" : "NAVUTU"
  },
  {
    "code" : "3772",
    "display" : "NAVUTU"
  },
  {
    "code" : "4580",
    "display" : "NAVUTU"
  },
  {
    "code" : "5312",
    "display" : "NAVUTU"
  },
  {
    "code" : "5355",
    "display" : "NAVUTU"
  },
  {
    "code" : "6053",
    "display" : "NAVUTU"
  },
  {
    "code" : "6480",
    "display" : "NAVUTU"
  },
  {
    "code" : "736",
    "display" : "NAVUTU"
  },
  {
    "code" : "9998",
    "display" : "NAVUTU"
  },
  {
    "code" : "7847",
    "display" : "NAVUTUDRA"
  },
  {
    "code" : "12987",
    "display" : "NAVUTUKALI"
  },
  {
    "code" : "12954",
    "display" : "NAVUTULEVU"
  },
  {
    "code" : "9451",
    "display" : "NAVUTULEVU"
  },
  {
    "code" : "2151",
    "display" : "NAVUTUVUTU"
  },
  {
    "code" : "10324",
    "display" : "NAVUVULO"
  },
  {
    "code" : "9720",
    "display" : "NAVUVULO"
  },
  {
    "code" : "559",
    "display" : "NAVUWAI"
  },
  {
    "code" : "8568",
    "display" : "NAVUWAI"
  },
  {
    "code" : "11601",
    "display" : "NAWABANIVIA"
  },
  {
    "code" : "5827",
    "display" : "NAWACAWACA"
  },
  {
    "code" : "9868",
    "display" : "NAWACIWACI"
  },
  {
    "code" : "9915",
    "display" : "NAWACIWACI"
  },
  {
    "code" : "806",
    "display" : "NAWADAI"
  },
  {
    "code" : "7608",
    "display" : "NAWADAIDAI"
  },
  {
    "code" : "7731",
    "display" : "NAWADAIDAI"
  },
  {
    "code" : "3529",
    "display" : "NAWADALI"
  },
  {
    "code" : "3938",
    "display" : "NAWADALI"
  },
  {
    "code" : "7515",
    "display" : "NAWADAMU"
  },
  {
    "code" : "6859",
    "display" : "NAWADANIDANI"
  },
  {
    "code" : "1326",
    "display" : "NAWADRAU"
  },
  {
    "code" : "10558",
    "display" : "NAWAI"
  },
  {
    "code" : "10936",
    "display" : "NAWAI"
  },
  {
    "code" : "6839",
    "display" : "NAWAIBUTA"
  },
  {
    "code" : "9930",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "9947",
    "display" : "NAWAIDINA"
  },
  {
    "code" : "9744",
    "display" : "NAWAIDINA (KAI NAWAIDINA)"
  },
  {
    "code" : "1459",
    "display" : "NAWAIDO"
  },
  {
    "code" : "1463",
    "display" : "NAWAIDO"
  },
  {
    "code" : "1758",
    "display" : "NAWAIDO"
  },
  {
    "code" : "1765",
    "display" : "NAWAIDO"
  },
  {
    "code" : "3843",
    "display" : "NAWAIETA"
  },
  {
    "code" : "3874",
    "display" : "NAWAIETA"
  },
  {
    "code" : "4356",
    "display" : "NAWAIKAMA"
  },
  {
    "code" : "5719",
    "display" : "NAWAIKELI"
  },
  {
    "code" : "9205",
    "display" : "NAWAIKERELEVU"
  },
  {
    "code" : "12993",
    "display" : "NAWAIKEREVUNI"
  },
  {
    "code" : "9175",
    "display" : "NAWAIKEREVUNI"
  },
  {
    "code" : "10925",
    "display" : "NAWAIKORO"
  },
  {
    "code" : "1394",
    "display" : "NAWAIKORO"
  },
  {
    "code" : "1420",
    "display" : "NAWAIKORO"
  },
  {
    "code" : "1617",
    "display" : "NAWAILIMA"
  },
  {
    "code" : "3954",
    "display" : "NAWAILIO"
  },
  {
    "code" : "9298",
    "display" : "NAWAILIWALIWA"
  },
  {
    "code" : "7793",
    "display" : "NAWAILOA"
  },
  {
    "code" : "4478",
    "display" : "NAWAILUTU"
  },
  {
    "code" : "11210",
    "display" : "NAWAIMALUA"
  },
  {
    "code" : "11276",
    "display" : "NAWAIMALUA"
  },
  {
    "code" : "12896",
    "display" : "NAWAIMALUA"
  },
  {
    "code" : "20",
    "display" : "NAWAIMALUA"
  },
  {
    "code" : "723",
    "display" : "NAWAIMALUA"
  },
  {
    "code" : "9418",
    "display" : "NAWAIMALUA"
  },
  {
    "code" : "12942",
    "display" : "NAWAIMASIRA"
  },
  {
    "code" : "1854",
    "display" : "NAWAIMATE"
  },
  {
    "code" : "12924",
    "display" : "NAWAINITU"
  },
  {
    "code" : "7472",
    "display" : "NAWAINITU"
  },
  {
    "code" : "8979",
    "display" : "NAWAINIUVI"
  },
  {
    "code" : "9039",
    "display" : "NAWAINIUVI"
  },
  {
    "code" : "9412",
    "display" : "NAWAINIVELI"
  },
  {
    "code" : "11816",
    "display" : "NAWAINOVO"
  },
  {
    "code" : "7248",
    "display" : "NAWAINOVO"
  },
  {
    "code" : "9665",
    "display" : "NAWAINOVO"
  },
  {
    "code" : "12632",
    "display" : "NAWAIQEA(KAI NAWAIQEA)"
  },
  {
    "code" : "7146",
    "display" : "NAWAIREVA"
  },
  {
    "code" : "1235",
    "display" : "NAWAIRIRI"
  },
  {
    "code" : "9306",
    "display" : "NAWAIRORO"
  },
  {
    "code" : "7841",
    "display" : "NAWAIRUA"
  },
  {
    "code" : "3247",
    "display" : "NAWAIRUKU"
  },
  {
    "code" : "9599",
    "display" : "NAWAIRUKUIRA"
  },
  {
    "code" : "6999",
    "display" : "NAWAISABESABE"
  },
  {
    "code" : "1807",
    "display" : "NAWAISAVU"
  },
  {
    "code" : "5847",
    "display" : "NAWAISEKE"
  },
  {
    "code" : "9726",
    "display" : "NAWAISEVU"
  },
  {
    "code" : "1321",
    "display" : "NAWAISOMO"
  },
  {
    "code" : "6951",
    "display" : "NAWAISOMO"
  },
  {
    "code" : "8067",
    "display" : "NAWAISOMO"
  },
  {
    "code" : "7353",
    "display" : "NAWAITA"
  },
  {
    "code" : "7505",
    "display" : "NAWAITA"
  },
  {
    "code" : "8891",
    "display" : "NAWAITAKE"
  },
  {
    "code" : "9253",
    "display" : "NAWAITALE"
  },
  {
    "code" : "9402",
    "display" : "NAWAITALE"
  },
  {
    "code" : "12797",
    "display" : "NAWAIVATU"
  },
  {
    "code" : "7782",
    "display" : "NAWAIVEVE"
  },
  {
    "code" : "730",
    "display" : "NAWAIVILI"
  },
  {
    "code" : "9154",
    "display" : "NAWAIVOLITA"
  },
  {
    "code" : "9193",
    "display" : "NAWAIVUGA"
  },
  {
    "code" : "6003",
    "display" : "NAWAIVURE"
  },
  {
    "code" : "5732",
    "display" : "NAWAIVUVU"
  },
  {
    "code" : "6615",
    "display" : "NAWAIWAI"
  },
  {
    "code" : "8570",
    "display" : "NAWAIWIRI"
  },
  {
    "code" : "10104",
    "display" : "NAWAIYAMA"
  },
  {
    "code" : "4132",
    "display" : "NAWAJIA"
  },
  {
    "code" : "12919",
    "display" : "NAWAKA"
  },
  {
    "code" : "2410",
    "display" : "NAWAKA"
  },
  {
    "code" : "516",
    "display" : "NAWAKA"
  },
  {
    "code" : "11923",
    "display" : "NAWAKANA"
  },
  {
    "code" : "7402",
    "display" : "NAWAKANA"
  },
  {
    "code" : "10662",
    "display" : "NAWAKANI"
  },
  {
    "code" : "12645",
    "display" : "NAWAKASA"
  },
  {
    "code" : "7390",
    "display" : "NAWAKASIGANI"
  },
  {
    "code" : "3974",
    "display" : "NAWAKISOSO"
  },
  {
    "code" : "10596",
    "display" : "NAWAKITACI"
  },
  {
    "code" : "12488",
    "display" : "NAWAKURA"
  },
  {
    "code" : "12594",
    "display" : "NAWAKURA"
  },
  {
    "code" : "6734",
    "display" : "NAWAKUWAGA"
  },
  {
    "code" : "11076",
    "display" : "NAWALA"
  },
  {
    "code" : "7220",
    "display" : "NAWALAILEKA"
  },
  {
    "code" : "7012",
    "display" : "NAWALAIVUTUKA"
  },
  {
    "code" : "8836",
    "display" : "NAWALE"
  },
  {
    "code" : "766",
    "display" : "NAWALEBA"
  },
  {
    "code" : "4472",
    "display" : "NAWALIA"
  },
  {
    "code" : "6926",
    "display" : "NAWALOA"
  },
  {
    "code" : "3563",
    "display" : "NAWALUVU"
  },
  {
    "code" : "356",
    "display" : "NAWAMAGIMAGI"
  },
  {
    "code" : "8015",
    "display" : "NAWAMASI"
  },
  {
    "code" : "623",
    "display" : "NAWAMATA"
  },
  {
    "code" : "8612",
    "display" : "NAWAMATA"
  },
  {
    "code" : "1815",
    "display" : "NAWANI"
  },
  {
    "code" : "4920",
    "display" : "NAWANIIKA"
  },
  {
    "code" : "10054",
    "display" : "NAWAQA"
  },
  {
    "code" : "10115",
    "display" : "NAWAQA"
  },
  {
    "code" : "1655",
    "display" : "NAWAQA"
  },
  {
    "code" : "6931",
    "display" : "NAWAQA"
  },
  {
    "code" : "6964",
    "display" : "NAWAQA"
  },
  {
    "code" : "8169",
    "display" : "NAWAQA"
  },
  {
    "code" : "9055",
    "display" : "NAWAQA"
  },
  {
    "code" : "9239",
    "display" : "NAWAQA"
  },
  {
    "code" : "9344",
    "display" : "NAWAQA"
  },
  {
    "code" : "9575",
    "display" : "NAWAQA"
  },
  {
    "code" : "4544",
    "display" : "NAWAQAI"
  },
  {
    "code" : "9080",
    "display" : "NAWAQAI"
  },
  {
    "code" : "2400",
    "display" : "NAWAQAIRA"
  },
  {
    "code" : "10029",
    "display" : "NAWAQAISAGA"
  },
  {
    "code" : "4846",
    "display" : "NAWAQAISAI"
  },
  {
    "code" : "10864",
    "display" : "NAWAQAIVANUA"
  },
  {
    "code" : "6984",
    "display" : "NAWAQAIVEDE"
  },
  {
    "code" : "9387",
    "display" : "NAWAQALIVA"
  },
  {
    "code" : "9610",
    "display" : "NAWAQALIVA"
  },
  {
    "code" : "11503",
    "display" : "NAWAQAMATE"
  },
  {
    "code" : "12013",
    "display" : "NAWAQAMATE"
  },
  {
    "code" : "2419",
    "display" : "NAWAQANITOGA"
  },
  {
    "code" : "7612",
    "display" : "NAWAQARAUVULA"
  },
  {
    "code" : "1089",
    "display" : "NAWAQARUA"
  },
  {
    "code" : "263",
    "display" : "NAWAQARUA"
  },
  {
    "code" : "4798",
    "display" : "NAWAQASALATO"
  },
  {
    "code" : "366",
    "display" : "NAWAQATABU"
  },
  {
    "code" : "8159",
    "display" : "NAWAQATABU"
  },
  {
    "code" : "9591",
    "display" : "NAWAQAVAKARAI"
  },
  {
    "code" : "10920",
    "display" : "NAWAQAVAKATOGA"
  },
  {
    "code" : "10929",
    "display" : "NAWAQAVAKATOGA"
  },
  {
    "code" : "2102",
    "display" : "NAWAQAVANUA"
  },
  {
    "code" : "4506",
    "display" : "NAWAQAVANUA"
  },
  {
    "code" : "4736",
    "display" : "NAWAQAVANUA"
  },
  {
    "code" : "4786",
    "display" : "NAWAQAVANUA"
  },
  {
    "code" : "6591",
    "display" : "NAWAQAVONO"
  },
  {
    "code" : "4950",
    "display" : "NAWAQAYALO"
  },
  {
    "code" : "9718",
    "display" : "NAWAQE"
  },
  {
    "code" : "8548",
    "display" : "NAWAQEA"
  },
  {
    "code" : "9048",
    "display" : "NAWAQEVA"
  },
  {
    "code" : "10112",
    "display" : "NAWARAI"
  },
  {
    "code" : "12381",
    "display" : "NAWARAI"
  },
  {
    "code" : "12812",
    "display" : "NAWARAI"
  },
  {
    "code" : "6820",
    "display" : "NAWARAI"
  },
  {
    "code" : "7562",
    "display" : "NAWARAI"
  },
  {
    "code" : "4719",
    "display" : "NAWARAVI"
  },
  {
    "code" : "12717",
    "display" : "NAWARUKU"
  },
  {
    "code" : "7652",
    "display" : "NAWARUKU"
  },
  {
    "code" : "748",
    "display" : "NAWASAKUBU"
  },
  {
    "code" : "5517",
    "display" : "NAWASAVAKATOGA"
  },
  {
    "code" : "7598",
    "display" : "NAWASEWASE"
  },
  {
    "code" : "11131",
    "display" : "NAWATE"
  },
  {
    "code" : "5997",
    "display" : "NAWATOKA"
  },
  {
    "code" : "2606",
    "display" : "NAWATUVA"
  },
  {
    "code" : "3126",
    "display" : "NAWAUA"
  },
  {
    "code" : "10881",
    "display" : "NAWAUNIBU"
  },
  {
    "code" : "12698",
    "display" : "NAWAVATU"
  },
  {
    "code" : "2744",
    "display" : "NAWAVATU"
  },
  {
    "code" : "6773",
    "display" : "NAWAVATU"
  },
  {
    "code" : "2625",
    "display" : "NAWAVE"
  },
  {
    "code" : "5832",
    "display" : "NAWAVE"
  },
  {
    "code" : "6127",
    "display" : "NAWAVE"
  },
  {
    "code" : "9526",
    "display" : "NAWAVI"
  },
  {
    "code" : "7124",
    "display" : "NAWAVICIKO"
  },
  {
    "code" : "12776",
    "display" : "NAWAVO"
  },
  {
    "code" : "5192",
    "display" : "NAWAVOLI"
  },
  {
    "code" : "7094",
    "display" : "NAWAVU"
  },
  {
    "code" : "7473",
    "display" : "NAWAVU"
  },
  {
    "code" : "7568",
    "display" : "NAWAVU"
  },
  {
    "code" : "5774",
    "display" : "NAWAWA"
  },
  {
    "code" : "11453",
    "display" : "NAWAWACAGI"
  },
  {
    "code" : "7502",
    "display" : "NAWAWAKECOLO"
  },
  {
    "code" : "7650",
    "display" : "NAWAWAKEREA"
  },
  {
    "code" : "7197",
    "display" : "NAWAWAKILAGI"
  },
  {
    "code" : "12962",
    "display" : "NAWAWAKIWAI"
  },
  {
    "code" : "12981",
    "display" : "NAWAWAKIWAI"
  },
  {
    "code" : "10915",
    "display" : "NAWAWAUA"
  },
  {
    "code" : "10232",
    "display" : "NAWAYAGA"
  },
  {
    "code" : "9754",
    "display" : "NAWAYAGA"
  },
  {
    "code" : "9895",
    "display" : "NAWAYAGA"
  },
  {
    "code" : "238",
    "display" : "NAWEGATA"
  },
  {
    "code" : "102",
    "display" : "NAWEIMALUA"
  },
  {
    "code" : "2381",
    "display" : "NAWENI"
  },
  {
    "code" : "4164",
    "display" : "NAWERELEVU"
  },
  {
    "code" : "4445",
    "display" : "NAWERELEVU"
  },
  {
    "code" : "5036",
    "display" : "NAWERELEVU"
  },
  {
    "code" : "9254",
    "display" : "NAWERENIMOTU"
  },
  {
    "code" : "1028",
    "display" : "NAWERETA"
  },
  {
    "code" : "12",
    "display" : "NAWEREVOU"
  },
  {
    "code" : "10182",
    "display" : "NAWEREWERE"
  },
  {
    "code" : "9940",
    "display" : "NAWEREWERE"
  },
  {
    "code" : "9324",
    "display" : "NAWEREWEREIKULA"
  },
  {
    "code" : "12198",
    "display" : "NAWETE"
  },
  {
    "code" : "1327",
    "display" : "NAWI"
  },
  {
    "code" : "4123",
    "display" : "NAWI"
  },
  {
    "code" : "4179",
    "display" : "NAWI"
  },
  {
    "code" : "4215",
    "display" : "NAWI"
  },
  {
    "code" : "6179",
    "display" : "NAWI"
  },
  {
    "code" : "6587",
    "display" : "NAWI"
  },
  {
    "code" : "7037",
    "display" : "NAWI"
  },
  {
    "code" : "9580",
    "display" : "NAWI"
  },
  {
    "code" : "4540",
    "display" : "NAWICOLO"
  },
  {
    "code" : "2073",
    "display" : "NAWIKACU"
  },
  {
    "code" : "4533",
    "display" : "NAWIRA"
  },
  {
    "code" : "11355",
    "display" : "NAWIRIWIRI"
  },
  {
    "code" : "12045",
    "display" : "NAWIRIWIRI"
  },
  {
    "code" : "2952",
    "display" : "NAWIVATU"
  },
  {
    "code" : "5026",
    "display" : "NAYABAKI"
  },
  {
    "code" : "12612",
    "display" : "NAYABO"
  },
  {
    "code" : "9334",
    "display" : "NAYABO"
  },
  {
    "code" : "9691",
    "display" : "NAYACA"
  },
  {
    "code" : "8173",
    "display" : "NAYAGO"
  },
  {
    "code" : "1223",
    "display" : "NAYAGOYAGO"
  },
  {
    "code" : "4106",
    "display" : "NAYAKA"
  },
  {
    "code" : "2063",
    "display" : "NAYALA"
  },
  {
    "code" : "4036",
    "display" : "NAYALA"
  },
  {
    "code" : "5119",
    "display" : "NAYALA"
  },
  {
    "code" : "6515",
    "display" : "NAYALA"
  },
  {
    "code" : "7576",
    "display" : "NAYALASA"
  },
  {
    "code" : "7588",
    "display" : "NAYALASA"
  },
  {
    "code" : "4396",
    "display" : "NAYALAVA"
  },
  {
    "code" : "4305",
    "display" : "NAYALE"
  },
  {
    "code" : "4070",
    "display" : "NAYALEWASALA"
  },
  {
    "code" : "5560",
    "display" : "NAYALEWAYADA"
  },
  {
    "code" : "11074",
    "display" : "NAYALONILEKUTU"
  },
  {
    "code" : "7638",
    "display" : "NAYALOYALO"
  },
  {
    "code" : "6543",
    "display" : "NAYAMENISIGA"
  },
  {
    "code" : "10330",
    "display" : "NAYAMOTU"
  },
  {
    "code" : "2317",
    "display" : "NAYAQE"
  },
  {
    "code" : "2922",
    "display" : "NAYAQE"
  },
  {
    "code" : "2953",
    "display" : "NAYAQE"
  },
  {
    "code" : "12760",
    "display" : "NAYARAGA"
  },
  {
    "code" : "6928",
    "display" : "NAYARARUKU"
  },
  {
    "code" : "7056",
    "display" : "NAYARARUKU"
  },
  {
    "code" : "7204",
    "display" : "NAYARARUKU"
  },
  {
    "code" : "10725",
    "display" : "NAYARE"
  },
  {
    "code" : "12991",
    "display" : "NAYARO"
  },
  {
    "code" : "9667",
    "display" : "NAYARO"
  },
  {
    "code" : "2106",
    "display" : "NAYASA"
  },
  {
    "code" : "11826",
    "display" : "NAYAU"
  },
  {
    "code" : "825",
    "display" : "NAYAU"
  },
  {
    "code" : "920",
    "display" : "NAYAU"
  },
  {
    "code" : "5034",
    "display" : "NAYAULOA"
  },
  {
    "code" : "88",
    "display" : "NAYAULUTAVA"
  },
  {
    "code" : "9763",
    "display" : "NAYAUVAKIA"
  },
  {
    "code" : "3239",
    "display" : "NAYAUVONO"
  },
  {
    "code" : "9166",
    "display" : "NAYAUWALE"
  },
  {
    "code" : "1676",
    "display" : "NAYAVALAVALA"
  },
  {
    "code" : "9642",
    "display" : "NAYAVALAVALA"
  },
  {
    "code" : "3037",
    "display" : "NAYAVITA"
  },
  {
    "code" : "9126",
    "display" : "NAYAVUBASAGA"
  },
  {
    "code" : "10931",
    "display" : "NAYAVUCA"
  },
  {
    "code" : "3333",
    "display" : "NAYAVUDULA"
  },
  {
    "code" : "7111",
    "display" : "NAYAVUKALOU"
  },
  {
    "code" : "8010",
    "display" : "NAYAVULAGILAGI"
  },
  {
    "code" : "9095",
    "display" : "NAYAVULAGILAGI"
  },
  {
    "code" : "9310",
    "display" : "NAYAVULAGILAGI"
  },
  {
    "code" : "942",
    "display" : "NAYAVULASE"
  },
  {
    "code" : "3362",
    "display" : "NAYAVULEVU"
  },
  {
    "code" : "381",
    "display" : "NAYAVUNABOGI"
  },
  {
    "code" : "10728",
    "display" : "NAYAVUNIKUMA"
  },
  {
    "code" : "6085",
    "display" : "NAYAVUNUKU"
  },
  {
    "code" : "8288",
    "display" : "NAYAVUREREGA"
  },
  {
    "code" : "8421",
    "display" : "NAYAVUREREGA"
  },
  {
    "code" : "8470",
    "display" : "NAYAVUREREGA"
  },
  {
    "code" : "11092",
    "display" : "NAYAVUSAMATA"
  },
  {
    "code" : "12140",
    "display" : "NAYAVUSOWATA"
  },
  {
    "code" : "2078",
    "display" : "NAYAVUTABU"
  },
  {
    "code" : "2127",
    "display" : "NAYAVUTOKA"
  },
  {
    "code" : "3975",
    "display" : "NAYAVUTOKA"
  },
  {
    "code" : "4272",
    "display" : "NAYAVUTOKA"
  },
  {
    "code" : "4331",
    "display" : "NAYAVUTOKA"
  },
  {
    "code" : "9651",
    "display" : "NAYAVUTOKA"
  },
  {
    "code" : "12936",
    "display" : "NAYAVUTOKAICOLO"
  },
  {
    "code" : "8923",
    "display" : "NAYAWAYAWA"
  },
  {
    "code" : "8956",
    "display" : "NAYAWE"
  },
  {
    "code" : "2556",
    "display" : "NAYAYA"
  },
  {
    "code" : "7021",
    "display" : "NDURENI"
  },
  {
    "code" : "7674",
    "display" : "NE"
  },
  {
    "code" : "2411",
    "display" : "NEDRE"
  },
  {
    "code" : "8400",
    "display" : "NEIDARAYAGA"
  },
  {
    "code" : "921",
    "display" : "NEIKO"
  },
  {
    "code" : "1188",
    "display" : "NEILESU"
  },
  {
    "code" : "553",
    "display" : "NEILESU"
  },
  {
    "code" : "1083",
    "display" : "NEINASU"
  },
  {
    "code" : "8458",
    "display" : "NEIQORO"
  },
  {
    "code" : "8506",
    "display" : "NEIQORO"
  },
  {
    "code" : "8743",
    "display" : "NEIRUSUNIKOUKOU"
  },
  {
    "code" : "8248",
    "display" : "NEITARA"
  },
  {
    "code" : "8569",
    "display" : "NEITUKU"
  },
  {
    "code" : "8306",
    "display" : "NEIVUA"
  },
  {
    "code" : "423",
    "display" : "NEIVUASEWA"
  },
  {
    "code" : "9676",
    "display" : "NENESA"
  },
  {
    "code" : "3231",
    "display" : "NEVEIYALA"
  },
  {
    "code" : "6669",
    "display" : "NIKA"
  },
  {
    "code" : "6671",
    "display" : "NIKAVULU"
  },
  {
    "code" : "3178",
    "display" : "NIKE"
  },
  {
    "code" : "10555",
    "display" : "NINIWA"
  },
  {
    "code" : "4985",
    "display" : "NIUBALA"
  },
  {
    "code" : "2779",
    "display" : "NIUBALE"
  },
  {
    "code" : "3950",
    "display" : "NIUBANAKI"
  },
  {
    "code" : "3727",
    "display" : "NIUBASAGA"
  },
  {
    "code" : "6055",
    "display" : "NIUBAVU"
  },
  {
    "code" : "4318",
    "display" : "NIUBURU"
  },
  {
    "code" : "4614",
    "display" : "NIUCADRAI"
  },
  {
    "code" : "12512",
    "display" : "NIUCAVU"
  },
  {
    "code" : "6467",
    "display" : "NIUCAWA"
  },
  {
    "code" : "4328",
    "display" : "NIUCEA"
  },
  {
    "code" : "4636",
    "display" : "NIUDOLO"
  },
  {
    "code" : "6713",
    "display" : "NIUDUA"
  },
  {
    "code" : "2401",
    "display" : "NIUKALAKALA"
  },
  {
    "code" : "8429",
    "display" : "NIUKALELE"
  },
  {
    "code" : "901",
    "display" : "NIUKALELE"
  },
  {
    "code" : "3070",
    "display" : "NIUKASEKASE"
  },
  {
    "code" : "1353",
    "display" : "NIUKASIKASI"
  },
  {
    "code" : "1576",
    "display" : "NIUKEAKEA"
  },
  {
    "code" : "1637",
    "display" : "NIUKOVE"
  },
  {
    "code" : "3712",
    "display" : "NIULEVU"
  },
  {
    "code" : "5013",
    "display" : "NIULEVU"
  },
  {
    "code" : "1493",
    "display" : "NIUMA"
  },
  {
    "code" : "1500",
    "display" : "NIUMA"
  },
  {
    "code" : "3245",
    "display" : "NIUMA"
  },
  {
    "code" : "2220",
    "display" : "NIUNITEI"
  },
  {
    "code" : "2395",
    "display" : "NIUOSO"
  },
  {
    "code" : "1236",
    "display" : "NIURUA"
  },
  {
    "code" : "1681",
    "display" : "NIURUA"
  },
  {
    "code" : "4485",
    "display" : "NIUSAWA"
  },
  {
    "code" : "11897",
    "display" : "NIUSUCU"
  },
  {
    "code" : "3571",
    "display" : "NIUTILA"
  },
  {
    "code" : "6282",
    "display" : "NIUTOKARUARUA"
  },
  {
    "code" : "2962",
    "display" : "NIUVIA"
  },
  {
    "code" : "1553",
    "display" : "NIUVOUVOU"
  },
  {
    "code" : "11365",
    "display" : "NIUWA"
  },
  {
    "code" : "10128",
    "display" : "NIWAU"
  },
  {
    "code" : "1281",
    "display" : "NIWAU"
  },
  {
    "code" : "658",
    "display" : "NLAUVATU"
  },
  {
    "code" : "203",
    "display" : "NO"
  },
  {
    "code" : "12989",
    "display" : "NOCO"
  },
  {
    "code" : "204",
    "display" : "NODAMU"
  },
  {
    "code" : "12319",
    "display" : "NODRASAVU"
  },
  {
    "code" : "11521",
    "display" : "NODRATABU"
  },
  {
    "code" : "8554",
    "display" : "NOGA"
  },
  {
    "code" : "9954",
    "display" : "NOGA"
  },
  {
    "code" : "7613",
    "display" : "NOIMALO"
  },
  {
    "code" : "11139",
    "display" : "NOIWAI"
  },
  {
    "code" : "5643",
    "display" : "NOKEWAQA"
  },
  {
    "code" : "11587",
    "display" : "NOKONOKO"
  },
  {
    "code" : "12841",
    "display" : "NOKONOKO"
  },
  {
    "code" : "205",
    "display" : "NOKONOKO"
  },
  {
    "code" : "1102",
    "display" : "NONESA"
  },
  {
    "code" : "2173",
    "display" : "NONONE"
  },
  {
    "code" : "10573",
    "display" : "NOQUKUWARA"
  },
  {
    "code" : "10685",
    "display" : "NOQUKUWARA"
  },
  {
    "code" : "1992",
    "display" : "NORO"
  },
  {
    "code" : "5700",
    "display" : "NORO"
  },
  {
    "code" : "3735",
    "display" : "NOSEA"
  },
  {
    "code" : "2997",
    "display" : "NOSO"
  },
  {
    "code" : "9973",
    "display" : "NOTU"
  },
  {
    "code" : "127",
    "display" : "NQAIQAI"
  },
  {
    "code" : "11030",
    "display" : "NUBU"
  },
  {
    "code" : "11586",
    "display" : "NUBU"
  },
  {
    "code" : "383",
    "display" : "NUBU"
  },
  {
    "code" : "6367",
    "display" : "NUBU"
  },
  {
    "code" : "9428",
    "display" : "NUBU"
  },
  {
    "code" : "4335",
    "display" : "NUBUCI"
  },
  {
    "code" : "2875",
    "display" : "NUBUI"
  },
  {
    "code" : "3863",
    "display" : "NUBUI"
  },
  {
    "code" : "3744",
    "display" : "NUBUILABA"
  },
  {
    "code" : "876",
    "display" : "NUBUILUVA"
  },
  {
    "code" : "3740",
    "display" : "NUBUIYALE"
  },
  {
    "code" : "10075",
    "display" : "NUBULEKA"
  },
  {
    "code" : "11021",
    "display" : "NUBULEVU"
  },
  {
    "code" : "2795",
    "display" : "NUBULEVU"
  },
  {
    "code" : "4051",
    "display" : "NUBULEVU"
  },
  {
    "code" : "9208",
    "display" : "NUBULEVU"
  },
  {
    "code" : "9777",
    "display" : "NUBULEVU"
  },
  {
    "code" : "9965",
    "display" : "NUBULEVU"
  },
  {
    "code" : "12631",
    "display" : "NUBULEVU(KAI NUBULEVU)"
  },
  {
    "code" : "6361",
    "display" : "NUBULILIWA"
  },
  {
    "code" : "8138",
    "display" : "NUBUMASIMASI"
  },
  {
    "code" : "10701",
    "display" : "NUBUNI"
  },
  {
    "code" : "6257",
    "display" : "NUBUNI"
  },
  {
    "code" : "10871",
    "display" : "NUBUNICOU"
  },
  {
    "code" : "11773",
    "display" : "NUBUNICOU"
  },
  {
    "code" : "2302",
    "display" : "NUBUNIDAVUI"
  },
  {
    "code" : "4667",
    "display" : "NUBUNIDRELI"
  },
  {
    "code" : "2347",
    "display" : "NUBUNIKOUKOU"
  },
  {
    "code" : "6199",
    "display" : "NUBUNILAGI"
  },
  {
    "code" : "6363",
    "display" : "NUBUNITOGA"
  },
  {
    "code" : "6136",
    "display" : "NUBUNIVIA"
  },
  {
    "code" : "10309",
    "display" : "NUBUQELE"
  },
  {
    "code" : "9155",
    "display" : "NUBUQELE"
  },
  {
    "code" : "7494",
    "display" : "NUBUSA"
  },
  {
    "code" : "2614",
    "display" : "NUBUSOMO"
  },
  {
    "code" : "2631",
    "display" : "NUBUSOMO"
  },
  {
    "code" : "6997",
    "display" : "NUBUTOLU"
  },
  {
    "code" : "7618",
    "display" : "NUBUTOLU"
  },
  {
    "code" : "7558",
    "display" : "NUBUWAQA"
  },
  {
    "code" : "6393",
    "display" : "NUKENUKE"
  },
  {
    "code" : "10019",
    "display" : "NUKU"
  },
  {
    "code" : "11462",
    "display" : "NUKU"
  },
  {
    "code" : "12016",
    "display" : "NUKU"
  },
  {
    "code" : "12659",
    "display" : "NUKU"
  },
  {
    "code" : "3728",
    "display" : "NUKU"
  },
  {
    "code" : "7338",
    "display" : "NUKU"
  },
  {
    "code" : "7662",
    "display" : "NUKU"
  },
  {
    "code" : "8797",
    "display" : "NUKUBA"
  },
  {
    "code" : "2722",
    "display" : "NUKUBALAVU"
  },
  {
    "code" : "5744",
    "display" : "NUKUBALAVU"
  },
  {
    "code" : "2732",
    "display" : "NUKUBASAGA"
  },
  {
    "code" : "5334",
    "display" : "NUKUBOLO"
  },
  {
    "code" : "2305",
    "display" : "NUKUBOLU"
  },
  {
    "code" : "3828",
    "display" : "NUKUCEREBU"
  },
  {
    "code" : "8497",
    "display" : "NUKUCIRI"
  },
  {
    "code" : "12725",
    "display" : "NUKUDAMU"
  },
  {
    "code" : "1924",
    "display" : "NUKUDAMU"
  },
  {
    "code" : "3121",
    "display" : "NUKUDAMU"
  },
  {
    "code" : "9539",
    "display" : "NUKUDAMU"
  },
  {
    "code" : "9644",
    "display" : "NUKUDAMU"
  },
  {
    "code" : "1927",
    "display" : "NUKUDAMUITAI"
  },
  {
    "code" : "11470",
    "display" : "NUKUDUA"
  },
  {
    "code" : "1283",
    "display" : "NUKUDUVA"
  },
  {
    "code" : "10821",
    "display" : "NUKUEVA"
  },
  {
    "code" : "4100",
    "display" : "NUKUIRA"
  },
  {
    "code" : "6850",
    "display" : "NUKUIRA"
  },
  {
    "code" : "7043",
    "display" : "NUKUIRA"
  },
  {
    "code" : "5518",
    "display" : "NUKUIREA"
  },
  {
    "code" : "1650",
    "display" : "NUKUISARA"
  },
  {
    "code" : "10577",
    "display" : "NUKUITA"
  },
  {
    "code" : "10690",
    "display" : "NUKUITA"
  },
  {
    "code" : "11479",
    "display" : "NUKULABA"
  },
  {
    "code" : "10892",
    "display" : "NUKULAU"
  },
  {
    "code" : "3899",
    "display" : "NUKULAU"
  },
  {
    "code" : "1722",
    "display" : "NUKULEKA"
  },
  {
    "code" : "1898",
    "display" : "NUKULEKA"
  },
  {
    "code" : "2210",
    "display" : "NUKULEKA"
  },
  {
    "code" : "2399",
    "display" : "NUKULEKA"
  },
  {
    "code" : "6215",
    "display" : "NUKULEKA"
  },
  {
    "code" : "1820",
    "display" : "NUKULEKALEKA"
  },
  {
    "code" : "2139",
    "display" : "NUKULEVU"
  },
  {
    "code" : "10020",
    "display" : "NUKULOA"
  },
  {
    "code" : "2762",
    "display" : "NUKULOA"
  },
  {
    "code" : "4520",
    "display" : "NUKULOKA"
  },
  {
    "code" : "6061",
    "display" : "NUKUMALA"
  },
  {
    "code" : "7157",
    "display" : "NUKUMALUA"
  },
  {
    "code" : "9367",
    "display" : "NUKUMANU"
  },
  {
    "code" : "10130",
    "display" : "NUKUMASIA"
  },
  {
    "code" : "2872",
    "display" : "NUKUMASIA"
  },
  {
    "code" : "6736",
    "display" : "NUKUMASIA"
  },
  {
    "code" : "8559",
    "display" : "NUKUMEKE"
  },
  {
    "code" : "8680",
    "display" : "NUKUMEKE"
  },
  {
    "code" : "11469",
    "display" : "NUKUMOTO"
  },
  {
    "code" : "4140",
    "display" : "NUKUNICAKE"
  },
  {
    "code" : "10504",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "11887",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "12235",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "1918",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "6793",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "8775",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "9278",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "1618",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "2178",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "2571",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "3934",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "6523",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "7566",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "8344",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "8706",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "12378",
    "display" : "NUKURUA"
  },
  {
    "code" : "11650",
    "display" : "NUKUSARA"
  },
  {
    "code" : "4133",
    "display" : "NUKUSEA"
  },
  {
    "code" : "6664",
    "display" : "NUKUSEUTA"
  },
  {
    "code" : "3047",
    "display" : "NUKUSEWALE"
  },
  {
    "code" : "1724",
    "display" : "NUKUSOLEVU"
  },
  {
    "code" : "1900",
    "display" : "NUKUSOLEVU"
  },
  {
    "code" : "3823",
    "display" : "NUKUSOQO"
  },
  {
    "code" : "11162",
    "display" : "NUKUTABUA"
  },
  {
    "code" : "11279",
    "display" : "NUKUTABUA"
  },
  {
    "code" : "7663",
    "display" : "NUKUTABUA"
  },
  {
    "code" : "7929",
    "display" : "NUKUTABUA"
  },
  {
    "code" : "9229",
    "display" : "NUKUTABUA"
  },
  {
    "code" : "5404",
    "display" : "NUKUTAIRERE"
  },
  {
    "code" : "12619",
    "display" : "NUKUTEREA"
  },
  {
    "code" : "3779",
    "display" : "NUKUTOLU"
  },
  {
    "code" : "9501",
    "display" : "NUKUTORO"
  },
  {
    "code" : "11827",
    "display" : "NUKUTUBU"
  },
  {
    "code" : "9233",
    "display" : "NUKUTUBU"
  },
  {
    "code" : "6030",
    "display" : "NUKUVESI"
  },
  {
    "code" : "5127",
    "display" : "NUKUVURA"
  },
  {
    "code" : "9236",
    "display" : "NUKUVUTO"
  },
  {
    "code" : "11924",
    "display" : "NUKUYAYA"
  },
  {
    "code" : "10143",
    "display" : "NULL"
  },
  {
    "code" : "3213",
    "display" : "NULL"
  },
  {
    "code" : "8592",
    "display" : "NULL"
  },
  {
    "code" : "3330",
    "display" : "NULUI"
  },
  {
    "code" : "11962",
    "display" : "NUQANUQA"
  },
  {
    "code" : "7699",
    "display" : "NVERE"
  },
  {
    "code" : "267",
    "display" : "OCOKANIKANI"
  },
  {
    "code" : "517",
    "display" : "OCOWAI"
  },
  {
    "code" : "8116",
    "display" : "ODA"
  },
  {
    "code" : "9314",
    "display" : "ODA"
  },
  {
    "code" : "3836",
    "display" : "OLORUA"
  },
  {
    "code" : "441",
    "display" : "ONANITU"
  },
  {
    "code" : "5689",
    "display" : "ONEIBAU"
  },
  {
    "code" : "3916",
    "display" : "ONELASE"
  },
  {
    "code" : "2784",
    "display" : "ONELOA"
  },
  {
    "code" : "3852",
    "display" : "ONENI"
  },
  {
    "code" : "4325",
    "display" : "ONERIKI"
  },
  {
    "code" : "2756",
    "display" : "ONETI"
  },
  {
    "code" : "6446",
    "display" : "ONEVAU"
  },
  {
    "code" : "3976",
    "display" : "ONEWAI"
  },
  {
    "code" : "1583",
    "display" : "ONO"
  },
  {
    "code" : "2740",
    "display" : "ONO"
  },
  {
    "code" : "2983",
    "display" : "ONO"
  },
  {
    "code" : "9516",
    "display" : "ONO"
  },
  {
    "code" : "3377",
    "display" : "ONOLE"
  },
  {
    "code" : "3456",
    "display" : "ONORIKI"
  },
  {
    "code" : "2831",
    "display" : "ONOVA"
  },
  {
    "code" : "6309",
    "display" : "ORA"
  },
  {
    "code" : "8381",
    "display" : "OSO"
  },
  {
    "code" : "9370",
    "display" : "OSOKINAISE"
  },
  {
    "code" : "1217",
    "display" : "OVA"
  },
  {
    "code" : "6819",
    "display" : "OVA"
  },
  {
    "code" : "1048",
    "display" : "OVAILAU"
  },
  {
    "code" : "1049",
    "display" : "OVAIVOVO"
  },
  {
    "code" : "9797",
    "display" : "OVALAU"
  },
  {
    "code" : "7023",
    "display" : "OVALAUIBURE"
  },
  {
    "code" : "7307",
    "display" : "OVALAUIBURE"
  },
  {
    "code" : "8490",
    "display" : "OVANALAGI"
  },
  {
    "code" : "543",
    "display" : "OVATU"
  },
  {
    "code" : "6420",
    "display" : "OVEI"
  },
  {
    "code" : "938",
    "display" : "PETO"
  },
  {
    "code" : "2282",
    "display" : "PONO"
  },
  {
    "code" : "6238",
    "display" : "PONO"
  },
  {
    "code" : "2299",
    "display" : "PUALEVU"
  },
  {
    "code" : "10175",
    "display" : "QAKAWA"
  },
  {
    "code" : "10253",
    "display" : "QAKAWA"
  },
  {
    "code" : "1624",
    "display" : "QAKICU"
  },
  {
    "code" : "3150",
    "display" : "QALA"
  },
  {
    "code" : "6232",
    "display" : "QALAKA"
  },
  {
    "code" : "2822",
    "display" : "QALALEKA"
  },
  {
    "code" : "2226",
    "display" : "QALAU"
  },
  {
    "code" : "490",
    "display" : "QALELA"
  },
  {
    "code" : "2258",
    "display" : "QALI"
  },
  {
    "code" : "4063",
    "display" : "QALI-I-CAKE"
  },
  {
    "code" : "8144",
    "display" : "QALIA"
  },
  {
    "code" : "4840",
    "display" : "QALIACOLO"
  },
  {
    "code" : "11972",
    "display" : "QALIBURE(KAI BURE)"
  },
  {
    "code" : "4255",
    "display" : "QALICEBA"
  },
  {
    "code" : "12450",
    "display" : "QALICOLO"
  },
  {
    "code" : "4843",
    "display" : "QALIERA"
  },
  {
    "code" : "3660",
    "display" : "QALIKALOU"
  },
  {
    "code" : "3669",
    "display" : "QALIKALOU"
  },
  {
    "code" : "3864",
    "display" : "QALIKARUA"
  },
  {
    "code" : "5569",
    "display" : "QALIKASAVU"
  },
  {
    "code" : "6193",
    "display" : "QALILEKA"
  },
  {
    "code" : "1107",
    "display" : "QALILEVU"
  },
  {
    "code" : "4590",
    "display" : "QALILEVU"
  },
  {
    "code" : "6510",
    "display" : "QALILI"
  },
  {
    "code" : "12117",
    "display" : "QALIQIO"
  },
  {
    "code" : "4189",
    "display" : "QALIRA"
  },
  {
    "code" : "5692",
    "display" : "QALISAU"
  },
  {
    "code" : "5722",
    "display" : "QALISAU"
  },
  {
    "code" : "4066",
    "display" : "QALISAWANA"
  },
  {
    "code" : "3907",
    "display" : "QALITAKALA"
  },
  {
    "code" : "1656",
    "display" : "QALITOKA"
  },
  {
    "code" : "4582",
    "display" : "QALITORA"
  },
  {
    "code" : "3762",
    "display" : "QALITU"
  },
  {
    "code" : "3888",
    "display" : "QALITU"
  },
  {
    "code" : "3274",
    "display" : "QALITURAGA"
  },
  {
    "code" : "7963",
    "display" : "QALITURAGA"
  },
  {
    "code" : "8062",
    "display" : "QALITURAGA"
  },
  {
    "code" : "8069",
    "display" : "QALITURAGA"
  },
  {
    "code" : "3920",
    "display" : "QALIVAKATURAGA"
  },
  {
    "code" : "3745",
    "display" : "QALIVAKAVANUA"
  },
  {
    "code" : "9433",
    "display" : "QALONICAGO"
  },
  {
    "code" : "10069",
    "display" : "QALOQALO"
  },
  {
    "code" : "11125",
    "display" : "QALOQALO"
  },
  {
    "code" : "11176",
    "display" : "QALOQALO"
  },
  {
    "code" : "9159",
    "display" : "QALOQALO"
  },
  {
    "code" : "3011",
    "display" : "QALULU"
  },
  {
    "code" : "11883",
    "display" : "QAMEA"
  },
  {
    "code" : "2263",
    "display" : "QAORU"
  },
  {
    "code" : "12534",
    "display" : "QAQA"
  },
  {
    "code" : "2836",
    "display" : "QAQA"
  },
  {
    "code" : "8960",
    "display" : "QAQA"
  },
  {
    "code" : "1704",
    "display" : "QAQADAI"
  },
  {
    "code" : "1880",
    "display" : "QAQADAI"
  },
  {
    "code" : "1329",
    "display" : "QAQADAMU"
  },
  {
    "code" : "6657",
    "display" : "QAQARAVU"
  },
  {
    "code" : "2914",
    "display" : "QAQAROKO"
  },
  {
    "code" : "3445",
    "display" : "QARA"
  },
  {
    "code" : "684",
    "display" : "QARA"
  },
  {
    "code" : "8362",
    "display" : "QARA"
  },
  {
    "code" : "914",
    "display" : "QARA"
  },
  {
    "code" : "460",
    "display" : "QARABALAVU"
  },
  {
    "code" : "2112",
    "display" : "QARAI"
  },
  {
    "code" : "5120",
    "display" : "QARAI"
  },
  {
    "code" : "6146",
    "display" : "QARAIMASI"
  },
  {
    "code" : "2787",
    "display" : "QARAISOKI"
  },
  {
    "code" : "2295",
    "display" : "QARAITOGA"
  },
  {
    "code" : "2782",
    "display" : "QARAKAYA"
  },
  {
    "code" : "5733",
    "display" : "QARALASELASE"
  },
  {
    "code" : "6271",
    "display" : "QARAMANULEVU"
  },
  {
    "code" : "8590",
    "display" : "QARANAULA"
  },
  {
    "code" : "11767",
    "display" : "QARANI"
  },
  {
    "code" : "4074",
    "display" : "QARANI"
  },
  {
    "code" : "4242",
    "display" : "QARANI"
  },
  {
    "code" : "5258",
    "display" : "QARANI"
  },
  {
    "code" : "5370",
    "display" : "QARANI"
  },
  {
    "code" : "6626",
    "display" : "QARANIKAVAI"
  },
  {
    "code" : "2637",
    "display" : "QARANILAKABE"
  },
  {
    "code" : "8626",
    "display" : "QARANIMOKO"
  },
  {
    "code" : "6706",
    "display" : "QARANIQAKO"
  },
  {
    "code" : "5909",
    "display" : "QARANIQOLI"
  },
  {
    "code" : "5919",
    "display" : "QARANISOKULA"
  },
  {
    "code" : "3990",
    "display" : "QARANITABUA"
  },
  {
    "code" : "6613",
    "display" : "QARANIUWA"
  },
  {
    "code" : "8686",
    "display" : "QARANIVUKADRIDRI"
  },
  {
    "code" : "2397",
    "display" : "QARANIYASE"
  },
  {
    "code" : "2495",
    "display" : "QARANIYASE"
  },
  {
    "code" : "8582",
    "display" : "QARAQARA"
  },
  {
    "code" : "6062",
    "display" : "QARARAVU"
  },
  {
    "code" : "2363",
    "display" : "QARASAKALAVE"
  },
  {
    "code" : "3173",
    "display" : "QARASALALA"
  },
  {
    "code" : "5169",
    "display" : "QARASARA"
  },
  {
    "code" : "5489",
    "display" : "QARASARA"
  },
  {
    "code" : "9679",
    "display" : "QARASUE"
  },
  {
    "code" : "6063",
    "display" : "QARATOKA"
  },
  {
    "code" : "6133",
    "display" : "QARATUTU"
  },
  {
    "code" : "6381",
    "display" : "QARAVATU"
  },
  {
    "code" : "2425",
    "display" : "QARAWAVE"
  },
  {
    "code" : "8651",
    "display" : "QARIVOLILI"
  },
  {
    "code" : "3504",
    "display" : "QASIBALE"
  },
  {
    "code" : "9745",
    "display" : "QASIKINAGONE"
  },
  {
    "code" : "9746",
    "display" : "QASIKINAGONE"
  },
  {
    "code" : "9747",
    "display" : "QASIKINAGONE"
  },
  {
    "code" : "6585",
    "display" : "QATIOTIO"
  },
  {
    "code" : "594",
    "display" : "QAUVARUA"
  },
  {
    "code" : "3544",
    "display" : "QAVIRO"
  },
  {
    "code" : "6622",
    "display" : "QAWAICOLO"
  },
  {
    "code" : "9271",
    "display" : "QELEDRAVUDRAVU"
  },
  {
    "code" : "1137",
    "display" : "QELEMA"
  },
  {
    "code" : "12635",
    "display" : "QELEMA"
  },
  {
    "code" : "4979",
    "display" : "QELEMALUTU"
  },
  {
    "code" : "8005",
    "display" : "QELENICAKE"
  },
  {
    "code" : "8006",
    "display" : "QELENIRA(KAI NAREBA)"
  },
  {
    "code" : "12660",
    "display" : "QELEQELE"
  },
  {
    "code" : "8233",
    "display" : "QELEQELE"
  },
  {
    "code" : "9706",
    "display" : "QELEQELE"
  },
  {
    "code" : "6156",
    "display" : "QELEWARA"
  },
  {
    "code" : "767",
    "display" : "QENITUVONO"
  },
  {
    "code" : "2037",
    "display" : "QERANAMOTO"
  },
  {
    "code" : "827",
    "display" : "QEREBA"
  },
  {
    "code" : "612",
    "display" : "QEREQERE"
  },
  {
    "code" : "48",
    "display" : "QEREQERETINI"
  },
  {
    "code" : "11468",
    "display" : "QILAI"
  },
  {
    "code" : "7989",
    "display" : "QILAI(KAI DREKENIWAI)"
  },
  {
    "code" : "3063",
    "display" : "QILAQILA"
  },
  {
    "code" : "9020",
    "display" : "QILAQILA"
  },
  {
    "code" : "9035",
    "display" : "QILAQILA"
  },
  {
    "code" : "2604",
    "display" : "QILO"
  },
  {
    "code" : "4174",
    "display" : "QILO"
  },
  {
    "code" : "4200",
    "display" : "QILO"
  },
  {
    "code" : "4589",
    "display" : "QIMA"
  },
  {
    "code" : "8136",
    "display" : "QIOMILA"
  },
  {
    "code" : "11031",
    "display" : "QIOVOU"
  },
  {
    "code" : "10308",
    "display" : "QISOWARARA"
  },
  {
    "code" : "2537",
    "display" : "QOILAGI"
  },
  {
    "code" : "5856",
    "display" : "QOINALAGI"
  },
  {
    "code" : "219",
    "display" : "QOLOU"
  },
  {
    "code" : "12964",
    "display" : "QOMA"
  },
  {
    "code" : "6797",
    "display" : "QOMA"
  },
  {
    "code" : "7417",
    "display" : "QOMA"
  },
  {
    "code" : "470",
    "display" : "QOQA"
  },
  {
    "code" : "6975",
    "display" : "QOROSO"
  },
  {
    "code" : "1180",
    "display" : "QOROTU"
  },
  {
    "code" : "1205",
    "display" : "QOROVAKATINI"
  },
  {
    "code" : "8192",
    "display" : "QOROVAKATINI"
  },
  {
    "code" : "4208",
    "display" : "QUA"
  },
  {
    "code" : "1827",
    "display" : "RA"
  },
  {
    "code" : "2281",
    "display" : "RA"
  },
  {
    "code" : "5060",
    "display" : "RA"
  },
  {
    "code" : "6237",
    "display" : "RA"
  },
  {
    "code" : "10507",
    "display" : "RAAMA"
  },
  {
    "code" : "4954",
    "display" : "RABE"
  },
  {
    "code" : "6151",
    "display" : "RABE"
  },
  {
    "code" : "12595",
    "display" : "RABOTA"
  },
  {
    "code" : "5987",
    "display" : "RACIBA"
  },
  {
    "code" : "1997",
    "display" : "RAIRAICAKE"
  },
  {
    "code" : "12288",
    "display" : "RAITENA"
  },
  {
    "code" : "2093",
    "display" : "RAITENA"
  },
  {
    "code" : "1121",
    "display" : "RAKIRAKI"
  },
  {
    "code" : "3485",
    "display" : "RAKIRAKI"
  },
  {
    "code" : "3963",
    "display" : "RAKIRAKI"
  },
  {
    "code" : "931",
    "display" : "RAKIRAKI"
  },
  {
    "code" : "3623",
    "display" : "RAKIRAKI-I-CAKE"
  },
  {
    "code" : "1074",
    "display" : "RAKIRAKINATO"
  },
  {
    "code" : "3624",
    "display" : "RAKIRAKITU"
  },
  {
    "code" : "10869",
    "display" : "RAMA"
  },
  {
    "code" : "5723",
    "display" : "RAMASI"
  },
  {
    "code" : "5829",
    "display" : "RAMUDU"
  },
  {
    "code" : "3467",
    "display" : "RANO"
  },
  {
    "code" : "3167",
    "display" : "RAQEWAI"
  },
  {
    "code" : "1008",
    "display" : "RARA"
  },
  {
    "code" : "11486",
    "display" : "RARA"
  },
  {
    "code" : "11508",
    "display" : "RARA"
  },
  {
    "code" : "11516",
    "display" : "RARA"
  },
  {
    "code" : "11541",
    "display" : "RARA"
  },
  {
    "code" : "11547",
    "display" : "RARA"
  },
  {
    "code" : "11553",
    "display" : "RARA"
  },
  {
    "code" : "11623",
    "display" : "RARA"
  },
  {
    "code" : "12266",
    "display" : "RARA"
  },
  {
    "code" : "12382",
    "display" : "RARA"
  },
  {
    "code" : "12393",
    "display" : "RARA"
  },
  {
    "code" : "12400",
    "display" : "RARA"
  },
  {
    "code" : "12418",
    "display" : "RARA"
  },
  {
    "code" : "12529",
    "display" : "RARA"
  },
  {
    "code" : "12617",
    "display" : "RARA"
  },
  {
    "code" : "12638",
    "display" : "RARA"
  },
  {
    "code" : "1269",
    "display" : "RARA"
  },
  {
    "code" : "12697",
    "display" : "RARA"
  },
  {
    "code" : "12787",
    "display" : "RARA"
  },
  {
    "code" : "12798",
    "display" : "RARA"
  },
  {
    "code" : "12813",
    "display" : "RARA"
  },
  {
    "code" : "1413",
    "display" : "RARA"
  },
  {
    "code" : "1591",
    "display" : "RARA"
  },
  {
    "code" : "1609",
    "display" : "RARA"
  },
  {
    "code" : "1723",
    "display" : "RARA"
  },
  {
    "code" : "1788",
    "display" : "RARA"
  },
  {
    "code" : "1816",
    "display" : "RARA"
  },
  {
    "code" : "1899",
    "display" : "RARA"
  },
  {
    "code" : "1912",
    "display" : "RARA"
  },
  {
    "code" : "1940",
    "display" : "RARA"
  },
  {
    "code" : "1949",
    "display" : "RARA"
  },
  {
    "code" : "1958",
    "display" : "RARA"
  },
  {
    "code" : "2140",
    "display" : "RARA"
  },
  {
    "code" : "2164",
    "display" : "RARA"
  },
  {
    "code" : "2174",
    "display" : "RARA"
  },
  {
    "code" : "2799",
    "display" : "RARA"
  },
  {
    "code" : "2811",
    "display" : "RARA"
  },
  {
    "code" : "4850",
    "display" : "RARA"
  },
  {
    "code" : "5460",
    "display" : "RARA"
  },
  {
    "code" : "5606",
    "display" : "RARA"
  },
  {
    "code" : "6247",
    "display" : "RARA"
  },
  {
    "code" : "6264",
    "display" : "RARA"
  },
  {
    "code" : "7277",
    "display" : "RARA"
  },
  {
    "code" : "7350",
    "display" : "RARA"
  },
  {
    "code" : "793",
    "display" : "RARA"
  },
  {
    "code" : "9454",
    "display" : "RARA"
  },
  {
    "code" : "9794",
    "display" : "RARA"
  },
  {
    "code" : "9822",
    "display" : "RARA"
  },
  {
    "code" : "9857",
    "display" : "RARA"
  },
  {
    "code" : "9865",
    "display" : "RARA"
  },
  {
    "code" : "4941",
    "display" : "RARA(KAI KAVULA)"
  },
  {
    "code" : "2129",
    "display" : "RARA(KAI LOA)"
  },
  {
    "code" : "6131",
    "display" : "RARABALAVU"
  },
  {
    "code" : "710",
    "display" : "RARABURA"
  },
  {
    "code" : "8711",
    "display" : "RARABURA"
  },
  {
    "code" : "8801",
    "display" : "RARABURA"
  },
  {
    "code" : "1414",
    "display" : "RARAICAKE"
  },
  {
    "code" : "3016",
    "display" : "RARAIVANUA"
  },
  {
    "code" : "6618",
    "display" : "RARAKULA"
  },
  {
    "code" : "1789",
    "display" : "RARALEVU"
  },
  {
    "code" : "5818",
    "display" : "RARALEVU"
  },
  {
    "code" : "637",
    "display" : "RARALEVU"
  },
  {
    "code" : "8525",
    "display" : "RARALEVU"
  },
  {
    "code" : "8847",
    "display" : "RARALEVU"
  },
  {
    "code" : "8924",
    "display" : "RARALEVU"
  },
  {
    "code" : "6690",
    "display" : "RARANICAGO"
  },
  {
    "code" : "2407",
    "display" : "RARANICIVI"
  },
  {
    "code" : "6696",
    "display" : "RARANIMEKE"
  },
  {
    "code" : "8130",
    "display" : "RARANISAU"
  },
  {
    "code" : "8236",
    "display" : "RARANISAU"
  },
  {
    "code" : "8329",
    "display" : "RARANITAVUI"
  },
  {
    "code" : "6639",
    "display" : "RARANITOA"
  },
  {
    "code" : "10313",
    "display" : "RARANIVULI"
  },
  {
    "code" : "7006",
    "display" : "RARATABUA"
  },
  {
    "code" : "9565",
    "display" : "RARAVAKATOGA"
  },
  {
    "code" : "504",
    "display" : "RARAVATU"
  },
  {
    "code" : "9052",
    "display" : "RARAVATU"
  },
  {
    "code" : "9059",
    "display" : "RARAVATU"
  },
  {
    "code" : "1375",
    "display" : "RARAVESI"
  },
  {
    "code" : "5701",
    "display" : "RARAVESI"
  },
  {
    "code" : "6225",
    "display" : "RARAVU"
  },
  {
    "code" : "1934",
    "display" : "RARAVULA"
  },
  {
    "code" : "1945",
    "display" : "RARAVULA"
  },
  {
    "code" : "9931",
    "display" : "RARAVULI"
  },
  {
    "code" : "10973",
    "display" : "RARAWAI"
  },
  {
    "code" : "2942",
    "display" : "RARAWAI"
  },
  {
    "code" : "478",
    "display" : "RARAWAQA"
  },
  {
    "code" : "4415",
    "display" : "RASEA"
  },
  {
    "code" : "5703",
    "display" : "RASEA"
  },
  {
    "code" : "6858",
    "display" : "RASEA"
  },
  {
    "code" : "5670",
    "display" : "RASEYA"
  },
  {
    "code" : "3590",
    "display" : "RATABALAVU"
  },
  {
    "code" : "5790",
    "display" : "RATINITINI"
  },
  {
    "code" : "4811",
    "display" : "RATU"
  },
  {
    "code" : "5436",
    "display" : "RATU"
  },
  {
    "code" : "2717",
    "display" : "RAUCO"
  },
  {
    "code" : "6459",
    "display" : "RAUDRANIDOVU"
  },
  {
    "code" : "2491",
    "display" : "RAUGI"
  },
  {
    "code" : "6147",
    "display" : "RAUIO"
  },
  {
    "code" : "5902",
    "display" : "RAUKANACE"
  },
  {
    "code" : "310",
    "display" : "RAULI"
  },
  {
    "code" : "5746",
    "display" : "RAUMALA"
  },
  {
    "code" : "3317",
    "display" : "RAUROTE"
  },
  {
    "code" : "2791",
    "display" : "RAVA"
  },
  {
    "code" : "4195",
    "display" : "RAVANUA"
  },
  {
    "code" : "2522",
    "display" : "RAVINIVATU"
  },
  {
    "code" : "5789",
    "display" : "RAVINIVATU"
  },
  {
    "code" : "3475",
    "display" : "RAVIRAUI"
  },
  {
    "code" : "12149",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "1906",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "2103",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "2181",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "2230",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "2286",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "4147",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "4427",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "5100",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "6099",
    "display" : "RAVIRAVIIRA"
  },
  {
    "code" : "8566",
    "display" : "RAVIRAVISA"
  },
  {
    "code" : "3314",
    "display" : "RAVITA"
  },
  {
    "code" : "3951",
    "display" : "RAVITA"
  },
  {
    "code" : "4220",
    "display" : "RAVITA"
  },
  {
    "code" : "4308",
    "display" : "RAVITA"
  },
  {
    "code" : "3530",
    "display" : "RAVITAKI"
  },
  {
    "code" : "1040",
    "display" : "RAVITISAI"
  },
  {
    "code" : "12424",
    "display" : "RAVOUVOU"
  },
  {
    "code" : "12591",
    "display" : "RAVOUVOU"
  },
  {
    "code" : "5434",
    "display" : "RAVOUVOU"
  },
  {
    "code" : "5983",
    "display" : "RAVOUVOU"
  },
  {
    "code" : "1021",
    "display" : "RAVUKA"
  },
  {
    "code" : "10855",
    "display" : "RAVUKA"
  },
  {
    "code" : "1855",
    "display" : "RAVUKA"
  },
  {
    "code" : "2514",
    "display" : "RAVUKA"
  },
  {
    "code" : "2607",
    "display" : "RAVUKA"
  },
  {
    "code" : "6125",
    "display" : "RAVUKA"
  },
  {
    "code" : "11629",
    "display" : "RAVUNIVUGALEI"
  },
  {
    "code" : "9681",
    "display" : "RAWALEKA"
  },
  {
    "code" : "12239",
    "display" : "RAWALEVU"
  },
  {
    "code" : "5476",
    "display" : "RAWALEVU"
  },
  {
    "code" : "4521",
    "display" : "REIREI"
  },
  {
    "code" : "3705",
    "display" : "REVO"
  },
  {
    "code" : "10812",
    "display" : "REVOKI"
  },
  {
    "code" : "11806",
    "display" : "REVOKI"
  },
  {
    "code" : "9550",
    "display" : "REWABULI"
  },
  {
    "code" : "10116",
    "display" : "REWAISAVU"
  },
  {
    "code" : "4774",
    "display" : "REWAREWA"
  },
  {
    "code" : "737",
    "display" : "REWASALI"
  },
  {
    "code" : "9459",
    "display" : "RIRIKINALAWE"
  },
  {
    "code" : "6520",
    "display" : "ROGOIWAI"
  },
  {
    "code" : "656",
    "display" : "ROGOKIBAU"
  },
  {
    "code" : "12824",
    "display" : "ROKACIKACI"
  },
  {
    "code" : "6783",
    "display" : "ROKACIKACI"
  },
  {
    "code" : "6834",
    "display" : "ROKACIKACI"
  },
  {
    "code" : "7050",
    "display" : "ROKACIKACI"
  },
  {
    "code" : "6551",
    "display" : "ROKEDRUKEDRU"
  },
  {
    "code" : "6452",
    "display" : "ROKOBAKERA"
  },
  {
    "code" : "12431",
    "display" : "ROKOBATI"
  },
  {
    "code" : "1847",
    "display" : "ROKODACEWA"
  },
  {
    "code" : "4694",
    "display" : "ROKODURU"
  },
  {
    "code" : "11525",
    "display" : "ROKODURUCOKO"
  },
  {
    "code" : "12289",
    "display" : "ROKOLAGO"
  },
  {
    "code" : "6781",
    "display" : "ROKOLAMILAMI"
  },
  {
    "code" : "6830",
    "display" : "ROKOMATOTO"
  },
  {
    "code" : "6402",
    "display" : "ROKOMOU"
  },
  {
    "code" : "12206",
    "display" : "ROKORAITE"
  },
  {
    "code" : "12583",
    "display" : "ROKORAITE"
  },
  {
    "code" : "3140",
    "display" : "ROKOSALASE"
  },
  {
    "code" : "5822",
    "display" : "ROKOSALASE"
  },
  {
    "code" : "6845",
    "display" : "ROKOTABUTABU"
  },
  {
    "code" : "6824",
    "display" : "ROKOTAKALA"
  },
  {
    "code" : "11458",
    "display" : "ROKOTAROTARO"
  },
  {
    "code" : "6751",
    "display" : "ROKOTAROTARO"
  },
  {
    "code" : "6762",
    "display" : "ROKOTAROTARO"
  },
  {
    "code" : "6846",
    "display" : "ROKOTAROTARO"
  },
  {
    "code" : "6009",
    "display" : "ROKOTERA"
  },
  {
    "code" : "12509",
    "display" : "ROKOTUIBAU"
  },
  {
    "code" : "12264",
    "display" : "ROKOTUICOLO"
  },
  {
    "code" : "12428",
    "display" : "ROKOTUICOLO"
  },
  {
    "code" : "12682",
    "display" : "ROKOTUICOLO"
  },
  {
    "code" : "12558",
    "display" : "ROKOTUILOMA"
  },
  {
    "code" : "12584",
    "display" : "ROKOTUILOMA"
  },
  {
    "code" : "12683",
    "display" : "ROKOTUILOMA"
  },
  {
    "code" : "12783",
    "display" : "ROKOTUILOMA"
  },
  {
    "code" : "12696",
    "display" : "ROKOTUINABATI"
  },
  {
    "code" : "12425",
    "display" : "ROKOTUITAI"
  },
  {
    "code" : "12432",
    "display" : "ROKOTUITAI"
  },
  {
    "code" : "12323",
    "display" : "ROKOTUNI"
  },
  {
    "code" : "5080",
    "display" : "ROKOTUNI"
  },
  {
    "code" : "2027",
    "display" : "ROKOUVI"
  },
  {
    "code" : "1423",
    "display" : "ROKOWAQA"
  },
  {
    "code" : "1436",
    "display" : "ROKOWAQA"
  },
  {
    "code" : "1440",
    "display" : "ROKOWAQA"
  },
  {
    "code" : "11955",
    "display" : "ROKOWIRI"
  },
  {
    "code" : "6815",
    "display" : "ROKOWIRI"
  },
  {
    "code" : "10912",
    "display" : "RORO"
  },
  {
    "code" : "11189",
    "display" : "RORO"
  },
  {
    "code" : "12148",
    "display" : "RORO"
  },
  {
    "code" : "3943",
    "display" : "RORO"
  },
  {
    "code" : "2677",
    "display" : "ROROBA"
  },
  {
    "code" : "8543",
    "display" : "ROROMALI"
  },
  {
    "code" : "8792",
    "display" : "ROTA"
  },
  {
    "code" : "7579",
    "display" : "ROVADRAU"
  },
  {
    "code" : "8102",
    "display" : "ROVADRAU"
  },
  {
    "code" : "6711",
    "display" : "ROVUROVU"
  },
  {
    "code" : "4996",
    "display" : "RUBE"
  },
  {
    "code" : "2691",
    "display" : "RUKUNA"
  },
  {
    "code" : "12252",
    "display" : "RUKUNIIVI"
  },
  {
    "code" : "1944",
    "display" : "RUKUNIVATULOA"
  },
  {
    "code" : "1953",
    "display" : "RUKUNIVATULOA"
  },
  {
    "code" : "1962",
    "display" : "RUKUNIVATULOA"
  },
  {
    "code" : "10168",
    "display" : "RUKURUKU"
  },
  {
    "code" : "10582",
    "display" : "RUKURUKU"
  },
  {
    "code" : "10695",
    "display" : "RUKURUKU"
  },
  {
    "code" : "11005",
    "display" : "RUKURUKU"
  },
  {
    "code" : "11626",
    "display" : "RUKURUKU"
  },
  {
    "code" : "12230",
    "display" : "RUKURUKU"
  },
  {
    "code" : "12549",
    "display" : "RUKURUKU"
  },
  {
    "code" : "12643",
    "display" : "RUKURUKU"
  },
  {
    "code" : "12867",
    "display" : "RUKURUKU"
  },
  {
    "code" : "2665",
    "display" : "RUKURUKU"
  },
  {
    "code" : "4429",
    "display" : "RUKURUKU"
  },
  {
    "code" : "6968",
    "display" : "RUKURUKU"
  },
  {
    "code" : "7214",
    "display" : "RUKURUKU"
  },
  {
    "code" : "7311",
    "display" : "RUKURUKU"
  },
  {
    "code" : "7324",
    "display" : "RUKURUKU"
  },
  {
    "code" : "9798",
    "display" : "RUKURUKU"
  },
  {
    "code" : "245",
    "display" : "RUMA"
  },
  {
    "code" : "8382",
    "display" : "RURUGU"
  },
  {
    "code" : "6598",
    "display" : "SABAI"
  },
  {
    "code" : "8652",
    "display" : "SABATA"
  },
  {
    "code" : "2308",
    "display" : "SABEUA"
  },
  {
    "code" : "2883",
    "display" : "SABUITEQA"
  },
  {
    "code" : "8588",
    "display" : "SADROYA"
  },
  {
    "code" : "4159",
    "display" : "SAGANIMARA"
  },
  {
    "code" : "8271",
    "display" : "SAGUNU"
  },
  {
    "code" : "8459",
    "display" : "SAGUNU"
  },
  {
    "code" : "8541",
    "display" : "SAGUNU"
  },
  {
    "code" : "9615",
    "display" : "SAIA"
  },
  {
    "code" : "9715",
    "display" : "SAIA"
  },
  {
    "code" : "2588",
    "display" : "SAIKODI"
  },
  {
    "code" : "4986",
    "display" : "SAISAI"
  },
  {
    "code" : "6064",
    "display" : "SAIVOU"
  },
  {
    "code" : "7680",
    "display" : "SAIVOU"
  },
  {
    "code" : "9100",
    "display" : "SAIVOU"
  },
  {
    "code" : "9147",
    "display" : "SAIVOU"
  },
  {
    "code" : "9169",
    "display" : "SAIVOU"
  },
  {
    "code" : "8958",
    "display" : "SAIWALAWALA"
  },
  {
    "code" : "3401",
    "display" : "SAKALO"
  },
  {
    "code" : "7990",
    "display" : "SAKALO(KAI DREKENIWAI)"
  },
  {
    "code" : "10290",
    "display" : "SAKASA"
  },
  {
    "code" : "9938",
    "display" : "SAKASA"
  },
  {
    "code" : "6298",
    "display" : "SAKEALEVU"
  },
  {
    "code" : "6602",
    "display" : "SAKEAQIEI"
  },
  {
    "code" : "7113",
    "display" : "SAKISA"
  },
  {
    "code" : "8916",
    "display" : "SALA (KAI SALA)"
  },
  {
    "code" : "9185",
    "display" : "SALA (KAI SALA)"
  },
  {
    "code" : "10693",
    "display" : "SALACEVACEVA"
  },
  {
    "code" : "10030",
    "display" : "SALADINA"
  },
  {
    "code" : "10036",
    "display" : "SALADINA"
  },
  {
    "code" : "7753",
    "display" : "SALADINA"
  },
  {
    "code" : "9956",
    "display" : "SALADINA"
  },
  {
    "code" : "5050",
    "display" : "SALAI"
  },
  {
    "code" : "7316",
    "display" : "SALAKAWANIMARAMA"
  },
  {
    "code" : "5644",
    "display" : "SALAKOVA"
  },
  {
    "code" : "4405",
    "display" : "SALANI"
  },
  {
    "code" : "11105",
    "display" : "SALATU"
  },
  {
    "code" : "12213",
    "display" : "SALATU"
  },
  {
    "code" : "12526",
    "display" : "SALATU"
  },
  {
    "code" : "12542",
    "display" : "SALATU"
  },
  {
    "code" : "6828",
    "display" : "SALATU"
  },
  {
    "code" : "7185",
    "display" : "SALATU"
  },
  {
    "code" : "7715",
    "display" : "SALATU"
  },
  {
    "code" : "1841",
    "display" : "SALELE"
  },
  {
    "code" : "6373",
    "display" : "SALEVUSIKA"
  },
  {
    "code" : "2523",
    "display" : "SALEVUTU"
  },
  {
    "code" : "3572",
    "display" : "SALEVUTU"
  },
  {
    "code" : "2094",
    "display" : "SALIA"
  },
  {
    "code" : "2107",
    "display" : "SALIA"
  },
  {
    "code" : "2656",
    "display" : "SALIA"
  },
  {
    "code" : "7935",
    "display" : "SALIA"
  },
  {
    "code" : "7654",
    "display" : "SALIADRAU"
  },
  {
    "code" : "2185",
    "display" : "SALIALAILAI"
  },
  {
    "code" : "4273",
    "display" : "SALIALEVU"
  },
  {
    "code" : "6057",
    "display" : "SALIALEVU"
  },
  {
    "code" : "6851",
    "display" : "SALILI"
  },
  {
    "code" : "8107",
    "display" : "SALISALI"
  },
  {
    "code" : "2912",
    "display" : "SALIYA(KAI KIOA)"
  },
  {
    "code" : "2447",
    "display" : "SALIYAGA"
  },
  {
    "code" : "4141",
    "display" : "SAMALE"
  },
  {
    "code" : "653",
    "display" : "SAMOA"
  },
  {
    "code" : "8222",
    "display" : "SAMUNILAYA"
  },
  {
    "code" : "2622",
    "display" : "SAMUWAGA"
  },
  {
    "code" : "6438",
    "display" : "SANESANE"
  },
  {
    "code" : "2697",
    "display" : "SANI"
  },
  {
    "code" : "3029",
    "display" : "SANI"
  },
  {
    "code" : "6366",
    "display" : "SANIBEKA"
  },
  {
    "code" : "5656",
    "display" : "SANISUGU"
  },
  {
    "code" : "5706",
    "display" : "SANISUGU"
  },
  {
    "code" : "2391",
    "display" : "SANITEBE"
  },
  {
    "code" : "12575",
    "display" : "SANIVEIKAU"
  },
  {
    "code" : "12236",
    "display" : "SANOKONOKO"
  },
  {
    "code" : "4562",
    "display" : "SAQAI"
  },
  {
    "code" : "6717",
    "display" : "SAQAILOMA"
  },
  {
    "code" : "5956",
    "display" : "SAQANI"
  },
  {
    "code" : "6455",
    "display" : "SAQANI"
  },
  {
    "code" : "8389",
    "display" : "SAQELE"
  },
  {
    "code" : "264",
    "display" : "SAQILA"
  },
  {
    "code" : "8484",
    "display" : "SAQILA"
  },
  {
    "code" : "6317",
    "display" : "SAQITAI"
  },
  {
    "code" : "5108",
    "display" : "SARABAU"
  },
  {
    "code" : "2754",
    "display" : "SARASARA"
  },
  {
    "code" : "2892",
    "display" : "SARAUKENA"
  },
  {
    "code" : "10317",
    "display" : "SARAVA"
  },
  {
    "code" : "1799",
    "display" : "SARAVA"
  },
  {
    "code" : "461",
    "display" : "SARAVA"
  },
  {
    "code" : "7749",
    "display" : "SARAVA"
  },
  {
    "code" : "9773",
    "display" : "SARAVA"
  },
  {
    "code" : "985",
    "display" : "SARAVA"
  },
  {
    "code" : "6521",
    "display" : "SARAVI"
  },
  {
    "code" : "731",
    "display" : "SARAVI"
  },
  {
    "code" : "7777",
    "display" : "SARAVI"
  },
  {
    "code" : "8219",
    "display" : "SARAVI"
  },
  {
    "code" : "3002",
    "display" : "SARI"
  },
  {
    "code" : "456",
    "display" : "SARU"
  },
  {
    "code" : "5899",
    "display" : "SASA"
  },
  {
    "code" : "6261",
    "display" : "SASAIVANUA"
  },
  {
    "code" : "63",
    "display" : "SASARAVA"
  },
  {
    "code" : "12220",
    "display" : "SATAVU"
  },
  {
    "code" : "2108",
    "display" : "SAU"
  },
  {
    "code" : "2235",
    "display" : "SAU"
  },
  {
    "code" : "2657",
    "display" : "SAU"
  },
  {
    "code" : "4145",
    "display" : "SAU"
  },
  {
    "code" : "4369",
    "display" : "SAUICAKE"
  },
  {
    "code" : "4370",
    "display" : "SAUIRA"
  },
  {
    "code" : "4474",
    "display" : "SAUKALOU"
  },
  {
    "code" : "12618",
    "display" : "SAUKAMA"
  },
  {
    "code" : "9712",
    "display" : "SAULACA"
  },
  {
    "code" : "3592",
    "display" : "SAUMA"
  },
  {
    "code" : "2160",
    "display" : "SAUMAIRA"
  },
  {
    "code" : "6965",
    "display" : "SAUMAKIA"
  },
  {
    "code" : "5135",
    "display" : "SAUMARAMA"
  },
  {
    "code" : "1092",
    "display" : "SAUMUA"
  },
  {
    "code" : "3449",
    "display" : "SAUMUA"
  },
  {
    "code" : "4110",
    "display" : "SAUMUA"
  },
  {
    "code" : "4116",
    "display" : "SAUMUA (MATAIBULI)"
  },
  {
    "code" : "4117",
    "display" : "SAUMUAIRA"
  },
  {
    "code" : "2346",
    "display" : "SAUNIDUNA"
  },
  {
    "code" : "6295",
    "display" : "SAUNIDUNA"
  },
  {
    "code" : "31",
    "display" : "SAUNINAVATU"
  },
  {
    "code" : "6640",
    "display" : "SAUNIQIO"
  },
  {
    "code" : "11594",
    "display" : "SAUNITURAGA"
  },
  {
    "code" : "6172",
    "display" : "SAUNIYALEWA"
  },
  {
    "code" : "11236",
    "display" : "SAUNOKONOKO"
  },
  {
    "code" : "2382",
    "display" : "SAUQAQA"
  },
  {
    "code" : "2161",
    "display" : "SAURAVUA"
  },
  {
    "code" : "7424",
    "display" : "SAURAVUA"
  },
  {
    "code" : "7438",
    "display" : "SAURAVUA"
  },
  {
    "code" : "3994",
    "display" : "SAURUA"
  },
  {
    "code" : "9732",
    "display" : "SAUSAULACA"
  },
  {
    "code" : "3038",
    "display" : "SAUSAUNIGA"
  },
  {
    "code" : "8616",
    "display" : "SAUSI"
  },
  {
    "code" : "491",
    "display" : "SAUTABA"
  },
  {
    "code" : "8555",
    "display" : "SAUTAMATA"
  },
  {
    "code" : "749",
    "display" : "SAUTOROTORO"
  },
  {
    "code" : "11507",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "12158",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "12290",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "12507",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "12551",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "12567",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "12770",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "12821",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "12848",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "2517",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "5246",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "5321",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "5627",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "5676",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "5695",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "1201",
    "display" : "SAUVAKARUA"
  },
  {
    "code" : "64",
    "display" : "SAUVAKARUA"
  },
  {
    "code" : "1195",
    "display" : "SAUVAKOLI"
  },
  {
    "code" : "3558",
    "display" : "SAVA"
  },
  {
    "code" : "8162",
    "display" : "SAVA"
  },
  {
    "code" : "8580",
    "display" : "SAVA"
  },
  {
    "code" : "8617",
    "display" : "SAVA"
  },
  {
    "code" : "8659",
    "display" : "SAVA"
  },
  {
    "code" : "1314",
    "display" : "SAVAI"
  },
  {
    "code" : "5585",
    "display" : "SAVAI"
  },
  {
    "code" : "4235",
    "display" : "SAVALO"
  },
  {
    "code" : "6290",
    "display" : "SAVANAURA"
  },
  {
    "code" : "2405",
    "display" : "SAVANIMANUMANU"
  },
  {
    "code" : "3025",
    "display" : "SAVAREKAREKA"
  },
  {
    "code" : "755",
    "display" : "SAVATU"
  },
  {
    "code" : "5223",
    "display" : "SAVENA"
  },
  {
    "code" : "5057",
    "display" : "SAVEWA"
  },
  {
    "code" : "5262",
    "display" : "SAVEWA"
  },
  {
    "code" : "10559",
    "display" : "SAVIDI"
  },
  {
    "code" : "1169",
    "display" : "SAVU"
  },
  {
    "code" : "7031",
    "display" : "SAVUBOU"
  },
  {
    "code" : "7444",
    "display" : "SAVUDIDI"
  },
  {
    "code" : "578",
    "display" : "SAVUGUNU"
  },
  {
    "code" : "11533",
    "display" : "SAVUIKUKU"
  },
  {
    "code" : "7317",
    "display" : "SAVUKINAMOTO"
  },
  {
    "code" : "9527",
    "display" : "SAVUKITA"
  },
  {
    "code" : "8980",
    "display" : "SAVUKOTORA"
  },
  {
    "code" : "7112",
    "display" : "SAVULA"
  },
  {
    "code" : "10861",
    "display" : "SAVULADA"
  },
  {
    "code" : "12328",
    "display" : "SAVULADA"
  },
  {
    "code" : "5534",
    "display" : "SAVULAILAI"
  },
  {
    "code" : "10135",
    "display" : "SAVULELE"
  },
  {
    "code" : "12365",
    "display" : "SAVULELE"
  },
  {
    "code" : "11706",
    "display" : "SAVULEVU"
  },
  {
    "code" : "5615",
    "display" : "SAVULU"
  },
  {
    "code" : "6524",
    "display" : "SAVUMACA"
  },
  {
    "code" : "6990",
    "display" : "SAVUMOLI"
  },
  {
    "code" : "10898",
    "display" : "SAVURA"
  },
  {
    "code" : "209",
    "display" : "SAVURAWAI"
  },
  {
    "code" : "3289",
    "display" : "SAVUROGO"
  },
  {
    "code" : "12415",
    "display" : "SAVURUA"
  },
  {
    "code" : "5093",
    "display" : "SAVUSA"
  },
  {
    "code" : "11709",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "1347",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "2884",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "3789",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "3814",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "3822",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "8308",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "900",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "981",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "1821",
    "display" : "SAVUSAVUIVANUA"
  },
  {
    "code" : "954",
    "display" : "SAVUSAVUWA"
  },
  {
    "code" : "4126",
    "display" : "SAWA"
  },
  {
    "code" : "11546",
    "display" : "SAWAI"
  },
  {
    "code" : "1714",
    "display" : "SAWAI"
  },
  {
    "code" : "1890",
    "display" : "SAWAI"
  },
  {
    "code" : "246",
    "display" : "SAWAIEKE"
  },
  {
    "code" : "1467",
    "display" : "SAWAILAU"
  },
  {
    "code" : "1781",
    "display" : "SAWAILAU"
  },
  {
    "code" : "4859",
    "display" : "SAWAKASA"
  },
  {
    "code" : "10963",
    "display" : "SAWALEVU"
  },
  {
    "code" : "12108",
    "display" : "SAWALEVU"
  },
  {
    "code" : "3699",
    "display" : "SAWALEVU"
  },
  {
    "code" : "7075",
    "display" : "SAWALEVU"
  },
  {
    "code" : "1426",
    "display" : "SAWANA"
  },
  {
    "code" : "2915",
    "display" : "SAWANA"
  },
  {
    "code" : "3363",
    "display" : "SAWANA"
  },
  {
    "code" : "3913",
    "display" : "SAWANA"
  },
  {
    "code" : "4024",
    "display" : "SAWANA"
  },
  {
    "code" : "4190",
    "display" : "SAWANA"
  },
  {
    "code" : "5187",
    "display" : "SAWANA"
  },
  {
    "code" : "12170",
    "display" : "SAWANI"
  },
  {
    "code" : "3768",
    "display" : "SAWANI"
  },
  {
    "code" : "4921",
    "display" : "SAWANI"
  },
  {
    "code" : "7108",
    "display" : "SAWANI"
  },
  {
    "code" : "7995",
    "display" : "SAWANI"
  },
  {
    "code" : "5679",
    "display" : "SAWANIBATI"
  },
  {
    "code" : "6573",
    "display" : "SAWANIDUA"
  },
  {
    "code" : "4892",
    "display" : "SAWANIKEDE"
  },
  {
    "code" : "1595",
    "display" : "SAWARA"
  },
  {
    "code" : "1836",
    "display" : "SAWARARA"
  },
  {
    "code" : "10102",
    "display" : "SAWARUA"
  },
  {
    "code" : "8794",
    "display" : "SAWAU"
  },
  {
    "code" : "1842",
    "display" : "SAWAVONU"
  },
  {
    "code" : "8394",
    "display" : "SAWAYA"
  },
  {
    "code" : "10040",
    "display" : "SAWEA"
  },
  {
    "code" : "10176",
    "display" : "SAWEA"
  },
  {
    "code" : "635",
    "display" : "SAWEILAU"
  },
  {
    "code" : "11211",
    "display" : "SAYAKE"
  },
  {
    "code" : "11669",
    "display" : "SAYAKE"
  },
  {
    "code" : "3955",
    "display" : "SAYAKE"
  },
  {
    "code" : "5874",
    "display" : "SEAQAQA"
  },
  {
    "code" : "5044",
    "display" : "SEBU"
  },
  {
    "code" : "5203",
    "display" : "SEBU"
  },
  {
    "code" : "5989",
    "display" : "SEGANI"
  },
  {
    "code" : "1665",
    "display" : "SELESELE"
  },
  {
    "code" : "8851",
    "display" : "SELIGA"
  },
  {
    "code" : "11170",
    "display" : "SEMA"
  },
  {
    "code" : "8722",
    "display" : "SEMA"
  },
  {
    "code" : "3374",
    "display" : "SENIBIAU"
  },
  {
    "code" : "6808",
    "display" : "SENIBUA"
  },
  {
    "code" : "1479",
    "display" : "SENILOA"
  },
  {
    "code" : "4390",
    "display" : "SENIMOLI"
  },
  {
    "code" : "8160",
    "display" : "SENITOUTOU"
  },
  {
    "code" : "719",
    "display" : "SENIVUTU"
  },
  {
    "code" : "7961",
    "display" : "SENIYALE"
  },
  {
    "code" : "6867",
    "display" : "SEREA"
  },
  {
    "code" : "7688",
    "display" : "SEREA"
  },
  {
    "code" : "6724",
    "display" : "SEREKALAVO"
  },
  {
    "code" : "4347",
    "display" : "SEREU"
  },
  {
    "code" : "6394",
    "display" : "SEREYAGA"
  },
  {
    "code" : "2640",
    "display" : "SERUA"
  },
  {
    "code" : "6236",
    "display" : "SERUA"
  },
  {
    "code" : "7860",
    "display" : "SERUA"
  },
  {
    "code" : "12388",
    "display" : "SERUBAI"
  },
  {
    "code" : "1424",
    "display" : "SESE"
  },
  {
    "code" : "1437",
    "display" : "SESE"
  },
  {
    "code" : "1441",
    "display" : "SESE"
  },
  {
    "code" : "7092",
    "display" : "SESE"
  },
  {
    "code" : "848",
    "display" : "SESE"
  },
  {
    "code" : "2910",
    "display" : "SEUMA"
  },
  {
    "code" : "6096",
    "display" : "SEVANICAGI"
  },
  {
    "code" : "5152",
    "display" : "SEVUSEVU"
  },
  {
    "code" : "5726",
    "display" : "SEVUSEVU"
  },
  {
    "code" : "8121",
    "display" : "SEWEBOTO"
  },
  {
    "code" : "5082",
    "display" : "SICILA"
  },
  {
    "code" : "8480",
    "display" : "SIGADRODRO"
  },
  {
    "code" : "1412",
    "display" : "SIGANAYADRENA"
  },
  {
    "code" : "9339",
    "display" : "SIGANIYAVULA"
  },
  {
    "code" : "9735",
    "display" : "SIGANIYAVULA"
  },
  {
    "code" : "4593",
    "display" : "SIGASIGA"
  },
  {
    "code" : "1700",
    "display" : "SIGAWE"
  },
  {
    "code" : "1876",
    "display" : "SIGAWE"
  },
  {
    "code" : "4306",
    "display" : "SIGAWE"
  },
  {
    "code" : "4319",
    "display" : "SIGAYADRENA"
  },
  {
    "code" : "10765",
    "display" : "SIKARUBE"
  },
  {
    "code" : "10103",
    "display" : "SIKASA"
  },
  {
    "code" : "7205",
    "display" : "SIKASIKAIROKOMATADRAU"
  },
  {
    "code" : "4151",
    "display" : "SIKEI"
  },
  {
    "code" : "7216",
    "display" : "SIKIDARAYA"
  },
  {
    "code" : "10239",
    "display" : "SIKO"
  },
  {
    "code" : "3798",
    "display" : "SILA"
  },
  {
    "code" : "2300",
    "display" : "SILATALE"
  },
  {
    "code" : "9464",
    "display" : "SILIKINABICI"
  },
  {
    "code" : "9211",
    "display" : "SILIKOLOVOSA"
  },
  {
    "code" : "5162",
    "display" : "SILISILI"
  },
  {
    "code" : "5170",
    "display" : "SILISILI"
  },
  {
    "code" : "575",
    "display" : "SILIVACAWA"
  },
  {
    "code" : "2696",
    "display" : "SINU"
  },
  {
    "code" : "2745",
    "display" : "SINUDAMU"
  },
  {
    "code" : "10584",
    "display" : "SINUKAIKAI"
  },
  {
    "code" : "5103",
    "display" : "SINULOKA"
  },
  {
    "code" : "4450",
    "display" : "SINUMANA"
  },
  {
    "code" : "8196",
    "display" : "SINUMATA"
  },
  {
    "code" : "1705",
    "display" : "SINUVEVE"
  },
  {
    "code" : "1881",
    "display" : "SINUVEVE"
  },
  {
    "code" : "11374",
    "display" : "SIRIA"
  },
  {
    "code" : "11386",
    "display" : "SIRIA"
  },
  {
    "code" : "1828",
    "display" : "SIROAVOKA"
  },
  {
    "code" : "2367",
    "display" : "SISIKA"
  },
  {
    "code" : "12651",
    "display" : "SISITOVUNIVALU"
  },
  {
    "code" : "5388",
    "display" : "SISIWA"
  },
  {
    "code" : "5575",
    "display" : "SISIWA"
  },
  {
    "code" : "305",
    "display" : "SIVA"
  },
  {
    "code" : "85",
    "display" : "SIVA"
  },
  {
    "code" : "265",
    "display" : "SIVIVOU"
  },
  {
    "code" : "4683",
    "display" : "SIVO"
  },
  {
    "code" : "5235",
    "display" : "SIVOKISUCUNI"
  },
  {
    "code" : "6119",
    "display" : "SIWA"
  },
  {
    "code" : "350",
    "display" : "SOAKULA"
  },
  {
    "code" : "8716",
    "display" : "SODO"
  },
  {
    "code" : "6157",
    "display" : "SOGOMANULALA"
  },
  {
    "code" : "2487",
    "display" : "SOGOYAQONA"
  },
  {
    "code" : "2365",
    "display" : "SOKENA"
  },
  {
    "code" : "2718",
    "display" : "SOKENA"
  },
  {
    "code" : "10939",
    "display" : "SOKENIWAI"
  },
  {
    "code" : "10964",
    "display" : "SOKINA"
  },
  {
    "code" : "3375",
    "display" : "SOLELE"
  },
  {
    "code" : "1449",
    "display" : "SOLEVU"
  },
  {
    "code" : "1460",
    "display" : "SOLEVU"
  },
  {
    "code" : "1462",
    "display" : "SOLEVU"
  },
  {
    "code" : "319",
    "display" : "SOLEVU"
  },
  {
    "code" : "343",
    "display" : "SOLEVU"
  },
  {
    "code" : "11079",
    "display" : "SOLIA"
  },
  {
    "code" : "11526",
    "display" : "SOLIA"
  },
  {
    "code" : "7047",
    "display" : "SOLIA"
  },
  {
    "code" : "7382",
    "display" : "SOLIA"
  },
  {
    "code" : "7771",
    "display" : "SOLIA"
  },
  {
    "code" : "7986",
    "display" : "SOLIA"
  },
  {
    "code" : "4581",
    "display" : "SOLIKORO"
  },
  {
    "code" : "10628",
    "display" : "SOLO"
  },
  {
    "code" : "11812",
    "display" : "SOLO"
  },
  {
    "code" : "7696",
    "display" : "SOLOIRA"
  },
  {
    "code" : "5593",
    "display" : "SOLOLAYA"
  },
  {
    "code" : "3708",
    "display" : "SOLONADI"
  },
  {
    "code" : "3713",
    "display" : "SOLONADI-I-RA"
  },
  {
    "code" : "3691",
    "display" : "SOLONI"
  },
  {
    "code" : "7114",
    "display" : "SOLONI"
  },
  {
    "code" : "10989",
    "display" : "SOLOSLO"
  },
  {
    "code" : "1361",
    "display" : "SOLOVE"
  },
  {
    "code" : "3026",
    "display" : "SOLOVE"
  },
  {
    "code" : "6148",
    "display" : "SOLOVE"
  },
  {
    "code" : "6349",
    "display" : "SOLOVE"
  },
  {
    "code" : "6090",
    "display" : "SOLOVENIDRIKA"
  },
  {
    "code" : "3844",
    "display" : "SOLOVIA"
  },
  {
    "code" : "1527",
    "display" : "SOMO SOMO"
  },
  {
    "code" : "1264",
    "display" : "SOMOSOMO"
  },
  {
    "code" : "1511",
    "display" : "SOMOSOMO"
  },
  {
    "code" : "72",
    "display" : "SOMOSOMO"
  },
  {
    "code" : "12592",
    "display" : "SONIWAI"
  },
  {
    "code" : "4744",
    "display" : "SONIWAI"
  },
  {
    "code" : "9872",
    "display" : "SOQO"
  },
  {
    "code" : "2104",
    "display" : "SOQULU"
  },
  {
    "code" : "6744",
    "display" : "SOROKONUBU"
  },
  {
    "code" : "855",
    "display" : "SORONAUKUUKU"
  },
  {
    "code" : "12762",
    "display" : "SOROTUISALA"
  },
  {
    "code" : "10998",
    "display" : "SOSO"
  },
  {
    "code" : "12074",
    "display" : "SOSO"
  },
  {
    "code" : "2132",
    "display" : "SOSO"
  },
  {
    "code" : "3614",
    "display" : "SOSO"
  },
  {
    "code" : "4468",
    "display" : "SOSO"
  },
  {
    "code" : "4500",
    "display" : "SOSO"
  },
  {
    "code" : "5565",
    "display" : "SOSO"
  },
  {
    "code" : "4184",
    "display" : "SOSO (QITAWA)"
  },
  {
    "code" : "2200",
    "display" : "SOSOLAILAI"
  },
  {
    "code" : "2201",
    "display" : "SOSOLEVU"
  },
  {
    "code" : "11062",
    "display" : "SOSORAVUA"
  },
  {
    "code" : "485",
    "display" : "SOSOVARUA"
  },
  {
    "code" : "6241",
    "display" : "SOVA"
  },
  {
    "code" : "9935",
    "display" : "SOVAKINADAWA"
  },
  {
    "code" : "1209",
    "display" : "SOVANATABUA"
  },
  {
    "code" : "7614",
    "display" : "SOVANATABUA"
  },
  {
    "code" : "2851",
    "display" : "SOVATABUA"
  },
  {
    "code" : "11064",
    "display" : "SOVI"
  },
  {
    "code" : "5083",
    "display" : "SOVIVI"
  },
  {
    "code" : "828",
    "display" : "SOVUKODAI"
  },
  {
    "code" : "1176",
    "display" : "SOVUSOVU"
  },
  {
    "code" : "8542",
    "display" : "SOVUSOVU"
  },
  {
    "code" : "8862",
    "display" : "SOVUTA"
  },
  {
    "code" : "9180",
    "display" : "SOVUTA"
  },
  {
    "code" : "6331",
    "display" : "SOWAGA"
  },
  {
    "code" : "11439",
    "display" : "SOWAQA"
  },
  {
    "code" : "2387",
    "display" : "SUCULEVU"
  },
  {
    "code" : "5319",
    "display" : "SUCUNI"
  },
  {
    "code" : "2790",
    "display" : "SUCUWALU"
  },
  {
    "code" : "3701",
    "display" : "SUELEVU"
  },
  {
    "code" : "3486",
    "display" : "SUESUE"
  },
  {
    "code" : "3646",
    "display" : "SUESUE"
  },
  {
    "code" : "8663",
    "display" : "SUGALULU"
  },
  {
    "code" : "598",
    "display" : "SUINASALI"
  },
  {
    "code" : "5813",
    "display" : "SUKA"
  },
  {
    "code" : "6838",
    "display" : "SUKANADOLI"
  },
  {
    "code" : "8141",
    "display" : "SUNASALI"
  },
  {
    "code" : "4801",
    "display" : "SUNIWAI"
  },
  {
    "code" : "10089",
    "display" : "SUVA"
  },
  {
    "code" : "10233",
    "display" : "SUVA"
  },
  {
    "code" : "10257",
    "display" : "SUVA"
  },
  {
    "code" : "10276",
    "display" : "SUVA"
  },
  {
    "code" : "10872",
    "display" : "SUVA"
  },
  {
    "code" : "12224",
    "display" : "SUVA"
  },
  {
    "code" : "12436",
    "display" : "SUVA"
  },
  {
    "code" : "5727",
    "display" : "SUVA"
  },
  {
    "code" : "7432",
    "display" : "SUVA"
  },
  {
    "code" : "7182",
    "display" : "SUVAIWAI"
  },
  {
    "code" : "12817",
    "display" : "SUVEINAIKA"
  },
  {
    "code" : "10305",
    "display" : "SUVIKINAYAQONA"
  },
  {
    "code" : "12580",
    "display" : "SUVINAIKA"
  },
  {
    "code" : "2434",
    "display" : "SUWENI"
  },
  {
    "code" : "6725",
    "display" : "SUWENI"
  },
  {
    "code" : "386",
    "display" : "TAALADRAU"
  },
  {
    "code" : "2698",
    "display" : "TABA"
  },
  {
    "code" : "5331",
    "display" : "TABAISA"
  },
  {
    "code" : "6962",
    "display" : "TABAIVUNAQUMU"
  },
  {
    "code" : "7592",
    "display" : "TABAIVUNAQUMU"
  },
  {
    "code" : "12687",
    "display" : "TABAKAU"
  },
  {
    "code" : "1170",
    "display" : "TABALE"
  },
  {
    "code" : "6391",
    "display" : "TABALE"
  },
  {
    "code" : "12680",
    "display" : "TABANIMALO"
  },
  {
    "code" : "7664",
    "display" : "TABARIKI"
  },
  {
    "code" : "8008",
    "display" : "TABARIKI"
  },
  {
    "code" : "8738",
    "display" : "TABATAKA"
  },
  {
    "code" : "895",
    "display" : "TABATAKA"
  },
  {
    "code" : "10834",
    "display" : "TABATI"
  },
  {
    "code" : "2757",
    "display" : "TABIA"
  },
  {
    "code" : "5957",
    "display" : "TABIA"
  },
  {
    "code" : "6486",
    "display" : "TABIA"
  },
  {
    "code" : "10505",
    "display" : "TABUATAMATA"
  },
  {
    "code" : "1206",
    "display" : "TABUATOLU"
  },
  {
    "code" : "7508",
    "display" : "TABUCAURAVOU"
  },
  {
    "code" : "7035",
    "display" : "TABUDRAVU"
  },
  {
    "code" : "6405",
    "display" : "TABUKALESU"
  },
  {
    "code" : "10456",
    "display" : "TABUKANACE"
  },
  {
    "code" : "8653",
    "display" : "TABUKURO"
  },
  {
    "code" : "4111",
    "display" : "TABUNIVO"
  },
  {
    "code" : "12510",
    "display" : "TABUQOLI"
  },
  {
    "code" : "2561",
    "display" : "TABURAI"
  },
  {
    "code" : "5741",
    "display" : "TABURARA"
  },
  {
    "code" : "12545",
    "display" : "TABURITI"
  },
  {
    "code" : "3995",
    "display" : "TABUROGOROGO"
  },
  {
    "code" : "9792",
    "display" : "TABUSUKA"
  },
  {
    "code" : "10457",
    "display" : "TABUSULUWA"
  },
  {
    "code" : "12221",
    "display" : "TABUTABU"
  },
  {
    "code" : "4807",
    "display" : "TABUTABU"
  },
  {
    "code" : "4813",
    "display" : "TABUTABU"
  },
  {
    "code" : "7463",
    "display" : "TABUTALE"
  },
  {
    "code" : "8768",
    "display" : "TABUVAKAROGO"
  },
  {
    "code" : "9636",
    "display" : "TABUWARUA"
  },
  {
    "code" : "5646",
    "display" : "TACILADA"
  },
  {
    "code" : "6357",
    "display" : "TACILAU"
  },
  {
    "code" : "10722",
    "display" : "TACILEVU"
  },
  {
    "code" : "11768",
    "display" : "TACILEVU"
  },
  {
    "code" : "4290",
    "display" : "TACILEVU"
  },
  {
    "code" : "1271",
    "display" : "TACILEVU`"
  },
  {
    "code" : "1022",
    "display" : "TACINI"
  },
  {
    "code" : "10461",
    "display" : "TACINI"
  },
  {
    "code" : "11268",
    "display" : "TACINI"
  },
  {
    "code" : "9739",
    "display" : "TADRALACA"
  },
  {
    "code" : "9442",
    "display" : "TADRALAGI"
  },
  {
    "code" : "5920",
    "display" : "TADRAUA"
  },
  {
    "code" : "3988",
    "display" : "TADRAVULA"
  },
  {
    "code" : "7881",
    "display" : "TADRAVULA"
  },
  {
    "code" : "10252",
    "display" : "TADRAWAI"
  },
  {
    "code" : "10999",
    "display" : "TADRAWAI"
  },
  {
    "code" : "4008",
    "display" : "TADULU"
  },
  {
    "code" : "1166",
    "display" : "TAGANIKULA"
  },
  {
    "code" : "6688",
    "display" : "TAGANIMATUA"
  },
  {
    "code" : "4487",
    "display" : "TAGANOTA"
  },
  {
    "code" : "5081",
    "display" : "TAGANUBU"
  },
  {
    "code" : "7384",
    "display" : "TAGATA"
  },
  {
    "code" : "1079",
    "display" : "TAGIMURI"
  },
  {
    "code" : "9841",
    "display" : "TAGINAAKALOU"
  },
  {
    "code" : "6153",
    "display" : "TAGINAKULA"
  },
  {
    "code" : "6440",
    "display" : "TAGINAKULA"
  },
  {
    "code" : "11830",
    "display" : "TAI"
  },
  {
    "code" : "12752",
    "display" : "TAI"
  },
  {
    "code" : "3196",
    "display" : "TAI"
  },
  {
    "code" : "4919",
    "display" : "TAI"
  },
  {
    "code" : "7441",
    "display" : "TAI"
  },
  {
    "code" : "7727",
    "display" : "TAI"
  },
  {
    "code" : "7783",
    "display" : "TAI"
  },
  {
    "code" : "10974",
    "display" : "TAIKALOU"
  },
  {
    "code" : "4874",
    "display" : "TAILEVU"
  },
  {
    "code" : "4879",
    "display" : "TAILEVU"
  },
  {
    "code" : "3632",
    "display" : "TAILI"
  },
  {
    "code" : "332",
    "display" : "TAITAI"
  },
  {
    "code" : "10975",
    "display" : "TAITURAGA"
  },
  {
    "code" : "12389",
    "display" : "TAIVUGALEI"
  },
  {
    "code" : "4778",
    "display" : "TAKALA"
  },
  {
    "code" : "3997",
    "display" : "TAKALAI"
  },
  {
    "code" : "10585",
    "display" : "TAKALAIA"
  },
  {
    "code" : "6811",
    "display" : "TAKALAIVUGALEI"
  },
  {
    "code" : "446",
    "display" : "TAKALI"
  },
  {
    "code" : "599",
    "display" : "TAKALI"
  },
  {
    "code" : "1570",
    "display" : "TAKARILEVU"
  },
  {
    "code" : "2133",
    "display" : "TAKARILIWALIWA"
  },
  {
    "code" : "6392",
    "display" : "TAKARIVATU"
  },
  {
    "code" : "5683",
    "display" : "TAKAVESI"
  },
  {
    "code" : "6758",
    "display" : "TAKINAKIA"
  },
  {
    "code" : "6498",
    "display" : "TAKONA"
  },
  {
    "code" : "8812",
    "display" : "TAKUNIREREGA"
  },
  {
    "code" : "8825",
    "display" : "TAKUNIREREGA"
  },
  {
    "code" : "8154",
    "display" : "TAKURUMAILAGI"
  },
  {
    "code" : "4320",
    "display" : "TAKUTAKU"
  },
  {
    "code" : "6320",
    "display" : "TALACAGI"
  },
  {
    "code" : "3998",
    "display" : "TALAKIMAMANA"
  },
  {
    "code" : "600",
    "display" : "TALANAWAI"
  },
  {
    "code" : "9064",
    "display" : "TALAU"
  },
  {
    "code" : "9237",
    "display" : "TALAVUNIKULA"
  },
  {
    "code" : "432",
    "display" : "TALE"
  },
  {
    "code" : "2186",
    "display" : "TALEITOGA"
  },
  {
    "code" : "9778",
    "display" : "TALEKINAMASI"
  },
  {
    "code" : "7199",
    "display" : "TALEKOTUIVATU"
  },
  {
    "code" : "726",
    "display" : "TALENADOKO"
  },
  {
    "code" : "8142",
    "display" : "TALENAIKA"
  },
  {
    "code" : "1177",
    "display" : "TALENAISUVE"
  },
  {
    "code" : "905",
    "display" : "TALENAIVALU"
  },
  {
    "code" : "8842",
    "display" : "TALENAKALOU"
  },
  {
    "code" : "1157",
    "display" : "TALENATUI"
  },
  {
    "code" : "522",
    "display" : "TALENATUSAU"
  },
  {
    "code" : "133",
    "display" : "TALENAUA"
  },
  {
    "code" : "223",
    "display" : "TALENAUA"
  },
  {
    "code" : "6877",
    "display" : "TALEYA"
  },
  {
    "code" : "6953",
    "display" : "TALEYA"
  },
  {
    "code" : "7701",
    "display" : "TALEYA"
  },
  {
    "code" : "7968",
    "display" : "TALEYA"
  },
  {
    "code" : "8030",
    "display" : "TALEYA"
  },
  {
    "code" : "5168",
    "display" : "TALICE"
  },
  {
    "code" : "929",
    "display" : "TALIGA"
  },
  {
    "code" : "185",
    "display" : "TALIGO"
  },
  {
    "code" : "2192",
    "display" : "TALIKU"
  },
  {
    "code" : "4127",
    "display" : "TALIKU"
  },
  {
    "code" : "6056",
    "display" : "TALIYAGA"
  },
  {
    "code" : "10620",
    "display" : "TALU"
  },
  {
    "code" : "11006",
    "display" : "TALUTU"
  },
  {
    "code" : "12804",
    "display" : "TAMAIWALU"
  },
  {
    "code" : "898",
    "display" : "TAMANI"
  },
  {
    "code" : "982",
    "display" : "TAMAUQALI"
  },
  {
    "code" : "11095",
    "display" : "TAMAVUA"
  },
  {
    "code" : "5917",
    "display" : "TAMICA"
  },
  {
    "code" : "5807",
    "display" : "TAMONA"
  },
  {
    "code" : "6274",
    "display" : "TAMONA"
  },
  {
    "code" : "6581",
    "display" : "TAMONA"
  },
  {
    "code" : "3071",
    "display" : "TAMONAILOMA"
  },
  {
    "code" : "2518",
    "display" : "TAMONIWAI"
  },
  {
    "code" : "2750",
    "display" : "TAMONIWAI"
  },
  {
    "code" : "1056",
    "display" : "TAMU"
  },
  {
    "code" : "1004",
    "display" : "TAMUQALI"
  },
  {
    "code" : "3596",
    "display" : "TANIBANI"
  },
  {
    "code" : "1973",
    "display" : "TANIDAMU"
  },
  {
    "code" : "1977",
    "display" : "TANIDAMUICAKE"
  },
  {
    "code" : "3358",
    "display" : "TANIQA"
  },
  {
    "code" : "12855",
    "display" : "TAQA"
  },
  {
    "code" : "2896",
    "display" : "TAQILA"
  },
  {
    "code" : "304",
    "display" : "TAQITAQIRI"
  },
  {
    "code" : "1256",
    "display" : "TARABA"
  },
  {
    "code" : "11380",
    "display" : "TARAIDA"
  },
  {
    "code" : "11392",
    "display" : "TARAIDA"
  },
  {
    "code" : "5231",
    "display" : "TARAKAI"
  },
  {
    "code" : "12031",
    "display" : "TARAKAIMATAI"
  },
  {
    "code" : "5713",
    "display" : "TARAKAIRA"
  },
  {
    "code" : "12046",
    "display" : "TARAKAIWAKAYA"
  },
  {
    "code" : "12142",
    "display" : "TARANAMARA"
  },
  {
    "code" : "4004",
    "display" : "TARAWAU"
  },
  {
    "code" : "6624",
    "display" : "TARAWAULOA"
  },
  {
    "code" : "4729",
    "display" : "TARISAU"
  },
  {
    "code" : "4203",
    "display" : "TARUKUALEKA"
  },
  {
    "code" : "6606",
    "display" : "TATAQALI"
  },
  {
    "code" : "6300",
    "display" : "TATASIGA"
  },
  {
    "code" : "8493",
    "display" : "TATUBALEVU"
  },
  {
    "code" : "8744",
    "display" : "TAUBENI"
  },
  {
    "code" : "1060",
    "display" : "TAUBERI"
  },
  {
    "code" : "534",
    "display" : "TAUBERI"
  },
  {
    "code" : "8499",
    "display" : "TAUCAKE"
  },
  {
    "code" : "8723",
    "display" : "TAUKALELE"
  },
  {
    "code" : "9474",
    "display" : "TAUKEINIKORO"
  },
  {
    "code" : "104",
    "display" : "TAUKONAVATU"
  },
  {
    "code" : "13",
    "display" : "TAUKONAVATU"
  },
  {
    "code" : "6726",
    "display" : "TAULAKEA"
  },
  {
    "code" : "354",
    "display" : "TAUNASAGATI"
  },
  {
    "code" : "815",
    "display" : "TAUNASAGATI"
  },
  {
    "code" : "680",
    "display" : "TAUNAVATU"
  },
  {
    "code" : "8353",
    "display" : "TAUNAVIA"
  },
  {
    "code" : "8583",
    "display" : "TAUNAVITUA"
  },
  {
    "code" : "8783",
    "display" : "TAUNOVO"
  },
  {
    "code" : "6344",
    "display" : "TAURAVATU"
  },
  {
    "code" : "12392",
    "display" : "TAURIDAVUI"
  },
  {
    "code" : "12454",
    "display" : "TAURIDAVUI"
  },
  {
    "code" : "4869",
    "display" : "TAURIKAU"
  },
  {
    "code" : "4678",
    "display" : "TAURISAU"
  },
  {
    "code" : "4702",
    "display" : "TAURISAU"
  },
  {
    "code" : "4706",
    "display" : "TAURISAU"
  },
  {
    "code" : "5594",
    "display" : "TAURISAU"
  },
  {
    "code" : "10126",
    "display" : "TAUSA"
  },
  {
    "code" : "8395",
    "display" : "TAUTAU"
  },
  {
    "code" : "8110",
    "display" : "TAUTAUNAKAI"
  },
  {
    "code" : "537",
    "display" : "TAUVA"
  },
  {
    "code" : "8947",
    "display" : "TAUVAU"
  },
  {
    "code" : "9206",
    "display" : "TAUVAU"
  },
  {
    "code" : "8984",
    "display" : "TAUVAU (KAWA NEI RAVUSAKI)"
  },
  {
    "code" : "6823",
    "display" : "TAUYA"
  },
  {
    "code" : "6342",
    "display" : "TAUYAVA"
  },
  {
    "code" : "6029",
    "display" : "TAVA"
  },
  {
    "code" : "8188",
    "display" : "TAVACURU"
  },
  {
    "code" : "8624",
    "display" : "TAVADEGE"
  },
  {
    "code" : "4101",
    "display" : "TAVAGA"
  },
  {
    "code" : "6035",
    "display" : "TAVAIRA"
  },
  {
    "code" : "9785",
    "display" : "TAVAKINAVATU"
  },
  {
    "code" : "9897",
    "display" : "TAVAKINAVATU"
  },
  {
    "code" : "10041",
    "display" : "TAVAKINAVONU"
  },
  {
    "code" : "7388",
    "display" : "TAVANAIYACA"
  },
  {
    "code" : "278",
    "display" : "TAVANAKI"
  },
  {
    "code" : "8332",
    "display" : "TAVANAKI"
  },
  {
    "code" : "221",
    "display" : "TAVANASA"
  },
  {
    "code" : "5677",
    "display" : "TAVASI"
  },
  {
    "code" : "783",
    "display" : "TAVASI"
  },
  {
    "code" : "134",
    "display" : "TAVATAVAIRA"
  },
  {
    "code" : "4404",
    "display" : "TAVAUA (KAI MAGO)"
  },
  {
    "code" : "2496",
    "display" : "TAVETA"
  },
  {
    "code" : "3510",
    "display" : "TAVEU"
  },
  {
    "code" : "311",
    "display" : "TAVEWA"
  },
  {
    "code" : "11366",
    "display" : "TAVIUNI"
  },
  {
    "code" : "4857",
    "display" : "TAVIYA"
  },
  {
    "code" : "6470",
    "display" : "TAVORO"
  },
  {
    "code" : "10245",
    "display" : "TAVUA"
  },
  {
    "code" : "11280",
    "display" : "TAVUA"
  },
  {
    "code" : "1688",
    "display" : "TAVUA"
  },
  {
    "code" : "1864",
    "display" : "TAVUA"
  },
  {
    "code" : "9426",
    "display" : "TAVUA"
  },
  {
    "code" : "3799",
    "display" : "TAVUKENIMADRAI"
  },
  {
    "code" : "11158",
    "display" : "TAVUKI"
  },
  {
    "code" : "217",
    "display" : "TAVUKI"
  },
  {
    "code" : "502",
    "display" : "TAVUKI"
  },
  {
    "code" : "5028",
    "display" : "TAVUKI"
  },
  {
    "code" : "6362",
    "display" : "TAVULOA"
  },
  {
    "code" : "5567",
    "display" : "TAVUNA"
  },
  {
    "code" : "3764",
    "display" : "TAVUNASICI"
  },
  {
    "code" : "5844",
    "display" : "TAVUNASICI"
  },
  {
    "code" : "8648",
    "display" : "TAVUNI"
  },
  {
    "code" : "5423",
    "display" : "TAVUNUKU"
  },
  {
    "code" : "9378",
    "display" : "TAVURANI"
  },
  {
    "code" : "837",
    "display" : "TAVURAU"
  },
  {
    "code" : "10511",
    "display" : "TAVUYAGA"
  },
  {
    "code" : "8246",
    "display" : "TAWABA"
  },
  {
    "code" : "3476",
    "display" : "TAWADRUMU"
  },
  {
    "code" : "3795",
    "display" : "TAWAKAVIKA"
  },
  {
    "code" : "3808",
    "display" : "TAWAKAVIKA"
  },
  {
    "code" : "3816",
    "display" : "TAWAKAVIKA"
  },
  {
    "code" : "3821",
    "display" : "TAWAKAVIKA"
  },
  {
    "code" : "4178",
    "display" : "TAWALIA"
  },
  {
    "code" : "1148",
    "display" : "TAWAMOLI"
  },
  {
    "code" : "8197",
    "display" : "TAWARAU"
  },
  {
    "code" : "3845",
    "display" : "TAWARUBE"
  },
  {
    "code" : "180",
    "display" : "TAWATAWADI"
  },
  {
    "code" : "8201",
    "display" : "TAWAU"
  },
  {
    "code" : "8300",
    "display" : "TAWAU"
  },
  {
    "code" : "9770",
    "display" : "TAWI"
  },
  {
    "code" : "6489",
    "display" : "TAYAGANIYASI"
  },
  {
    "code" : "10829",
    "display" : "TEALAU"
  },
  {
    "code" : "4980",
    "display" : "TEBUTEBU"
  },
  {
    "code" : "1041",
    "display" : "TECI"
  },
  {
    "code" : "765",
    "display" : "TEGE"
  },
  {
    "code" : "4432",
    "display" : "TEIDURU"
  },
  {
    "code" : "2552",
    "display" : "TEITEICIVA"
  },
  {
    "code" : "9437",
    "display" : "TEITEIKASI"
  },
  {
    "code" : "6197",
    "display" : "TEIVUROVURO"
  },
  {
    "code" : "12836",
    "display" : "TELAKA"
  },
  {
    "code" : "6474",
    "display" : "TELAU"
  },
  {
    "code" : "9467",
    "display" : "TELAU"
  },
  {
    "code" : "4154",
    "display" : "TERUKU"
  },
  {
    "code" : "705",
    "display" : "TEVA"
  },
  {
    "code" : "8735",
    "display" : "TEVAI"
  },
  {
    "code" : "2377",
    "display" : "TEWE"
  },
  {
    "code" : "6425",
    "display" : "TIBITIBI"
  },
  {
    "code" : "12707",
    "display" : "TIGARU"
  },
  {
    "code" : "5661",
    "display" : "TIGARU"
  },
  {
    "code" : "10984",
    "display" : "TIKINA"
  },
  {
    "code" : "11009",
    "display" : "TIKINA"
  },
  {
    "code" : "1796",
    "display" : "TIKINAICAKE"
  },
  {
    "code" : "4083",
    "display" : "TIKINAIRA"
  },
  {
    "code" : "12633",
    "display" : "TIKOIVATU(KAI NAWAIQEA)"
  },
  {
    "code" : "7000",
    "display" : "TIKOKODIGO"
  },
  {
    "code" : "7218",
    "display" : "TIKOKOLEWADRAVU"
  },
  {
    "code" : "3201",
    "display" : "TIKOU"
  },
  {
    "code" : "10995",
    "display" : "TILIVA"
  },
  {
    "code" : "12750",
    "display" : "TILIVA"
  },
  {
    "code" : "1625",
    "display" : "TILIVA"
  },
  {
    "code" : "3378",
    "display" : "TILIVA"
  },
  {
    "code" : "3605",
    "display" : "TILIVA"
  },
  {
    "code" : "3724",
    "display" : "TILIVA"
  },
  {
    "code" : "4285",
    "display" : "TILIVA"
  },
  {
    "code" : "4382",
    "display" : "TILIVA"
  },
  {
    "code" : "4592",
    "display" : "TILIVA"
  },
  {
    "code" : "1289",
    "display" : "TILIVAICAKE"
  },
  {
    "code" : "1345",
    "display" : "TILIVAICAKE"
  },
  {
    "code" : "3956",
    "display" : "TILIVAILEWETI"
  },
  {
    "code" : "4378",
    "display" : "TILIVALAILAI"
  },
  {
    "code" : "4379",
    "display" : "TILIVALEVU"
  },
  {
    "code" : "11166",
    "display" : "TILIVASEWA"
  },
  {
    "code" : "1224",
    "display" : "TILIVASEWA"
  },
  {
    "code" : "8392",
    "display" : "TILIVASEWA"
  },
  {
    "code" : "12861",
    "display" : "TINAKORO"
  },
  {
    "code" : "2049",
    "display" : "TINANIVALE"
  },
  {
    "code" : "4628",
    "display" : "TINIKADUA"
  },
  {
    "code" : "8932",
    "display" : "TIO (KAI TIO)"
  },
  {
    "code" : "10624",
    "display" : "TIRIKAVU"
  },
  {
    "code" : "10588",
    "display" : "TIRISAMUTA"
  },
  {
    "code" : "3871",
    "display" : "TIRISAMUTA"
  },
  {
    "code" : "6570",
    "display" : "TITI"
  },
  {
    "code" : "11858",
    "display" : "TIVI"
  },
  {
    "code" : "12690",
    "display" : "TIVI"
  },
  {
    "code" : "8340",
    "display" : "TIVOLI"
  },
  {
    "code" : "8125",
    "display" : "TO"
  },
  {
    "code" : "363",
    "display" : "TOBEMA"
  },
  {
    "code" : "8187",
    "display" : "TOBERUA"
  },
  {
    "code" : "2814",
    "display" : "TOBILO"
  },
  {
    "code" : "124",
    "display" : "TOBUNIGA"
  },
  {
    "code" : "8983",
    "display" : "TOBUNILOLO"
  },
  {
    "code" : "3099",
    "display" : "TOBUNISOQO"
  },
  {
    "code" : "6512",
    "display" : "TODROU"
  },
  {
    "code" : "10355",
    "display" : "TOGA"
  },
  {
    "code" : "10965",
    "display" : "TOGA"
  },
  {
    "code" : "12028",
    "display" : "TOGA"
  },
  {
    "code" : "12375",
    "display" : "TOGA"
  },
  {
    "code" : "13001",
    "display" : "TOGA"
  },
  {
    "code" : "1555",
    "display" : "TOGA"
  },
  {
    "code" : "2529",
    "display" : "TOGA"
  },
  {
    "code" : "3444",
    "display" : "TOGA"
  },
  {
    "code" : "4096",
    "display" : "TOGA"
  },
  {
    "code" : "4336",
    "display" : "TOGA"
  },
  {
    "code" : "5360",
    "display" : "TOGA"
  },
  {
    "code" : "5362",
    "display" : "TOGA"
  },
  {
    "code" : "8425",
    "display" : "TOGA"
  },
  {
    "code" : "8779",
    "display" : "TOGA"
  },
  {
    "code" : "8864",
    "display" : "TOGA"
  },
  {
    "code" : "8915",
    "display" : "TOGA"
  },
  {
    "code" : "8934",
    "display" : "TOGA"
  },
  {
    "code" : "9194",
    "display" : "TOGA"
  },
  {
    "code" : "9235",
    "display" : "TOGA"
  },
  {
    "code" : "9321",
    "display" : "TOGA"
  },
  {
    "code" : "9381",
    "display" : "TOGA"
  },
  {
    "code" : "9409",
    "display" : "TOGA"
  },
  {
    "code" : "9435",
    "display" : "TOGA"
  },
  {
    "code" : "9460",
    "display" : "TOGA"
  },
  {
    "code" : "9693",
    "display" : "TOGA"
  },
  {
    "code" : "7332",
    "display" : "TOGADRAVU"
  },
  {
    "code" : "4733",
    "display" : "TOGAIRAKAVONO"
  },
  {
    "code" : "6652",
    "display" : "TOGAIVULA"
  },
  {
    "code" : "10066",
    "display" : "TOGALEKA"
  },
  {
    "code" : "4547",
    "display" : "TOGALEKA"
  },
  {
    "code" : "8282",
    "display" : "TOGALEKA"
  },
  {
    "code" : "11206",
    "display" : "TOGALEVU"
  },
  {
    "code" : "4460",
    "display" : "TOGALEVU"
  },
  {
    "code" : "9234",
    "display" : "TOGALEVU"
  },
  {
    "code" : "2202",
    "display" : "TOGAMAITAI"
  },
  {
    "code" : "8913",
    "display" : "TOGANIIVI"
  },
  {
    "code" : "273",
    "display" : "TOGANISAROI"
  },
  {
    "code" : "5094",
    "display" : "TOGAVIAVIA"
  },
  {
    "code" : "6468",
    "display" : "TOGAWILIWILI"
  },
  {
    "code" : "11237",
    "display" : "TOGOBITU"
  },
  {
    "code" : "7610",
    "display" : "TOGOBITU"
  },
  {
    "code" : "3731",
    "display" : "TOGOMATO"
  },
  {
    "code" : "10496",
    "display" : "TOGORU"
  },
  {
    "code" : "11527",
    "display" : "TOGOYA"
  },
  {
    "code" : "8423",
    "display" : "TOKA"
  },
  {
    "code" : "7207",
    "display" : "TOKACOVUCOVU"
  },
  {
    "code" : "9967",
    "display" : "TOKADRUA"
  },
  {
    "code" : "3275",
    "display" : "TOKAIDAGA"
  },
  {
    "code" : "1093",
    "display" : "TOKAIKORO"
  },
  {
    "code" : "12610",
    "display" : "TOKAIMALO"
  },
  {
    "code" : "4853",
    "display" : "TOKAITUA"
  },
  {
    "code" : "4084",
    "display" : "TOKANA"
  },
  {
    "code" : "7359",
    "display" : "TOKANASAQA"
  },
  {
    "code" : "7222",
    "display" : "TOKANASAU"
  },
  {
    "code" : "9413",
    "display" : "TOKANASENIVONU"
  },
  {
    "code" : "1633",
    "display" : "TOKANONOYA"
  },
  {
    "code" : "7162",
    "display" : "TOKAROKIA"
  },
  {
    "code" : "7943",
    "display" : "TOKASUNA"
  },
  {
    "code" : "2526",
    "display" : "TOKAYAVAYA"
  },
  {
    "code" : "9149",
    "display" : "TOKIA"
  },
  {
    "code" : "9631",
    "display" : "TOKIA"
  },
  {
    "code" : "8550",
    "display" : "TOKO"
  },
  {
    "code" : "570",
    "display" : "TOKOI"
  },
  {
    "code" : "8422",
    "display" : "TOKOQUTO"
  },
  {
    "code" : "8508",
    "display" : "TOKOTABUA"
  },
  {
    "code" : "12152",
    "display" : "TOKOU"
  },
  {
    "code" : "9899",
    "display" : "TOKOVIRI"
  },
  {
    "code" : "1084",
    "display" : "TOKOVOU"
  },
  {
    "code" : "5805",
    "display" : "TOLAKATIA"
  },
  {
    "code" : "11265",
    "display" : "TOLUGA"
  },
  {
    "code" : "11367",
    "display" : "TOLUGA"
  },
  {
    "code" : "9640",
    "display" : "TOMITOMI"
  },
  {
    "code" : "4616",
    "display" : "TOMUNAWAI"
  },
  {
    "code" : "1240",
    "display" : "TOMUREMURE"
  },
  {
    "code" : "12269",
    "display" : "TORA"
  },
  {
    "code" : "6843",
    "display" : "TORA"
  },
  {
    "code" : "4707",
    "display" : "TORADIGILO"
  },
  {
    "code" : "12139",
    "display" : "TORAKAINAMARA"
  },
  {
    "code" : "6835",
    "display" : "TORANASAU"
  },
  {
    "code" : "4779",
    "display" : "TORAU"
  },
  {
    "code" : "1219",
    "display" : "TORE"
  },
  {
    "code" : "435",
    "display" : "TORE"
  },
  {
    "code" : "557",
    "display" : "TORE"
  },
  {
    "code" : "8695",
    "display" : "TORE"
  },
  {
    "code" : "2841",
    "display" : "TOROLO"
  },
  {
    "code" : "5903",
    "display" : "TOTAVATU"
  },
  {
    "code" : "3953",
    "display" : "TOTE"
  },
  {
    "code" : "4966",
    "display" : "TOTOGO"
  },
  {
    "code" : "5673",
    "display" : "TOTOGO"
  },
  {
    "code" : "8139",
    "display" : "TOTOKANALAGI"
  },
  {
    "code" : "508",
    "display" : "TOTOKO"
  },
  {
    "code" : "1673",
    "display" : "TOVA"
  },
  {
    "code" : "7401",
    "display" : "TOVA"
  },
  {
    "code" : "151",
    "display" : "TOVATOVA"
  },
  {
    "code" : "560",
    "display" : "TOVATOVA"
  },
  {
    "code" : "7315",
    "display" : "TOVIYA"
  },
  {
    "code" : "4975",
    "display" : "TOVUNI"
  },
  {
    "code" : "8929",
    "display" : "TOVUTIVUTI"
  },
  {
    "code" : "4229",
    "display" : "TOVUVANUA"
  },
  {
    "code" : "2812",
    "display" : "TOYAVU"
  },
  {
    "code" : "4130",
    "display" : "TOYOVU"
  },
  {
    "code" : "4183",
    "display" : "TU-TU"
  },
  {
    "code" : "3065",
    "display" : "TUAREWA"
  },
  {
    "code" : "3223",
    "display" : "TUAREWA"
  },
  {
    "code" : "6031",
    "display" : "TUAREWA"
  },
  {
    "code" : "10366",
    "display" : "TUATUA"
  },
  {
    "code" : "10381",
    "display" : "TUATUA"
  },
  {
    "code" : "10395",
    "display" : "TUATUA"
  },
  {
    "code" : "10409",
    "display" : "TUATUA"
  },
  {
    "code" : "10429",
    "display" : "TUATUA"
  },
  {
    "code" : "10443",
    "display" : "TUATUA"
  },
  {
    "code" : "10521",
    "display" : "TUATUA"
  },
  {
    "code" : "11678",
    "display" : "TUATUA"
  },
  {
    "code" : "2863",
    "display" : "TUATUA"
  },
  {
    "code" : "3385",
    "display" : "TUATUA"
  },
  {
    "code" : "3553",
    "display" : "TUATUA"
  },
  {
    "code" : "3939",
    "display" : "TUATUA"
  },
  {
    "code" : "4523",
    "display" : "TUATUA"
  },
  {
    "code" : "5345",
    "display" : "TUATUA"
  },
  {
    "code" : "5369",
    "display" : "TUATUADONU"
  },
  {
    "code" : "4097",
    "display" : "TUBA"
  },
  {
    "code" : "8336",
    "display" : "TUBAGATA"
  },
  {
    "code" : "8434",
    "display" : "TUBAILOMAWAI"
  },
  {
    "code" : "614",
    "display" : "TUBAIWAISAVU"
  },
  {
    "code" : "12888",
    "display" : "TUBALEVU"
  },
  {
    "code" : "7646",
    "display" : "TUBALEVU"
  },
  {
    "code" : "8048",
    "display" : "TUBALEVU"
  },
  {
    "code" : "8065",
    "display" : "TUBALEVU"
  },
  {
    "code" : "8075",
    "display" : "TUBALEVU"
  },
  {
    "code" : "7973",
    "display" : "TUBALEVU(KAI NABORO)"
  },
  {
    "code" : "891",
    "display" : "TUBAMASI"
  },
  {
    "code" : "8208",
    "display" : "TUBANAWAI"
  },
  {
    "code" : "838",
    "display" : "TUBE"
  },
  {
    "code" : "8388",
    "display" : "TUBEIBILA"
  },
  {
    "code" : "8609",
    "display" : "TUBEIDUA"
  },
  {
    "code" : "4342",
    "display" : "TUDAUNIBAU"
  },
  {
    "code" : "1052",
    "display" : "TUI-SAKORO"
  },
  {
    "code" : "12433",
    "display" : "TUI-TACILEVU"
  },
  {
    "code" : "12438",
    "display" : "TUI-VATOA"
  },
  {
    "code" : "7580",
    "display" : "TUIAKELO"
  },
  {
    "code" : "10589",
    "display" : "TUIBUREKALOU"
  },
  {
    "code" : "12731",
    "display" : "TUIBURENITU"
  },
  {
    "code" : "12437",
    "display" : "TUICOLO"
  },
  {
    "code" : "5085",
    "display" : "TUIDAWA"
  },
  {
    "code" : "12159",
    "display" : "TUIDEUBA"
  },
  {
    "code" : "11529",
    "display" : "TUIDI"
  },
  {
    "code" : "11537",
    "display" : "TUIDI"
  },
  {
    "code" : "2285",
    "display" : "TUILEVUKA"
  },
  {
    "code" : "4071",
    "display" : "TUILOMANI"
  },
  {
    "code" : "12559",
    "display" : "TUIMAKUBU"
  },
  {
    "code" : "12675",
    "display" : "TUIMAUMI"
  },
  {
    "code" : "5171",
    "display" : "TUIMUA"
  },
  {
    "code" : "5672",
    "display" : "TUIMUA"
  },
  {
    "code" : "2916",
    "display" : "TUINA"
  },
  {
    "code" : "12773",
    "display" : "TUINABULEBULEWA"
  },
  {
    "code" : "9026",
    "display" : "TUINAIVAGA"
  },
  {
    "code" : "12699",
    "display" : "TUINAQILU"
  },
  {
    "code" : "12554",
    "display" : "TUINARO"
  },
  {
    "code" : "2301",
    "display" : "TUINASAU"
  },
  {
    "code" : "12748",
    "display" : "TUINAVATULEBA"
  },
  {
    "code" : "12565",
    "display" : "TUINAVITILEVU"
  },
  {
    "code" : "12585",
    "display" : "TUINONA"
  },
  {
    "code" : "5372",
    "display" : "TUINUKUYAWENI"
  },
  {
    "code" : "7305",
    "display" : "TUIOVALAU"
  },
  {
    "code" : "5665",
    "display" : "TUIRA"
  },
  {
    "code" : "10470",
    "display" : "TUIRARA"
  },
  {
    "code" : "10497",
    "display" : "TUIRARA"
  },
  {
    "code" : "12104",
    "display" : "TUIRARA"
  },
  {
    "code" : "12756",
    "display" : "TUIRARA"
  },
  {
    "code" : "12814",
    "display" : "TUIRARA"
  },
  {
    "code" : "12818",
    "display" : "TUIRARA"
  },
  {
    "code" : "12822",
    "display" : "TUIRARA"
  },
  {
    "code" : "12853",
    "display" : "TUIRARA"
  },
  {
    "code" : "4301",
    "display" : "TUIRARA"
  },
  {
    "code" : "4583",
    "display" : "TUIRARA"
  },
  {
    "code" : "4925",
    "display" : "TUIRARA"
  },
  {
    "code" : "6776",
    "display" : "TUIRARA"
  },
  {
    "code" : "3722",
    "display" : "TUISAISAI"
  },
  {
    "code" : "12586",
    "display" : "TUIVANUALEVU"
  },
  {
    "code" : "12581",
    "display" : "TUIVATU"
  },
  {
    "code" : "12596",
    "display" : "TUIVESI"
  },
  {
    "code" : "12774",
    "display" : "TUIVUNIVAU"
  },
  {
    "code" : "4348",
    "display" : "TUIWAI"
  },
  {
    "code" : "5278",
    "display" : "TUIYAKAVA"
  },
  {
    "code" : "12455",
    "display" : "TUKAIMARAMA"
  },
  {
    "code" : "12163",
    "display" : "TUKAISECOKO"
  },
  {
    "code" : "1192",
    "display" : "TUKALE"
  },
  {
    "code" : "10464",
    "display" : "TUKANI"
  },
  {
    "code" : "6075",
    "display" : "TUKATUKAGASAU"
  },
  {
    "code" : "682",
    "display" : "TUKOLEKE"
  },
  {
    "code" : "1571",
    "display" : "TUKULOU"
  },
  {
    "code" : "1181",
    "display" : "TUKUNASALI"
  },
  {
    "code" : "4216",
    "display" : "TULAKI"
  },
  {
    "code" : "11327",
    "display" : "TUMAVIA"
  },
  {
    "code" : "9058",
    "display" : "TUMAVUA"
  },
  {
    "code" : "1053",
    "display" : "TUNABUALEVU"
  },
  {
    "code" : "12164",
    "display" : "TUNAKAIVI"
  },
  {
    "code" : "4784",
    "display" : "TUNAREWA"
  },
  {
    "code" : "4785",
    "display" : "TUNAUTU"
  },
  {
    "code" : "8879",
    "display" : "TUNAVUA"
  },
  {
    "code" : "12291",
    "display" : "TUNAWAINOVO"
  },
  {
    "code" : "5130",
    "display" : "TUNI"
  },
  {
    "code" : "1715",
    "display" : "TUNIDANI"
  },
  {
    "code" : "1891",
    "display" : "TUNIDANI"
  },
  {
    "code" : "11100",
    "display" : "TUNIDAU"
  },
  {
    "code" : "12394",
    "display" : "TUNIDAU"
  },
  {
    "code" : "12408",
    "display" : "TUNIDAU"
  },
  {
    "code" : "5299",
    "display" : "TUNIDAU"
  },
  {
    "code" : "6043",
    "display" : "TUNIDAU"
  },
  {
    "code" : "11627",
    "display" : "TUNIMAKUBU"
  },
  {
    "code" : "11143",
    "display" : "TUNIMARAMA"
  },
  {
    "code" : "11998",
    "display" : "TUNIMATA"
  },
  {
    "code" : "12141",
    "display" : "TUNIMATA"
  },
  {
    "code" : "12160",
    "display" : "TUNIMATA"
  },
  {
    "code" : "12180",
    "display" : "TUNIMATA"
  },
  {
    "code" : "2776",
    "display" : "TUNIMATA"
  },
  {
    "code" : "12161",
    "display" : "TUNIMATALEVUKANA"
  },
  {
    "code" : "12225",
    "display" : "TUNIMATANIKUMI"
  },
  {
    "code" : "11628",
    "display" : "TUNIMATARUKURUKU"
  },
  {
    "code" : "11472",
    "display" : "TUNITOGA"
  },
  {
    "code" : "11960",
    "display" : "TUNITOGA"
  },
  {
    "code" : "5353",
    "display" : "TUNITOGA"
  },
  {
    "code" : "5447",
    "display" : "TUNITOGA"
  },
  {
    "code" : "11556",
    "display" : "TUNIVONO"
  },
  {
    "code" : "1001",
    "display" : "TUNULOA"
  },
  {
    "code" : "10228",
    "display" : "TUNULOA"
  },
  {
    "code" : "1211",
    "display" : "TUNULOA"
  },
  {
    "code" : "8405",
    "display" : "TUNULOA"
  },
  {
    "code" : "8418",
    "display" : "TUNULOA"
  },
  {
    "code" : "8117",
    "display" : "TUQERE"
  },
  {
    "code" : "7492",
    "display" : "TURIBULILEKA"
  },
  {
    "code" : "2311",
    "display" : "TURIWAI"
  },
  {
    "code" : "5926",
    "display" : "TURIWAILEVU"
  },
  {
    "code" : "7550",
    "display" : "TURO"
  },
  {
    "code" : "2098",
    "display" : "TUTU"
  },
  {
    "code" : "8591",
    "display" : "TUVA"
  },
  {
    "code" : "3665",
    "display" : "TUVAKA"
  },
  {
    "code" : "5224",
    "display" : "TUVAKEDRE"
  },
  {
    "code" : "489",
    "display" : "TUVALA"
  },
  {
    "code" : "4134",
    "display" : "TUVANA"
  },
  {
    "code" : "9336",
    "display" : "TUVATUVA"
  },
  {
    "code" : "10042",
    "display" : "TUVAVATU"
  },
  {
    "code" : "1068",
    "display" : "TUVU"
  },
  {
    "code" : "6067",
    "display" : "TUVU"
  },
  {
    "code" : "8228",
    "display" : "TUVUNAILAKE"
  },
  {
    "code" : "9902",
    "display" : "TUVURORO"
  },
  {
    "code" : "6374",
    "display" : "TUVUTUVU"
  },
  {
    "code" : "3989",
    "display" : "TUWARI"
  },
  {
    "code" : "3901",
    "display" : "TUWAVI"
  },
  {
    "code" : "3191",
    "display" : "UADOMO"
  },
  {
    "code" : "10583",
    "display" : "UCIWAI"
  },
  {
    "code" : "10696",
    "display" : "UCIWAI"
  },
  {
    "code" : "4230",
    "display" : "UCIWAI"
  },
  {
    "code" : "12024",
    "display" : "UCUIBULU"
  },
  {
    "code" : "5780",
    "display" : "UCUIVASUA"
  },
  {
    "code" : "4934",
    "display" : "UCUNA"
  },
  {
    "code" : "2938",
    "display" : "UCUNIVATU"
  },
  {
    "code" : "2470",
    "display" : "UDU"
  },
  {
    "code" : "9852",
    "display" : "UDU"
  },
  {
    "code" : "2099",
    "display" : "UDUKACU"
  },
  {
    "code" : "7751",
    "display" : "UDUKULA"
  },
  {
    "code" : "4321",
    "display" : "UKAUKA"
  },
  {
    "code" : "12145",
    "display" : "ULAI"
  },
  {
    "code" : "11928",
    "display" : "ULANA"
  },
  {
    "code" : "9353",
    "display" : "ULAVATABU"
  },
  {
    "code" : "7368",
    "display" : "ULIRA"
  },
  {
    "code" : "6782",
    "display" : "ULIVI"
  },
  {
    "code" : "8625",
    "display" : "ULUCAVU"
  },
  {
    "code" : "8675",
    "display" : "ULUCAVU"
  },
  {
    "code" : "12620",
    "display" : "ULUDA"
  },
  {
    "code" : "7119",
    "display" : "ULUDA"
  },
  {
    "code" : "10944",
    "display" : "ULUGAI"
  },
  {
    "code" : "12557",
    "display" : "ULUGAI"
  },
  {
    "code" : "1966",
    "display" : "ULUIBAU"
  },
  {
    "code" : "4887",
    "display" : "ULUIBAU"
  },
  {
    "code" : "11538",
    "display" : "ULUIKUKU"
  },
  {
    "code" : "11557",
    "display" : "ULUIKUKU"
  },
  {
    "code" : "12892",
    "display" : "ULUILAGI"
  },
  {
    "code" : "9414",
    "display" : "ULUILAGI"
  },
  {
    "code" : "8443",
    "display" : "ULUIMAQA"
  },
  {
    "code" : "12628",
    "display" : "ULUINAVULA(KAI ULUINAVULA)"
  },
  {
    "code" : "9475",
    "display" : "ULUIQUA"
  },
  {
    "code" : "12513",
    "display" : "ULUITAMAITALE"
  },
  {
    "code" : "12320",
    "display" : "ULUITOVA"
  },
  {
    "code" : "3746",
    "display" : "ULUIYALE"
  },
  {
    "code" : "3940",
    "display" : "ULUNIKORO"
  },
  {
    "code" : "7201",
    "display" : "ULUSICI"
  },
  {
    "code" : "615",
    "display" : "ULUVACU"
  },
  {
    "code" : "12879",
    "display" : "ULUVATABU"
  },
  {
    "code" : "8272",
    "display" : "ULUVATU"
  },
  {
    "code" : "8355",
    "display" : "ULUVATU"
  },
  {
    "code" : "11032",
    "display" : "URATA"
  },
  {
    "code" : "2442",
    "display" : "URATA"
  },
  {
    "code" : "3012",
    "display" : "URATA"
  },
  {
    "code" : "596",
    "display" : "URU"
  },
  {
    "code" : "8556",
    "display" : "URU"
  },
  {
    "code" : "12684",
    "display" : "USOTU"
  },
  {
    "code" : "5297",
    "display" : "UWEYA"
  },
  {
    "code" : "4461",
    "display" : "VA'VAU"
  },
  {
    "code" : "2082",
    "display" : "VACALEYA"
  },
  {
    "code" : "254",
    "display" : "VADACOKO"
  },
  {
    "code" : "9672",
    "display" : "VADANI"
  },
  {
    "code" : "9801",
    "display" : "VADANI"
  },
  {
    "code" : "2651",
    "display" : "VADRA"
  },
  {
    "code" : "3811",
    "display" : "VADRABATI"
  },
  {
    "code" : "11086",
    "display" : "VADRACOKA"
  },
  {
    "code" : "3729",
    "display" : "VADRAI"
  },
  {
    "code" : "8209",
    "display" : "VADRAIYAWA"
  },
  {
    "code" : "991",
    "display" : "VADRAIYAWA"
  },
  {
    "code" : "9498",
    "display" : "VADRAKA"
  },
  {
    "code" : "2679",
    "display" : "VADRAKILI"
  },
  {
    "code" : "10799",
    "display" : "VADRALEKA"
  },
  {
    "code" : "1225",
    "display" : "VADRANASIGA"
  },
  {
    "code" : "8406",
    "display" : "VADRANASIGA"
  },
  {
    "code" : "2967",
    "display" : "VADRANI"
  },
  {
    "code" : "6307",
    "display" : "VADRANI"
  },
  {
    "code" : "155",
    "display" : "VADRASIGA"
  },
  {
    "code" : "37",
    "display" : "VADRASIGA"
  },
  {
    "code" : "8843",
    "display" : "VADRASIGA"
  },
  {
    "code" : "11216",
    "display" : "VADRASIGA (KAI NAVATUSILA)"
  },
  {
    "code" : "4973",
    "display" : "VADRATAU"
  },
  {
    "code" : "4903",
    "display" : "VADRATI"
  },
  {
    "code" : "1080",
    "display" : "VADRAVADRA"
  },
  {
    "code" : "2862",
    "display" : "VADRAVADRA"
  },
  {
    "code" : "4171",
    "display" : "VADRAVADRA"
  },
  {
    "code" : "4407",
    "display" : "VADRAVADRA"
  },
  {
    "code" : "8953",
    "display" : "VADRAVADRA"
  },
  {
    "code" : "8975",
    "display" : "VADRAVADRA (KAWA NEI SU)"
  },
  {
    "code" : "4057",
    "display" : "VADRAVUE"
  },
  {
    "code" : "10759",
    "display" : "VADRAVULA"
  },
  {
    "code" : "4777",
    "display" : "VADRAWA"
  },
  {
    "code" : "4197",
    "display" : "VAGA"
  },
  {
    "code" : "4509",
    "display" : "VAGADACIICOLO"
  },
  {
    "code" : "11804",
    "display" : "VAGADRA"
  },
  {
    "code" : "1228",
    "display" : "VAGADRA"
  },
  {
    "code" : "3273",
    "display" : "VAGADRA"
  },
  {
    "code" : "4595",
    "display" : "VAGADRA"
  },
  {
    "code" : "8511",
    "display" : "VAGADRA"
  },
  {
    "code" : "4091",
    "display" : "VAGADUKU"
  },
  {
    "code" : "6329",
    "display" : "VAGAICOLO"
  },
  {
    "code" : "5340",
    "display" : "VAGALACA"
  },
  {
    "code" : "1596",
    "display" : "VAGALAILAI"
  },
  {
    "code" : "4329",
    "display" : "VAGALAILAI"
  },
  {
    "code" : "5030",
    "display" : "VAGALAILAI"
  },
  {
    "code" : "2632",
    "display" : "VAGANI"
  },
  {
    "code" : "4085",
    "display" : "VAGARIKI"
  },
  {
    "code" : "4287",
    "display" : "VAGARIKI"
  },
  {
    "code" : "9215",
    "display" : "VAIKITU"
  },
  {
    "code" : "9183",
    "display" : "VAILOSE"
  },
  {
    "code" : "6233",
    "display" : "VAIOA"
  },
  {
    "code" : "9038",
    "display" : "VAISOBE"
  },
  {
    "code" : "9161",
    "display" : "VAISOBE"
  },
  {
    "code" : "8266",
    "display" : "VAITAU"
  },
  {
    "code" : "8859",
    "display" : "VAIVIDI"
  },
  {
    "code" : "9078",
    "display" : "VAIVIDI"
  },
  {
    "code" : "5204",
    "display" : "VAKA"
  },
  {
    "code" : "3694",
    "display" : "VAKACAVAISUA"
  },
  {
    "code" : "7996",
    "display" : "VAKACOKAIVALU"
  },
  {
    "code" : "3045",
    "display" : "VAKALAMA"
  },
  {
    "code" : "11376",
    "display" : "VAKALI"
  },
  {
    "code" : "11388",
    "display" : "VAKALI"
  },
  {
    "code" : "11398",
    "display" : "VAKALI"
  },
  {
    "code" : "2658",
    "display" : "VAKALIYACA"
  },
  {
    "code" : "6024",
    "display" : "VAKANAUA"
  },
  {
    "code" : "1072",
    "display" : "VAKANUNU"
  },
  {
    "code" : "1998",
    "display" : "VAKARASA"
  },
  {
    "code" : "3917",
    "display" : "VAKATA"
  },
  {
    "code" : "5803",
    "display" : "VAKATAGISAU"
  },
  {
    "code" : "6462",
    "display" : "VAKATAGISAU"
  },
  {
    "code" : "8111",
    "display" : "VAKATALESAU"
  },
  {
    "code" : "9226",
    "display" : "VAKATAVIYATA"
  },
  {
    "code" : "5730",
    "display" : "VAKAVANUA"
  },
  {
    "code" : "10060",
    "display" : "VAKAVU"
  },
  {
    "code" : "4121",
    "display" : "VALAKEIVORO"
  },
  {
    "code" : "865",
    "display" : "VALAU"
  },
  {
    "code" : "2788",
    "display" : "VALAULI"
  },
  {
    "code" : "10659",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "10801",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "3408",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "3414",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "3747",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "3929",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "5247",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "5338",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "5561",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "8787",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "9090",
    "display" : "VALEBASAGA"
  },
  {
    "code" : "6103",
    "display" : "VALEBOLA"
  },
  {
    "code" : "10506",
    "display" : "VALEBOLABOLA"
  },
  {
    "code" : "11694",
    "display" : "VALEBOLITI"
  },
  {
    "code" : "4769",
    "display" : "VALEBOLITI"
  },
  {
    "code" : "3584",
    "display" : "VALEBULA"
  },
  {
    "code" : "2796",
    "display" : "VALEBULITI"
  },
  {
    "code" : "2867",
    "display" : "VALEBULITI"
  },
  {
    "code" : "10835",
    "display" : "VALEBURE"
  },
  {
    "code" : "11571",
    "display" : "VALEBURE"
  },
  {
    "code" : "11675",
    "display" : "VALEBURE"
  },
  {
    "code" : "12002",
    "display" : "VALEBURE"
  },
  {
    "code" : "12439",
    "display" : "VALEBURE"
  },
  {
    "code" : "5302",
    "display" : "VALEBURE"
  },
  {
    "code" : "5669",
    "display" : "VALEBURE"
  },
  {
    "code" : "7060",
    "display" : "VALEBURE"
  },
  {
    "code" : "7147",
    "display" : "VALEBURE"
  },
  {
    "code" : "2808",
    "display" : "VALECAVU"
  },
  {
    "code" : "5232",
    "display" : "VALECAVU"
  },
  {
    "code" : "2798",
    "display" : "VALECI"
  },
  {
    "code" : "3638",
    "display" : "VALECO"
  },
  {
    "code" : "10352",
    "display" : "VALECULA"
  },
  {
    "code" : "10574",
    "display" : "VALECULA"
  },
  {
    "code" : "10686",
    "display" : "VALECULA"
  },
  {
    "code" : "10465",
    "display" : "VALEDA"
  },
  {
    "code" : "9343",
    "display" : "VALEDA"
  },
  {
    "code" : "9483",
    "display" : "VALEDA"
  },
  {
    "code" : "2876",
    "display" : "VALEDABO"
  },
  {
    "code" : "3748",
    "display" : "VALEDREGA"
  },
  {
    "code" : "5027",
    "display" : "VALEDRUA"
  },
  {
    "code" : "1064",
    "display" : "VALEGA"
  },
  {
    "code" : "4889",
    "display" : "VALEIBE"
  },
  {
    "code" : "3278",
    "display" : "VALEICAKE"
  },
  {
    "code" : "10993",
    "display" : "VALEILAWA"
  },
  {
    "code" : "11022",
    "display" : "VALEILAWA"
  },
  {
    "code" : "3684",
    "display" : "VALEILAWA"
  },
  {
    "code" : "4297",
    "display" : "VALEILAWA"
  },
  {
    "code" : "5217",
    "display" : "VALEILAWA"
  },
  {
    "code" : "4015",
    "display" : "VALEILOMA"
  },
  {
    "code" : "4304",
    "display" : "VALEILOMA"
  },
  {
    "code" : "11019",
    "display" : "VALEISAU"
  },
  {
    "code" : "2438",
    "display" : "VALEIWAI"
  },
  {
    "code" : "5008",
    "display" : "VALEKABAI"
  },
  {
    "code" : "5234",
    "display" : "VALEKADRA"
  },
  {
    "code" : "10891",
    "display" : "VALEKALOU"
  },
  {
    "code" : "11498",
    "display" : "VALEKALOU"
  },
  {
    "code" : "11681",
    "display" : "VALEKALOU"
  },
  {
    "code" : "3643",
    "display" : "VALEKALOU"
  },
  {
    "code" : "5040",
    "display" : "VALEKEU"
  },
  {
    "code" : "11409",
    "display" : "VALEKEVE"
  },
  {
    "code" : "5215",
    "display" : "VALEKISI"
  },
  {
    "code" : "2352",
    "display" : "VALEKULA"
  },
  {
    "code" : "3883",
    "display" : "VALEKULA"
  },
  {
    "code" : "545",
    "display" : "VALEKULA"
  },
  {
    "code" : "10708",
    "display" : "VALEKUMA"
  },
  {
    "code" : "11325",
    "display" : "VALEKUMA"
  },
  {
    "code" : "5104",
    "display" : "VALELAILAI"
  },
  {
    "code" : "10491",
    "display" : "VALELAWA"
  },
  {
    "code" : "10880",
    "display" : "VALELAWA"
  },
  {
    "code" : "11636",
    "display" : "VALELAWA"
  },
  {
    "code" : "12200",
    "display" : "VALELAWA"
  },
  {
    "code" : "12763",
    "display" : "VALELAWA"
  },
  {
    "code" : "12837",
    "display" : "VALELAWA"
  },
  {
    "code" : "2323",
    "display" : "VALELAWA"
  },
  {
    "code" : "3603",
    "display" : "VALELAWA"
  },
  {
    "code" : "4522",
    "display" : "VALELAWA"
  },
  {
    "code" : "4572",
    "display" : "VALELAWA"
  },
  {
    "code" : "4931",
    "display" : "VALELAWA"
  },
  {
    "code" : "4951",
    "display" : "VALELAWA"
  },
  {
    "code" : "6608",
    "display" : "VALELAWA"
  },
  {
    "code" : "10830",
    "display" : "VALELEKA"
  },
  {
    "code" : "2426",
    "display" : "VALELEKA"
  },
  {
    "code" : "7560",
    "display" : "VALELEKA"
  },
  {
    "code" : "10343",
    "display" : "VALELEVU"
  },
  {
    "code" : "10489",
    "display" : "VALELEVU"
  },
  {
    "code" : "10534",
    "display" : "VALELEVU"
  },
  {
    "code" : "11123",
    "display" : "VALELEVU"
  },
  {
    "code" : "11558",
    "display" : "VALELEVU"
  },
  {
    "code" : "11591",
    "display" : "VALELEVU"
  },
  {
    "code" : "11796",
    "display" : "VALELEVU"
  },
  {
    "code" : "11814",
    "display" : "VALELEVU"
  },
  {
    "code" : "1471",
    "display" : "VALELEVU"
  },
  {
    "code" : "1784",
    "display" : "VALELEVU"
  },
  {
    "code" : "2041",
    "display" : "VALELEVU"
  },
  {
    "code" : "2109",
    "display" : "VALELEVU"
  },
  {
    "code" : "2208",
    "display" : "VALELEVU"
  },
  {
    "code" : "2223",
    "display" : "VALELEVU"
  },
  {
    "code" : "2256",
    "display" : "VALELEVU"
  },
  {
    "code" : "2473",
    "display" : "VALELEVU"
  },
  {
    "code" : "2648",
    "display" : "VALELEVU"
  },
  {
    "code" : "2692",
    "display" : "VALELEVU"
  },
  {
    "code" : "2767",
    "display" : "VALELEVU"
  },
  {
    "code" : "2780",
    "display" : "VALELEVU"
  },
  {
    "code" : "2785",
    "display" : "VALELEVU"
  },
  {
    "code" : "2852",
    "display" : "VALELEVU"
  },
  {
    "code" : "2868",
    "display" : "VALELEVU"
  },
  {
    "code" : "2923",
    "display" : "VALELEVU"
  },
  {
    "code" : "3419",
    "display" : "VALELEVU"
  },
  {
    "code" : "3423",
    "display" : "VALELEVU"
  },
  {
    "code" : "3492",
    "display" : "VALELEVU"
  },
  {
    "code" : "3551",
    "display" : "VALELEVU"
  },
  {
    "code" : "3564",
    "display" : "VALELEVU"
  },
  {
    "code" : "3567",
    "display" : "VALELEVU"
  },
  {
    "code" : "3598",
    "display" : "VALELEVU"
  },
  {
    "code" : "3717",
    "display" : "VALELEVU"
  },
  {
    "code" : "3765",
    "display" : "VALELEVU"
  },
  {
    "code" : "3944",
    "display" : "VALELEVU"
  },
  {
    "code" : "4086",
    "display" : "VALELEVU"
  },
  {
    "code" : "4349",
    "display" : "VALELEVU"
  },
  {
    "code" : "4451",
    "display" : "VALELEVU"
  },
  {
    "code" : "4524",
    "display" : "VALELEVU"
  },
  {
    "code" : "5022",
    "display" : "VALELEVU"
  },
  {
    "code" : "5076",
    "display" : "VALELEVU"
  },
  {
    "code" : "5430",
    "display" : "VALELEVU"
  },
  {
    "code" : "1081",
    "display" : "VALELEWAVOLI"
  },
  {
    "code" : "5928",
    "display" : "VALELOA"
  },
  {
    "code" : "10353",
    "display" : "VALELUVU"
  },
  {
    "code" : "11316",
    "display" : "VALEMABO"
  },
  {
    "code" : "266",
    "display" : "VALEMAGIMAGI"
  },
  {
    "code" : "4550",
    "display" : "VALEMAGIMAGI"
  },
  {
    "code" : "2800",
    "display" : "VALEMALUMU"
  },
  {
    "code" : "3853",
    "display" : "VALEMARA"
  },
  {
    "code" : "3666",
    "display" : "VALEMATAU"
  },
  {
    "code" : "6318",
    "display" : "VALEMAWA"
  },
  {
    "code" : "4372",
    "display" : "VALENI"
  },
  {
    "code" : "4107",
    "display" : "VALENIKATO"
  },
  {
    "code" : "2786",
    "display" : "VALENILAWA"
  },
  {
    "code" : "3758",
    "display" : "VALENIMATAU"
  },
  {
    "code" : "5972",
    "display" : "VALENIMATAU"
  },
  {
    "code" : "2616",
    "display" : "VALENIMOTO"
  },
  {
    "code" : "5808",
    "display" : "VALENIQOLI"
  },
  {
    "code" : "2866",
    "display" : "VALENISAU"
  },
  {
    "code" : "1097",
    "display" : "VALENISIGA"
  },
  {
    "code" : "11965",
    "display" : "VALENITALI"
  },
  {
    "code" : "3004",
    "display" : "VALENIVUAKA"
  },
  {
    "code" : "2999",
    "display" : "VALENIVUDI"
  },
  {
    "code" : "3617",
    "display" : "VALENIWAQA"
  },
  {
    "code" : "11714",
    "display" : "VALENUNU"
  },
  {
    "code" : "1011",
    "display" : "VALEQIA"
  },
  {
    "code" : "10744",
    "display" : "VALERAU"
  },
  {
    "code" : "11328",
    "display" : "VALERAU"
  },
  {
    "code" : "11440",
    "display" : "VALERAU"
  },
  {
    "code" : "12038",
    "display" : "VALERAU"
  },
  {
    "code" : "11087",
    "display" : "VALERERE"
  },
  {
    "code" : "5960",
    "display" : "VALERIKO"
  },
  {
    "code" : "10597",
    "display" : "VALESASA"
  },
  {
    "code" : "10368",
    "display" : "VALESEMA"
  },
  {
    "code" : "10383",
    "display" : "VALESEMA"
  },
  {
    "code" : "12052",
    "display" : "VALESEMA"
  },
  {
    "code" : "10028",
    "display" : "VALETAKALA"
  },
  {
    "code" : "6514",
    "display" : "VALETIBITIBI"
  },
  {
    "code" : "6097",
    "display" : "VALETUKI"
  },
  {
    "code" : "6123",
    "display" : "VALETUKI"
  },
  {
    "code" : "5106",
    "display" : "VALETURU"
  },
  {
    "code" : "3393",
    "display" : "VALEUTU"
  },
  {
    "code" : "4108",
    "display" : "VALEVADRA"
  },
  {
    "code" : "8778",
    "display" : "VALEVALE"
  },
  {
    "code" : "1550",
    "display" : "VALEVANUA"
  },
  {
    "code" : "2721",
    "display" : "VALEVAVANI"
  },
  {
    "code" : "12111",
    "display" : "VALEVOU"
  },
  {
    "code" : "10567",
    "display" : "VALEVU"
  },
  {
    "code" : "2605",
    "display" : "VALEVUKI"
  },
  {
    "code" : "7468",
    "display" : "VALEVULA"
  },
  {
    "code" : "7498",
    "display" : "VALEVULA"
  },
  {
    "code" : "2572",
    "display" : "VALEVUTU"
  },
  {
    "code" : "2828",
    "display" : "VALEWAQA"
  },
  {
    "code" : "3932",
    "display" : "VALEWAQA"
  },
  {
    "code" : "4947",
    "display" : "VALEWAQA"
  },
  {
    "code" : "5557",
    "display" : "VALEWAQA"
  },
  {
    "code" : "5598",
    "display" : "VALEWAQA"
  },
  {
    "code" : "7019",
    "display" : "VALEWATU"
  },
  {
    "code" : "7484",
    "display" : "VALEWATU"
  },
  {
    "code" : "10454",
    "display" : "VALIKI"
  },
  {
    "code" : "6226",
    "display" : "VALIYACA"
  },
  {
    "code" : "4288",
    "display" : "VALOLO"
  },
  {
    "code" : "3035",
    "display" : "VANIVANIYAE"
  },
  {
    "code" : "2900",
    "display" : "VANUA"
  },
  {
    "code" : "5734",
    "display" : "VANUABALAVU"
  },
  {
    "code" : "10966",
    "display" : "VANUABUCA"
  },
  {
    "code" : "7636",
    "display" : "VANUACA"
  },
  {
    "code" : "7875",
    "display" : "VANUACA"
  },
  {
    "code" : "8051",
    "display" : "VANUACA"
  },
  {
    "code" : "10466",
    "display" : "VANUAKULA"
  },
  {
    "code" : "1061",
    "display" : "VANUAKULA"
  },
  {
    "code" : "1149",
    "display" : "VANUAKULA"
  },
  {
    "code" : "7829",
    "display" : "VANUAKULA"
  },
  {
    "code" : "12767",
    "display" : "VANUALEVU"
  },
  {
    "code" : "390",
    "display" : "VANUALEVU"
  },
  {
    "code" : "3525",
    "display" : "VANUASEVA"
  },
  {
    "code" : "5275",
    "display" : "VANUASO"
  },
  {
    "code" : "2415",
    "display" : "VANUATABU"
  },
  {
    "code" : "2546",
    "display" : "VANUATABU"
  },
  {
    "code" : "2567",
    "display" : "VANUAUMI"
  },
  {
    "code" : "4354",
    "display" : "VANUAVATU"
  },
  {
    "code" : "7102",
    "display" : "VANUAVATU"
  },
  {
    "code" : "613",
    "display" : "VANUAVOU"
  },
  {
    "code" : "6354",
    "display" : "VANUAVOU"
  },
  {
    "code" : "7547",
    "display" : "VANUAYALI"
  },
  {
    "code" : "6532",
    "display" : "VAONA"
  },
  {
    "code" : "3382",
    "display" : "VAQELE"
  },
  {
    "code" : "2292",
    "display" : "VARAKUI"
  },
  {
    "code" : "4496",
    "display" : "VARO"
  },
  {
    "code" : "4716",
    "display" : "VARO"
  },
  {
    "code" : "6073",
    "display" : "VASUA"
  },
  {
    "code" : "12395",
    "display" : "VASUKIVUGALEI"
  },
  {
    "code" : "11007",
    "display" : "VATAIKEDE"
  },
  {
    "code" : "7826",
    "display" : "VATAKESA"
  },
  {
    "code" : "8685",
    "display" : "VATANISA"
  },
  {
    "code" : "109",
    "display" : "VATANITAWAKE"
  },
  {
    "code" : "16",
    "display" : "VATANITAWAKE"
  },
  {
    "code" : "11026",
    "display" : "VATAVATA"
  },
  {
    "code" : "988",
    "display" : "VATIA"
  },
  {
    "code" : "7169",
    "display" : "VATIRI"
  },
  {
    "code" : "12253",
    "display" : "VATOA"
  },
  {
    "code" : "1254",
    "display" : "VATOA"
  },
  {
    "code" : "5200",
    "display" : "VATOA"
  },
  {
    "code" : "6144",
    "display" : "VATOA"
  },
  {
    "code" : "6508",
    "display" : "VATOA"
  },
  {
    "code" : "8604",
    "display" : "VATOALALAI"
  },
  {
    "code" : "5714",
    "display" : "VATOWAITOGA"
  },
  {
    "code" : "10144",
    "display" : "VATU"
  },
  {
    "code" : "11865",
    "display" : "VATU"
  },
  {
    "code" : "4526",
    "display" : "VATU"
  },
  {
    "code" : "67",
    "display" : "VATU"
  },
  {
    "code" : "8649",
    "display" : "VATU"
  },
  {
    "code" : "9006",
    "display" : "VATU"
  },
  {
    "code" : "9068",
    "display" : "VATU"
  },
  {
    "code" : "9654",
    "display" : "VATU"
  },
  {
    "code" : "11266",
    "display" : "VATUBA"
  },
  {
    "code" : "7656",
    "display" : "VATUBA"
  },
  {
    "code" : "7901",
    "display" : "VATUBA"
  },
  {
    "code" : "2050",
    "display" : "VATUBALAVU"
  },
  {
    "code" : "2659",
    "display" : "VATUBALAVU"
  },
  {
    "code" : "486",
    "display" : "VATUBALAVU"
  },
  {
    "code" : "5123",
    "display" : "VATUBALAVU"
  },
  {
    "code" : "7252",
    "display" : "VATUBALAVU"
  },
  {
    "code" : "123",
    "display" : "VATUBETO"
  },
  {
    "code" : "2446",
    "display" : "VATUBILI"
  },
  {
    "code" : "3179",
    "display" : "VATUBURU"
  },
  {
    "code" : "11191",
    "display" : "VATUCOU"
  },
  {
    "code" : "1492",
    "display" : "VATUCOU"
  },
  {
    "code" : "1499",
    "display" : "VATUCOU"
  },
  {
    "code" : "7627",
    "display" : "VATUCOU"
  },
  {
    "code" : "6737",
    "display" : "VATUDADAVA"
  },
  {
    "code" : "8683",
    "display" : "VATUDAKA"
  },
  {
    "code" : "2321",
    "display" : "VATUDAMU"
  },
  {
    "code" : "2532",
    "display" : "VATUDAMU"
  },
  {
    "code" : "2973",
    "display" : "VATUDAMU"
  },
  {
    "code" : "7931",
    "display" : "VATUDAMU"
  },
  {
    "code" : "9760",
    "display" : "VATUDAMU"
  },
  {
    "code" : "12886",
    "display" : "VATUDAMU(EXTINCT)"
  },
  {
    "code" : "4102",
    "display" : "VATUDARA"
  },
  {
    "code" : "11153",
    "display" : "VATUDAVUTU"
  },
  {
    "code" : "12865",
    "display" : "VATUDI"
  },
  {
    "code" : "10602",
    "display" : "VATUDIO"
  },
  {
    "code" : "1435",
    "display" : "VATUDIO"
  },
  {
    "code" : "4358",
    "display" : "VATUDIODIO"
  },
  {
    "code" : "2564",
    "display" : "VATUDRAVU"
  },
  {
    "code" : "2332",
    "display" : "VATUDRIGITA"
  },
  {
    "code" : "2143",
    "display" : "VATUDRIKA"
  },
  {
    "code" : "10810",
    "display" : "VATUDUA"
  },
  {
    "code" : "3918",
    "display" : "VATUDUA"
  },
  {
    "code" : "5563",
    "display" : "VATUDUGU"
  },
  {
    "code" : "11184",
    "display" : "VATUEBA"
  },
  {
    "code" : "3161",
    "display" : "VATUGASAU"
  },
  {
    "code" : "6399",
    "display" : "VATUGILO"
  },
  {
    "code" : "2574",
    "display" : "VATUI"
  },
  {
    "code" : "5376",
    "display" : "VATUI"
  },
  {
    "code" : "5516",
    "display" : "VATUI"
  },
  {
    "code" : "3202",
    "display" : "VATUILOLO"
  },
  {
    "code" : "8904",
    "display" : "VATUKACA"
  },
  {
    "code" : "6049",
    "display" : "VATUKAISIA"
  },
  {
    "code" : "10051",
    "display" : "VATUKALO"
  },
  {
    "code" : "2287",
    "display" : "VATUKALO"
  },
  {
    "code" : "12898",
    "display" : "VATUKALOKO"
  },
  {
    "code" : "9422",
    "display" : "VATUKALOKO"
  },
  {
    "code" : "6932",
    "display" : "VATUKALUVIA"
  },
  {
    "code" : "442",
    "display" : "VATUKARASA"
  },
  {
    "code" : "1542",
    "display" : "VATUKAROKARO"
  },
  {
    "code" : "5958",
    "display" : "VATUKASALA"
  },
  {
    "code" : "10480",
    "display" : "VATUKATA"
  },
  {
    "code" : "4473",
    "display" : "VATUKATIA"
  },
  {
    "code" : "2379",
    "display" : "VATUKAU"
  },
  {
    "code" : "683",
    "display" : "VATUKEA"
  },
  {
    "code" : "2934",
    "display" : "VATUKEDREKEDRE"
  },
  {
    "code" : "7070",
    "display" : "VATUKETEI"
  },
  {
    "code" : "10038",
    "display" : "VATUKIA"
  },
  {
    "code" : "2573",
    "display" : "VATUKILI"
  },
  {
    "code" : "6646",
    "display" : "VATUKINI"
  },
  {
    "code" : "10205",
    "display" : "VATUKORO"
  },
  {
    "code" : "829",
    "display" : "VATUKORO"
  },
  {
    "code" : "9419",
    "display" : "VATUKUBU"
  },
  {
    "code" : "8993",
    "display" : "VATULABATI"
  },
  {
    "code" : "2303",
    "display" : "VATULALAKEYA"
  },
  {
    "code" : "3092",
    "display" : "VATULAWA"
  },
  {
    "code" : "5976",
    "display" : "VATULAWA"
  },
  {
    "code" : "7582",
    "display" : "VATULAWA"
  },
  {
    "code" : "10145",
    "display" : "VATULAWALAWA"
  },
  {
    "code" : "7175",
    "display" : "VATULAWALAWA"
  },
  {
    "code" : "9477",
    "display" : "VATULAWALAWA"
  },
  {
    "code" : "6914",
    "display" : "VATULEBA"
  },
  {
    "code" : "9337",
    "display" : "VATULEBA"
  },
  {
    "code" : "10024",
    "display" : "VATULELE"
  },
  {
    "code" : "12309",
    "display" : "VATULELE"
  },
  {
    "code" : "8655",
    "display" : "VATULELEITOGA"
  },
  {
    "code" : "6436",
    "display" : "VATULI"
  },
  {
    "code" : "4929",
    "display" : "VATULILIWAQA"
  },
  {
    "code" : "1647",
    "display" : "VATULIMALIMA"
  },
  {
    "code" : "10005",
    "display" : "VATULITIA"
  },
  {
    "code" : "5887",
    "display" : "VATULOALOA"
  },
  {
    "code" : "2772",
    "display" : "VATULOBE"
  },
  {
    "code" : "2403",
    "display" : "VATULOGATA"
  },
  {
    "code" : "1363",
    "display" : "VATULUTU"
  },
  {
    "code" : "1377",
    "display" : "VATULUTU"
  },
  {
    "code" : "1382",
    "display" : "VATULUTU"
  },
  {
    "code" : "1387",
    "display" : "VATULUTU"
  },
  {
    "code" : "3667",
    "display" : "VATULUTU"
  },
  {
    "code" : "4213",
    "display" : "VATULUTU"
  },
  {
    "code" : "6258",
    "display" : "VATULUVEA"
  },
  {
    "code" : "949",
    "display" : "VATUMA"
  },
  {
    "code" : "2458",
    "display" : "VATUMABU"
  },
  {
    "code" : "6426",
    "display" : "VATUMAKADRE"
  },
  {
    "code" : "8514",
    "display" : "VATUMAKURU"
  },
  {
    "code" : "2832",
    "display" : "VATUMATAU"
  },
  {
    "code" : "1994",
    "display" : "VATUMOIMOI"
  },
  {
    "code" : "2389",
    "display" : "VATUMULO"
  },
  {
    "code" : "1220",
    "display" : "VATUNADRIMU"
  },
  {
    "code" : "2028",
    "display" : "VATUNAIO"
  },
  {
    "code" : "8227",
    "display" : "VATUNAVULA"
  },
  {
    "code" : "12641",
    "display" : "VATUNI"
  },
  {
    "code" : "5176",
    "display" : "VATUNI"
  },
  {
    "code" : "6403",
    "display" : "VATUNIBALABALA"
  },
  {
    "code" : "156",
    "display" : "VATUNIBO"
  },
  {
    "code" : "1657",
    "display" : "VATUNIIKA"
  },
  {
    "code" : "1744",
    "display" : "VATUNIMARAVU"
  },
  {
    "code" : "9099",
    "display" : "VATUNIMARAVU"
  },
  {
    "code" : "6697",
    "display" : "VATUNISITO"
  },
  {
    "code" : "2533",
    "display" : "VATUNISUCUVE"
  },
  {
    "code" : "5550",
    "display" : "VATUNITEI"
  },
  {
    "code" : "9762",
    "display" : "VATUNIVAIVAI"
  },
  {
    "code" : "9136",
    "display" : "VATUNIVITOLO"
  },
  {
    "code" : "11185",
    "display" : "VATUNORA"
  },
  {
    "code" : "11534",
    "display" : "VATUOSO"
  },
  {
    "code" : "7839",
    "display" : "VATURAKAWA"
  },
  {
    "code" : "817",
    "display" : "VATURAVI"
  },
  {
    "code" : "10822",
    "display" : "VATURAVITA"
  },
  {
    "code" : "2739",
    "display" : "VATURAVITA"
  },
  {
    "code" : "9809",
    "display" : "VATURAVUA"
  },
  {
    "code" : "9793",
    "display" : "VATUROKACA"
  },
  {
    "code" : "5359",
    "display" : "VATUROKO"
  },
  {
    "code" : "1658",
    "display" : "VATURORO"
  },
  {
    "code" : "2482",
    "display" : "VATUROVA"
  },
  {
    "code" : "6444",
    "display" : "VATUROVA"
  },
  {
    "code" : "10318",
    "display" : "VATURUA"
  },
  {
    "code" : "10322",
    "display" : "VATURUA"
  },
  {
    "code" : "2819",
    "display" : "VATURUA"
  },
  {
    "code" : "8250",
    "display" : "VATURUA"
  },
  {
    "code" : "8970",
    "display" : "VATURUA"
  },
  {
    "code" : "9818",
    "display" : "VATURUA"
  },
  {
    "code" : "9867",
    "display" : "VATURUA"
  },
  {
    "code" : "1045",
    "display" : "VATUSAVU"
  },
  {
    "code" : "9071",
    "display" : "VATUSEKE"
  },
  {
    "code" : "12605",
    "display" : "VATUSESE"
  },
  {
    "code" : "6023",
    "display" : "VATUSOMI"
  },
  {
    "code" : "6115",
    "display" : "VATUSOMI"
  },
  {
    "code" : "7017",
    "display" : "VATUTABU"
  },
  {
    "code" : "9697",
    "display" : "VATUTAGITAGI"
  },
  {
    "code" : "8283",
    "display" : "VATUTAMATA"
  },
  {
    "code" : "3181",
    "display" : "VATUTAVA"
  },
  {
    "code" : "2064",
    "display" : "VATUTAYA"
  },
  {
    "code" : "7855",
    "display" : "VATUTEA"
  },
  {
    "code" : "5055",
    "display" : "VATUTEI"
  },
  {
    "code" : "6041",
    "display" : "VATUTOKA"
  },
  {
    "code" : "6685",
    "display" : "VATUTOLU"
  },
  {
    "code" : "2306",
    "display" : "VATUTOQI"
  },
  {
    "code" : "4274",
    "display" : "VATUTUVA"
  },
  {
    "code" : "5023",
    "display" : "VATUTUVA"
  },
  {
    "code" : "9012",
    "display" : "VATUURAURA"
  },
  {
    "code" : "9021",
    "display" : "VATUURAURA"
  },
  {
    "code" : "5165",
    "display" : "VATUVADA"
  },
  {
    "code" : "6278",
    "display" : "VATUVAGANIA"
  },
  {
    "code" : "6666",
    "display" : "VATUVANA"
  },
  {
    "code" : "4399",
    "display" : "VATUVARA"
  },
  {
    "code" : "902",
    "display" : "VATUVATULEVU"
  },
  {
    "code" : "4762",
    "display" : "VATUVEITOKAI"
  },
  {
    "code" : "4257",
    "display" : "VATUVIA"
  },
  {
    "code" : "8256",
    "display" : "VATUVILA"
  },
  {
    "code" : "5787",
    "display" : "VATUVIRIKA"
  },
  {
    "code" : "5043",
    "display" : "VATUVITI"
  },
  {
    "code" : "2820",
    "display" : "VATUVOCETAKI"
  },
  {
    "code" : "10048",
    "display" : "VATUVODO"
  },
  {
    "code" : "10225",
    "display" : "VATUVODO"
  },
  {
    "code" : "10289",
    "display" : "VATUVODO"
  },
  {
    "code" : "2448",
    "display" : "VATUVODO"
  },
  {
    "code" : "9108",
    "display" : "VATUVOKA"
  },
  {
    "code" : "9196",
    "display" : "VATUVOKA"
  },
  {
    "code" : "9696",
    "display" : "VATUVONU"
  },
  {
    "code" : "1260",
    "display" : "VATUVULA"
  },
  {
    "code" : "12825",
    "display" : "VATUVULA"
  },
  {
    "code" : "6094",
    "display" : "VATUVULA"
  },
  {
    "code" : "6411",
    "display" : "VATUVULA"
  },
  {
    "code" : "7773",
    "display" : "VATUVULA"
  },
  {
    "code" : "7975",
    "display" : "VATUVULA"
  },
  {
    "code" : "8072",
    "display" : "VATUVULA"
  },
  {
    "code" : "8085",
    "display" : "VATUVULA"
  },
  {
    "code" : "9057",
    "display" : "VATUVULA"
  },
  {
    "code" : "9086",
    "display" : "VATUVULA"
  },
  {
    "code" : "9109",
    "display" : "VATUVULA"
  },
  {
    "code" : "9600",
    "display" : "VATUVULA"
  },
  {
    "code" : "9724",
    "display" : "VATUVULA"
  },
  {
    "code" : "6113",
    "display" : "VATUVURE"
  },
  {
    "code" : "5934",
    "display" : "VATUWA"
  },
  {
    "code" : "2524",
    "display" : "VATUWALE"
  },
  {
    "code" : "3977",
    "display" : "VATUWAQA"
  },
  {
    "code" : "5650",
    "display" : "VATUWAQA"
  },
  {
    "code" : "3175",
    "display" : "VATUWAVIVI"
  },
  {
    "code" : "2182",
    "display" : "VATUWIRI"
  },
  {
    "code" : "9112",
    "display" : "VATUYACAWA"
  },
  {
    "code" : "9204",
    "display" : "VATUYACAWA"
  },
  {
    "code" : "9576",
    "display" : "VATUYACAWA"
  },
  {
    "code" : "11154",
    "display" : "VATUYAQONA"
  },
  {
    "code" : "10411",
    "display" : "VAUANIMABA"
  },
  {
    "code" : "3559",
    "display" : "VAUAVA"
  },
  {
    "code" : "3409",
    "display" : "VAUNUICAKE"
  },
  {
    "code" : "3410",
    "display" : "VAUNUIRA"
  },
  {
    "code" : "199",
    "display" : "VAVALAGI"
  },
  {
    "code" : "81",
    "display" : "VAVALAGI"
  },
  {
    "code" : "7845",
    "display" : "VAVAROVA"
  },
  {
    "code" : "10980",
    "display" : "VAWA"
  },
  {
    "code" : "9066",
    "display" : "VAWA"
  },
  {
    "code" : "10729",
    "display" : "VAYAWA"
  },
  {
    "code" : "10740",
    "display" : "VAYAWA"
  },
  {
    "code" : "12109",
    "display" : "VCUCI"
  },
  {
    "code" : "10644",
    "display" : "VEIBITU"
  },
  {
    "code" : "5681",
    "display" : "VEIBITU"
  },
  {
    "code" : "11780",
    "display" : "VEIBORETE"
  },
  {
    "code" : "7459",
    "display" : "VEICALOA"
  },
  {
    "code" : "12143",
    "display" : "VEIDOGO"
  },
  {
    "code" : "791",
    "display" : "VEIDRADRA"
  },
  {
    "code" : "5477",
    "display" : "VEIGASAU"
  },
  {
    "code" : "4098",
    "display" : "VEIJIAGO"
  },
  {
    "code" : "12561",
    "display" : "VEIKAU"
  },
  {
    "code" : "12733",
    "display" : "VEIKAU"
  },
  {
    "code" : "7678",
    "display" : "VEIKAU"
  },
  {
    "code" : "7570",
    "display" : "VEIKOKA"
  },
  {
    "code" : "10760",
    "display" : "VEIKULUVA"
  },
  {
    "code" : "1727",
    "display" : "VEIKURAKURA"
  },
  {
    "code" : "1903",
    "display" : "VEIKURAKURA"
  },
  {
    "code" : "7861",
    "display" : "VEILETIYAKI"
  },
  {
    "code" : "3725",
    "display" : "VEILIALIA"
  },
  {
    "code" : "10300",
    "display" : "VEILOCI"
  },
  {
    "code" : "12280",
    "display" : "VEILUKULAYA"
  },
  {
    "code" : "12106",
    "display" : "VEINIU"
  },
  {
    "code" : "2254",
    "display" : "VEINIU"
  },
  {
    "code" : "5201",
    "display" : "VEINIU"
  },
  {
    "code" : "5525",
    "display" : "VEINIULELEKA"
  },
  {
    "code" : "6350",
    "display" : "VEINIUNIU"
  },
  {
    "code" : "12588",
    "display" : "VEINUQA"
  },
  {
    "code" : "6122",
    "display" : "VEISERERUA"
  },
  {
    "code" : "9991",
    "display" : "VEITALA"
  },
  {
    "code" : "11283",
    "display" : "VEITIRI"
  },
  {
    "code" : "11313",
    "display" : "VEITIRI"
  },
  {
    "code" : "5373",
    "display" : "VEITIRI"
  },
  {
    "code" : "6141",
    "display" : "VEITUATUA"
  },
  {
    "code" : "3219",
    "display" : "VEITURU"
  },
  {
    "code" : "10777",
    "display" : "VEIUCI"
  },
  {
    "code" : "10167",
    "display" : "VEIVATU"
  },
  {
    "code" : "10213",
    "display" : "VEIVATU"
  },
  {
    "code" : "830",
    "display" : "VEIVATU"
  },
  {
    "code" : "4896",
    "display" : "VEIVAU"
  },
  {
    "code" : "5374",
    "display" : "VEIVESI"
  },
  {
    "code" : "5751",
    "display" : "VEIVUDI"
  },
  {
    "code" : "10905",
    "display" : "VEIVUTUVUTU"
  },
  {
    "code" : "4491",
    "display" : "VENUMU"
  },
  {
    "code" : "2079",
    "display" : "VERATA"
  },
  {
    "code" : "3312",
    "display" : "VERATA"
  },
  {
    "code" : "3319",
    "display" : "VERATA"
  },
  {
    "code" : "3542",
    "display" : "VERATA"
  },
  {
    "code" : "3696",
    "display" : "VERATA"
  },
  {
    "code" : "3776",
    "display" : "VERATA"
  },
  {
    "code" : "3837",
    "display" : "VERATA"
  },
  {
    "code" : "4309",
    "display" : "VERATA"
  },
  {
    "code" : "4852",
    "display" : "VERATA"
  },
  {
    "code" : "5309",
    "display" : "VERATA"
  },
  {
    "code" : "6712",
    "display" : "VERATA"
  },
  {
    "code" : "7831",
    "display" : "VERATA"
  },
  {
    "code" : "3305",
    "display" : "VERATALAILAI"
  },
  {
    "code" : "3302",
    "display" : "VERATALEVU"
  },
  {
    "code" : "969",
    "display" : "VERAULO"
  },
  {
    "code" : "8730",
    "display" : "VEREKOLI"
  },
  {
    "code" : "1094",
    "display" : "VERUKU"
  },
  {
    "code" : "10598",
    "display" : "VESI"
  },
  {
    "code" : "11441",
    "display" : "VESI"
  },
  {
    "code" : "3609",
    "display" : "VESI"
  },
  {
    "code" : "2147",
    "display" : "VESIKANA"
  },
  {
    "code" : "6963",
    "display" : "VETAWA"
  },
  {
    "code" : "7800",
    "display" : "VETAWA"
  },
  {
    "code" : "3243",
    "display" : "VEYAU"
  },
  {
    "code" : "6332",
    "display" : "VEYAU"
  },
  {
    "code" : "6699",
    "display" : "VIAIKAWA"
  },
  {
    "code" : "2702",
    "display" : "VIANI"
  },
  {
    "code" : "2623",
    "display" : "VICELEYA"
  },
  {
    "code" : "9806",
    "display" : "VICO"
  },
  {
    "code" : "8724",
    "display" : "VICOVAKI"
  },
  {
    "code" : "2238",
    "display" : "VIDAWA"
  },
  {
    "code" : "955",
    "display" : "VIDIGI"
  },
  {
    "code" : "6091",
    "display" : "VIKARO"
  },
  {
    "code" : "2538",
    "display" : "VIKATA"
  },
  {
    "code" : "2510",
    "display" : "VIKINI"
  },
  {
    "code" : "2911",
    "display" : "VILACA"
  },
  {
    "code" : "8223",
    "display" : "VILAGOLAGO"
  },
  {
    "code" : "2917",
    "display" : "VILALI"
  },
  {
    "code" : "572",
    "display" : "VILANAREBA"
  },
  {
    "code" : "2885",
    "display" : "VILASE"
  },
  {
    "code" : "6159",
    "display" : "VILASE"
  },
  {
    "code" : "962",
    "display" : "VILE"
  },
  {
    "code" : "971",
    "display" : "VILE"
  },
  {
    "code" : "4970",
    "display" : "VILOCO"
  },
  {
    "code" : "3610",
    "display" : "VILOTUMA"
  },
  {
    "code" : "3440",
    "display" : "VINENEYAKU"
  },
  {
    "code" : "8764",
    "display" : "VINIUNIU"
  },
  {
    "code" : "3703",
    "display" : "VIQA"
  },
  {
    "code" : "823",
    "display" : "VIRARA"
  },
  {
    "code" : "4302",
    "display" : "VIRIA"
  },
  {
    "code" : "7354",
    "display" : "VIRIA"
  },
  {
    "code" : "7396",
    "display" : "VIRIA"
  },
  {
    "code" : "7506",
    "display" : "VIRIA"
  },
  {
    "code" : "387",
    "display" : "VIRIBALE"
  },
  {
    "code" : "6667",
    "display" : "VIRIVIRI"
  },
  {
    "code" : "2626",
    "display" : "VISA"
  },
  {
    "code" : "6763",
    "display" : "VISABUKA"
  },
  {
    "code" : "6089",
    "display" : "VISAILELE"
  },
  {
    "code" : "4825",
    "display" : "VISALA"
  },
  {
    "code" : "2649",
    "display" : "VISAVULU"
  },
  {
    "code" : "2553",
    "display" : "VISEYA"
  },
  {
    "code" : "8852",
    "display" : "VISI"
  },
  {
    "code" : "4536",
    "display" : "VISIKANA"
  },
  {
    "code" : "4915",
    "display" : "VISIKANA"
  },
  {
    "code" : "5172",
    "display" : "VISIKANA"
  },
  {
    "code" : "10766",
    "display" : "VISINU"
  },
  {
    "code" : "10792",
    "display" : "VISINU"
  },
  {
    "code" : "2877",
    "display" : "VISORE"
  },
  {
    "code" : "2137",
    "display" : "VISOU"
  },
  {
    "code" : "165",
    "display" : "VITA"
  },
  {
    "code" : "6627",
    "display" : "VITADRA"
  },
  {
    "code" : "568",
    "display" : "VITALA"
  },
  {
    "code" : "7729",
    "display" : "VITALA"
  },
  {
    "code" : "9823",
    "display" : "VITALA"
  },
  {
    "code" : "4568",
    "display" : "VITALATALA"
  },
  {
    "code" : "187",
    "display" : "VITAVA"
  },
  {
    "code" : "10302",
    "display" : "VITI"
  },
  {
    "code" : "975",
    "display" : "VITI"
  },
  {
    "code" : "6191",
    "display" : "VITINA"
  },
  {
    "code" : "1138",
    "display" : "VITOGO"
  },
  {
    "code" : "1146",
    "display" : "VITOGO"
  },
  {
    "code" : "11746",
    "display" : "VIUCIKULA"
  },
  {
    "code" : "10772",
    "display" : "VIVAU"
  },
  {
    "code" : "11303",
    "display" : "VIVAU"
  },
  {
    "code" : "8238",
    "display" : "VIVUGA"
  },
  {
    "code" : "11489",
    "display" : "VIWA"
  },
  {
    "code" : "150",
    "display" : "VIWA"
  },
  {
    "code" : "9767",
    "display" : "VIWA"
  },
  {
    "code" : "6700",
    "display" : "VIYA"
  },
  {
    "code" : "777",
    "display" : "VIYAGOIRATU"
  },
  {
    "code" : "778",
    "display" : "VIYAGONISAU"
  },
  {
    "code" : "3851",
    "display" : "VIYALAVI"
  },
  {
    "code" : "11118",
    "display" : "VOCAKAU"
  },
  {
    "code" : "9499",
    "display" : "VOCE"
  },
  {
    "code" : "11424",
    "display" : "VODA"
  },
  {
    "code" : "10958",
    "display" : "VODAVUI"
  },
  {
    "code" : "617",
    "display" : "VODAWA"
  },
  {
    "code" : "3570",
    "display" : "VODOKANA"
  },
  {
    "code" : "649",
    "display" : "VODRISI"
  },
  {
    "code" : "3234",
    "display" : "VOLA"
  },
  {
    "code" : "8855",
    "display" : "VOLA"
  },
  {
    "code" : "9091",
    "display" : "VOLACA"
  },
  {
    "code" : "11293",
    "display" : "VOLASA"
  },
  {
    "code" : "10575",
    "display" : "VOLEYA"
  },
  {
    "code" : "10687",
    "display" : "VOLEYA(YAV.VEYAU)"
  },
  {
    "code" : "1402",
    "display" : "VOLITI"
  },
  {
    "code" : "1619",
    "display" : "VOLITILAU"
  },
  {
    "code" : "2992",
    "display" : "VOLITIQAQA"
  },
  {
    "code" : "10091",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "10096",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "11281",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "12555",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "2084",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "2680",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "2824",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "3019",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "5879",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "8925",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "9332",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "9354",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "9416",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "9456",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "9968",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "2703",
    "display" : "VOLIVOLI(KAI MAKOGAI)"
  },
  {
    "code" : "3276",
    "display" : "VOLOYA"
  },
  {
    "code" : "8242",
    "display" : "VOMO"
  },
  {
    "code" : "8396",
    "display" : "VONOKULA"
  },
  {
    "code" : "8105",
    "display" : "VONOLEVU"
  },
  {
    "code" : "10719",
    "display" : "VONOWAI"
  },
  {
    "code" : "9922",
    "display" : "VORA"
  },
  {
    "code" : "10049",
    "display" : "VOSA"
  },
  {
    "code" : "5724",
    "display" : "VOSACIRI"
  },
  {
    "code" : "5553",
    "display" : "VOSAICAVA"
  },
  {
    "code" : "8593",
    "display" : "VOSAILAGI"
  },
  {
    "code" : "9087",
    "display" : "VOSAMARAVU"
  },
  {
    "code" : "7090",
    "display" : "VOSAMATA"
  },
  {
    "code" : "5725",
    "display" : "VOSARAMASI"
  },
  {
    "code" : "12519",
    "display" : "VOSARAVUNIBAU"
  },
  {
    "code" : "12324",
    "display" : "VOSAROKACIKACI"
  },
  {
    "code" : "5667",
    "display" : "VOSATABUTABU"
  },
  {
    "code" : "5720",
    "display" : "VOSATABUTABU"
  },
  {
    "code" : "5716",
    "display" : "VOSATUIRARA"
  },
  {
    "code" : "11550",
    "display" : "VOSATUNIDAU"
  },
  {
    "code" : "4932",
    "display" : "VOTAVOTA"
  },
  {
    "code" : "1030",
    "display" : "VOTUA"
  },
  {
    "code" : "10334",
    "display" : "VOTUA"
  },
  {
    "code" : "5820",
    "display" : "VOTUA"
  },
  {
    "code" : "810",
    "display" : "VOTUA"
  },
  {
    "code" : "8229",
    "display" : "VOTUA"
  },
  {
    "code" : "9695",
    "display" : "VOTUA"
  },
  {
    "code" : "2927",
    "display" : "VOTUNA"
  },
  {
    "code" : "2521",
    "display" : "VOTUVOTU"
  },
  {
    "code" : "3226",
    "display" : "VOVOWAI"
  },
  {
    "code" : "2699",
    "display" : "VSUNISAWANA"
  },
  {
    "code" : "6400",
    "display" : "VUABILO"
  },
  {
    "code" : "3005",
    "display" : "VUADOMO"
  },
  {
    "code" : "11103",
    "display" : "VUAI"
  },
  {
    "code" : "6432",
    "display" : "VUAMATOKA"
  },
  {
    "code" : "5728",
    "display" : "VUANIBAU"
  },
  {
    "code" : "12732",
    "display" : "VUANIBAWA"
  },
  {
    "code" : "10476",
    "display" : "VUANIBORO"
  },
  {
    "code" : "12677",
    "display" : "VUANIBORO"
  },
  {
    "code" : "9172",
    "display" : "VUANIBULI (KAI SAIVOU)"
  },
  {
    "code" : "6653",
    "display" : "VUANICAU"
  },
  {
    "code" : "6854",
    "display" : "VUANIDAKUA"
  },
  {
    "code" : "11952",
    "display" : "VUANIIVI"
  },
  {
    "code" : "9661",
    "display" : "VUANIKALU"
  },
  {
    "code" : "6807",
    "display" : "VUANILEBA"
  },
  {
    "code" : "10397",
    "display" : "VUANIMABA"
  },
  {
    "code" : "10523",
    "display" : "VUANIMABA"
  },
  {
    "code" : "2187",
    "display" : "VUANIMAKITA"
  },
  {
    "code" : "4391",
    "display" : "VUANIMOLI"
  },
  {
    "code" : "3545",
    "display" : "VUANINIU"
  },
  {
    "code" : "10901",
    "display" : "VUANISAQIWA"
  },
  {
    "code" : "4185",
    "display" : "VUANISEA"
  },
  {
    "code" : "11141",
    "display" : "VUANITAVOLA"
  },
  {
    "code" : "11707",
    "display" : "VUANITAVOLA"
  },
  {
    "code" : "12582",
    "display" : "VUANITAVOLA"
  },
  {
    "code" : "3431",
    "display" : "VUANITOGO"
  },
  {
    "code" : "3825",
    "display" : "VUANITOGO"
  },
  {
    "code" : "11522",
    "display" : "VUANIVAIVAI"
  },
  {
    "code" : "2211",
    "display" : "VUANIVONO"
  },
  {
    "code" : "11609",
    "display" : "VUANIVUTU"
  },
  {
    "code" : "11618",
    "display" : "VUANIVUTU"
  },
  {
    "code" : "6244",
    "display" : "VUASEA"
  },
  {
    "code" : "10614",
    "display" : "VUCI"
  },
  {
    "code" : "1242",
    "display" : "VUCI"
  },
  {
    "code" : "1645",
    "display" : "VUCI"
  },
  {
    "code" : "3235",
    "display" : "VUCI"
  },
  {
    "code" : "3404",
    "display" : "VUCI"
  },
  {
    "code" : "4956",
    "display" : "VUCI"
  },
  {
    "code" : "10508",
    "display" : "VUCIBOUMA"
  },
  {
    "code" : "4660",
    "display" : "VUCILEVU"
  },
  {
    "code" : "4967",
    "display" : "VUCILEVU"
  },
  {
    "code" : "9444",
    "display" : "VUCILEVU"
  },
  {
    "code" : "9884",
    "display" : "VUCILEVU"
  },
  {
    "code" : "2667",
    "display" : "VUCIMACA"
  },
  {
    "code" : "1634",
    "display" : "VUCIMACAMACA"
  },
  {
    "code" : "10710",
    "display" : "VUGADELE"
  },
  {
    "code" : "1183",
    "display" : "VUGADRA"
  },
  {
    "code" : "11670",
    "display" : "VUGALA"
  },
  {
    "code" : "5184",
    "display" : "VUGALA"
  },
  {
    "code" : "8995",
    "display" : "VUGALA"
  },
  {
    "code" : "2488",
    "display" : "VUILOA"
  },
  {
    "code" : "2498",
    "display" : "VUINADI"
  },
  {
    "code" : "6428",
    "display" : "VUINAMATA"
  },
  {
    "code" : "6025",
    "display" : "VUINAQALATU"
  },
  {
    "code" : "4064",
    "display" : "VUINAYAU"
  },
  {
    "code" : "2489",
    "display" : "VUINUBU"
  },
  {
    "code" : "2312",
    "display" : "VUIROKOWIRI"
  },
  {
    "code" : "7532",
    "display" : "VUISIGA"
  },
  {
    "code" : "7183",
    "display" : "VUIVAU"
  },
  {
    "code" : "6686",
    "display" : "VUIYAKANA"
  },
  {
    "code" : "5912",
    "display" : "VUIYALAVA"
  },
  {
    "code" : "5823",
    "display" : "VUKA"
  },
  {
    "code" : "3644",
    "display" : "VUKAVU"
  },
  {
    "code" : "1716",
    "display" : "VUKEVUKE"
  },
  {
    "code" : "1892",
    "display" : "VUKEVUKE"
  },
  {
    "code" : "10458",
    "display" : "VUKINAVANUA"
  },
  {
    "code" : "5058",
    "display" : "VUKU"
  },
  {
    "code" : "5579",
    "display" : "VUKU"
  },
  {
    "code" : "5671",
    "display" : "VUKU"
  },
  {
    "code" : "3670",
    "display" : "VULA"
  },
  {
    "code" : "11059",
    "display" : "VULAGA"
  },
  {
    "code" : "10067",
    "display" : "VULAGI"
  },
  {
    "code" : "11689",
    "display" : "VULAVULA"
  },
  {
    "code" : "12094",
    "display" : "VULAWA"
  },
  {
    "code" : "7085",
    "display" : "VULEA"
  },
  {
    "code" : "11364",
    "display" : "VULEBA"
  },
  {
    "code" : "12095",
    "display" : "VULEBA"
  },
  {
    "code" : "12943",
    "display" : "VULI"
  },
  {
    "code" : "6456",
    "display" : "VULINAVONU"
  },
  {
    "code" : "6533",
    "display" : "VULOVI"
  },
  {
    "code" : "6280",
    "display" : "VULUVULUDABALA"
  },
  {
    "code" : "5445",
    "display" : "VUMA"
  },
  {
    "code" : "10645",
    "display" : "VUNA"
  },
  {
    "code" : "10874",
    "display" : "VUNA"
  },
  {
    "code" : "408",
    "display" : "VUNA"
  },
  {
    "code" : "268",
    "display" : "VUNABAKA"
  },
  {
    "code" : "8348",
    "display" : "VUNABAKA"
  },
  {
    "code" : "8518",
    "display" : "VUNABAKA"
  },
  {
    "code" : "8690",
    "display" : "VUNABAKA"
  },
  {
    "code" : "8813",
    "display" : "VUNABAKA"
  },
  {
    "code" : "527",
    "display" : "VUNABOBOI"
  },
  {
    "code" : "1233",
    "display" : "VUNABUA"
  },
  {
    "code" : "340",
    "display" : "VUNABUBU"
  },
  {
    "code" : "1185",
    "display" : "VUNADAKUA"
  },
  {
    "code" : "183",
    "display" : "VUNADAKUA"
  },
  {
    "code" : "8594",
    "display" : "VUNADAKUA"
  },
  {
    "code" : "8676",
    "display" : "VUNADAKUA"
  },
  {
    "code" : "665",
    "display" : "VUNADALIDALI"
  },
  {
    "code" : "1095",
    "display" : "VUNADAMUDAMU"
  },
  {
    "code" : "418",
    "display" : "VUNADILO"
  },
  {
    "code" : "448",
    "display" : "VUNADOI"
  },
  {
    "code" : "8385",
    "display" : "VUNADOI"
  },
  {
    "code" : "8546",
    "display" : "VUNADOI"
  },
  {
    "code" : "689",
    "display" : "VUNADROU"
  },
  {
    "code" : "8374",
    "display" : "VUNADROU"
  },
  {
    "code" : "8526",
    "display" : "VUNAERARA"
  },
  {
    "code" : "707",
    "display" : "VUNAIVI"
  },
  {
    "code" : "8745",
    "display" : "VUNAIVI"
  },
  {
    "code" : "746",
    "display" : "VUNAIVIBUBU"
  },
  {
    "code" : "8746",
    "display" : "VUNAIVIIRA"
  },
  {
    "code" : "8237",
    "display" : "VUNAIVILAI"
  },
  {
    "code" : "903",
    "display" : "VUNAIVILASE"
  },
  {
    "code" : "8747",
    "display" : "VUNAIVIREWA"
  },
  {
    "code" : "8428",
    "display" : "VUNAIVISERE"
  },
  {
    "code" : "904",
    "display" : "VUNAIVITABAKAMATA"
  },
  {
    "code" : "8708",
    "display" : "VUNAIVIVOLA"
  },
  {
    "code" : "8407",
    "display" : "VUNAIVIYARABA"
  },
  {
    "code" : "8736",
    "display" : "VUNAKABA"
  },
  {
    "code" : "8460",
    "display" : "VUNAKAISIGA"
  },
  {
    "code" : "1086",
    "display" : "VUNAKAVIKA"
  },
  {
    "code" : "247",
    "display" : "VUNAKAVIKA"
  },
  {
    "code" : "341",
    "display" : "VUNAKAVIKA"
  },
  {
    "code" : "8731",
    "display" : "VUNAKAVIKA"
  },
  {
    "code" : "451",
    "display" : "VUNAKOTO"
  },
  {
    "code" : "638",
    "display" : "VUNAKULURAURAU"
  },
  {
    "code" : "8011",
    "display" : "VUNAKURA"
  },
  {
    "code" : "896",
    "display" : "VUNAKURA"
  },
  {
    "code" : "8576",
    "display" : "VUNALAGI"
  },
  {
    "code" : "720",
    "display" : "VUNALOLO"
  },
  {
    "code" : "685",
    "display" : "VUNAMADRAKA"
  },
  {
    "code" : "8193",
    "display" : "VUNAMAKOSOI"
  },
  {
    "code" : "234",
    "display" : "VUNAMAOLI"
  },
  {
    "code" : "372",
    "display" : "VUNAMAOLI"
  },
  {
    "code" : "768",
    "display" : "VUNAMAOLI"
  },
  {
    "code" : "8522",
    "display" : "VUNAMARASA"
  },
  {
    "code" : "312",
    "display" : "VUNAMASEI"
  },
  {
    "code" : "498",
    "display" : "VUNAMASEI"
  },
  {
    "code" : "716",
    "display" : "VUNAMASEI"
  },
  {
    "code" : "8439",
    "display" : "VUNAMATAU"
  },
  {
    "code" : "646",
    "display" : "VUNAMATOLU"
  },
  {
    "code" : "8311",
    "display" : "VUNAMOCELOLO"
  },
  {
    "code" : "751",
    "display" : "VUNAMOLI"
  },
  {
    "code" : "8495",
    "display" : "VUNAMOLI"
  },
  {
    "code" : "8769",
    "display" : "VUNAMOLI"
  },
  {
    "code" : "10878",
    "display" : "VUNANAMU"
  },
  {
    "code" : "11132",
    "display" : "VUNANIMASEI"
  },
  {
    "code" : "644",
    "display" : "VUNANIU"
  },
  {
    "code" : "932",
    "display" : "VUNANIU"
  },
  {
    "code" : "640",
    "display" : "VUNANIUBALAVU"
  },
  {
    "code" : "687",
    "display" : "VUNANIUKALA"
  },
  {
    "code" : "8337",
    "display" : "VUNANUNU"
  },
  {
    "code" : "1075",
    "display" : "VUNAQALO"
  },
  {
    "code" : "8181",
    "display" : "VUNAQORONILAU"
  },
  {
    "code" : "8249",
    "display" : "VUNAQORONILAU"
  },
  {
    "code" : "924",
    "display" : "VUNARARO"
  },
  {
    "code" : "11093",
    "display" : "VUNAREWA"
  },
  {
    "code" : "8390",
    "display" : "VUNAREWA"
  },
  {
    "code" : "674",
    "display" : "VUNASOWAQA"
  },
  {
    "code" : "8174",
    "display" : "VUNASUNA"
  },
  {
    "code" : "956",
    "display" : "VUNATAGIA"
  },
  {
    "code" : "8247",
    "display" : "VUNATARUTARU"
  },
  {
    "code" : "1098",
    "display" : "VUNATAWA"
  },
  {
    "code" : "11180",
    "display" : "VUNATAWA"
  },
  {
    "code" : "1196",
    "display" : "VUNATAWA"
  },
  {
    "code" : "196",
    "display" : "VUNATAWA"
  },
  {
    "code" : "316",
    "display" : "VUNATAWA"
  },
  {
    "code" : "388",
    "display" : "VUNATAWA"
  },
  {
    "code" : "404",
    "display" : "VUNATAWA"
  },
  {
    "code" : "410",
    "display" : "VUNATAWA"
  },
  {
    "code" : "732",
    "display" : "VUNATAWA"
  },
  {
    "code" : "758",
    "display" : "VUNATAWA"
  },
  {
    "code" : "8176",
    "display" : "VUNATAWA"
  },
  {
    "code" : "8235",
    "display" : "VUNATAWA"
  },
  {
    "code" : "922",
    "display" : "VUNATAWALEVU"
  },
  {
    "code" : "411",
    "display" : "VUNATAWARAU"
  },
  {
    "code" : "8132",
    "display" : "VUNATIRAU"
  },
  {
    "code" : "678",
    "display" : "VUNATIVI"
  },
  {
    "code" : "8294",
    "display" : "VUNATIVI"
  },
  {
    "code" : "8749",
    "display" : "VUNATIVI"
  },
  {
    "code" : "519",
    "display" : "VUNATIVIYAVA"
  },
  {
    "code" : "306",
    "display" : "VUNATODRISIDRISI"
  },
  {
    "code" : "739",
    "display" : "VUNATOLO"
  },
  {
    "code" : "693",
    "display" : "VUNATOSIGA"
  },
  {
    "code" : "762",
    "display" : "VUNATOSIGA"
  },
  {
    "code" : "1099",
    "display" : "VUNATOTO"
  },
  {
    "code" : "11163",
    "display" : "VUNATOTO"
  },
  {
    "code" : "515",
    "display" : "VUNATOTO"
  },
  {
    "code" : "925",
    "display" : "VUNATOTO"
  },
  {
    "code" : "1005",
    "display" : "VUNATOUTOU"
  },
  {
    "code" : "675",
    "display" : "VUNATOUTOU"
  },
  {
    "code" : "8146",
    "display" : "VUNATOUTOU"
  },
  {
    "code" : "8720",
    "display" : "VUNATOUTOU"
  },
  {
    "code" : "586",
    "display" : "VUNATOVAU"
  },
  {
    "code" : "8827",
    "display" : "VUNAUCI"
  },
  {
    "code" : "8179",
    "display" : "VUNAVALA"
  },
  {
    "code" : "1033",
    "display" : "VUNAVAU"
  },
  {
    "code" : "271",
    "display" : "VUNAVAU"
  },
  {
    "code" : "325",
    "display" : "VUNAVAU"
  },
  {
    "code" : "691",
    "display" : "VUNAVAU"
  },
  {
    "code" : "8571",
    "display" : "VUNAVAVO"
  },
  {
    "code" : "8217",
    "display" : "VUNAVESI"
  },
  {
    "code" : "8295",
    "display" : "VUNAVESI"
  },
  {
    "code" : "424",
    "display" : "VUNAVIA"
  },
  {
    "code" : "8106",
    "display" : "VUNAVUGA"
  },
  {
    "code" : "8707",
    "display" : "VUNAVUGA"
  },
  {
    "code" : "752",
    "display" : "VUNAVUTU"
  },
  {
    "code" : "8567",
    "display" : "VUNAVUTU"
  },
  {
    "code" : "8740",
    "display" : "VUNAVUTU"
  },
  {
    "code" : "966",
    "display" : "VUNAVUTU"
  },
  {
    "code" : "8296",
    "display" : "VUNAWESI"
  },
  {
    "code" : "626",
    "display" : "VUNAWI"
  },
  {
    "code" : "8287",
    "display" : "VUNAWI"
  },
  {
    "code" : "906",
    "display" : "VUNAWI"
  },
  {
    "code" : "671",
    "display" : "VUNAYAWA"
  },
  {
    "code" : "8264",
    "display" : "VUNBAKALE"
  },
  {
    "code" : "10481",
    "display" : "VUNI"
  },
  {
    "code" : "2417",
    "display" : "VUNIANITA"
  },
  {
    "code" : "10499",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "11561",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "12010",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "2042",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "3283",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "3582",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "3923",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "5045",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "5739",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "5815",
    "display" : "VUNIBAKA"
  },
  {
    "code" : "1566",
    "display" : "VUNIBAKALAILAI(KAI WAI)"
  },
  {
    "code" : "4819",
    "display" : "VUNIBAKANAWA"
  },
  {
    "code" : "2212",
    "display" : "VUNIBAKAROGO"
  },
  {
    "code" : "10807",
    "display" : "VUNIBAKAVULA"
  },
  {
    "code" : "12214",
    "display" : "VUNIBALAWA"
  },
  {
    "code" : "1988",
    "display" : "VUNIBALAWA"
  },
  {
    "code" : "9889",
    "display" : "VUNIBALAWA"
  },
  {
    "code" : "5891",
    "display" : "VUNIBALAWA(MAI CAUMATALEVU)"
  },
  {
    "code" : "1638",
    "display" : "VUNIBAMA"
  },
  {
    "code" : "10550",
    "display" : "VUNIBAU"
  },
  {
    "code" : "7259",
    "display" : "VUNIBAU"
  },
  {
    "code" : "3097",
    "display" : "VUNIBAUDAMU"
  },
  {
    "code" : "2547",
    "display" : "VUNIBELELEKA"
  },
  {
    "code" : "11673",
    "display" : "VUNIBIKASI"
  },
  {
    "code" : "10594",
    "display" : "VUNIBOKASI"
  },
  {
    "code" : "11572",
    "display" : "VUNIBOKASI"
  },
  {
    "code" : "4668",
    "display" : "VUNIBOKASI"
  },
  {
    "code" : "5417",
    "display" : "VUNIBOKASI"
  },
  {
    "code" : "5675",
    "display" : "VUNIBOKASI"
  },
  {
    "code" : "1674",
    "display" : "VUNIBOKO"
  },
  {
    "code" : "5653",
    "display" : "VUNIBOKOI"
  },
  {
    "code" : "4172",
    "display" : "VUNIBOSUA"
  },
  {
    "code" : "5421",
    "display" : "VUNIBOVO"
  },
  {
    "code" : "3480",
    "display" : "VUNIBOVUA"
  },
  {
    "code" : "10752",
    "display" : "VUNIBUA"
  },
  {
    "code" : "10926",
    "display" : "VUNIBUA"
  },
  {
    "code" : "11566",
    "display" : "VUNIBUA"
  },
  {
    "code" : "12315",
    "display" : "VUNIBUA"
  },
  {
    "code" : "2969",
    "display" : "VUNIBUA"
  },
  {
    "code" : "3227",
    "display" : "VUNIBUA"
  },
  {
    "code" : "4367",
    "display" : "VUNIBUA"
  },
  {
    "code" : "5064",
    "display" : "VUNIBUA"
  },
  {
    "code" : "6208",
    "display" : "VUNIBUA"
  },
  {
    "code" : "10679",
    "display" : "VUNIBUCO"
  },
  {
    "code" : "11397",
    "display" : "VUNIBUCO"
  },
  {
    "code" : "12044",
    "display" : "VUNIBUCO"
  },
  {
    "code" : "12057",
    "display" : "VUNIBUCO"
  },
  {
    "code" : "12150",
    "display" : "VUNIBUCO"
  },
  {
    "code" : "12171",
    "display" : "VUNIBUCO"
  },
  {
    "code" : "6774",
    "display" : "VUNIBUCO"
  },
  {
    "code" : "9668",
    "display" : "VUNIBUKA"
  },
  {
    "code" : "3689",
    "display" : "VUNIBULU"
  },
  {
    "code" : "4997",
    "display" : "VUNIBULU"
  },
  {
    "code" : "5221",
    "display" : "VUNIBULU"
  },
  {
    "code" : "5499",
    "display" : "VUNIBULU"
  },
  {
    "code" : "5510",
    "display" : "VUNIBULU"
  },
  {
    "code" : "5514",
    "display" : "VUNIBULU"
  },
  {
    "code" : "2421",
    "display" : "VUNICAU"
  },
  {
    "code" : "3710",
    "display" : "VUNICAU"
  },
  {
    "code" : "4112",
    "display" : "VUNICAU"
  },
  {
    "code" : "6610",
    "display" : "VUNICAUKURO"
  },
  {
    "code" : "5915",
    "display" : "VUNICEVUYA"
  },
  {
    "code" : "11262",
    "display" : "VUNIDAKUA"
  },
  {
    "code" : "11277",
    "display" : "VUNIDAKUA"
  },
  {
    "code" : "11551",
    "display" : "VUNIDAKUA"
  },
  {
    "code" : "7987",
    "display" : "VUNIDAKUA"
  },
  {
    "code" : "2409",
    "display" : "VUNIDALICE"
  },
  {
    "code" : "3411",
    "display" : "VUNIDALICE"
  },
  {
    "code" : "3422",
    "display" : "VUNIDALICE"
  },
  {
    "code" : "3770",
    "display" : "VUNIDALICE"
  },
  {
    "code" : "12470",
    "display" : "VUNIDAMANU"
  },
  {
    "code" : "4802",
    "display" : "VUNIDANIDANI"
  },
  {
    "code" : "10571",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "10683",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "10698",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "10886",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "11671",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "11677",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "12026",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "1488",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "1497",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "1544",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "1725",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "1901",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "2015",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "2385",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "2755",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "4307",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "4662",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "4763",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "5219",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "5236",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "5257",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "5282",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "5708",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "6010",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "6071",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "6263",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "5342",
    "display" : "VUNIDAWAUTO"
  },
  {
    "code" : "4653",
    "display" : "VUNIDAWAVATU"
  },
  {
    "code" : "4725",
    "display" : "VUNIDAWAVATU"
  },
  {
    "code" : "10605",
    "display" : "VUNIDILO"
  },
  {
    "code" : "12098",
    "display" : "VUNIDILO"
  },
  {
    "code" : "1930",
    "display" : "VUNIDILO"
  },
  {
    "code" : "3412",
    "display" : "VUNIDILO"
  },
  {
    "code" : "582",
    "display" : "VUNIDILO"
  },
  {
    "code" : "6338",
    "display" : "VUNIDILO"
  },
  {
    "code" : "6503",
    "display" : "VUNIDILO"
  },
  {
    "code" : "9113",
    "display" : "VUNIDILO"
  },
  {
    "code" : "10625",
    "display" : "VUNIDOGO"
  },
  {
    "code" : "11564",
    "display" : "VUNIDOGO"
  },
  {
    "code" : "1512",
    "display" : "VUNIDOGOLEVU"
  },
  {
    "code" : "11565",
    "display" : "VUNIDOI"
  },
  {
    "code" : "6377",
    "display" : "VUNIDOI"
  },
  {
    "code" : "9188",
    "display" : "VUNIDOI"
  },
  {
    "code" : "9579",
    "display" : "VUNIDOI"
  },
  {
    "code" : "12370",
    "display" : "VUNIDOMODUA"
  },
  {
    "code" : "11492",
    "display" : "VUNIDRALA"
  },
  {
    "code" : "5573",
    "display" : "VUNIDRALA"
  },
  {
    "code" : "5604",
    "display" : "VUNIDRALA"
  },
  {
    "code" : "3481",
    "display" : "VUNIDREUWACI"
  },
  {
    "code" : "2575",
    "display" : "VUNIDRUGU"
  },
  {
    "code" : "2074",
    "display" : "VUNIDUVA"
  },
  {
    "code" : "6137",
    "display" : "VUNIEVUEVU"
  },
  {
    "code" : "11698",
    "display" : "VUNIGADORA"
  },
  {
    "code" : "2581",
    "display" : "VUNIGASAU"
  },
  {
    "code" : "5599",
    "display" : "VUNIGASAU"
  },
  {
    "code" : "10648",
    "display" : "VUNIIVI"
  },
  {
    "code" : "11654",
    "display" : "VUNIIVI"
  },
  {
    "code" : "11685",
    "display" : "VUNIIVI"
  },
  {
    "code" : "11703",
    "display" : "VUNIIVI"
  },
  {
    "code" : "12112",
    "display" : "VUNIIVI"
  },
  {
    "code" : "12258",
    "display" : "VUNIIVI"
  },
  {
    "code" : "12784",
    "display" : "VUNIIVI"
  },
  {
    "code" : "1971",
    "display" : "VUNIIVI"
  },
  {
    "code" : "3618",
    "display" : "VUNIIVI"
  },
  {
    "code" : "3653",
    "display" : "VUNIIVI"
  },
  {
    "code" : "3685",
    "display" : "VUNIIVI"
  },
  {
    "code" : "12593",
    "display" : "VUNIIVIDAMU"
  },
  {
    "code" : "3141",
    "display" : "VUNIIVIDAMU"
  },
  {
    "code" : "6401",
    "display" : "VUNIIVIDAMU"
  },
  {
    "code" : "10906",
    "display" : "VUNIIVIKEIVUAKA"
  },
  {
    "code" : "2483",
    "display" : "VUNIIVILEVU"
  },
  {
    "code" : "2617",
    "display" : "VUNIIVILEVU"
  },
  {
    "code" : "4366",
    "display" : "VUNIIVILEVU"
  },
  {
    "code" : "5712",
    "display" : "VUNIIVILEVU"
  },
  {
    "code" : "2356",
    "display" : "VUNIIVILOA"
  },
  {
    "code" : "168",
    "display" : "VUNIIVILOLO"
  },
  {
    "code" : "5752",
    "display" : "VUNIIVIQILI"
  },
  {
    "code" : "10403",
    "display" : "VUNIIVISERE"
  },
  {
    "code" : "10423",
    "display" : "VUNIIVISERE"
  },
  {
    "code" : "10437",
    "display" : "VUNIIVISERE"
  },
  {
    "code" : "11871",
    "display" : "VUNIIVISERE"
  },
  {
    "code" : "4821",
    "display" : "VUNIIVISERE"
  },
  {
    "code" : "5691",
    "display" : "VUNIIVISERE"
  },
  {
    "code" : "659",
    "display" : "VUNIIVITABESEVU"
  },
  {
    "code" : "2638",
    "display" : "VUNIIVIVULA"
  },
  {
    "code" : "10543",
    "display" : "VUNIKALASAI"
  },
  {
    "code" : "10850",
    "display" : "VUNIKALASAI"
  },
  {
    "code" : "11480",
    "display" : "VUNIKALASAI"
  },
  {
    "code" : "11690",
    "display" : "VUNIKALASAI"
  },
  {
    "code" : "11576",
    "display" : "VUNIKALASIA"
  },
  {
    "code" : "11041",
    "display" : "VUNIKALOU"
  },
  {
    "code" : "12165",
    "display" : "VUNIKALOU"
  },
  {
    "code" : "2589",
    "display" : "VUNIKASIGA"
  },
  {
    "code" : "3540",
    "display" : "VUNIKAULOA"
  },
  {
    "code" : "11404",
    "display" : "VUNIKAVIKA"
  },
  {
    "code" : "12088",
    "display" : "VUNIKAVIKA"
  },
  {
    "code" : "2834",
    "display" : "VUNIKAVIKA"
  },
  {
    "code" : "3824",
    "display" : "VUNIKAVIKA"
  },
  {
    "code" : "4087",
    "display" : "VUNIKAVIKA"
  },
  {
    "code" : "6169",
    "display" : "VUNIKAVIKA"
  },
  {
    "code" : "2592",
    "display" : "VUNIKAVIKADRUA"
  },
  {
    "code" : "11314",
    "display" : "VUNIKOKA"
  },
  {
    "code" : "11369",
    "display" : "VUNIKOKA"
  },
  {
    "code" : "1152",
    "display" : "VUNIKOKA"
  },
  {
    "code" : "11889",
    "display" : "VUNIKOKA"
  },
  {
    "code" : "12730",
    "display" : "VUNIKOKA"
  },
  {
    "code" : "7046",
    "display" : "VUNIKOKA"
  },
  {
    "code" : "10349",
    "display" : "VUNIKOQO"
  },
  {
    "code" : "10421",
    "display" : "VUNIKOQO"
  },
  {
    "code" : "10649",
    "display" : "VUNIKOQO"
  },
  {
    "code" : "10779",
    "display" : "VUNIKOQO"
  },
  {
    "code" : "10828",
    "display" : "VUNIKOQO"
  },
  {
    "code" : "2810",
    "display" : "VUNIKOQO"
  },
  {
    "code" : "3826",
    "display" : "VUNIKOQO"
  },
  {
    "code" : "11341",
    "display" : "VUNIKORA"
  },
  {
    "code" : "4165",
    "display" : "VUNIKORO"
  },
  {
    "code" : "538",
    "display" : "VUNIKORO"
  },
  {
    "code" : "3405",
    "display" : "VUNIKOYAKOYA"
  },
  {
    "code" : "813",
    "display" : "VUNIKULU"
  },
  {
    "code" : "11548",
    "display" : "VUNIKULUVA"
  },
  {
    "code" : "10608",
    "display" : "VUNIKURA"
  },
  {
    "code" : "1065",
    "display" : "VUNIKURA"
  },
  {
    "code" : "10887",
    "display" : "VUNIKURA"
  },
  {
    "code" : "10959",
    "display" : "VUNIKURA"
  },
  {
    "code" : "11096",
    "display" : "VUNIKURA"
  },
  {
    "code" : "11642",
    "display" : "VUNIKURA"
  },
  {
    "code" : "11874",
    "display" : "VUNIKURA"
  },
  {
    "code" : "3715",
    "display" : "VUNIKURA"
  },
  {
    "code" : "4280",
    "display" : "VUNIKURA"
  },
  {
    "code" : "4352",
    "display" : "VUNIKURA"
  },
  {
    "code" : "4602",
    "display" : "VUNIKURA"
  },
  {
    "code" : "4648",
    "display" : "VUNIKURA"
  },
  {
    "code" : "4823",
    "display" : "VUNIKURA"
  },
  {
    "code" : "5245",
    "display" : "VUNIKURA"
  },
  {
    "code" : "5552",
    "display" : "VUNIKURA"
  },
  {
    "code" : "5647",
    "display" : "VUNIKURA"
  },
  {
    "code" : "6087",
    "display" : "VUNIKURA"
  },
  {
    "code" : "6217",
    "display" : "VUNIKURA"
  },
  {
    "code" : "5611",
    "display" : "VUNILACI"
  },
  {
    "code" : "3203",
    "display" : "VUNILAGAKALI"
  },
  {
    "code" : "2065",
    "display" : "VUNILAGI"
  },
  {
    "code" : "2453",
    "display" : "VUNILAGI"
  },
  {
    "code" : "6209",
    "display" : "VUNILAGI"
  },
  {
    "code" : "2719",
    "display" : "VUNILATO"
  },
  {
    "code" : "11580",
    "display" : "VUNILAUCI"
  },
  {
    "code" : "11704",
    "display" : "VUNILAUCI"
  },
  {
    "code" : "11979",
    "display" : "VUNILAUCI"
  },
  {
    "code" : "5110",
    "display" : "VUNILAUCI"
  },
  {
    "code" : "5717",
    "display" : "VUNILAUCI"
  },
  {
    "code" : "10459",
    "display" : "VUNILEBA"
  },
  {
    "code" : "10468",
    "display" : "VUNILEBA"
  },
  {
    "code" : "11588",
    "display" : "VUNILEBA"
  },
  {
    "code" : "12259",
    "display" : "VUNILEBA"
  },
  {
    "code" : "3059",
    "display" : "VUNILEBA"
  },
  {
    "code" : "4727",
    "display" : "VUNILEBA"
  },
  {
    "code" : "9399",
    "display" : "VUNILEBA"
  },
  {
    "code" : "6447",
    "display" : "VUNILOA"
  },
  {
    "code" : "11497",
    "display" : "VUNILOLO"
  },
  {
    "code" : "1285",
    "display" : "VUNILOLO"
  },
  {
    "code" : "1341",
    "display" : "VUNILOLO"
  },
  {
    "code" : "3859",
    "display" : "VUNILOLO"
  },
  {
    "code" : "3906",
    "display" : "VUNILOLO"
  },
  {
    "code" : "4669",
    "display" : "VUNILOLO"
  },
  {
    "code" : "7330",
    "display" : "VUNILOLODAMU"
  },
  {
    "code" : "2576",
    "display" : "VUNILULUWA"
  },
  {
    "code" : "11477",
    "display" : "VUNIMABA"
  },
  {
    "code" : "4907",
    "display" : "VUNIMABA"
  },
  {
    "code" : "5131",
    "display" : "VUNIMABA"
  },
  {
    "code" : "11630",
    "display" : "VUNIMADA"
  },
  {
    "code" : "8660",
    "display" : "VUNIMAKITA"
  },
  {
    "code" : "10870",
    "display" : "VUNIMAKOSOI"
  },
  {
    "code" : "7073",
    "display" : "VUNIMAKOSOI"
  },
  {
    "code" : "3076",
    "display" : "VUNIMALA"
  },
  {
    "code" : "3090",
    "display" : "VUNIMALA"
  },
  {
    "code" : "6014",
    "display" : "VUNIMALA"
  },
  {
    "code" : "6039",
    "display" : "VUNIMALA"
  },
  {
    "code" : "7241",
    "display" : "VUNIMALAWACI"
  },
  {
    "code" : "12337",
    "display" : "VUNIMALO"
  },
  {
    "code" : "12358",
    "display" : "VUNIMALO"
  },
  {
    "code" : "12363",
    "display" : "VUNIMALO"
  },
  {
    "code" : "6812",
    "display" : "VUNIMALO"
  },
  {
    "code" : "12466",
    "display" : "VUNIMALOKITOGA"
  },
  {
    "code" : "2751",
    "display" : "VUNIMAMAKARA"
  },
  {
    "code" : "1648",
    "display" : "VUNIMASA"
  },
  {
    "code" : "672",
    "display" : "VUNIMASEI"
  },
  {
    "code" : "7148",
    "display" : "VUNIMASI"
  },
  {
    "code" : "5937",
    "display" : "VUNIMASIMASI"
  },
  {
    "code" : "4423",
    "display" : "VUNIMATADRA"
  },
  {
    "code" : "10646",
    "display" : "VUNIMOKOSOI"
  },
  {
    "code" : "11655",
    "display" : "VUNIMOKOSOI"
  },
  {
    "code" : "11798",
    "display" : "VUNIMOKOSOI"
  },
  {
    "code" : "5749",
    "display" : "VUNIMOKOSOI"
  },
  {
    "code" : "2116",
    "display" : "VUNIMOLAU"
  },
  {
    "code" : "10556",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "10642",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "10816",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "11181",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "11648",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "12053",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "12795",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "1610",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "1666",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "2124",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "2245",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "2439",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "2543",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "2957",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "3341",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "3654",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "3884",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "3981",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "5456",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "5931",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "6484",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "6798",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "6885",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "7702",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "8776",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "1604",
    "display" : "VUNINIU"
  },
  {
    "code" : "6116",
    "display" : "VUNINIU"
  },
  {
    "code" : "10606",
    "display" : "VUNINIUBALAVU"
  },
  {
    "code" : "2577",
    "display" : "VUNINIUDAMU"
  },
  {
    "code" : "11342",
    "display" : "VUNINIULEKA"
  },
  {
    "code" : "6529",
    "display" : "VUNINIULEKA"
  },
  {
    "code" : "2423",
    "display" : "VUNINIUNIU"
  },
  {
    "code" : "11581",
    "display" : "VUNINIUSAWA"
  },
  {
    "code" : "4248",
    "display" : "VUNINIUSAWA"
  },
  {
    "code" : "12062",
    "display" : "VUNINOKO"
  },
  {
    "code" : "8869",
    "display" : "VUNINOKOBOKO"
  },
  {
    "code" : "11060",
    "display" : "VUNINOKONOKO"
  },
  {
    "code" : "11700",
    "display" : "VUNINOKONOKO"
  },
  {
    "code" : "1494",
    "display" : "VUNINUKU"
  },
  {
    "code" : "2268",
    "display" : "VUNINUKU"
  },
  {
    "code" : "2277",
    "display" : "VUNINUKU"
  },
  {
    "code" : "2327",
    "display" : "VUNINUKU"
  },
  {
    "code" : "3008",
    "display" : "VUNINUKU"
  },
  {
    "code" : "3041",
    "display" : "VUNINUKU"
  },
  {
    "code" : "3320",
    "display" : "VUNINUKUDARAMA"
  },
  {
    "code" : "6106",
    "display" : "VUNIQA"
  },
  {
    "code" : "6463",
    "display" : "VUNIQA"
  },
  {
    "code" : "6203",
    "display" : "VUNIQAKU"
  },
  {
    "code" : "5880",
    "display" : "VUNIQALO"
  },
  {
    "code" : "7530",
    "display" : "VUNIQELE"
  },
  {
    "code" : "2578",
    "display" : "VUNIQEREU"
  },
  {
    "code" : "5409",
    "display" : "VUNIQIO"
  },
  {
    "code" : "1708",
    "display" : "VUNIQORI"
  },
  {
    "code" : "1884",
    "display" : "VUNIQORI"
  },
  {
    "code" : "2193",
    "display" : "VUNIQORI"
  },
  {
    "code" : "3896",
    "display" : "VUNIQORI"
  },
  {
    "code" : "1572",
    "display" : "VUNIRARA"
  },
  {
    "code" : "1717",
    "display" : "VUNIRARA"
  },
  {
    "code" : "1893",
    "display" : "VUNIRARA"
  },
  {
    "code" : "2758",
    "display" : "VUNIRARA"
  },
  {
    "code" : "3075",
    "display" : "VUNIRARA"
  },
  {
    "code" : "6154",
    "display" : "VUNIRARA"
  },
  {
    "code" : "1069",
    "display" : "VUNIREWA"
  },
  {
    "code" : "1368",
    "display" : "VUNIREWA"
  },
  {
    "code" : "1671",
    "display" : "VUNIREWA"
  },
  {
    "code" : "4611",
    "display" : "VUNIREWA"
  },
  {
    "code" : "2360",
    "display" : "VUNIRORO"
  },
  {
    "code" : "3594",
    "display" : "VUNIRORO"
  },
  {
    "code" : "7374",
    "display" : "VUNISACAU"
  },
  {
    "code" : "11474",
    "display" : "VUNISALATO"
  },
  {
    "code" : "12063",
    "display" : "VUNISALATO"
  },
  {
    "code" : "12188",
    "display" : "VUNISALATO"
  },
  {
    "code" : "12262",
    "display" : "VUNISALATO"
  },
  {
    "code" : "3889",
    "display" : "VUNISALATO"
  },
  {
    "code" : "5079",
    "display" : "VUNISALATO"
  },
  {
    "code" : "6647",
    "display" : "VUNISALOTE"
  },
  {
    "code" : "3424",
    "display" : "VUNISALUSALU"
  },
  {
    "code" : "4948",
    "display" : "VUNISALUSALU"
  },
  {
    "code" : "5523",
    "display" : "VUNISALUSALU"
  },
  {
    "code" : "6079",
    "display" : "VUNISAMA"
  },
  {
    "code" : "11644",
    "display" : "VUNISAQIWA"
  },
  {
    "code" : "12090",
    "display" : "VUNISAQIWA"
  },
  {
    "code" : "9743",
    "display" : "VUNISAQIWA"
  },
  {
    "code" : "6210",
    "display" : "VUNISAVISAVI"
  },
  {
    "code" : "7713",
    "display" : "VUNISAWANA"
  },
  {
    "code" : "7740",
    "display" : "VUNISAWANA"
  },
  {
    "code" : "10852",
    "display" : "VUNISEA"
  },
  {
    "code" : "1158",
    "display" : "VUNISEA"
  },
  {
    "code" : "1315",
    "display" : "VUNISEA"
  },
  {
    "code" : "1333",
    "display" : "VUNISEA"
  },
  {
    "code" : "1504",
    "display" : "VUNISEA"
  },
  {
    "code" : "1525",
    "display" : "VUNISEA"
  },
  {
    "code" : "1964",
    "display" : "VUNISEA"
  },
  {
    "code" : "2440",
    "display" : "VUNISEA"
  },
  {
    "code" : "2608",
    "display" : "VUNISEA"
  },
  {
    "code" : "3154",
    "display" : "VUNISEA"
  },
  {
    "code" : "4295",
    "display" : "VUNISEA"
  },
  {
    "code" : "4594",
    "display" : "VUNISEA"
  },
  {
    "code" : "5148",
    "display" : "VUNISEA"
  },
  {
    "code" : "6569",
    "display" : "VUNISEA"
  },
  {
    "code" : "6631",
    "display" : "VUNISEA"
  },
  {
    "code" : "5953",
    "display" : "VUNISEALEKA"
  },
  {
    "code" : "1797",
    "display" : "VUNISEAVULA"
  },
  {
    "code" : "3686",
    "display" : "VUNISEGAI"
  },
  {
    "code" : "11218",
    "display" : "VUNISEI"
  },
  {
    "code" : "12245",
    "display" : "VUNISEI"
  },
  {
    "code" : "3773",
    "display" : "VUNISEI"
  },
  {
    "code" : "6033",
    "display" : "VUNISEI"
  },
  {
    "code" : "7130",
    "display" : "VUNISEI"
  },
  {
    "code" : "10773",
    "display" : "VUNISELALA"
  },
  {
    "code" : "4923",
    "display" : "VUNISELALA (KAI NOCO)"
  },
  {
    "code" : "12647",
    "display" : "VUNISERE"
  },
  {
    "code" : "11490",
    "display" : "VUNISERUA"
  },
  {
    "code" : "11340",
    "display" : "VUNISEVUA"
  },
  {
    "code" : "12017",
    "display" : "VUNISEVUA"
  },
  {
    "code" : "2994",
    "display" : "VUNISEYA"
  },
  {
    "code" : "7299",
    "display" : "VUNISIGA"
  },
  {
    "code" : "2511",
    "display" : "VUNISIKAU"
  },
  {
    "code" : "2582",
    "display" : "VUNISIKECI"
  },
  {
    "code" : "2886",
    "display" : "VUNISIKECI"
  },
  {
    "code" : "3210",
    "display" : "VUNISIKECI"
  },
  {
    "code" : "5156",
    "display" : "VUNISIKECI"
  },
  {
    "code" : "5943",
    "display" : "VUNISIKECI"
  },
  {
    "code" : "1829",
    "display" : "VUNISIKOSIKO"
  },
  {
    "code" : "10862",
    "display" : "VUNISINU"
  },
  {
    "code" : "11361",
    "display" : "VUNISINU"
  },
  {
    "code" : "11494",
    "display" : "VUNISINU"
  },
  {
    "code" : "11661",
    "display" : "VUNISINU"
  },
  {
    "code" : "11679",
    "display" : "VUNISINU"
  },
  {
    "code" : "12008",
    "display" : "VUNISINU"
  },
  {
    "code" : "2759",
    "display" : "VUNISINU"
  },
  {
    "code" : "6448",
    "display" : "VUNISINU"
  },
  {
    "code" : "2462",
    "display" : "VUNISISICI"
  },
  {
    "code" : "12130",
    "display" : "VUNISITI"
  },
  {
    "code" : "3088",
    "display" : "VUNISITISITI"
  },
  {
    "code" : "3094",
    "display" : "VUNISITISITI"
  },
  {
    "code" : "5876",
    "display" : "VUNISITISITI"
  },
  {
    "code" : "10876",
    "display" : "VUNISONI"
  },
  {
    "code" : "11820",
    "display" : "VUNISONI"
  },
  {
    "code" : "5435",
    "display" : "VUNISONI"
  },
  {
    "code" : "6738",
    "display" : "VUNISONI"
  },
  {
    "code" : "10369",
    "display" : "VUNISOWAQA"
  },
  {
    "code" : "10398",
    "display" : "VUNISOWAQA"
  },
  {
    "code" : "10412",
    "display" : "VUNISOWAQA"
  },
  {
    "code" : "10524",
    "display" : "VUNISOWAQA"
  },
  {
    "code" : "3774",
    "display" : "VUNISULUWANU"
  },
  {
    "code" : "12568",
    "display" : "VUNISUVA"
  },
  {
    "code" : "5811",
    "display" : "VUNITAGIA"
  },
  {
    "code" : "7063",
    "display" : "VUNITAKAL"
  },
  {
    "code" : "12340",
    "display" : "VUNITARAWAU"
  },
  {
    "code" : "2583",
    "display" : "VUNITARAWAU"
  },
  {
    "code" : "3396",
    "display" : "VUNITARAWAU"
  },
  {
    "code" : "4501",
    "display" : "VUNITARAWAU"
  },
  {
    "code" : "4620",
    "display" : "VUNITARAWAU"
  },
  {
    "code" : "6423",
    "display" : "VUNITARAWAU"
  },
  {
    "code" : "7129",
    "display" : "VUNITARAWAU"
  },
  {
    "code" : "11113",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "11488",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "11567",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "11592",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "11963",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "12234",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "12302",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "12463",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "3402",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "5366",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "5432",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "5482",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "7455",
    "display" : "VUNITAVOLA"
  },
  {
    "code" : "3331",
    "display" : "VUNITAWA"
  },
  {
    "code" : "3777",
    "display" : "VUNITAWADUGU"
  },
  {
    "code" : "3292",
    "display" : "VUNITAWAMOLI"
  },
  {
    "code" : "3867",
    "display" : "VUNITAWASERE"
  },
  {
    "code" : "2901",
    "display" : "VUNITIALE"
  },
  {
    "code" : "10473",
    "display" : "VUNITIRI"
  },
  {
    "code" : "12064",
    "display" : "VUNITIRI"
  },
  {
    "code" : "3482",
    "display" : "VUNITIRI-I-RA"
  },
  {
    "code" : "3197",
    "display" : "VUNITIVI"
  },
  {
    "code" : "6588",
    "display" : "VUNITIVI"
  },
  {
    "code" : "7125",
    "display" : "VUNITIVI"
  },
  {
    "code" : "60",
    "display" : "VUNITOGOLOA"
  },
  {
    "code" : "8761",
    "display" : "VUNITOSIGA"
  },
  {
    "code" : "4180",
    "display" : "VUNITUITUI"
  },
  {
    "code" : "2579",
    "display" : "VUNITUURAURA"
  },
  {
    "code" : "9053",
    "display" : "VUNIUA"
  },
  {
    "code" : "12021",
    "display" : "VUNIUTO"
  },
  {
    "code" : "12134",
    "display" : "VUNIUTO"
  },
  {
    "code" : "12791",
    "display" : "VUNIUTO"
  },
  {
    "code" : "4502",
    "display" : "VUNIUTO"
  },
  {
    "code" : "7121",
    "display" : "VUNIUTO"
  },
  {
    "code" : "7155",
    "display" : "VUNIUTO"
  },
  {
    "code" : "5411",
    "display" : "VUNIUTOLOA"
  },
  {
    "code" : "5415",
    "display" : "VUNIUTOLOA"
  },
  {
    "code" : "3101",
    "display" : "VUNIUTOQOQO"
  },
  {
    "code" : "3290",
    "display" : "VUNIUTOREA"
  },
  {
    "code" : "6333",
    "display" : "VUNIUTOVONU"
  },
  {
    "code" : "5819",
    "display" : "VUNIUTOVULA"
  },
  {
    "code" : "6735",
    "display" : "VUNIVACEA"
  },
  {
    "code" : "11402",
    "display" : "VUNIVADRA"
  },
  {
    "code" : "3521",
    "display" : "VUNIVADRA"
  },
  {
    "code" : "10631",
    "display" : "VUNIVAIVAI"
  },
  {
    "code" : "10907",
    "display" : "VUNIVAIVAI"
  },
  {
    "code" : "10908",
    "display" : "VUNIVAIVAI"
  },
  {
    "code" : "10917",
    "display" : "VUNIVAIVAI"
  },
  {
    "code" : "6371",
    "display" : "VUNIVAIVAI"
  },
  {
    "code" : "6732",
    "display" : "VUNIVAIVAI"
  },
  {
    "code" : "11944",
    "display" : "VUNIVALU"
  },
  {
    "code" : "12127",
    "display" : "VUNIVALU"
  },
  {
    "code" : "12826",
    "display" : "VUNIVALU"
  },
  {
    "code" : "4503",
    "display" : "VUNIVALU"
  },
  {
    "code" : "4651",
    "display" : "VUNIVALU"
  },
  {
    "code" : "4759",
    "display" : "VUNIVALU"
  },
  {
    "code" : "7483",
    "display" : "VUNIVAO"
  },
  {
    "code" : "11691",
    "display" : "VUNIVARAQA"
  },
  {
    "code" : "2492",
    "display" : "VUNIVASA"
  },
  {
    "code" : "3902",
    "display" : "VUNIVASA"
  },
  {
    "code" : "5193",
    "display" : "VUNIVASA"
  },
  {
    "code" : "3142",
    "display" : "VUNIVASAKULA"
  },
  {
    "code" : "6772",
    "display" : "VUNIVASILI"
  },
  {
    "code" : "10325",
    "display" : "VUNIVATU"
  },
  {
    "code" : "10745",
    "display" : "VUNIVATU"
  },
  {
    "code" : "10782",
    "display" : "VUNIVATU"
  },
  {
    "code" : "11517",
    "display" : "VUNIVATU"
  },
  {
    "code" : "12125",
    "display" : "VUNIVATU"
  },
  {
    "code" : "12313",
    "display" : "VUNIVATU"
  },
  {
    "code" : "12349",
    "display" : "VUNIVATU"
  },
  {
    "code" : "12543",
    "display" : "VUNIVATU"
  },
  {
    "code" : "2562",
    "display" : "VUNIVATU"
  },
  {
    "code" : "6814",
    "display" : "VUNIVATU"
  },
  {
    "code" : "9719",
    "display" : "VUNIVATU"
  },
  {
    "code" : "10131",
    "display" : "VUNIVAU"
  },
  {
    "code" : "10643",
    "display" : "VUNIVAU"
  },
  {
    "code" : "11347",
    "display" : "VUNIVAU"
  },
  {
    "code" : "11699",
    "display" : "VUNIVAU"
  },
  {
    "code" : "11756",
    "display" : "VUNIVAU"
  },
  {
    "code" : "12475",
    "display" : "VUNIVAU"
  },
  {
    "code" : "12961",
    "display" : "VUNIVAU"
  },
  {
    "code" : "12995",
    "display" : "VUNIVAU"
  },
  {
    "code" : "1730",
    "display" : "VUNIVAU"
  },
  {
    "code" : "1740",
    "display" : "VUNIVAU"
  },
  {
    "code" : "1772",
    "display" : "VUNIVAU"
  },
  {
    "code" : "5020",
    "display" : "VUNIVAU"
  },
  {
    "code" : "5062",
    "display" : "VUNIVAU"
  },
  {
    "code" : "5559",
    "display" : "VUNIVAU"
  },
  {
    "code" : "3429",
    "display" : "VUNIVAULEKA"
  },
  {
    "code" : "3291",
    "display" : "VUNIVECEA"
  },
  {
    "code" : "379",
    "display" : "VUNIVEDUGU"
  },
  {
    "code" : "10731",
    "display" : "VUNIVESI"
  },
  {
    "code" : "2247",
    "display" : "VUNIVESI"
  },
  {
    "code" : "2371",
    "display" : "VUNIVESI"
  },
  {
    "code" : "2792",
    "display" : "VUNIVESI"
  },
  {
    "code" : "2985",
    "display" : "VUNIVESI"
  },
  {
    "code" : "3279",
    "display" : "VUNIVESI"
  },
  {
    "code" : "3356",
    "display" : "VUNIVESI"
  },
  {
    "code" : "4708",
    "display" : "VUNIVESI"
  },
  {
    "code" : "4960",
    "display" : "VUNIVESI"
  },
  {
    "code" : "5009",
    "display" : "VUNIVESI"
  },
  {
    "code" : "5229",
    "display" : "VUNIVESI"
  },
  {
    "code" : "8302",
    "display" : "VUNIVESI"
  },
  {
    "code" : "8910",
    "display" : "VUNIVESI"
  },
  {
    "code" : "9748",
    "display" : "VUNIVESI"
  },
  {
    "code" : "10472",
    "display" : "VUNIVESIVESI"
  },
  {
    "code" : "11645",
    "display" : "VUNIVETAU"
  },
  {
    "code" : "12058",
    "display" : "VUNIVETAU"
  },
  {
    "code" : "12070",
    "display" : "VUNIVETAU"
  },
  {
    "code" : "3295",
    "display" : "VUNIVETAU"
  },
  {
    "code" : "3457",
    "display" : "VUNIVETAU"
  },
  {
    "code" : "5326",
    "display" : "VUNIVETAU"
  },
  {
    "code" : "6304",
    "display" : "VUNIVIA"
  },
  {
    "code" : "11589",
    "display" : "VUNIVIAVIA"
  },
  {
    "code" : "2838",
    "display" : "VUNIVIAVIA"
  },
  {
    "code" : "4624",
    "display" : "VUNIVICEMECEME"
  },
  {
    "code" : "3519",
    "display" : "VUNIVIIVISERE"
  },
  {
    "code" : "8397",
    "display" : "VUNIVILE"
  },
  {
    "code" : "5330",
    "display" : "VUNIVILEVU"
  },
  {
    "code" : "10360",
    "display" : "VUNIVISERE"
  },
  {
    "code" : "6803",
    "display" : "VUNIVIU"
  },
  {
    "code" : "11343",
    "display" : "VUNIVIVI"
  },
  {
    "code" : "4753",
    "display" : "VUNIVIVI"
  },
  {
    "code" : "4789",
    "display" : "VUNIVIVI"
  },
  {
    "code" : "5688",
    "display" : "VUNIVIVI"
  },
  {
    "code" : "6325",
    "display" : "VUNIVIVULA"
  },
  {
    "code" : "1429",
    "display" : "VUNIVONO"
  },
  {
    "code" : "2188",
    "display" : "VUNIVOTA"
  },
  {
    "code" : "2413",
    "display" : "VUNIVOTA"
  },
  {
    "code" : "2590",
    "display" : "VUNIVOTA"
  },
  {
    "code" : "11578",
    "display" : "VUNIVOTOVOTO"
  },
  {
    "code" : "11873",
    "display" : "VUNIVOTOVOTO"
  },
  {
    "code" : "4515",
    "display" : "VUNIVOTOVOTO"
  },
  {
    "code" : "10716",
    "display" : "VUNIVUGA"
  },
  {
    "code" : "7867",
    "display" : "VUNIVUGA"
  },
  {
    "code" : "6800",
    "display" : "VUNIVUTORO"
  },
  {
    "code" : "7131",
    "display" : "VUNIVUTORO"
  },
  {
    "code" : "10670",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "10713",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "11304",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "11407",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "11582",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "11665",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "11711",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "12211",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "12376",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "2231",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "3057",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "3827",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "4658",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "4772",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "6134",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "6145",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "6321",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "6791",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "7163",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "7485",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "4027",
    "display" : "VUNIVUTUVALA"
  },
  {
    "code" : "1585",
    "display" : "VUNIWAI"
  },
  {
    "code" : "2515",
    "display" : "VUNIWAI"
  },
  {
    "code" : "6589",
    "display" : "VUNIWAI"
  },
  {
    "code" : "2611",
    "display" : "VUNIWAIRUA"
  },
  {
    "code" : "2987",
    "display" : "VUNIWAIRUA"
  },
  {
    "code" : "7755",
    "display" : "VUNIWAIWAI"
  },
  {
    "code" : "4731",
    "display" : "VUNIWALAI"
  },
  {
    "code" : "6259",
    "display" : "VUNIWASE"
  },
  {
    "code" : "6531",
    "display" : "VUNIWASE"
  },
  {
    "code" : "4757",
    "display" : "VUNIWAU"
  },
  {
    "code" : "7261",
    "display" : "VUNIWAU"
  },
  {
    "code" : "5892",
    "display" : "VUNIWESI"
  },
  {
    "code" : "10600",
    "display" : "VUNIWI"
  },
  {
    "code" : "10836",
    "display" : "VUNIWI"
  },
  {
    "code" : "11651",
    "display" : "VUNIWI"
  },
  {
    "code" : "1651",
    "display" : "VUNIWI"
  },
  {
    "code" : "1677",
    "display" : "VUNIWI"
  },
  {
    "code" : "2714",
    "display" : "VUNIWI"
  },
  {
    "code" : "2826",
    "display" : "VUNIWI"
  },
  {
    "code" : "3462",
    "display" : "VUNIWI"
  },
  {
    "code" : "3484",
    "display" : "VUNIWI"
  },
  {
    "code" : "3496",
    "display" : "VUNIWI"
  },
  {
    "code" : "4058",
    "display" : "VUNIWI"
  },
  {
    "code" : "5025",
    "display" : "VUNIWI"
  },
  {
    "code" : "5233",
    "display" : "VUNIWI"
  },
  {
    "code" : "5305",
    "display" : "VUNIWI"
  },
  {
    "code" : "5761",
    "display" : "VUNIWI"
  },
  {
    "code" : "5901",
    "display" : "VUNIWI"
  },
  {
    "code" : "6058",
    "display" : "VUNIWI"
  },
  {
    "code" : "6181",
    "display" : "VUNIWI"
  },
  {
    "code" : "7153",
    "display" : "VUNIWI"
  },
  {
    "code" : "7279",
    "display" : "VUNIWI"
  },
  {
    "code" : "9245",
    "display" : "VUNIWI"
  },
  {
    "code" : "4214",
    "display" : "VUNIWIRIWIRI"
  },
  {
    "code" : "4512",
    "display" : "VUNIWIRIWIRI"
  },
  {
    "code" : "5290",
    "display" : "VUNIWIRIWIRI"
  },
  {
    "code" : "9333",
    "display" : "VUNIYACA"
  },
  {
    "code" : "9669",
    "display" : "VUNIYACA"
  },
  {
    "code" : "10778",
    "display" : "VUNIYANU"
  },
  {
    "code" : "2557",
    "display" : "VUNIYARO"
  },
  {
    "code" : "2855",
    "display" : "VUNIYARO"
  },
  {
    "code" : "1626",
    "display" : "VUNIYAROICAKE"
  },
  {
    "code" : "10450",
    "display" : "VUNIYAVU"
  },
  {
    "code" : "12530",
    "display" : "VUNIYAVU"
  },
  {
    "code" : "3199",
    "display" : "VUNIYAYASI"
  },
  {
    "code" : "5918",
    "display" : "VUNNIBAU"
  },
  {
    "code" : "4204",
    "display" : "VUNUKU"
  },
  {
    "code" : "5088",
    "display" : "VUNUKU"
  },
  {
    "code" : "4479",
    "display" : "VURAGI"
  },
  {
    "code" : "6163",
    "display" : "VURAUMALA"
  },
  {
    "code" : "6369",
    "display" : "VURAUMALA"
  },
  {
    "code" : "1659",
    "display" : "VURAVURAISAU"
  },
  {
    "code" : "10238",
    "display" : "VURE"
  },
  {
    "code" : "3671",
    "display" : "VUREVURE"
  },
  {
    "code" : "3052",
    "display" : "VURIWAITUI"
  },
  {
    "code" : "10848",
    "display" : "VURO"
  },
  {
    "code" : "9470",
    "display" : "VURUNA"
  },
  {
    "code" : "2232",
    "display" : "VUSABETE"
  },
  {
    "code" : "6648",
    "display" : "VUSADREVU"
  },
  {
    "code" : "6415",
    "display" : "VUSAI"
  },
  {
    "code" : "11975",
    "display" : "VUSAKACI"
  },
  {
    "code" : "11987",
    "display" : "VUSAKACI"
  },
  {
    "code" : "5357",
    "display" : "VUSAKACI"
  },
  {
    "code" : "2711",
    "display" : "VUSAKACIKACI"
  },
  {
    "code" : "10451",
    "display" : "VUSAMATAI"
  },
  {
    "code" : "10462",
    "display" : "VUSAMATAI"
  },
  {
    "code" : "6265",
    "display" : "VUSAMOI"
  },
  {
    "code" : "12368",
    "display" : "VUSANAITAKA"
  },
  {
    "code" : "12409",
    "display" : "VUSANAITAKA"
  },
  {
    "code" : "11619",
    "display" : "VUSANAITENA"
  },
  {
    "code" : "11622",
    "display" : "VUSANAITENA"
  },
  {
    "code" : "10460",
    "display" : "VUSANAMU"
  },
  {
    "code" : "3784",
    "display" : "VUSANAMU"
  },
  {
    "code" : "3941",
    "display" : "VUSANAMU"
  },
  {
    "code" : "10474",
    "display" : "VUSANIU"
  },
  {
    "code" : "11961",
    "display" : "VUSARADIA"
  },
  {
    "code" : "2904",
    "display" : "VUSARANADI"
  },
  {
    "code" : "2095",
    "display" : "VUSARATU"
  },
  {
    "code" : "2175",
    "display" : "VUSARATU"
  },
  {
    "code" : "2354",
    "display" : "VUSARATU"
  },
  {
    "code" : "2534",
    "display" : "VUSARATU"
  },
  {
    "code" : "2887",
    "display" : "VUSARATU"
  },
  {
    "code" : "2905",
    "display" : "VUSARATU"
  },
  {
    "code" : "4401",
    "display" : "VUSARATU"
  },
  {
    "code" : "5519",
    "display" : "VUSARATU"
  },
  {
    "code" : "5532",
    "display" : "VUSARATU"
  },
  {
    "code" : "12341",
    "display" : "VUSAROKACIKACI"
  },
  {
    "code" : "12356",
    "display" : "VUSAROKACIKACI"
  },
  {
    "code" : "12452",
    "display" : "VUSAROKOLI"
  },
  {
    "code" : "12330",
    "display" : "VUSAROKOTABUTABU"
  },
  {
    "code" : "6810",
    "display" : "VUSAROKOTABUTABU"
  },
  {
    "code" : "11518",
    "display" : "VUSAROKOTUNI"
  },
  {
    "code" : "12316",
    "display" : "VUSAROKOTUNI"
  },
  {
    "code" : "12357",
    "display" : "VUSAROKOTUNI"
  },
  {
    "code" : "6813",
    "display" : "VUSAROKOVAKA"
  },
  {
    "code" : "12359",
    "display" : "VUSAROKOVURAI"
  },
  {
    "code" : "2893",
    "display" : "VUSASIVO"
  },
  {
    "code" : "9666",
    "display" : "VUSATABUA"
  },
  {
    "code" : "11552",
    "display" : "VUSATORANIKUKU"
  },
  {
    "code" : "11976",
    "display" : "VUSATUIRARA"
  },
  {
    "code" : "12325",
    "display" : "VUSATUNIDAU"
  },
  {
    "code" : "12331",
    "display" : "VUSATUNIDAU"
  },
  {
    "code" : "12344",
    "display" : "VUSATUNIDAU"
  },
  {
    "code" : "2233",
    "display" : "VUSATURAGA"
  },
  {
    "code" : "6764",
    "display" : "VUSATURAGA"
  },
  {
    "code" : "8221",
    "display" : "VUSIKA"
  },
  {
    "code" : "6759",
    "display" : "VUSOI"
  },
  {
    "code" : "4847",
    "display" : "VUSONITOKULA"
  },
  {
    "code" : "7511",
    "display" : "VUSOVUSO"
  },
  {
    "code" : "11230",
    "display" : "VUSU"
  },
  {
    "code" : "3565",
    "display" : "VUTEVU"
  },
  {
    "code" : "8037",
    "display" : "VUTIA"
  },
  {
    "code" : "7960",
    "display" : "VUTIA(KAI NAVITILEVU)"
  },
  {
    "code" : "7898",
    "display" : "VUTIAA"
  },
  {
    "code" : "9904",
    "display" : "VUTILOA"
  },
  {
    "code" : "12970",
    "display" : "VUTO"
  },
  {
    "code" : "2250",
    "display" : "VUTOVUTO"
  },
  {
    "code" : "4913",
    "display" : "VUTUAKATA"
  },
  {
    "code" : "10756",
    "display" : "VUTUKATA"
  },
  {
    "code" : "229",
    "display" : "VUTUNA"
  },
  {
    "code" : "436",
    "display" : "VUTUNA"
  },
  {
    "code" : "6110",
    "display" : "VUTUNA"
  },
  {
    "code" : "9663",
    "display" : "VUTUNA"
  },
  {
    "code" : "3254",
    "display" : "VUTUSIGA"
  },
  {
    "code" : "12173",
    "display" : "VUWAI"
  },
  {
    "code" : "1406",
    "display" : "VUYA"
  },
  {
    "code" : "5735",
    "display" : "VUYA"
  },
  {
    "code" : "7572",
    "display" : "VUYA"
  },
  {
    "code" : "8097",
    "display" : "VUYA"
  },
  {
    "code" : "10105",
    "display" : "WABOGI"
  },
  {
    "code" : "9120",
    "display" : "WABU"
  },
  {
    "code" : "1982",
    "display" : "WACA"
  },
  {
    "code" : "353",
    "display" : "WACA"
  },
  {
    "code" : "12958",
    "display" : "WACAKENA"
  },
  {
    "code" : "8957",
    "display" : "WACAKENA"
  },
  {
    "code" : "1932",
    "display" : "WACALIA"
  },
  {
    "code" : "2353",
    "display" : "WACAWACA"
  },
  {
    "code" : "2503",
    "display" : "WACAWACA"
  },
  {
    "code" : "6412",
    "display" : "WACAWACA"
  },
  {
    "code" : "297",
    "display" : "WADIGI"
  },
  {
    "code" : "8989",
    "display" : "WADRAWA"
  },
  {
    "code" : "10109",
    "display" : "WAI"
  },
  {
    "code" : "10194",
    "display" : "WAI"
  },
  {
    "code" : "12735",
    "display" : "WAI"
  },
  {
    "code" : "12805",
    "display" : "WAI"
  },
  {
    "code" : "12875",
    "display" : "WAI"
  },
  {
    "code" : "3882",
    "display" : "WAI"
  },
  {
    "code" : "784",
    "display" : "WAI"
  },
  {
    "code" : "8987",
    "display" : "WAI"
  },
  {
    "code" : "9197",
    "display" : "WAI (KAI WAI)"
  },
  {
    "code" : "11787",
    "display" : "WAIBALAVU"
  },
  {
    "code" : "6996",
    "display" : "WAIBASAGA"
  },
  {
    "code" : "7953",
    "display" : "WAIBASAGA"
  },
  {
    "code" : "9970",
    "display" : "WAIBASAGA"
  },
  {
    "code" : "6424",
    "display" : "WAIBATA"
  },
  {
    "code" : "11362",
    "display" : "WAIBILIA"
  },
  {
    "code" : "7857",
    "display" : "WAIBOLEI"
  },
  {
    "code" : "3132",
    "display" : "WAIBONA"
  },
  {
    "code" : "9878",
    "display" : "WAIBUA"
  },
  {
    "code" : "2100",
    "display" : "WAICA"
  },
  {
    "code" : "2444",
    "display" : "WAICA"
  },
  {
    "code" : "6869",
    "display" : "WAICA"
  },
  {
    "code" : "6924",
    "display" : "WAICA"
  },
  {
    "code" : "7008",
    "display" : "WAICA"
  },
  {
    "code" : "5905",
    "display" : "WAICAVUSERU"
  },
  {
    "code" : "1520",
    "display" : "WAICINAVI"
  },
  {
    "code" : "8115",
    "display" : "WAICOBA"
  },
  {
    "code" : "7479",
    "display" : "WAICOVULA"
  },
  {
    "code" : "1856",
    "display" : "WAICULA"
  },
  {
    "code" : "3914",
    "display" : "WAICULA"
  },
  {
    "code" : "831",
    "display" : "WAIDANU"
  },
  {
    "code" : "11070",
    "display" : "WAIDAVUI"
  },
  {
    "code" : "4722",
    "display" : "WAIDRA"
  },
  {
    "code" : "5263",
    "display" : "WAIDRAICAKE"
  },
  {
    "code" : "5261",
    "display" : "WAIDRAIRA"
  },
  {
    "code" : "5506",
    "display" : "WAIDRANU"
  },
  {
    "code" : "6316",
    "display" : "WAIDRANU"
  },
  {
    "code" : "11002",
    "display" : "WAIDREU"
  },
  {
    "code" : "4434",
    "display" : "WAIDREUDREU"
  },
  {
    "code" : "8119",
    "display" : "WAIDRIWA"
  },
  {
    "code" : "10529",
    "display" : "WAIDROKA"
  },
  {
    "code" : "7336",
    "display" : "WAIDROMU"
  },
  {
    "code" : "3151",
    "display" : "WAIDRUDRE"
  },
  {
    "code" : "12815",
    "display" : "WAIDUA"
  },
  {
    "code" : "1198",
    "display" : "WAIKALOU"
  },
  {
    "code" : "7362",
    "display" : "WAIKALOU"
  },
  {
    "code" : "3759",
    "display" : "WAIKAMETE"
  },
  {
    "code" : "2043",
    "display" : "WAIKAVA"
  },
  {
    "code" : "9879",
    "display" : "WAIKELIA"
  },
  {
    "code" : "6829",
    "display" : "WAIKELOKELO"
  },
  {
    "code" : "10262",
    "display" : "WAIKEREKERE"
  },
  {
    "code" : "6801",
    "display" : "WAIKILO"
  },
  {
    "code" : "6416",
    "display" : "WAIKILOA"
  },
  {
    "code" : "1364",
    "display" : "WAIKORO"
  },
  {
    "code" : "6504",
    "display" : "WAIKOVU"
  },
  {
    "code" : "6552",
    "display" : "WAIKOVU"
  },
  {
    "code" : "6566",
    "display" : "WAIKOVU"
  },
  {
    "code" : "3183",
    "display" : "WAIKURUCALA"
  },
  {
    "code" : "3259",
    "display" : "WAILABU"
  },
  {
    "code" : "2857",
    "display" : "WAILADA"
  },
  {
    "code" : "10702",
    "display" : "WAILAILAI"
  },
  {
    "code" : "1837",
    "display" : "WAILAILAI"
  },
  {
    "code" : "3741",
    "display" : "WAILAILAI"
  },
  {
    "code" : "4065",
    "display" : "WAILAILAI"
  },
  {
    "code" : "4395",
    "display" : "WAILAILAI"
  },
  {
    "code" : "6625",
    "display" : "WAILAILAI"
  },
  {
    "code" : "9041",
    "display" : "WAILAILAI"
  },
  {
    "code" : "9212",
    "display" : "WAILAILAI"
  },
  {
    "code" : "4186",
    "display" : "WAILAILAI (GONEULU)"
  },
  {
    "code" : "10985",
    "display" : "WAILAKENA"
  },
  {
    "code" : "1627",
    "display" : "WAILAVO"
  },
  {
    "code" : "3966",
    "display" : "WAILE"
  },
  {
    "code" : "6721",
    "display" : "WAILEA"
  },
  {
    "code" : "12552",
    "display" : "WAILEVU"
  },
  {
    "code" : "12569",
    "display" : "WAILEVU"
  },
  {
    "code" : "12667",
    "display" : "WAILEVU"
  },
  {
    "code" : "12819",
    "display" : "WAILEVU"
  },
  {
    "code" : "1691",
    "display" : "WAILEVU"
  },
  {
    "code" : "1867",
    "display" : "WAILEVU"
  },
  {
    "code" : "2066",
    "display" : "WAILEVU"
  },
  {
    "code" : "2519",
    "display" : "WAILEVU"
  },
  {
    "code" : "2928",
    "display" : "WAILEVU"
  },
  {
    "code" : "2954",
    "display" : "WAILEVU"
  },
  {
    "code" : "3303",
    "display" : "WAILEVU"
  },
  {
    "code" : "3359",
    "display" : "WAILEVU"
  },
  {
    "code" : "3622",
    "display" : "WAILEVU"
  },
  {
    "code" : "3736",
    "display" : "WAILEVU"
  },
  {
    "code" : "3754",
    "display" : "WAILEVU"
  },
  {
    "code" : "3924",
    "display" : "WAILEVU"
  },
  {
    "code" : "5109",
    "display" : "WAILEVU"
  },
  {
    "code" : "5468",
    "display" : "WAILEVU"
  },
  {
    "code" : "7795",
    "display" : "WAILEVU"
  },
  {
    "code" : "7923",
    "display" : "WAILEVU"
  },
  {
    "code" : "8837",
    "display" : "WAILEVU"
  },
  {
    "code" : "8892",
    "display" : "WAILEVU"
  },
  {
    "code" : "8971",
    "display" : "WAILEVU"
  },
  {
    "code" : "8991",
    "display" : "WAILEVU"
  },
  {
    "code" : "9455",
    "display" : "WAILEVU"
  },
  {
    "code" : "9504",
    "display" : "WAILEVU"
  },
  {
    "code" : "8938",
    "display" : "WAILEVU (KAI WAILEVU)"
  },
  {
    "code" : "6872",
    "display" : "WAILILIWA"
  },
  {
    "code" : "4332",
    "display" : "WAILIWALIWA"
  },
  {
    "code" : "4192",
    "display" : "WAILOA"
  },
  {
    "code" : "6539",
    "display" : "WAILOA"
  },
  {
    "code" : "2499",
    "display" : "WAILOALOA"
  },
  {
    "code" : "4067",
    "display" : "WAILOLI"
  },
  {
    "code" : "10621",
    "display" : "WAILUMU"
  },
  {
    "code" : "2224",
    "display" : "WAIMA"
  },
  {
    "code" : "2383",
    "display" : "WAIMACA"
  },
  {
    "code" : "7346",
    "display" : "WAIMACA"
  },
  {
    "code" : "2678",
    "display" : "WAIMACAMACA"
  },
  {
    "code" : "4225",
    "display" : "WAIMACI"
  },
  {
    "code" : "5114",
    "display" : "WAIMAKILU"
  },
  {
    "code" : "7806",
    "display" : "WAIMAKO"
  },
  {
    "code" : "2641",
    "display" : "WAIMALA"
  },
  {
    "code" : "5017",
    "display" : "WAIMALAILAI"
  },
  {
    "code" : "11199",
    "display" : "WAIMALE"
  },
  {
    "code" : "8446",
    "display" : "WAIMALUA"
  },
  {
    "code" : "12379",
    "display" : "WAIMANU"
  },
  {
    "code" : "8893",
    "display" : "WAIMARE"
  },
  {
    "code" : "11239",
    "display" : "WAIMARO"
  },
  {
    "code" : "5071",
    "display" : "WAIMARO"
  },
  {
    "code" : "5588",
    "display" : "WAIMARO"
  },
  {
    "code" : "7136",
    "display" : "WAIMARO"
  },
  {
    "code" : "7151",
    "display" : "WAIMARO"
  },
  {
    "code" : "7159",
    "display" : "WAIMARO"
  },
  {
    "code" : "7684",
    "display" : "WAIMARO"
  },
  {
    "code" : "9049",
    "display" : "WAIMARO"
  },
  {
    "code" : "11200",
    "display" : "WAIMATE"
  },
  {
    "code" : "2642",
    "display" : "WAIMOTU"
  },
  {
    "code" : "9858",
    "display" : "WAINABENA"
  },
  {
    "code" : "7640",
    "display" : "WAINABORO"
  },
  {
    "code" : "7747",
    "display" : "WAINADAVELOA"
  },
  {
    "code" : "6920",
    "display" : "WAINADAWA"
  },
  {
    "code" : "4712",
    "display" : "WAINAKAVIKA"
  },
  {
    "code" : "7660",
    "display" : "WAINALONA"
  },
  {
    "code" : "9614",
    "display" : "WAINASAGA"
  },
  {
    "code" : "10653",
    "display" : "WAINASUE"
  },
  {
    "code" : "12614",
    "display" : "WAINEKE"
  },
  {
    "code" : "3742",
    "display" : "WAINI"
  },
  {
    "code" : "11117",
    "display" : "WAINIDINU"
  },
  {
    "code" : "2454",
    "display" : "WAINIGADRU"
  },
  {
    "code" : "3171",
    "display" : "WAINIGATA"
  },
  {
    "code" : "10531",
    "display" : "WAINIKA"
  },
  {
    "code" : "6698",
    "display" : "WAINIKAI"
  },
  {
    "code" : "2297",
    "display" : "WAINIKELI"
  },
  {
    "code" : "4350",
    "display" : "WAINIKELI"
  },
  {
    "code" : "5526",
    "display" : "WAINIKELI"
  },
  {
    "code" : "2298",
    "display" : "WAINIKELILEWENA"
  },
  {
    "code" : "6319",
    "display" : "WAINIKORO"
  },
  {
    "code" : "11747",
    "display" : "WAINIKOVI"
  },
  {
    "code" : "10780",
    "display" : "WAINIKURO"
  },
  {
    "code" : "284",
    "display" : "WAINILE"
  },
  {
    "code" : "7348",
    "display" : "WAINILIA"
  },
  {
    "code" : "2344",
    "display" : "WAINIMANIMA"
  },
  {
    "code" : "7001",
    "display" : "WAINIMOTO"
  },
  {
    "code" : "2241",
    "display" : "WAININIU"
  },
  {
    "code" : "6998",
    "display" : "WAINIQARUA"
  },
  {
    "code" : "5841",
    "display" : "WAINIQELE"
  },
  {
    "code" : "5888",
    "display" : "WAINIQELE"
  },
  {
    "code" : "5940",
    "display" : "WAINIQEU"
  },
  {
    "code" : "5961",
    "display" : "WAINISEVU"
  },
  {
    "code" : "1972",
    "display" : "WAINISICI"
  },
  {
    "code" : "3152",
    "display" : "WAINISICI"
  },
  {
    "code" : "1279",
    "display" : "WAINITANA"
  },
  {
    "code" : "5178",
    "display" : "WAINITELA"
  },
  {
    "code" : "10831",
    "display" : "WAINIULAWE"
  },
  {
    "code" : "5870",
    "display" : "WAINIURA"
  },
  {
    "code" : "2264",
    "display" : "WAINIVAVA"
  },
  {
    "code" : "9779",
    "display" : "WAINIVESI"
  },
  {
    "code" : "9322",
    "display" : "WAINIVOLA"
  },
  {
    "code" : "4805",
    "display" : "WAINIWAU"
  },
  {
    "code" : "10591",
    "display" : "WAINIYAKU"
  },
  {
    "code" : "2183",
    "display" : "WAINIYAKU"
  },
  {
    "code" : "2265",
    "display" : "WAINIYAROVA"
  },
  {
    "code" : "6142",
    "display" : "WAINOVO"
  },
  {
    "code" : "10767",
    "display" : "WAINUBU"
  },
  {
    "code" : "3668",
    "display" : "WAINUBU"
  },
  {
    "code" : "6267",
    "display" : "WAINUNU"
  },
  {
    "code" : "9641",
    "display" : "WAINUNU"
  },
  {
    "code" : "9736",
    "display" : "WAINUNU"
  },
  {
    "code" : "4021",
    "display" : "WAIPOA"
  },
  {
    "code" : "1848",
    "display" : "WAIQAQA"
  },
  {
    "code" : "4792",
    "display" : "WAIRAMO"
  },
  {
    "code" : "12736",
    "display" : "WAIRIKI"
  },
  {
    "code" : "2435",
    "display" : "WAIRIKILEVU"
  },
  {
    "code" : "2269",
    "display" : "WAIRIVIA"
  },
  {
    "code" : "11231",
    "display" : "WAIROA"
  },
  {
    "code" : "10356",
    "display" : "WAIRUA"
  },
  {
    "code" : "11411",
    "display" : "WAIRUA"
  },
  {
    "code" : "12421",
    "display" : "WAIRUA"
  },
  {
    "code" : "4323",
    "display" : "WAIRUA"
  },
  {
    "code" : "12304",
    "display" : "WAIRUKU"
  },
  {
    "code" : "2328",
    "display" : "WAIRUKU"
  },
  {
    "code" : "2686",
    "display" : "WAIRUKU"
  },
  {
    "code" : "2768",
    "display" : "WAIRUKU"
  },
  {
    "code" : "9677",
    "display" : "WAIRUKU"
  },
  {
    "code" : "12307",
    "display" : "WAIRURU"
  },
  {
    "code" : "12608",
    "display" : "WAISA"
  },
  {
    "code" : "12639",
    "display" : "WAISA"
  },
  {
    "code" : "4061",
    "display" : "WAISA"
  },
  {
    "code" : "6875",
    "display" : "WAISA"
  },
  {
    "code" : "7528",
    "display" : "WAISA"
  },
  {
    "code" : "6364",
    "display" : "WAISAI"
  },
  {
    "code" : "800",
    "display" : "WAISAI"
  },
  {
    "code" : "2965",
    "display" : "WAISALI"
  },
  {
    "code" : "6472",
    "display" : "WAISALI"
  },
  {
    "code" : "5881",
    "display" : "WAISAVU"
  },
  {
    "code" : "6216",
    "display" : "WAISAVU"
  },
  {
    "code" : "12121",
    "display" : "WAISERE"
  },
  {
    "code" : "10547",
    "display" : "WAISERUA"
  },
  {
    "code" : "2662",
    "display" : "WAISEU"
  },
  {
    "code" : "11049",
    "display" : "WAISEVU"
  },
  {
    "code" : "1928",
    "display" : "WAISEVU"
  },
  {
    "code" : "7360",
    "display" : "WAISEVUGA"
  },
  {
    "code" : "5466",
    "display" : "WAISIKITI"
  },
  {
    "code" : "7137",
    "display" : "WAISOBUTU"
  },
  {
    "code" : "12701",
    "display" : "WAISOMIA"
  },
  {
    "code" : "1974",
    "display" : "WAISOMO"
  },
  {
    "code" : "2549",
    "display" : "WAISOMO"
  },
  {
    "code" : "10910",
    "display" : "WAISOUSOU"
  },
  {
    "code" : "3365",
    "display" : "WAITABU"
  },
  {
    "code" : "10572",
    "display" : "WAITABUA"
  },
  {
    "code" : "10684",
    "display" : "WAITABUA"
  },
  {
    "code" : "10793",
    "display" : "WAITABUA"
  },
  {
    "code" : "11043",
    "display" : "WAITABUA"
  },
  {
    "code" : "7145",
    "display" : "WAITABUA"
  },
  {
    "code" : "3672",
    "display" : "WAITADRA"
  },
  {
    "code" : "12846",
    "display" : "WAITAGI"
  },
  {
    "code" : "6409",
    "display" : "WAITAGICI"
  },
  {
    "code" : "10865",
    "display" : "WAITAGITAGI"
  },
  {
    "code" : "11137",
    "display" : "WAITAGITAGI"
  },
  {
    "code" : "1452",
    "display" : "WAITAGITAGI"
  },
  {
    "code" : "6861",
    "display" : "WAITAGITAGI"
  },
  {
    "code" : "6427",
    "display" : "WAITAKALA"
  },
  {
    "code" : "6691",
    "display" : "WAITAKALA"
  },
  {
    "code" : "5492",
    "display" : "WAITALETALE"
  },
  {
    "code" : "11634",
    "display" : "WAITAMIA"
  },
  {
    "code" : "6239",
    "display" : "WAITAPU"
  },
  {
    "code" : "9652",
    "display" : "WAITAQA"
  },
  {
    "code" : "9945",
    "display" : "WAITAQA"
  },
  {
    "code" : "10791",
    "display" : "WAITIKAI"
  },
  {
    "code" : "10202",
    "display" : "WAITOBO"
  },
  {
    "code" : "12810",
    "display" : "WAITORA"
  },
  {
    "code" : "3555",
    "display" : "WAITOVU"
  },
  {
    "code" : "11348",
    "display" : "WAITUI"
  },
  {
    "code" : "11356",
    "display" : "WAITUI"
  },
  {
    "code" : "6976",
    "display" : "WAITUITUI"
  },
  {
    "code" : "4456",
    "display" : "WAITUKI"
  },
  {
    "code" : "6429",
    "display" : "WAITUKIA"
  },
  {
    "code" : "7634",
    "display" : "WAITURU"
  },
  {
    "code" : "12184",
    "display" : "WAITURUTURU"
  },
  {
    "code" : "4909",
    "display" : "WAITURUTURU"
  },
  {
    "code" : "4420",
    "display" : "WAIVASI"
  },
  {
    "code" : "7513",
    "display" : "WAIVATU"
  },
  {
    "code" : "74",
    "display" : "WAIVELURI"
  },
  {
    "code" : "5265",
    "display" : "WAIVIROCA"
  },
  {
    "code" : "6959",
    "display" : "WAIVITORA"
  },
  {
    "code" : "5377",
    "display" : "WAIVOLITA"
  },
  {
    "code" : "10297",
    "display" : "WAIVOSA"
  },
  {
    "code" : "12556",
    "display" : "WAIVOU"
  },
  {
    "code" : "2003",
    "display" : "WAIVOU"
  },
  {
    "code" : "6430",
    "display" : "WAIVULA"
  },
  {
    "code" : "7403",
    "display" : "WAIVULA"
  },
  {
    "code" : "11014",
    "display" : "WAIWAI"
  },
  {
    "code" : "2944",
    "display" : "WAIWAI"
  },
  {
    "code" : "529",
    "display" : "WAIWAIMACA"
  },
  {
    "code" : "513",
    "display" : "WAIWAITUI"
  },
  {
    "code" : "2675",
    "display" : "WAIWALIWALI"
  },
  {
    "code" : "6445",
    "display" : "WAIYAQIA"
  },
  {
    "code" : "8894",
    "display" : "WAKALOU (KAI VATUBOKO)"
  },
  {
    "code" : "8601",
    "display" : "WAKAVERE"
  },
  {
    "code" : "11649",
    "display" : "WAKAYA"
  },
  {
    "code" : "11904",
    "display" : "WAKAYA"
  },
  {
    "code" : "4243",
    "display" : "WAKAYA"
  },
  {
    "code" : "5252",
    "display" : "WAKAYA"
  },
  {
    "code" : "5612",
    "display" : "WAKAYA"
  },
  {
    "code" : "4511",
    "display" : "WAKAYALAILAI"
  },
  {
    "code" : "2217",
    "display" : "WAKEA"
  },
  {
    "code" : "4103",
    "display" : "WAKO"
  },
  {
    "code" : "8754",
    "display" : "WALA"
  },
  {
    "code" : "4187",
    "display" : "WALAKEWA"
  },
  {
    "code" : "2700",
    "display" : "WALAWALA"
  },
  {
    "code" : "1231",
    "display" : "WALU"
  },
  {
    "code" : "8184",
    "display" : "WALUWALU"
  },
  {
    "code" : "9913",
    "display" : "WAMARO"
  },
  {
    "code" : "10118",
    "display" : "WANAVATU"
  },
  {
    "code" : "10122",
    "display" : "WANAVATU"
  },
  {
    "code" : "2194",
    "display" : "WANIMAKILU"
  },
  {
    "code" : "9458",
    "display" : "WANIVOLA"
  },
  {
    "code" : "3991",
    "display" : "WAQABALAVU"
  },
  {
    "code" : "8602",
    "display" : "WAQALIQALI"
  },
  {
    "code" : "4275",
    "display" : "WAQATALACA"
  },
  {
    "code" : "5335",
    "display" : "WAQATALACA"
  },
  {
    "code" : "8931",
    "display" : "WAQATUBARUA"
  },
  {
    "code" : "9262",
    "display" : "WAQAVO"
  },
  {
    "code" : "8637",
    "display" : "WARALUMU"
  },
  {
    "code" : "2741",
    "display" : "WARASEA"
  },
  {
    "code" : "6464",
    "display" : "WARI"
  },
  {
    "code" : "937",
    "display" : "WARIBUTA"
  },
  {
    "code" : "7744",
    "display" : "WARICAGO"
  },
  {
    "code" : "2920",
    "display" : "WARIYAKO"
  },
  {
    "code" : "4236",
    "display" : "WAROKA"
  },
  {
    "code" : "7723",
    "display" : "WARUCIA"
  },
  {
    "code" : "8950",
    "display" : "WARUMATAI"
  },
  {
    "code" : "1843",
    "display" : "WASA"
  },
  {
    "code" : "5877",
    "display" : "WASAVULU"
  },
  {
    "code" : "6037",
    "display" : "WASAVULU"
  },
  {
    "code" : "6104",
    "display" : "WASAVULU"
  },
  {
    "code" : "6301",
    "display" : "WASAVULU"
  },
  {
    "code" : "6407",
    "display" : "WASAVULU"
  },
  {
    "code" : "6502",
    "display" : "WASAVULU"
  },
  {
    "code" : "8762",
    "display" : "WASEWA"
  },
  {
    "code" : "2251",
    "display" : "WASOKI"
  },
  {
    "code" : "2032",
    "display" : "WATIA"
  },
  {
    "code" : "6422",
    "display" : "WATUVA"
  },
  {
    "code" : "4916",
    "display" : "WAUSOMO"
  },
  {
    "code" : "10813",
    "display" : "WAUWA"
  },
  {
    "code" : "2493",
    "display" : "WAVU"
  },
  {
    "code" : "1163",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "1430",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "785",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "832",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "9673",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "9800",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "7548",
    "display" : "WAWABURE"
  },
  {
    "code" : "6809",
    "display" : "WAWAECOLO"
  },
  {
    "code" : "6404",
    "display" : "WAWARI"
  },
  {
    "code" : "6689",
    "display" : "WAWARI"
  },
  {
    "code" : "8155",
    "display" : "WAYA"
  },
  {
    "code" : "9097",
    "display" : "WEDALAU"
  },
  {
    "code" : "9186",
    "display" : "WEDALAU (KAI WEDALAU)"
  },
  {
    "code" : "703",
    "display" : "WEKA"
  },
  {
    "code" : "5356",
    "display" : "WELAGI"
  },
  {
    "code" : "2148",
    "display" : "WELITOA"
  },
  {
    "code" : "5056",
    "display" : "WELITOA"
  },
  {
    "code" : "2075",
    "display" : "WENI"
  },
  {
    "code" : "8239",
    "display" : "WENIODA"
  },
  {
    "code" : "128",
    "display" : "WENIVESI"
  },
  {
    "code" : "230",
    "display" : "WERECAKACA"
  },
  {
    "code" : "2774",
    "display" : "WEREKANUNU"
  },
  {
    "code" : "622",
    "display" : "WERELEVU"
  },
  {
    "code" : "8419",
    "display" : "WERENIDRI"
  },
  {
    "code" : "8166",
    "display" : "WEREVANI"
  },
  {
    "code" : "540",
    "display" : "WEREYANITU"
  },
  {
    "code" : "2931",
    "display" : "WEYA"
  },
  {
    "code" : "175",
    "display" : "X"
  },
  {
    "code" : "4687",
    "display" : "X"
  },
  {
    "code" : "9114",
    "display" : "X"
  },
  {
    "code" : "9502",
    "display" : "X"
  },
  {
    "code" : "292",
    "display" : "XVUNAKAVIKA"
  },
  {
    "code" : "9925",
    "display" : "YABA"
  },
  {
    "code" : "8697",
    "display" : "YABERUSU"
  },
  {
    "code" : "510",
    "display" : "YABOLA"
  },
  {
    "code" : "11422",
    "display" : "YABU"
  },
  {
    "code" : "11447",
    "display" : "YABU"
  },
  {
    "code" : "5306",
    "display" : "YACATA"
  },
  {
    "code" : "9514",
    "display" : "YACATA"
  },
  {
    "code" : "8375",
    "display" : "YADRILI"
  },
  {
    "code" : "1006",
    "display" : "YADRONU"
  },
  {
    "code" : "1057",
    "display" : "YADU"
  },
  {
    "code" : "10339",
    "display" : "YADUA"
  },
  {
    "code" : "992",
    "display" : "YADUITOVU"
  },
  {
    "code" : "654",
    "display" : "YAI"
  },
  {
    "code" : "4300",
    "display" : "YAIRA"
  },
  {
    "code" : "1031",
    "display" : "YAKETE"
  },
  {
    "code" : "3342",
    "display" : "YAKOVA"
  },
  {
    "code" : "8338",
    "display" : "YALAMARAWA"
  },
  {
    "code" : "506",
    "display" : "YALATINA"
  },
  {
    "code" : "2801",
    "display" : "YALAVATAKELO"
  },
  {
    "code" : "2067",
    "display" : "YALAVE"
  },
  {
    "code" : "6623",
    "display" : "YALAVESI"
  },
  {
    "code" : "8257",
    "display" : "YALE"
  },
  {
    "code" : "6620",
    "display" : "YALELE"
  },
  {
    "code" : "7556",
    "display" : "YALOI"
  },
  {
    "code" : "9493",
    "display" : "YALOVIA"
  },
  {
    "code" : "12113",
    "display" : "YALOWA"
  },
  {
    "code" : "3912",
    "display" : "YALUWA"
  },
  {
    "code" : "976",
    "display" : "YAMUA"
  },
  {
    "code" : "3620",
    "display" : "YANAWANAWA"
  },
  {
    "code" : "4406",
    "display" : "YANUBU"
  },
  {
    "code" : "8230",
    "display" : "YAQETA"
  },
  {
    "code" : "6577",
    "display" : "YARAWA"
  },
  {
    "code" : "4231",
    "display" : "YARO"
  },
  {
    "code" : "2030",
    "display" : "YAROI"
  },
  {
    "code" : "2881",
    "display" : "YAROI"
  },
  {
    "code" : "4201",
    "display" : "YAROVI"
  },
  {
    "code" : "7095",
    "display" : "YASA"
  },
  {
    "code" : "3351",
    "display" : "YASANIWAI"
  },
  {
    "code" : "12920",
    "display" : "YASAWA"
  },
  {
    "code" : "2467",
    "display" : "YASAWA"
  },
  {
    "code" : "530",
    "display" : "YASAWA"
  },
  {
    "code" : "8856",
    "display" : "YASAWA"
  },
  {
    "code" : "8946",
    "display" : "YASAWA"
  },
  {
    "code" : "9603",
    "display" : "YASAWA"
  },
  {
    "code" : "3266",
    "display" : "YASAYASAWAI"
  },
  {
    "code" : "2283",
    "display" : "YATAFU"
  },
  {
    "code" : "4397",
    "display" : "YATUBABA"
  },
  {
    "code" : "4424",
    "display" : "YATUNAKORO"
  },
  {
    "code" : "4398",
    "display" : "YATUSAWANA"
  },
  {
    "code" : "6287",
    "display" : "YAUDIGI"
  },
  {
    "code" : "4223",
    "display" : "YAUKORO"
  },
  {
    "code" : "8853",
    "display" : "YAULAGI"
  },
  {
    "code" : "2693",
    "display" : "YAUTIBI"
  },
  {
    "code" : "2869",
    "display" : "YAUTIBI"
  },
  {
    "code" : "2455",
    "display" : "YAUVA"
  },
  {
    "code" : "1978",
    "display" : "YAUVULA"
  },
  {
    "code" : "1628",
    "display" : "YAVA"
  },
  {
    "code" : "6227",
    "display" : "YAVAI"
  },
  {
    "code" : "6128",
    "display" : "YAVEA"
  },
  {
    "code" : "2206",
    "display" : "YAVU"
  },
  {
    "code" : "2471",
    "display" : "YAVU"
  },
  {
    "code" : "8167",
    "display" : "YAVUBALAVU"
  },
  {
    "code" : "8409",
    "display" : "YAVUBALAVU"
  },
  {
    "code" : "727",
    "display" : "YAVUKANIKANI"
  },
  {
    "code" : "717",
    "display" : "YAVULAGI"
  },
  {
    "code" : "113",
    "display" : "YAVULAGILAGI"
  },
  {
    "code" : "8509",
    "display" : "YAVULAGILAGI"
  },
  {
    "code" : "9144",
    "display" : "YAVULAGILAGI"
  },
  {
    "code" : "9408",
    "display" : "YAVULAGILAGI"
  },
  {
    "code" : "9142",
    "display" : "YAVULEVU"
  },
  {
    "code" : "9562",
    "display" : "YAVULEVU"
  },
  {
    "code" : "4198",
    "display" : "YAVULIKU"
  },
  {
    "code" : "668",
    "display" : "YAVULO"
  },
  {
    "code" : "8350",
    "display" : "YAVUNABOGI"
  },
  {
    "code" : "1023",
    "display" : "YAVUSA"
  },
  {
    "code" : "4408",
    "display" : "YAVUSA"
  },
  {
    "code" : "2227",
    "display" : "YAVUSABETE"
  },
  {
    "code" : "1849",
    "display" : "YAVUSAGOSAGO"
  },
  {
    "code" : "6865",
    "display" : "YAVUSAKACIKACI"
  },
  {
    "code" : "6895",
    "display" : "YAVUSAKACIKACI"
  },
  {
    "code" : "6970",
    "display" : "YAVUSAKACIKACI"
  },
  {
    "code" : "7004",
    "display" : "YAVUSAKACIKACI"
  },
  {
    "code" : "12806",
    "display" : "YAVUSAKALOU"
  },
  {
    "code" : "12859",
    "display" : "YAVUSAKALOU"
  },
  {
    "code" : "7088",
    "display" : "YAVUSAMATA"
  },
  {
    "code" : "4368",
    "display" : "YAVUSAMATAI"
  },
  {
    "code" : "4922",
    "display" : "YAVUSARATAVUTO (KAI KORO)"
  },
  {
    "code" : "1112",
    "display" : "YAVUSARATU"
  },
  {
    "code" : "7048",
    "display" : "YAVUSAROKOTUIVUNA"
  },
  {
    "code" : "7231",
    "display" : "YAVUSAROKOVASA"
  },
  {
    "code" : "5405",
    "display" : "YAVUSATOA"
  },
  {
    "code" : "3599",
    "display" : "YAVUSATU"
  },
  {
    "code" : "8784",
    "display" : "YAVUSATU"
  },
  {
    "code" : "6314",
    "display" : "YAVUSESE"
  },
  {
    "code" : "6571",
    "display" : "YAVUSESE"
  },
  {
    "code" : "8190",
    "display" : "YAVUSILA"
  },
  {
    "code" : "2687",
    "display" : "YAVUSOMO"
  },
  {
    "code" : "114",
    "display" : "YAVUTU"
  },
  {
    "code" : "140",
    "display" : "YAVUTU"
  },
  {
    "code" : "317",
    "display" : "YAVUTU"
  },
  {
    "code" : "3796",
    "display" : "YAVUTU"
  },
  {
    "code" : "3809",
    "display" : "YAVUTU"
  },
  {
    "code" : "3817",
    "display" : "YAVUTU"
  },
  {
    "code" : "3895",
    "display" : "YAVUTU"
  },
  {
    "code" : "409",
    "display" : "YAVUTU"
  },
  {
    "code" : "8334",
    "display" : "YAVUTU"
  },
  {
    "code" : "5538",
    "display" : "YAWA"
  },
  {
    "code" : "6413",
    "display" : "YAWAKISI"
  },
  {
    "code" : "5395",
    "display" : "YAWALEVU"
  },
  {
    "code" : "6414",
    "display" : "YAWALEVU"
  },
  {
    "code" : "4258",
    "display" : "YAWALEVUIMATA"
  },
  {
    "code" : "979",
    "display" : "YAWEKATA"
  },
  {
    "code" : "1014",
    "display" : "YAWINI"
  }]
}

```
