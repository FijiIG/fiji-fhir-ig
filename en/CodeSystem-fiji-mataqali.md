# Fiji Mataqali CodeSystem - Draft Fiji Core Implementation Guide v0.9.4

## CodeSystem: Fiji Mataqali CodeSystem 

This Code system is referenced in the definition of the following value sets:

* [Fiji Mataqali Value Set](ValueSet-fiji-mataqali.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "fiji-mataqali",
  "url" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-mataqali",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.16.3"
  }],
  "version" : "0.9.4",
  "name" : "FijiMataqaliCS",
  "title" : "Fiji Mataqali CodeSystem",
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
  "description" : "A code system representing Mataqali for use in healthcare information exchange.\n\nCodes and display names below are derived from authoritative Fiji administrative dataset in 'Reference Data For FHIR IG.xlsx' workbook (see Docs).\n\nERRORS in source data (rows not written to the .fsh file)\nRow 132: description has no alphanumeric characters: '????'  [code='361', description='????']\nRow 133: description has no alphanumeric characters: '????'  [code='363', description='????']\nRow 134: description has no alphanumeric characters: '????'  [code='380', description='????']\nRow 135: description has no alphanumeric characters: '????'  [code='384', description='????']\nRow 136: description has no alphanumeric characters: '????'  [code='4251', description='????']\nRow 137: description has no alphanumeric characters: '????'  [code='82', description='????']",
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
  "count" : 6533,
  "concept" : [{
    "code" : "2865",
    "display" : "(BUCAIRA)"
  },
  {
    "code" : "4321",
    "display" : "(DEWALA)(YAV.WAILEVU)"
  },
  {
    "code" : "2768",
    "display" : "(KAI NADUGU)"
  },
  {
    "code" : "4786",
    "display" : "(KAI NAYAMOTU/BUA)"
  },
  {
    "code" : "2852",
    "display" : "(KAI TOGA)"
  },
  {
    "code" : "3580",
    "display" : "(KAI WAILEVU)"
  },
  {
    "code" : "2836",
    "display" : "(LALINI)"
  },
  {
    "code" : "51",
    "display" : "(MAQT.MATANIBOLA)"
  },
  {
    "code" : "394",
    "display" : "(MASTQ.BUASALI)"
  },
  {
    "code" : "39",
    "display" : "(MATQ.BATINIVATU)"
  },
  {
    "code" : "65",
    "display" : "(MATQ.BATINIVATU)"
  },
  {
    "code" : "96",
    "display" : "(MATQ.BATINIVATU)"
  },
  {
    "code" : "34",
    "display" : "(MATQ.BATIRI)"
  },
  {
    "code" : "86",
    "display" : "(MATQ.BATIRIBALAVU)"
  },
  {
    "code" : "22",
    "display" : "(MATQ.BAU)"
  },
  {
    "code" : "19",
    "display" : "(MATQ.BOTILAKI)"
  },
  {
    "code" : "229",
    "display" : "(MATQ.BUA)"
  },
  {
    "code" : "186",
    "display" : "(MATQ.BUASALI)"
  },
  {
    "code" : "4125",
    "display" : "(MATQ.BUCONA)"
  },
  {
    "code" : "4136",
    "display" : "(MATQ.BUCONA)"
  },
  {
    "code" : "6",
    "display" : "(MATQ.BULETE)"
  },
  {
    "code" : "77",
    "display" : "(MATQ.DARATALEVU)"
  },
  {
    "code" : "4055",
    "display" : "(MATQ.DAUNIYARAWA)"
  },
  {
    "code" : "4134",
    "display" : "(MATQ.EKUBU)"
  },
  {
    "code" : "356",
    "display" : "(MATQ.ELOTO)"
  },
  {
    "code" : "434",
    "display" : "(MATQ.ELUVUKA)"
  },
  {
    "code" : "79",
    "display" : "(MATQ.KAWA)"
  },
  {
    "code" : "4064",
    "display" : "(MATQ.KETENARUKUSARA)"
  },
  {
    "code" : "451",
    "display" : "(MATQ.KETENATACINI)"
  },
  {
    "code" : "460",
    "display" : "(MATQ.KETENATACINI)"
  },
  {
    "code" : "15",
    "display" : "(MATQ.KETENAVU)"
  },
  {
    "code" : "76",
    "display" : "(MATQ.KORO)"
  },
  {
    "code" : "98",
    "display" : "(MATQ.KOROINABULU)"
  },
  {
    "code" : "90",
    "display" : "(MATQ.KOROKORO)"
  },
  {
    "code" : "83",
    "display" : "(MATQ.KOROVOU)"
  },
  {
    "code" : "210",
    "display" : "(MATQ.LEWEILOLO)"
  },
  {
    "code" : "4049",
    "display" : "(MATQ.LEWEIONO)"
  },
  {
    "code" : "385",
    "display" : "(MATQ.LOVONATAKUBU)"
  },
  {
    "code" : "463",
    "display" : "(MATQ.LOVONATAKUBU)"
  },
  {
    "code" : "3981",
    "display" : "(MATQ.MATANISIGA)"
  },
  {
    "code" : "411",
    "display" : "(MATQ.MATARISIGA)"
  },
  {
    "code" : "45",
    "display" : "(MATQ.MOTA)"
  },
  {
    "code" : "435",
    "display" : "(MATQ.NABALACA)"
  },
  {
    "code" : "425",
    "display" : "(MATQ.NABATINIVATU)"
  },
  {
    "code" : "415",
    "display" : "(MATQ.NABILA)"
  },
  {
    "code" : "381",
    "display" : "(MATQ.NABOUWALU)"
  },
  {
    "code" : "438",
    "display" : "(MATQ.NABOUWALU)"
  },
  {
    "code" : "54",
    "display" : "(MATQ.NABUASA)"
  },
  {
    "code" : "60",
    "display" : "(MATQ.NABUASA)"
  },
  {
    "code" : "68",
    "display" : "(MATQ.NABUASA)"
  },
  {
    "code" : "422",
    "display" : "(MATQ.NADUA)"
  },
  {
    "code" : "44",
    "display" : "(MATQ.NADUABASAGA)"
  },
  {
    "code" : "412",
    "display" : "(MATQ.NADULA)"
  },
  {
    "code" : "7",
    "display" : "(MATQ.NADURUWAQA)"
  },
  {
    "code" : "80",
    "display" : "(MATQ.NAILAWA)"
  },
  {
    "code" : "66",
    "display" : "(MATQ.NAISOROSORO)"
  },
  {
    "code" : "1",
    "display" : "(MATQ.NAKOROWALA)"
  },
  {
    "code" : "56",
    "display" : "(MATQ.NAKOROWALA)"
  },
  {
    "code" : "69",
    "display" : "(MATQ.NAKUBUTI)"
  },
  {
    "code" : "213",
    "display" : "(MATQ.NAKURASIGA)"
  },
  {
    "code" : "404",
    "display" : "(MATQ.NAKURUYAWA)"
  },
  {
    "code" : "91",
    "display" : "(MATQ.NAMACUKU"
  },
  {
    "code" : "353",
    "display" : "(MATQ.NAMATUA)"
  },
  {
    "code" : "13",
    "display" : "(MATQ.NAMONA)"
  },
  {
    "code" : "70",
    "display" : "(MATQ.NAQATA"
  },
  {
    "code" : "398",
    "display" : "(MATQ.NASALIVAKARUA)"
  },
  {
    "code" : "215",
    "display" : "(MATQ.NASARU)"
  },
  {
    "code" : "426",
    "display" : "(MATQ.NASARU)"
  },
  {
    "code" : "443",
    "display" : "(MATQ.NASARU)"
  },
  {
    "code" : "4248",
    "display" : "(MATQ.NASAUCOKO)"
  },
  {
    "code" : "446",
    "display" : "(MATQ.NASAUTABU)"
  },
  {
    "code" : "58",
    "display" : "(MATQ.NASIVI)"
  },
  {
    "code" : "53",
    "display" : "(MATQ.NASUKAMOCE)"
  },
  {
    "code" : "306",
    "display" : "(MATQ.NATAUBULA)"
  },
  {
    "code" : "128",
    "display" : "(MATQ.NATAUVESI)"
  },
  {
    "code" : "405",
    "display" : "(MATQ.NATUARUA)"
  },
  {
    "code" : "16",
    "display" : "(MATQ.NAVOLI)"
  },
  {
    "code" : "92",
    "display" : "(MATQ.NAVOLI)"
  },
  {
    "code" : "379",
    "display" : "(MATQ.NAWASAKUBU)"
  },
  {
    "code" : "4056",
    "display" : "(MATQ.NUKU)"
  },
  {
    "code" : "243",
    "display" : "(MATQ.QERELEVU)"
  },
  {
    "code" : "4123",
    "display" : "(MATQ.RARAKAVIDI)"
  },
  {
    "code" : "4127",
    "display" : "(MATQ.RARALEVU"
  },
  {
    "code" : "4282",
    "display" : "(MATQ.SAQILA)"
  },
  {
    "code" : "4117",
    "display" : "(MATQ.SENIBUA)"
  },
  {
    "code" : "4066",
    "display" : "(MATQ.SONARA)"
  },
  {
    "code" : "194",
    "display" : "(MATQ.SUELEVU)"
  },
  {
    "code" : "4240",
    "display" : "(MATQ.SUNA)"
  },
  {
    "code" : "73",
    "display" : "(MATQ.TACINI)"
  },
  {
    "code" : "191",
    "display" : "(MATQ.TOKO)"
  },
  {
    "code" : "95",
    "display" : "(MATQ.TOKO)"
  },
  {
    "code" : "50",
    "display" : "(MATQ.TOVATO)"
  },
  {
    "code" : "88",
    "display" : "(MATQ.TOVATOVA)"
  },
  {
    "code" : "4120",
    "display" : "(MATQ.VADROUKAWA)"
  },
  {
    "code" : "362",
    "display" : "(MATQ.VALEMAGIMAGI)"
  },
  {
    "code" : "67",
    "display" : "(MATQ.VIYAGOIRATU)"
  },
  {
    "code" : "452",
    "display" : "(MATQ.VUNAIVI)"
  },
  {
    "code" : "383",
    "display" : "(MATQ.VUNAMASEI)"
  },
  {
    "code" : "354",
    "display" : "(MATQ.VUNATIVI)"
  },
  {
    "code" : "378",
    "display" : "(MATQ.VUNAVUTU)"
  },
  {
    "code" : "17",
    "display" : "(MATQ.VUNIMASI)"
  },
  {
    "code" : "5",
    "display" : "(MATQ.VUNIMASI)"
  },
  {
    "code" : "55",
    "display" : "(MATQ.VUNIMASI)"
  },
  {
    "code" : "18",
    "display" : "(MATQ.VUNIVAU)"
  },
  {
    "code" : "441",
    "display" : "(MATQ.WAINITABUA)"
  },
  {
    "code" : "445",
    "display" : "(MATQ.WAINITABUA)"
  },
  {
    "code" : "21",
    "display" : "(MATQ.YASAWA)"
  },
  {
    "code" : "40",
    "display" : "(MATQ.YASAWA)"
  },
  {
    "code" : "59",
    "display" : "(MATQ.YASAWA)"
  },
  {
    "code" : "355",
    "display" : "(MATQ.YAVOLI)"
  },
  {
    "code" : "373",
    "display" : "(MATQ.YAVOLI)"
  },
  {
    "code" : "108",
    "display" : "(MTQ.KETENASAU)"
  },
  {
    "code" : "4322",
    "display" : "(NABAQATAI)(YAV.NACOLO)"
  },
  {
    "code" : "4330",
    "display" : "(NAGAGA)(YAV.VITI)"
  },
  {
    "code" : "2795",
    "display" : "(NASESE)"
  },
  {
    "code" : "4323",
    "display" : "(NASESE)(YAV.SAIVOU)"
  },
  {
    "code" : "4979",
    "display" : "(NAVUNIDOI)(YAV.BURENITU)"
  },
  {
    "code" : "5001",
    "display" : "(NAWAQALIVA)(YAV.NAWAQALIVA)"
  },
  {
    "code" : "4790",
    "display" : "(SALAUSA)(YAV.NARAIWAQA)"
  },
  {
    "code" : "104",
    "display" : "(TOKO)"
  },
  {
    "code" : "4331",
    "display" : "(WANA)(YAV.NUBU)"
  },
  {
    "code" : "2769",
    "display" : "(WAVUWAVU)"
  },
  {
    "code" : "4909",
    "display" : "(YAV.KOROLEVU)"
  },
  {
    "code" : "4957",
    "display" : "(YAV.NAKATUTU)"
  },
  {
    "code" : "4324",
    "display" : "(YAV.NAVISAMA)"
  },
  {
    "code" : "4958",
    "display" : "(YAV.NAVUNISAQIWA)"
  },
  {
    "code" : "5246",
    "display" : "(YAV.SAIVOU)(MATARISIGA)"
  },
  {
    "code" : "4800",
    "display" : "(YAV.VITI)"
  },
  {
    "code" : "2898",
    "display" : "(YAVUSA BUCAISAU)"
  },
  {
    "code" : "2941",
    "display" : "(YAVUSA VUNISIKAU)"
  },
  {
    "code" : "6300",
    "display" : "0ATABUWAI(NAITUTU) TK818819"
  },
  {
    "code" : "2321",
    "display" : "AITENE(NAWAIKAMA) TK758759"
  },
  {
    "code" : "767",
    "display" : "AVALEVAKALOLO TK22"
  },
  {
    "code" : "1544",
    "display" : "B NAILAGO(YAV.NASOVATA)"
  },
  {
    "code" : "3423",
    "display" : "BABACEVA TK213"
  },
  {
    "code" : "2487",
    "display" : "BABITU(YAV.NASAU)"
  },
  {
    "code" : "2512",
    "display" : "BABITU(YAV.NASAU)"
  },
  {
    "code" : "4430",
    "display" : "BAIBAI(VITAWA) TK6"
  },
  {
    "code" : "1501",
    "display" : "BAITABU(NAVUATU) TK185-187"
  },
  {
    "code" : "1389",
    "display" : "BAKIBAKI (VATUVONU) TK5152"
  },
  {
    "code" : "5637",
    "display" : "BALA(SULIYAGA) TK553"
  },
  {
    "code" : "137",
    "display" : "BALACA"
  },
  {
    "code" : "1595",
    "display" : "BALAGITA"
  },
  {
    "code" : "2102",
    "display" : "BALAGITA(YAV.WAILAILAI)"
  },
  {
    "code" : "3320",
    "display" : "BALAUMA(VUISIGA) TK:210"
  },
  {
    "code" : "2780",
    "display" : "BALEBALE"
  },
  {
    "code" : "3339",
    "display" : "BALEIMOTO TK255"
  },
  {
    "code" : "5187",
    "display" : "BANACEVA(NAYAULEVU)TK273274"
  },
  {
    "code" : "2476",
    "display" : "BANI"
  },
  {
    "code" : "2853",
    "display" : "BANITO(NASEKULA) TK249"
  },
  {
    "code" : "2709",
    "display" : "BARAKA(NABAVATU) TK684"
  },
  {
    "code" : "1998",
    "display" : "BATI"
  },
  {
    "code" : "2679",
    "display" : "BATIDRADRU(NAVIDAMU) TK608609"
  },
  {
    "code" : "2153",
    "display" : "BATIKADI(NATOKALAU) TK418419"
  },
  {
    "code" : "1969",
    "display" : "BATIKEITUINONO(YAV.KAI NALOTO)"
  },
  {
    "code" : "2595",
    "display" : "BATILEKA TK569570"
  },
  {
    "code" : "6231",
    "display" : "BATILEKALEKA TK961962"
  },
  {
    "code" : "5961",
    "display" : "BATILEKALEKA(VATURUA)TK120-123"
  },
  {
    "code" : "5658",
    "display" : "BATILUVA(YANUCA) TK2425"
  },
  {
    "code" : "236",
    "display" : "BATINAREBA"
  },
  {
    "code" : "5523",
    "display" : "BATINIDRUKA(VISINU) TK309-311"
  },
  {
    "code" : "2802",
    "display" : "BATINIKULA(NASEKULA) TK307308"
  },
  {
    "code" : "3301",
    "display" : "BATINIRARA"
  },
  {
    "code" : "911",
    "display" : "BATINISALAIVANUA TK195"
  },
  {
    "code" : "912",
    "display" : "BATINISALAIVANUA(NALEVU) TK171"
  },
  {
    "code" : "887",
    "display" : "BATINISALAIVANUA(NASAVU)TK166"
  },
  {
    "code" : "888",
    "display" : "BATINISALAIWAI(NALEVU) TK172"
  },
  {
    "code" : "889",
    "display" : "BATINISALAIWAI(NASAVU)TK167"
  },
  {
    "code" : "913",
    "display" : "BATINISALAIWAI(NASOLO)TK196"
  },
  {
    "code" : "1490",
    "display" : "BATINISOLO TK209210"
  },
  {
    "code" : "109",
    "display" : "BATINIVATU"
  },
  {
    "code" : "25",
    "display" : "BATINIVATU TK540-672"
  },
  {
    "code" : "5484",
    "display" : "BATIQA(NABUDRAU) TK170-172"
  },
  {
    "code" : "6128",
    "display" : "BATIRARA"
  },
  {
    "code" : "6306",
    "display" : "BATIRARA(NAKALAWACA) TK799"
  },
  {
    "code" : "1297",
    "display" : "BATIRI"
  },
  {
    "code" : "2866",
    "display" : "BATIRI(MATANIWAI) TK414416"
  },
  {
    "code" : "2684",
    "display" : "BATIRI(NIURUA) TK636"
  },
  {
    "code" : "135",
    "display" : "BATIRIBALAVU"
  },
  {
    "code" : "2122",
    "display" : "BATIVAVANUA:LEVUKAIRA TK123"
  },
  {
    "code" : "61",
    "display" : "BAU"
  },
  {
    "code" : "6455",
    "display" : "BAU(NAYAVU) TK871872"
  },
  {
    "code" : "4189",
    "display" : "BAU(YARO) TK416416A"
  },
  {
    "code" : "1104",
    "display" : "BAU(YAROI) TK562-565"
  },
  {
    "code" : "4833",
    "display" : "BAU(YAV.NAVUVULO)"
  },
  {
    "code" : "1190",
    "display" : "BAVANA(VUINADI) TK117118"
  },
  {
    "code" : "829",
    "display" : "BEKALEVU(NADUA) TK138138A"
  },
  {
    "code" : "313",
    "display" : "BEKASAISAI (NADELEI) TK239"
  },
  {
    "code" : "3023",
    "display" : "BELENI(VUNIKODI) TK753754"
  },
  {
    "code" : "3024",
    "display" : "BELENI(YAV. CUKU)"
  },
  {
    "code" : "234",
    "display" : "BEMANU"
  },
  {
    "code" : "1040",
    "display" : "BENAUICAKE"
  },
  {
    "code" : "1057",
    "display" : "BENAUIRA"
  },
  {
    "code" : "5576",
    "display" : "BERANABUKA(MATAISAU)(NACOKAIKA)"
  },
  {
    "code" : "1953",
    "display" : "BETE"
  },
  {
    "code" : "1982",
    "display" : "BETE"
  },
  {
    "code" : "2419",
    "display" : "BETE"
  },
  {
    "code" : "2513",
    "display" : "BETE"
  },
  {
    "code" : "4315",
    "display" : "BETE"
  },
  {
    "code" : "4758",
    "display" : "BETE"
  },
  {
    "code" : "5736",
    "display" : "BETE"
  },
  {
    "code" : "5382",
    "display" : "BETE (NASIGATOKA) TK55-57"
  },
  {
    "code" : "6158",
    "display" : "BETE (NASINU) TK:620"
  },
  {
    "code" : "2429",
    "display" : "BETE TK865865A"
  },
  {
    "code" : "4730",
    "display" : "BETE(BUREIBAU) TK868"
  },
  {
    "code" : "3810",
    "display" : "BETE(NABAITAVO) TK56"
  },
  {
    "code" : "2547",
    "display" : "BETE(NASAU) TK534536"
  },
  {
    "code" : "1714",
    "display" : "BETE(NUKUNUKU) TK1278"
  },
  {
    "code" : "2558",
    "display" : "BETE(SINUVACA) TK511512"
  },
  {
    "code" : "1976",
    "display" : "BETE(YAV.VUVU)"
  },
  {
    "code" : "2304",
    "display" : "BETELEVU"
  },
  {
    "code" : "224",
    "display" : "BETOVAKABULI"
  },
  {
    "code" : "1198",
    "display" : "BIAUGUNU(VUINADI) TK137138"
  },
  {
    "code" : "303",
    "display" : "BILA"
  },
  {
    "code" : "5643",
    "display" : "BITOLEVU TK37-40"
  },
  {
    "code" : "5649",
    "display" : "BITOLEVU TK5253"
  },
  {
    "code" : "4239",
    "display" : "BITOLEVU(WALA) TK 122123"
  },
  {
    "code" : "2854",
    "display" : "BOKE(NASEKULA) EXTINCT TK:241"
  },
  {
    "code" : "3000",
    "display" : "BOKE(WAILEVU) CSA TK1 EXTINCT"
  },
  {
    "code" : "413",
    "display" : "BOLABOLA"
  },
  {
    "code" : "6240",
    "display" : "BONA (NALOTO) TK:988"
  },
  {
    "code" : "2742",
    "display" : "BONA(VUNISEA) TK714"
  },
  {
    "code" : "416",
    "display" : "BOTELAKI"
  },
  {
    "code" : "4176",
    "display" : "BOTILUVUKA"
  },
  {
    "code" : "1731",
    "display" : "BOUBUNIA(YADRANA) TK12831284"
  },
  {
    "code" : "1898",
    "display" : "BOUCIWA(DAKUILOMALOMA) TK33"
  },
  {
    "code" : "1762",
    "display" : "BOUREWA(DOI) TK1211"
  },
  {
    "code" : "3712",
    "display" : "BOUTA TK19"
  },
  {
    "code" : "3811",
    "display" : "BOUTA(NABAITAVO) TK57"
  },
  {
    "code" : "5581",
    "display" : "BOUTACI"
  },
  {
    "code" : "521",
    "display" : "BOUTOLU(NAMARA)TK41-43"
  },
  {
    "code" : "2954",
    "display" : "BOUTOLU(VUNIVUTU) TK153-155"
  },
  {
    "code" : "4193",
    "display" : "BOUWAQA TK 448 449"
  },
  {
    "code" : "475",
    "display" : "BOUWAQA(TECI) TK142-146"
  },
  {
    "code" : "240",
    "display" : "BUA"
  },
  {
    "code" : "2764",
    "display" : "BUA (KAI KIYA)"
  },
  {
    "code" : "5076",
    "display" : "BUA(YAV.BUA)"
  },
  {
    "code" : "5233",
    "display" : "BUA(YAV.BUA)"
  },
  {
    "code" : "5391",
    "display" : "BUAGATA"
  },
  {
    "code" : "544",
    "display" : "BUAIRA(BUA) TK329330"
  },
  {
    "code" : "439",
    "display" : "BUASALI"
  },
  {
    "code" : "5131",
    "display" : "BUASALI(NABALABALA)TK262263"
  },
  {
    "code" : "3473",
    "display" : "BUASAUNI TK340"
  },
  {
    "code" : "2920",
    "display" : "BUAWAQA(NAKELIKOSO) TK126128   sfsdfsdfsdfsdfdsfs"
  },
  {
    "code" : "4452",
    "display" : "BUBU(YAV.RAVIRAVI)"
  },
  {
    "code" : "1906",
    "display" : "BUCA (LOMALOMA)TK78"
  },
  {
    "code" : "1901",
    "display" : "BUCA(LEVUKANA) TK2324"
  },
  {
    "code" : "1381",
    "display" : "BUCA(VALENI) TK44A"
  },
  {
    "code" : "2137",
    "display" : "BUCA(YAV.NAVUSAIRATU)"
  },
  {
    "code" : "1169",
    "display" : "BUCAIRA(NAYARABALE) TK197-199"
  },
  {
    "code" : "1239",
    "display" : "BUCAKOMOLI(NAVAKURU)CSA967 EXT"
  },
  {
    "code" : "3988",
    "display" : "BUCONA"
  },
  {
    "code" : "5711",
    "display" : "BUKANIBABALE"
  },
  {
    "code" : "545",
    "display" : "BUKEIWAIRUA(BUA) TK328"
  },
  {
    "code" : "113",
    "display" : "BUKUYA(BUKUYA) TK2A"
  },
  {
    "code" : "286",
    "display" : "BULEI(TORE)-TK244-248"
  },
  {
    "code" : "87",
    "display" : "BULETE"
  },
  {
    "code" : "608",
    "display" : "BULEYA(NAMUAVOIVOI) TK456"
  },
  {
    "code" : "697",
    "display" : "BULEYA(YAV.TAVUA)"
  },
  {
    "code" : "541",
    "display" : "BULU"
  },
  {
    "code" : "6088",
    "display" : "BULU (VUCI) TK430-432"
  },
  {
    "code" : "6332",
    "display" : "BULU TK917918"
  },
  {
    "code" : "542",
    "display" : "BULU(YAKANI) TK182-184"
  },
  {
    "code" : "5027",
    "display" : "BULUKINADALI(YAV.NASOQAQA)"
  },
  {
    "code" : "5077",
    "display" : "BULUKINAMASI(SAIVOU) TK363"
  },
  {
    "code" : "5082",
    "display" : "BULUKINAMASI(ULUILAGI)TK372"
  },
  {
    "code" : "3408",
    "display" : "BULUYA"
  },
  {
    "code" : "3829",
    "display" : "BULUYA"
  },
  {
    "code" : "3605",
    "display" : "BULUYA TK460"
  },
  {
    "code" : "2178",
    "display" : "BUNA"
  },
  {
    "code" : "2184",
    "display" : "BUNA"
  },
  {
    "code" : "5337",
    "display" : "BURE"
  },
  {
    "code" : "5346",
    "display" : "BURE"
  },
  {
    "code" : "5406",
    "display" : "BURE"
  },
  {
    "code" : "5338",
    "display" : "BURE (DREKENA) TK118119"
  },
  {
    "code" : "5371",
    "display" : "BURE TK24-26"
  },
  {
    "code" : "5377",
    "display" : "BURE(NAROCIVO) TK47"
  },
  {
    "code" : "5962",
    "display" : "BURE(VATURUA) TK130-132"
  },
  {
    "code" : "5407",
    "display" : "BURE(VUNUKU) TK4040B"
  },
  {
    "code" : "1725",
    "display" : "BURE(WACIWACI) TK12531254"
  },
  {
    "code" : "5401",
    "display" : "BURE(YAV.BURENIVALU)"
  },
  {
    "code" : "3688",
    "display" : "BURECA(REWASAU) TK89"
  },
  {
    "code" : "6323",
    "display" : "BUREDIGO"
  },
  {
    "code" : "1438",
    "display" : "BUREGADRO(SOLODAMU) TK573574"
  },
  {
    "code" : "6324",
    "display" : "BUREIDIGO TK738A"
  },
  {
    "code" : "2472",
    "display" : "BUREIRA"
  },
  {
    "code" : "2630",
    "display" : "BUREISENI(BUAVOU) TK657658"
  },
  {
    "code" : "3505",
    "display" : "BUREKALOU TK290"
  },
  {
    "code" : "3620",
    "display" : "BUREKALOU TK457458"
  },
  {
    "code" : "6044",
    "display" : "BUREKALOU TK468"
  },
  {
    "code" : "3859",
    "display" : "BUREKALOU(NAMOSI) TK5051"
  },
  {
    "code" : "5506",
    "display" : "BUREKALOU(NAQARANI) TK:283-285"
  },
  {
    "code" : "3862",
    "display" : "BUREKALOU(NASIGATOKA) TK72"
  },
  {
    "code" : "5518",
    "display" : "BUREKALOU(TACI) TK206207"
  },
  {
    "code" : "5965",
    "display" : "BUREKALOU(YAV.DRAVUNI OF NAMASAISAI)"
  },
  {
    "code" : "3621",
    "display" : "BUREKALOU(YAV.VANUACA)"
  },
  {
    "code" : "5953",
    "display" : "BUREKONASEI"
  },
  {
    "code" : "6362",
    "display" : "BURELA TK10881089"
  },
  {
    "code" : "5385",
    "display" : "BURELADA"
  },
  {
    "code" : "3776",
    "display" : "BURELADA(NATAVEA) TK149150"
  },
  {
    "code" : "2212",
    "display" : "BURELAILAI"
  },
  {
    "code" : "5855",
    "display" : "BURELAILAI TK188"
  },
  {
    "code" : "2444",
    "display" : "BURELAILAI(LAMITI) TK941-943"
  },
  {
    "code" : "4381",
    "display" : "BURELEVU"
  },
  {
    "code" : "2439",
    "display" : "BURELEVU(BETE)"
  },
  {
    "code" : "2440",
    "display" : "BURELEVU(LAMITI) TK935-937"
  },
  {
    "code" : "4652",
    "display" : "BURELEVU(NABUKADRA) TK922"
  },
  {
    "code" : "5923",
    "display" : "BURELEVU(NAIMALAVAU) TK8283"
  },
  {
    "code" : "4980",
    "display" : "BURELEVU(NAMARAI) TK963"
  },
  {
    "code" : "777",
    "display" : "BURELEVU(NAMATARI) TK51"
  },
  {
    "code" : "4653",
    "display" : "BURELEVU(NAVAKAWALUWALU) TK935"
  },
  {
    "code" : "3231",
    "display" : "BURELEVU(NUBUMAKITA)TK:428429"
  },
  {
    "code" : "2336",
    "display" : "BURELEVU(NUKULOA) TK824-826"
  },
  {
    "code" : "730",
    "display" : "BURELEVU(TAVULOMO) TK281"
  },
  {
    "code" : "4458",
    "display" : "BURELEVU(YAV.NABUBUCO)"
  },
  {
    "code" : "3367",
    "display" : "BUREMACI"
  },
  {
    "code" : "3553",
    "display" : "BUREMACI"
  },
  {
    "code" : "6372",
    "display" : "BUREMACI TK13041305"
  },
  {
    "code" : "6474",
    "display" : "BUREMACI(BURENITU) TK95"
  },
  {
    "code" : "6484",
    "display" : "BUREMACI(DELAI) TK92"
  },
  {
    "code" : "5511",
    "display" : "BURENICAGI(NAROCAKE) TK298-300"
  },
  {
    "code" : "3745",
    "display" : "BURENICAVA TK4041"
  },
  {
    "code" : "5644",
    "display" : "BURENIKADI TK41"
  },
  {
    "code" : "1376",
    "display" : "BURENITU"
  },
  {
    "code" : "4133",
    "display" : "BURENITU"
  },
  {
    "code" : "431",
    "display" : "BURENITU"
  },
  {
    "code" : "4834",
    "display" : "BURENITU"
  },
  {
    "code" : "4485",
    "display" : "BURENITU (NAGADI)-TK607"
  },
  {
    "code" : "4500",
    "display" : "BURENITU (NAUSORI) TK629"
  },
  {
    "code" : "4592",
    "display" : "BURENITU TK725726"
  },
  {
    "code" : "4695",
    "display" : "BURENITU(BALEKINAGA)TK838-839A"
  },
  {
    "code" : "816",
    "display" : "BURENITU(DARIA) TK102103"
  },
  {
    "code" : "4509",
    "display" : "BURENITU(KOROVOU) TK477-477B"
  },
  {
    "code" : "835",
    "display" : "BURENITU(NAKAWAKAWA)TK111112"
  },
  {
    "code" : "836",
    "display" : "BURENITU(NANIUDRAU) TK 120"
  },
  {
    "code" : "899",
    "display" : "BURENITU(NASAWANA) TK179"
  },
  {
    "code" : "900",
    "display" : "BURENITU(NASAWANA)TK 188"
  },
  {
    "code" : "4122",
    "display" : "BURENITU(NASIGATOKA) TK 6"
  },
  {
    "code" : "882",
    "display" : "BURENITU(NAWAIDO) TK210-212"
  },
  {
    "code" : "4860",
    "display" : "BURENITU(NAYAVUIRA) TK540"
  },
  {
    "code" : "901",
    "display" : "BURENITU(SAWANI) TK183"
  },
  {
    "code" : "2699",
    "display" : "BURENITU(TUVU) TK674675"
  },
  {
    "code" : "2903",
    "display" : "BURENIVALU"
  },
  {
    "code" : "6347",
    "display" : "BURENIVALU TK1055"
  },
  {
    "code" : "6315",
    "display" : "BURENIVALU(VEINUQA) TK805806"
  },
  {
    "code" : "3368",
    "display" : "BURENIVUAKA"
  },
  {
    "code" : "6305",
    "display" : "BURENIWAU TK770"
  },
  {
    "code" : "6160",
    "display" : "BUREQELE(NASINU) TK618"
  },
  {
    "code" : "6003",
    "display" : "BURERUA"
  },
  {
    "code" : "5733",
    "display" : "BURERUA TK1149"
  },
  {
    "code" : "6434",
    "display" : "BURESE (WAINITABUA) TK42"
  },
  {
    "code" : "589",
    "display" : "BURESE(BUA) TK335"
  },
  {
    "code" : "4849",
    "display" : "BURESE(NAVUNIIVI) TK577-579"
  },
  {
    "code" : "3830",
    "display" : "BURESELEI"
  },
  {
    "code" : "3076",
    "display" : "BURESIVO(KOROTUBU) TK520-523"
  },
  {
    "code" : "746",
    "display" : "BURESIVO(NADIVAKARUA) TK6565A"
  },
  {
    "code" : "830",
    "display" : "BURESIVO(NADUA) TK140141"
  },
  {
    "code" : "757",
    "display" : "BURESIVO(NAKOROVOU) TK73"
  },
  {
    "code" : "758",
    "display" : "BURESIVO(YAV.REWA)"
  },
  {
    "code" : "747",
    "display" : "BURESIVO(YAV.VATUSUGU)"
  },
  {
    "code" : "2396",
    "display" : "BURESOASOA(YAV.NAIVAKALAU)"
  },
  {
    "code" : "6333",
    "display" : "BURESUASUA(NAISAUMUA)TK921922"
  },
  {
    "code" : "2441",
    "display" : "BURESUASUA(YAV.NAIVAKALAU)"
  },
  {
    "code" : "5832",
    "display" : "BURETA TK216"
  },
  {
    "code" : "6133",
    "display" : "BURETA TK562563"
  },
  {
    "code" : "2190",
    "display" : "BURETABU"
  },
  {
    "code" : "778",
    "display" : "BURETAKELO TK5050A"
  },
  {
    "code" : "6054",
    "display" : "BURETU (NABITU) TK366"
  },
  {
    "code" : "3191",
    "display" : "BUREULUULU(NABEWA) TK:153"
  },
  {
    "code" : "6415",
    "display" : "BUREVULI (MANU) TK55"
  },
  {
    "code" : "2704",
    "display" : "BUREWAQA(YARO) TK632632A633"
  },
  {
    "code" : "3433",
    "display" : "BUREWATU TK392"
  },
  {
    "code" : "6289",
    "display" : "BUREWATUWATU TK764-766"
  },
  {
    "code" : "4303",
    "display" : "BUROKO(NUBUTOLU) TK 6869"
  },
  {
    "code" : "5469",
    "display" : "BUROTU TK382"
  },
  {
    "code" : "1826",
    "display" : "BUROTU(MAKADRU) TK740-743"
  },
  {
    "code" : "5615",
    "display" : "BUTO(DAKUIBEQA) TK522523"
  },
  {
    "code" : "5623",
    "display" : "BUTO(DAKUNI) TK547"
  },
  {
    "code" : "1696",
    "display" : "BUTO(NAUCIWAI) TK533534"
  },
  {
    "code" : "1635",
    "display" : "BUTOBUTO(DRAVUWALU) TK261-263"
  },
  {
    "code" : "1603",
    "display" : "BUTOIRA(NABUKELEVUIRA) TK1516"
  },
  {
    "code" : "1737",
    "display" : "BUTONIVANUA TK1069-1071"
  },
  {
    "code" : "4079",
    "display" : "BUVAKA"
  },
  {
    "code" : "2904",
    "display" : "C VUNISIKECI(YAVUSA NAUA)"
  },
  {
    "code" : "4012",
    "display" : "CABE(KOMAVE) TK181"
  },
  {
    "code" : "1191",
    "display" : "CABEU(VUINADI) TK123124"
  },
  {
    "code" : "5202",
    "display" : "CABO(BUKA) TK205"
  },
  {
    "code" : "6398",
    "display" : "CABO(NAIBITA) TK54"
  },
  {
    "code" : "5629",
    "display" : "CAGIIRA(RUKUA) TK:555"
  },
  {
    "code" : "1358",
    "display" : "CAKAUDROVE"
  },
  {
    "code" : "938",
    "display" : "CAKAUDROVE(LOVONIVONU) TK835"
  },
  {
    "code" : "961",
    "display" : "CAKAUDROVE(SOMOSOMO) TK819-822"
  },
  {
    "code" : "2705",
    "display" : "CAKAUDROVE(YARO) TK627628"
  },
  {
    "code" : "2154",
    "display" : "CAKE"
  },
  {
    "code" : "557",
    "display" : "CAKE(BUA) TK356357"
  },
  {
    "code" : "598",
    "display" : "CAKE(GALOA) TK440"
  },
  {
    "code" : "1908",
    "display" : "CAKEA(LOMALOMA) TK13"
  },
  {
    "code" : "1044",
    "display" : "CAKETI"
  },
  {
    "code" : "5902",
    "display" : "CAKOVA TK330331"
  },
  {
    "code" : "630",
    "display" : "CAKOVA(NAIVAKA) TK399"
  },
  {
    "code" : "4654",
    "display" : "CALOVI"
  },
  {
    "code" : "4177",
    "display" : "CALUA"
  },
  {
    "code" : "1857",
    "display" : "CANAWAQA(NASOKI) TK456457"
  },
  {
    "code" : "4709",
    "display" : "CAQURU(NAQELEQAQA) TK827"
  },
  {
    "code" : "714",
    "display" : "CARAKINAYAGI"
  },
  {
    "code" : "613",
    "display" : "CARAKINAYAGI TK475476"
  },
  {
    "code" : "2710",
    "display" : "CARAKOLO(NABAVATU) TK689690"
  },
  {
    "code" : "2926",
    "display" : "CARATINI(NASASA) TK9697"
  },
  {
    "code" : "3064",
    "display" : "CAUBOROA(VISOQO) TK865"
  },
  {
    "code" : "976",
    "display" : "CAULEVE(DREKETI) TK672"
  },
  {
    "code" : "845",
    "display" : "CAUMATA"
  },
  {
    "code" : "2656",
    "display" : "CAUMATALEVU(NADURI) TK560-564"
  },
  {
    "code" : "2767",
    "display" : "CAUMATALEVU(VESI) TK215"
  },
  {
    "code" : "5364",
    "display" : "CAURAVOU(LOMANIKORO) TK111112"
  },
  {
    "code" : "4844",
    "display" : "CAVAWAWA"
  },
  {
    "code" : "3131",
    "display" : "CAVU(NACEREYAGA) TK542"
  },
  {
    "code" : "1867",
    "display" : "CAVUCOROGA(BOITACI)TK77"
  },
  {
    "code" : "5539",
    "display" : "CAVULA(NAKOROVOU) TK475-477"
  },
  {
    "code" : "4357",
    "display" : "CAWA"
  },
  {
    "code" : "768",
    "display" : "CAWADREKA(NAMALATA) TK23-23C"
  },
  {
    "code" : "796",
    "display" : "CAWADREKA(WAISA) TK29"
  },
  {
    "code" : "2842",
    "display" : "CAWAIRA"
  },
  {
    "code" : "567",
    "display" : "CAWALEVU(KOROINASOLO) 375376"
  },
  {
    "code" : "631",
    "display" : "CAWALEVU(NAIVAKA) TK398"
  },
  {
    "code" : "417",
    "display" : "CAWANISA"
  },
  {
    "code" : "5699",
    "display" : "CAWANISA TK190190A"
  },
  {
    "code" : "1047",
    "display" : "CEKEBULI(SAQANI) TK225"
  },
  {
    "code" : "1718",
    "display" : "CEKENA(TUBOU) TK1231"
  },
  {
    "code" : "2881",
    "display" : "CENAILELE"
  },
  {
    "code" : "1732",
    "display" : "CENU(YADRANA) TK12811282"
  },
  {
    "code" : "287",
    "display" : "CEVUGA"
  },
  {
    "code" : "1055",
    "display" : "CIBACIBA(LAKEBA) TK252-255"
  },
  {
    "code" : "5166",
    "display" : "CIBALEDRAU(NARAVIRAVI)TK323"
  },
  {
    "code" : "3850",
    "display" : "CIVALI"
  },
  {
    "code" : "5607",
    "display" : "COLADUKI TK482483"
  },
  {
    "code" : "2259",
    "display" : "COLASAU"
  },
  {
    "code" : "6442",
    "display" : "COLATA(NAVEICOVATU) TK831"
  },
  {
    "code" : "3238",
    "display" : "COLO"
  },
  {
    "code" : "4655",
    "display" : "COLOCI(NABUKADRA) TK924"
  },
  {
    "code" : "5774",
    "display" : "COLOI TK1044"
  },
  {
    "code" : "3777",
    "display" : "COLOI TK143144"
  },
  {
    "code" : "6241",
    "display" : "COLOIVATOA TK990"
  },
  {
    "code" : "5002",
    "display" : "CORIKA"
  },
  {
    "code" : "4917",
    "display" : "CORIKA(DRAUNALEKA) TK761761A"
  },
  {
    "code" : "4675",
    "display" : "CORIKA(NABUKADRA) TK933"
  },
  {
    "code" : "5003",
    "display" : "CORIKA(VATURUA) TK1020"
  },
  {
    "code" : "4951",
    "display" : "CORIKA(VEREVERE) TK1007"
  },
  {
    "code" : "4676",
    "display" : "CORIKA(YAV.WAILADA)"
  },
  {
    "code" : "225",
    "display" : "CU"
  },
  {
    "code" : "1065",
    "display" : "CUKULEVU(WAINIIKA) TK154-156"
  },
  {
    "code" : "506",
    "display" : "CUKUMOTU(MAROU) TK9091"
  },
  {
    "code" : "2676",
    "display" : "CUQUMA(NASUVA) TK615"
  },
  {
    "code" : "4633",
    "display" : "CURUKIVADA(NUKULAU) TK8081"
  },
  {
    "code" : "4727",
    "display" : "CUVA(SOWA) TK816817"
  },
  {
    "code" : "3541",
    "display" : "DABOLO"
  },
  {
    "code" : "1260",
    "display" : "DABU(NAKASA) TK506"
  },
  {
    "code" : "3050",
    "display" : "DAEREERE"
  },
  {
    "code" : "3051",
    "display" : "DAEREERE(NAUA) TK845"
  },
  {
    "code" : "4088",
    "display" : "DAGA"
  },
  {
    "code" : "6366",
    "display" : "DAKAINIKULA TK1067"
  },
  {
    "code" : "5621",
    "display" : "DAKU TK562563"
  },
  {
    "code" : "2672",
    "display" : "DAKU(EXTINCT) TK652"
  },
  {
    "code" : "1415",
    "display" : "DAKU(GALOA) TK637-642"
  },
  {
    "code" : "1661",
    "display" : "DAKU(NACOMOTO) TK329-331"
  },
  {
    "code" : "1102",
    "display" : "DAKU(YAROI) TK604606"
  },
  {
    "code" : "2420",
    "display" : "DAKU(YAV.DAKU)"
  },
  {
    "code" : "5174",
    "display" : "DAKUDA"
  },
  {
    "code" : "4561",
    "display" : "DAKUDA(KOROIGETI) TK655"
  },
  {
    "code" : "4562",
    "display" : "DAKUDA(LAGILEVU) TK657"
  },
  {
    "code" : "5133",
    "display" : "DAKUDA(NAILAWA) TK266267"
  },
  {
    "code" : "4563",
    "display" : "DAKUDA(VATURUA) TK684"
  },
  {
    "code" : "5039",
    "display" : "DAKUDA(YAV.WEDALAU)"
  },
  {
    "code" : "5134",
    "display" : "DAKUDA(YAV.WEDALAU)"
  },
  {
    "code" : "941",
    "display" : "DAKUDAKU(NAKOBO) TK866-868"
  },
  {
    "code" : "558",
    "display" : "DAKUIBEQA(BUA) TK353354"
  },
  {
    "code" : "973",
    "display" : "DAKUICAKE(YACATA) TK890891"
  },
  {
    "code" : "3781",
    "display" : "DAKUIDREKETI TK137"
  },
  {
    "code" : "3465",
    "display" : "DAKUINABARAMAI TK345"
  },
  {
    "code" : "3581",
    "display" : "DAKUINADUBA(VUNIDAWA) TK:354"
  },
  {
    "code" : "5993",
    "display" : "DAKUINAKASAVA (BURETU) TK492"
  },
  {
    "code" : "2634",
    "display" : "DAKUIRA(DAKU) TK624625"
  },
  {
    "code" : "4916",
    "display" : "DAKUITOGA(KORODALAWE) 746-748"
  },
  {
    "code" : "6152",
    "display" : "DAKUITOVA(NATALEIRA) TK:607"
  },
  {
    "code" : "3869",
    "display" : "DAKUNIBURE(WAIVAKA) TK73"
  },
  {
    "code" : "1316",
    "display" : "DAKUNIKALOU"
  },
  {
    "code" : "1261",
    "display" : "DAKUNIVALE(NAKASA) TK508"
  },
  {
    "code" : "3119",
    "display" : "DAKUNIVALE(NAREQALI) TK544"
  },
  {
    "code" : "6007",
    "display" : "DAKUNIVANUA (DAKU) TK530531"
  },
  {
    "code" : "1574",
    "display" : "DAKUNIVANUA(VABEA) TK445-447"
  },
  {
    "code" : "1101",
    "display" : "DALANA(YAROI) TK570571"
  },
  {
    "code" : "4910",
    "display" : "DALAVATANITI TK 794 795"
  },
  {
    "code" : "4665",
    "display" : "DALAVATANITI(YAV.NASOMOSOMO)"
  },
  {
    "code" : "1735",
    "display" : "DALICEWAQA(LIKU) TK10851086"
  },
  {
    "code" : "1954",
    "display" : "DALISILA(YAV.YAKAVA)"
  },
  {
    "code" : "4981",
    "display" : "DALITAULEVU"
  },
  {
    "code" : "4982",
    "display" : "DALITAULEVU(NAMARAI) TK988-992"
  },
  {
    "code" : "4983",
    "display" : "DALITAULEVU(YAV.DALITAULEVU)"
  },
  {
    "code" : "559",
    "display" : "DALOMO(BUA) TK351"
  },
  {
    "code" : "507",
    "display" : "DALOMO(MAROU) TK87-89"
  },
  {
    "code" : "769",
    "display" : "DALOMO(NAMALATA) TK1819"
  },
  {
    "code" : "774",
    "display" : "DALOMO(NAMATARI) TK30"
  },
  {
    "code" : "797",
    "display" : "DALOMO(WAISA) TK26"
  },
  {
    "code" : "4731",
    "display" : "DAMA"
  },
  {
    "code" : "4732",
    "display" : "DAMA(BUREIBAU) TK863-865"
  },
  {
    "code" : "2071",
    "display" : "DAMU(NAUOUO) TK:8485"
  },
  {
    "code" : "702",
    "display" : "DANAWAI(NARUWAI) TK309-310"
  },
  {
    "code" : "6383",
    "display" : "DANUWA (NABULINI) TK79"
  },
  {
    "code" : "250",
    "display" : "DARATA"
  },
  {
    "code" : "89",
    "display" : "DARATALEVU"
  },
  {
    "code" : "1704",
    "display" : "DAULAKEBA(LEVUKA) TK12411242"
  },
  {
    "code" : "2559",
    "display" : "DAULAKEBA(YAV.KAI LEVUKA)"
  },
  {
    "code" : "5719",
    "display" : "DAULEVU (KIUVA) TK1246-1248"
  },
  {
    "code" : "5596",
    "display" : "DAUMALABI(LALATI) TK:506"
  },
  {
    "code" : "5386",
    "display" : "DAUNAKELO"
  },
  {
    "code" : "5935",
    "display" : "DAUNAKELO(NASILAI) TK133-135"
  },
  {
    "code" : "4757",
    "display" : "DAUNAVATU(NADOGOLOA) TK919"
  },
  {
    "code" : "5582",
    "display" : "DAUNICAKAU(MATAISAU)"
  },
  {
    "code" : "3935",
    "display" : "DAUNIKADAWA"
  },
  {
    "code" : "5720",
    "display" : "DAUNIKIUVA (KIUVA) TK1249-1251"
  },
  {
    "code" : "5721",
    "display" : "DAUNIKIUVA(YAV.GONEDAU)"
  },
  {
    "code" : "5924",
    "display" : "DAUNINAKELO(YAV.DAUNINAKELO)"
  },
  {
    "code" : "3402",
    "display" : "DAUNINAQALI"
  },
  {
    "code" : "6179",
    "display" : "DAUNINAVATU (QOMA) TK:720"
  },
  {
    "code" : "3409",
    "display" : "DAUNINAVUREVURE TK187"
  },
  {
    "code" : "5577",
    "display" : "DAUNIVUWAI(MATAISAU)"
  },
  {
    "code" : "150",
    "display" : "DAURUA (NADRUGU) TK:25"
  },
  {
    "code" : "5242",
    "display" : "DAVEKADRA(NAWAMAGIMAGI)TK160"
  },
  {
    "code" : "2777",
    "display" : "DAVETALEVU(VOROVORO) TK184"
  },
  {
    "code" : "6022",
    "display" : "DAVETANIBULA TK514515"
  },
  {
    "code" : "6071",
    "display" : "DAVETANIIVI (VANUADINA) TK402"
  },
  {
    "code" : "659",
    "display" : "DAVIKO(NAVAVE) TK226227"
  },
  {
    "code" : "6443",
    "display" : "DAVIKO(NAVEICOVATU) TK832"
  },
  {
    "code" : "719",
    "display" : "DAVIKO(NAWACA) TK313"
  },
  {
    "code" : "3059",
    "display" : "DAVOIRARA(SOLOWARU) TK869870"
  },
  {
    "code" : "2751",
    "display" : "DAVUI"
  },
  {
    "code" : "6320",
    "display" : "DAVUILEVU(NAITUTU) TK812813"
  },
  {
    "code" : "862",
    "display" : "DAVUKELEVU TK150151"
  },
  {
    "code" : "5519",
    "display" : "DAVUKINI TK208"
  },
  {
    "code" : "863",
    "display" : "DAWACUMU(NAVAKASALI) TK147"
  },
  {
    "code" : "4390",
    "display" : "DAWADIGO(NAVALELAWA)TK2323A"
  },
  {
    "code" : "4393",
    "display" : "DAWADIGO(NIUYABABA) TK18"
  },
  {
    "code" : "2407",
    "display" : "DAWAKEI"
  },
  {
    "code" : "2560",
    "display" : "DAWALA"
  },
  {
    "code" : "2561",
    "display" : "DAWALA(YAV.VATUVITI)"
  },
  {
    "code" : "2587",
    "display" : "DAWALUTU TK602603"
  },
  {
    "code" : "643",
    "display" : "DAWAMOLI(AILEYA)  TK386"
  },
  {
    "code" : "3010",
    "display" : "DAWAMONA(NAMUKALAU) TK789790"
  },
  {
    "code" : "2562",
    "display" : "DAWANIKINI"
  },
  {
    "code" : "864",
    "display" : "DAWAQELE(NAVAKASALI)TK153"
  },
  {
    "code" : "3285",
    "display" : "DAWASAMU TK184"
  },
  {
    "code" : "6060",
    "display" : "DAWAU(YAV.BURETU)"
  },
  {
    "code" : "660",
    "display" : "DAWAVA(NAVAVE) TK231231A"
  },
  {
    "code" : "691",
    "display" : "DAWAVATU(NAGADOWA) TK292"
  },
  {
    "code" : "1148",
    "display" : "DELA(BUCA) TK335-337"
  },
  {
    "code" : "4596",
    "display" : "DELAI"
  },
  {
    "code" : "3782",
    "display" : "DELAI TK136"
  },
  {
    "code" : "5035",
    "display" : "DELAI(BAROTU) TK515"
  },
  {
    "code" : "4459",
    "display" : "DELAI(BURENITU) TK654B"
  },
  {
    "code" : "5893",
    "display" : "DELAI(MOKANI) TK344"
  },
  {
    "code" : "3629",
    "display" : "DELAI(SAWANIKULA) TK300"
  },
  {
    "code" : "4460",
    "display" : "DELAI(YAV.KOROLEVU)"
  },
  {
    "code" : "4564",
    "display" : "DELAIBEQA"
  },
  {
    "code" : "4812",
    "display" : "DELAIBEQA"
  },
  {
    "code" : "4837",
    "display" : "DELAIBEQA"
  },
  {
    "code" : "4832",
    "display" : "DELAIBEQA(NAVUNIIVI) TK597A"
  },
  {
    "code" : "4556",
    "display" : "DELAIBEQA(OF LAGILEVU)"
  },
  {
    "code" : "4565",
    "display" : "DELAIBEQA(YAV.DAKUDA OF NALAVOLAVO)"
  },
  {
    "code" : "4838",
    "display" : "DELAIBEQA(YAV.WAILEVU)"
  },
  {
    "code" : "1964",
    "display" : "DELAIBOU"
  },
  {
    "code" : "2222",
    "display" : "DELAIBURETA(NASAGA) TK249"
  },
  {
    "code" : "6490",
    "display" : "DELAIKABA"
  },
  {
    "code" : "1705",
    "display" : "DELAIKOROLEVU TK1245-1247"
  },
  {
    "code" : "1988",
    "display" : "DELAIKUBULAU TK:678-680"
  },
  {
    "code" : "3506",
    "display" : "DELAIKUVUKUVU TK286"
  },
  {
    "code" : "5949",
    "display" : "DELAILAGI TK21-23"
  },
  {
    "code" : "3615",
    "display" : "DELAINACAU(NAIVUCINI) TK459"
  },
  {
    "code" : "2685",
    "display" : "DELAINADI(NIURUA) TK638"
  },
  {
    "code" : "5810",
    "display" : "DELAINADURU TK282"
  },
  {
    "code" : "1200",
    "display" : "DELAIONE(EXTINCT) TK995996"
  },
  {
    "code" : "3403",
    "display" : "DELAITAI"
  },
  {
    "code" : "4733",
    "display" : "DELAITALO(YAV.REWAISAVU)"
  },
  {
    "code" : "2403",
    "display" : "DELAITENI TK799800"
  },
  {
    "code" : "4577",
    "display" : "DELAIVEISAMA(LAU) TK701-703"
  },
  {
    "code" : "2075",
    "display" : "DELAIVIDAWA(YAV.RUBE)"
  },
  {
    "code" : "3168",
    "display" : "DELANA(NAIRUKURUKU) TK128"
  },
  {
    "code" : "4821",
    "display" : "DELANIKORO"
  },
  {
    "code" : "2262",
    "display" : "DELANIKORO TK308309"
  },
  {
    "code" : "2240",
    "display" : "DELANIKORO(KAI QOMA)"
  },
  {
    "code" : "1809",
    "display" : "DELANIKORO(VANUAVATU)"
  },
  {
    "code" : "4822",
    "display" : "DELANIKORO(YAV.NAGILOGILO)"
  },
  {
    "code" : "5004",
    "display" : "DELARAIWAQA"
  },
  {
    "code" : "5005",
    "display" : "DELARAIWAQA TK10031003A"
  },
  {
    "code" : "6409",
    "display" : "DELAVATULEVU TK60"
  },
  {
    "code" : "4582",
    "display" : "DELAVEISAMA(YAV.NAKATUTU)"
  },
  {
    "code" : "5142",
    "display" : "DELEDELE(NAILAWA) TK250A"
  },
  {
    "code" : "5143",
    "display" : "DELEDELE(YAV.NAVITINI)"
  },
  {
    "code" : "2899",
    "display" : "DENIMANU(KAVEWA) TK9091"
  },
  {
    "code" : "3192",
    "display" : "DERE"
  },
  {
    "code" : "5006",
    "display" : "DERIKIA"
  },
  {
    "code" : "5007",
    "display" : "DERIKIA(VEREVERE) TK1021"
  },
  {
    "code" : "5660",
    "display" : "DEUBA TK81-86"
  },
  {
    "code" : "3125",
    "display" : "DEVO(NATUA) TK555556"
  },
  {
    "code" : "3706",
    "display" : "DEVODEVO TK9091"
  },
  {
    "code" : "6165",
    "display" : "DEVODEVO(SILANA) TK609610"
  },
  {
    "code" : "2457",
    "display" : "DEWALA(NACAVANADI) TK913914"
  },
  {
    "code" : "4338",
    "display" : "DEWALA(VATUSEKIYASAWA)TK8081"
  },
  {
    "code" : "2404",
    "display" : "DEWALA(YAV.DEWALA)"
  },
  {
    "code" : "2170",
    "display" : "DIGILO"
  },
  {
    "code" : "308",
    "display" : "DIGIO(KOROVOU) TK211"
  },
  {
    "code" : "1806",
    "display" : "DIGODIGO(KETEI)TK978-992"
  },
  {
    "code" : "977",
    "display" : "DILIKAMOU"
  },
  {
    "code" : "1338",
    "display" : "DOGORU"
  },
  {
    "code" : "781",
    "display" : "DOIDOI(NATOKALAU) TK4949A"
  },
  {
    "code" : "3417",
    "display" : "DOKANA"
  },
  {
    "code" : "3120",
    "display" : "DOMONIWAI(NAREQALI) TK549"
  },
  {
    "code" : "4597",
    "display" : "DONUMAIBULU(ROKOVUAKA) TK667"
  },
  {
    "code" : "365",
    "display" : "DOVIA"
  },
  {
    "code" : "4016",
    "display" : "DRADRA"
  },
  {
    "code" : "3996",
    "display" : "DRADRA(RARALEVU)"
  },
  {
    "code" : "2129",
    "display" : "DRAIBA(YAV.TOTOGO)"
  },
  {
    "code" : "1213",
    "display" : "DRAKANIWAI"
  },
  {
    "code" : "1295",
    "display" : "DRAKANIWAI(VAKATIVA) TK478-480"
  },
  {
    "code" : "458",
    "display" : "DRAKORO"
  },
  {
    "code" : "4373",
    "display" : "DRALAVUTI(NAVOLAU) TK118"
  },
  {
    "code" : "1320",
    "display" : "DRALIVA"
  },
  {
    "code" : "2984",
    "display" : "DRAMEA"
  },
  {
    "code" : "1120",
    "display" : "DRAMEA(DREKENIWAI) TK401402"
  },
  {
    "code" : "3077",
    "display" : "DRAMEA(TABIA) TK530"
  },
  {
    "code" : "2284",
    "display" : "DRANIKAU"
  },
  {
    "code" : "3044",
    "display" : "DRANO"
  },
  {
    "code" : "3021",
    "display" : "DRANO(VUNIKODI) TK749-751"
  },
  {
    "code" : "3925",
    "display" : "DRANO(WAINIYAVU) TK133134"
  },
  {
    "code" : "4896",
    "display" : "DRANU(BURELOA) TK777778"
  },
  {
    "code" : "4680",
    "display" : "DRANU(NABUKADRA) TK925"
  },
  {
    "code" : "4959",
    "display" : "DRANU(NAMARAI) TK964"
  },
  {
    "code" : "4339",
    "display" : "DRAQARA(VATUSEKIYASAWA)TK8283"
  },
  {
    "code" : "304",
    "display" : "DRASA"
  },
  {
    "code" : "418",
    "display" : "DRASA"
  },
  {
    "code" : "6531",
    "display" : "DRATA"
  },
  {
    "code" : "3618",
    "display" : "DRATA TK441442"
  },
  {
    "code" : "3325",
    "display" : "DRAUKOSOVA"
  },
  {
    "code" : "3645",
    "display" : "DRAULEBO(MATAINASAU) TK288289"
  },
  {
    "code" : "5387",
    "display" : "DRAUMAKITA"
  },
  {
    "code" : "6355",
    "display" : "DRAUMAKITA(VISA) TK1069-1071"
  },
  {
    "code" : "6093",
    "display" : "DRAUNIMABA TK406-408"
  },
  {
    "code" : "6166",
    "display" : "DRAUNIVAU(SILANA) TK615"
  },
  {
    "code" : "4572",
    "display" : "DRAVIDAMU(LAU) TK710711"
  },
  {
    "code" : "5876",
    "display" : "DRAVO TK295296"
  },
  {
    "code" : "6334",
    "display" : "DRAVOLAU TK915916"
  },
  {
    "code" : "2397",
    "display" : "DRAVOLAU(YAV.NAIVAKALAU)"
  },
  {
    "code" : "5661",
    "display" : "DRAVUNI TK67-70"
  },
  {
    "code" : "3418",
    "display" : "DRAVUNI(TOVUTOVU) TK248"
  },
  {
    "code" : "5983",
    "display" : "DRAVUTU(WAIKETE) TK5960"
  },
  {
    "code" : "2325",
    "display" : "DRAVUWALU"
  },
  {
    "code" : "2362",
    "display" : "DRAVUWALU(SAWAIEKE) TK750751"
  },
  {
    "code" : "1390",
    "display" : "DRAWA(VATUVONU) TK48"
  },
  {
    "code" : "1370",
    "display" : "DREKA(NAYARAILAGI) TK27"
  },
  {
    "code" : "2791",
    "display" : "DREKABULU TK362363"
  },
  {
    "code" : "850",
    "display" : "DREKADAMU(DARIA) TK9293"
  },
  {
    "code" : "851",
    "display" : "DREKEDAMU"
  },
  {
    "code" : "3760",
    "display" : "DREKENIWAI TK156"
  },
  {
    "code" : "3239",
    "display" : "DREKENIWAI TK368369"
  },
  {
    "code" : "6465",
    "display" : "DREKENIWAI TK889890"
  },
  {
    "code" : "3791",
    "display" : "DREKENIWAI(VIRIA) TK117"
  },
  {
    "code" : "3177",
    "display" : "DREKETI TK132"
  },
  {
    "code" : "5203",
    "display" : "DREKETI(BUKA)EXTINCT TK:201"
  },
  {
    "code" : "5685",
    "display" : "DREKETI(GALOA) TK 120 - 121"
  },
  {
    "code" : "4560",
    "display" : "DREKETI(LAU) TK662-664"
  },
  {
    "code" : "1775",
    "display" : "DREKETI(LOMAJI) TK316-318"
  },
  {
    "code" : "1710",
    "display" : "DREKETI(NASAQALAU)TK12681268A"
  },
  {
    "code" : "1164",
    "display" : "DREKETI(NATEWA) TK301-303"
  },
  {
    "code" : "4540",
    "display" : "DREKETI(NAWAIRUKU) TK455455A"
  },
  {
    "code" : "3265",
    "display" : "DREKETI(NAWAISOMO) TK402403"
  },
  {
    "code" : "5188",
    "display" : "DREKETI(NAYAULEVU)TK271272"
  },
  {
    "code" : "4627",
    "display" : "DREKETI(NUBUMAKITA) TK6970"
  },
  {
    "code" : "4595",
    "display" : "DREKETI(YAV.LAGILEVU)"
  },
  {
    "code" : "4685",
    "display" : "DREKETI(YAV.LAGILEVU)"
  },
  {
    "code" : "3086",
    "display" : "DREUDREU(NAMAKOMAKO) TK490"
  },
  {
    "code" : "2868",
    "display" : "DREVA"
  },
  {
    "code" : "3297",
    "display" : "DREVEKAI(NAKOROVATU) TK188"
  },
  {
    "code" : "3891",
    "display" : "DRIVIDAMU TK10-12"
  },
  {
    "code" : "3606",
    "display" : "DRIVIDAMU(YAV.NABUKEBUKE)"
  },
  {
    "code" : "2577",
    "display" : "DROMUDROMU TK548548A549"
  },
  {
    "code" : "1382",
    "display" : "DRONIWAI(VALENI) TK7"
  },
  {
    "code" : "3976",
    "display" : "DRUADRUA(NADRALA) TK 229230"
  },
  {
    "code" : "4306",
    "display" : "DRUIDRUI"
  },
  {
    "code" : "3596",
    "display" : "DRUKUYA"
  },
  {
    "code" : "3542",
    "display" : "DRUKUYA TK266267"
  },
  {
    "code" : "3597",
    "display" : "DRUKUYA(SEREA) TK334"
  },
  {
    "code" : "4227",
    "display" : "DUA(NASAUCOKO) TK9496"
  },
  {
    "code" : "309",
    "display" : "DUAIRA(KOROVOU) TK216217"
  },
  {
    "code" : "310",
    "display" : "DUAIYATA(YAV.NABUNA)"
  },
  {
    "code" : "6307",
    "display" : "DUATUA(NAKALAWACA) TK796-798"
  },
  {
    "code" : "4610",
    "display" : "DUBAWALU(NASAU) TK3334"
  },
  {
    "code" : "2787",
    "display" : "DUGUYAQONA(VUNIVAU) TK356"
  },
  {
    "code" : "169",
    "display" : "DUIYATA"
  },
  {
    "code" : "3110",
    "display" : "DULUABETE(KOROTUBU) TK517-519"
  },
  {
    "code" : "3340",
    "display" : "DURUCOKO"
  },
  {
    "code" : "4861",
    "display" : "DURUKUNA"
  },
  {
    "code" : "4862",
    "display" : "DURUKUNA(NAYAVUIRA) TK547"
  },
  {
    "code" : "2448",
    "display" : "DUVUNIQELE(LEKANAI) TK896-901"
  },
  {
    "code" : "1799",
    "display" : "EBA(RAVIRAVIICAKE)TK942943"
  },
  {
    "code" : "2409",
    "display" : "EBOKO"
  },
  {
    "code" : "414",
    "display" : "EDU"
  },
  {
    "code" : "199",
    "display" : "EKUBU"
  },
  {
    "code" : "340",
    "display" : "EKUBU"
  },
  {
    "code" : "5028",
    "display" : "EKUBU(DUGUTINAWAI)TK506-508"
  },
  {
    "code" : "5036",
    "display" : "EKUBU(LEWA)TK516"
  },
  {
    "code" : "5091",
    "display" : "EKUBU(NAMARA) TK354"
  },
  {
    "code" : "4551",
    "display" : "EKUBU(NAWAIRUKU) TK483-485"
  },
  {
    "code" : "4132",
    "display" : "EKUBU(VOLIVOLI) TK 19-21"
  },
  {
    "code" : "4461",
    "display" : "EKUBU(YAV.KOROLEVU)"
  },
  {
    "code" : "5122",
    "display" : "EKUBU(YAV.KOROLEVU)"
  },
  {
    "code" : "5432",
    "display" : "EKUTA(MUANAICAKE) TK329330"
  },
  {
    "code" : "371",
    "display" : "ELOTO"
  },
  {
    "code" : "393",
    "display" : "ELOTO"
  },
  {
    "code" : "454",
    "display" : "ELOTO"
  },
  {
    "code" : "386",
    "display" : "ELUVUKA"
  },
  {
    "code" : "230",
    "display" : "EMALU"
  },
  {
    "code" : "3949",
    "display" : "EMALU"
  },
  {
    "code" : "3961",
    "display" : "ETUBA"
  },
  {
    "code" : "4139",
    "display" : "ETUBA(YAVULO) TK 910"
  },
  {
    "code" : "165",
    "display" : "EWALU(TOGE) TK36-39"
  },
  {
    "code" : "115",
    "display" : "GADELE (BUKUYA) TK:1G"
  },
  {
    "code" : "2076",
    "display" : "GAGATAVA(YAV.RUKURUKU)"
  },
  {
    "code" : "3824",
    "display" : "GALUNATOA"
  },
  {
    "code" : "4431",
    "display" : "GANA"
  },
  {
    "code" : "562",
    "display" : "GANA(KOROINASOLO) TK370"
  },
  {
    "code" : "632",
    "display" : "GANA(NAIVAKA) TK394"
  },
  {
    "code" : "307",
    "display" : "GASAUSE"
  },
  {
    "code" : "3186",
    "display" : "GASELE"
  },
  {
    "code" : "3746",
    "display" : "GASELE TK3738"
  },
  {
    "code" : "2155",
    "display" : "GAU(YAV.KAI GAU)"
  },
  {
    "code" : "2191",
    "display" : "GAVO"
  },
  {
    "code" : "2061",
    "display" : "GAVO(YAV.GAVO)"
  },
  {
    "code" : "6221",
    "display" : "GONEBATI (QOMA) TK:717-719"
  },
  {
    "code" : "4254",
    "display" : "GONEBATI(NUKUILAU) TK55"
  },
  {
    "code" : "4696",
    "display" : "GOVIYAWA(BALEKINAGA)TK840-841A"
  },
  {
    "code" : "5712",
    "display" : "GUSUNA (CAUTATA) TK1177-1179"
  },
  {
    "code" : "5700",
    "display" : "ILIKENA RAQURA DES OF TK191G"
  },
  {
    "code" : "196",
    "display" : "ILOVARAVARA"
  },
  {
    "code" : "153",
    "display" : "ISEU (NADRUGU) TK22"
  },
  {
    "code" : "1791",
    "display" : "JIRO(TARUKUA) TK306-308"
  },
  {
    "code" : "4600",
    "display" : "KABA(ROKOVUAKA) TK680681"
  },
  {
    "code" : "6416",
    "display" : "KABACOKO"
  },
  {
    "code" : "2686",
    "display" : "KADAVU(NIURUA) TK634635"
  },
  {
    "code" : "5189",
    "display" : "KADRAGI(NAYAULEVU) TK297298"
  },
  {
    "code" : "2247",
    "display" : "KAI BURETA"
  },
  {
    "code" : "2296",
    "display" : "KAI BURETA"
  },
  {
    "code" : "2496",
    "display" : "KAI DRAVUNI"
  },
  {
    "code" : "2578",
    "display" : "KAI DRAVUNI"
  },
  {
    "code" : "2363",
    "display" : "KAI LAMITI(YAV.LAMITI)"
  },
  {
    "code" : "1942",
    "display" : "KAI LASAKAU"
  },
  {
    "code" : "2004",
    "display" : "KAI LASAKAU"
  },
  {
    "code" : "2410",
    "display" : "KAI LASAKAU"
  },
  {
    "code" : "2520",
    "display" : "KAI LASAKAU"
  },
  {
    "code" : "2411",
    "display" : "KAI LASAKAU TK857A"
  },
  {
    "code" : "2023",
    "display" : "KAI LOMU"
  },
  {
    "code" : "2024",
    "display" : "KAI MOALA"
  },
  {
    "code" : "2502",
    "display" : "KAI NABUNA"
  },
  {
    "code" : "2514",
    "display" : "KAI NADUGUCA"
  },
  {
    "code" : "2308",
    "display" : "KAI NAGIGI(YAV.NAGIGI)"
  },
  {
    "code" : "2482",
    "display" : "KAI NAGUSU"
  },
  {
    "code" : "2297",
    "display" : "KAI NAKORO"
  },
  {
    "code" : "2754",
    "display" : "KAI NAKOROVATU (BUA)"
  },
  {
    "code" : "2250",
    "display" : "KAI NALOTO"
  },
  {
    "code" : "2488",
    "display" : "KAI NALOTO"
  },
  {
    "code" : "2385",
    "display" : "KAI NALOTO(YAV.NALOTO)"
  },
  {
    "code" : "2025",
    "display" : "KAI NAMALATA"
  },
  {
    "code" : "2243",
    "display" : "KAI NAMALATA"
  },
  {
    "code" : "2026",
    "display" : "KAI NAMALATA(MUA) TK947A"
  },
  {
    "code" : "2015",
    "display" : "KAI NAMARA"
  },
  {
    "code" : "2287",
    "display" : "KAI NAMARA"
  },
  {
    "code" : "2288",
    "display" : "KAI NAMENA"
  },
  {
    "code" : "2515",
    "display" : "KAI NAROCIVO"
  },
  {
    "code" : "2970",
    "display" : "KAI NATUA(YAV.SEAQAQA )"
  },
  {
    "code" : "2497",
    "display" : "KAI NAVAGA"
  },
  {
    "code" : "2016",
    "display" : "KAI NAVIAVIA"
  },
  {
    "code" : "2563",
    "display" : "KAI NAVIAVIA"
  },
  {
    "code" : "1943",
    "display" : "KAI QARANI"
  },
  {
    "code" : "2377",
    "display" : "KAI QARANI(YAV.QARANI)"
  },
  {
    "code" : "2564",
    "display" : "KAI RA"
  },
  {
    "code" : "2989",
    "display" : "KAI SASA"
  },
  {
    "code" : "2251",
    "display" : "KAI SAWAKASA"
  },
  {
    "code" : "2548",
    "display" : "KAI SICILA"
  },
  {
    "code" : "2549",
    "display" : "KAI SOVIVI"
  },
  {
    "code" : "2277",
    "display" : "KAI TAILEVU"
  },
  {
    "code" : "2252",
    "display" : "KAI TAVIYA"
  },
  {
    "code" : "2529",
    "display" : "KAI TAVUKI"
  },
  {
    "code" : "2357",
    "display" : "KAI TOGA(YAV.TOGA)"
  },
  {
    "code" : "2009",
    "display" : "KAI TOTOGO"
  },
  {
    "code" : "1989",
    "display" : "KAI UWEYA"
  },
  {
    "code" : "2530",
    "display" : "KAI VAGALAILAI"
  },
  {
    "code" : "1955",
    "display" : "KAI VANUASO"
  },
  {
    "code" : "1970",
    "display" : "KAI VERATA"
  },
  {
    "code" : "2253",
    "display" : "KAI VERATA"
  },
  {
    "code" : "2309",
    "display" : "KAI VUMA(YAV.VUMA)"
  },
  {
    "code" : "2412",
    "display" : "KAI WAINIKELI"
  },
  {
    "code" : "2413",
    "display" : "KAI WAINIKELI TK852A"
  },
  {
    "code" : "1944",
    "display" : "KAI WAKAYA"
  },
  {
    "code" : "2458",
    "display" : "KAI WAKAYA"
  },
  {
    "code" : "3437",
    "display" : "KAIBURE TK387"
  },
  {
    "code" : "2278",
    "display" : "KAINAKORO&ETC -362-369371-373"
  },
  {
    "code" : "2298",
    "display" : "KAINAKORO&OTHERS TK362-363371"
  },
  {
    "code" : "5745",
    "display" : "KAINASARAVI(BAU) TK11391140"
  },
  {
    "code" : "3977",
    "display" : "KAINISABULA"
  },
  {
    "code" : "5402",
    "display" : "KAISALA"
  },
  {
    "code" : "4074",
    "display" : "KAIVESI"
  },
  {
    "code" : "5135",
    "display" : "KAKA"
  },
  {
    "code" : "2053",
    "display" : "KALABA"
  },
  {
    "code" : "2054",
    "display" : "KALABA&OTHER TK1-367915"
  },
  {
    "code" : "1350",
    "display" : "KALAVO"
  },
  {
    "code" : "3995",
    "display" : "KALUKALU(VOTUALAILAI) TK298"
  },
  {
    "code" : "2662",
    "display" : "KAMA (NAMAMA) EXTINCT TK587"
  },
  {
    "code" : "1149",
    "display" : "KAMA(BUCA) TK331-334"
  },
  {
    "code" : "1743",
    "display" : "KAMALI(NASAU) TK907-910"
  },
  {
    "code" : "3554",
    "display" : "KANANAKAI(VANUAKULA) TK370"
  },
  {
    "code" : "4327",
    "display" : "KARAVI"
  },
  {
    "code" : "4325",
    "display" : "KARAVI(NAVUTULEVU) TK74E"
  },
  {
    "code" : "2451",
    "display" : "KASAVU(MALAWAI) TK926-928"
  },
  {
    "code" : "1719",
    "display" : "KATUBALEVU(TUBOU) TK12321233"
  },
  {
    "code" : "996",
    "display" : "KAULAU(NASELESELE) TK720721"
  },
  {
    "code" : "5601",
    "display" : "KAUVALA(NACEVA) TK510"
  },
  {
    "code" : "3954",
    "display" : "KAVALI"
  },
  {
    "code" : "1917",
    "display" : "KAVIKA(NAROCIVO) TK31"
  },
  {
    "code" : "2889",
    "display" : "KAVUGALEI"
  },
  {
    "code" : "2890",
    "display" : "KAVUGALEI(NASEKULA) TK284"
  },
  {
    "code" : "4712",
    "display" : "KAVULA(NAMOLIBALE) TK824825"
  },
  {
    "code" : "4740",
    "display" : "KAVULA(WAINIVESI) TK903"
  },
  {
    "code" : "4647",
    "display" : "KAVULA(YAV.KAVULA)"
  },
  {
    "code" : "4077",
    "display" : "KAVUSA"
  },
  {
    "code" : "9",
    "display" : "KAWA"
  },
  {
    "code" : "3997",
    "display" : "KAWABU"
  },
  {
    "code" : "4296",
    "display" : "KAWABU"
  },
  {
    "code" : "6512",
    "display" : "KAWAIMATEA"
  },
  {
    "code" : "6309",
    "display" : "KAWAIRALUVE TK790-791"
  },
  {
    "code" : "4734",
    "display" : "KAWAIVUNIVALU(BUREIBAU) TK869"
  },
  {
    "code" : "4677",
    "display" : "KAWAIVUNIVALU(NABUKADRA) TK932"
  },
  {
    "code" : "4813",
    "display" : "KAWAKAWAVESI(YAV.NAVATU)"
  },
  {
    "code" : "4140",
    "display" : "KEASUNA(YAVULO) TK 78"
  },
  {
    "code" : "2796",
    "display" : "KEDEIRA(LOVELOVE) TK373-375"
  },
  {
    "code" : "3713",
    "display" : "KELIA TK14"
  },
  {
    "code" : "2205",
    "display" : "KESU(YAV.VATUVATUVA)"
  },
  {
    "code" : "1135",
    "display" : "KETEI(NASINU)-TK451"
  },
  {
    "code" : "1091",
    "display" : "KETEI(SAVUDRODRO) TK587"
  },
  {
    "code" : "1853",
    "display" : "KETEICAKE(NAROI) TK414-416"
  },
  {
    "code" : "1827",
    "display" : "KETEIJILIVA(YAROI) TK698-703"
  },
  {
    "code" : "227",
    "display" : "KETEISABA"
  },
  {
    "code" : "3941",
    "display" : "KETEISESE(NAVUEVU) TK 6969A"
  },
  {
    "code" : "499",
    "display" : "KETEKETE(VUAKI) TK255-259"
  },
  {
    "code" : "4190",
    "display" : "KETENAMASI"
  },
  {
    "code" : "4124",
    "display" : "KETENAMASI(NASIGATOKA) TK34"
  },
  {
    "code" : "4171",
    "display" : "KETENAMASI(SOLEVU) TK393"
  },
  {
    "code" : "423",
    "display" : "KETENARATU"
  },
  {
    "code" : "3939",
    "display" : "KETENARUKUSARA"
  },
  {
    "code" : "5655",
    "display" : "KETENARUKUSARA TK34-36"
  },
  {
    "code" : "47",
    "display" : "KETENASAU"
  },
  {
    "code" : "99",
    "display" : "KETENASAU TK638-652A"
  },
  {
    "code" : "332",
    "display" : "KETENASAU(TAVUA) TK199"
  },
  {
    "code" : "187",
    "display" : "KETENATACINI"
  },
  {
    "code" : "232",
    "display" : "KETENATACINI"
  },
  {
    "code" : "4078",
    "display" : "KETENATACINI"
  },
  {
    "code" : "207",
    "display" : "KETENATUKANI"
  },
  {
    "code" : "233",
    "display" : "KETENATUKANI"
  },
  {
    "code" : "401",
    "display" : "KETENATUKANI"
  },
  {
    "code" : "4085",
    "display" : "KETENATUKANI"
  },
  {
    "code" : "4249",
    "display" : "KETENATUKANI"
  },
  {
    "code" : "4284",
    "display" : "KETENATUKANI TK 166167"
  },
  {
    "code" : "5689",
    "display" : "KETENATUKANI TK153154"
  },
  {
    "code" : "4000",
    "display" : "KETENATUKANI TK159-161"
  },
  {
    "code" : "3992",
    "display" : "KETENATUKANI(VOTUA) TK311"
  },
  {
    "code" : "5666",
    "display" : "KETENATUKANI(VUNIBAU) TK:5455"
  },
  {
    "code" : "81",
    "display" : "KETENAVU"
  },
  {
    "code" : "3622",
    "display" : "KETEWAI(SAUMAKIA) TK468469"
  },
  {
    "code" : "3562",
    "display" : "KETEWAI(WAINAWAQA) TK315"
  },
  {
    "code" : "946",
    "display" : "KICILA(NAKOBO) TK858859"
  },
  {
    "code" : "3842",
    "display" : "KIKIYA TK84"
  },
  {
    "code" : "4569",
    "display" : "KINIKINITIA"
  },
  {
    "code" : "735",
    "display" : "KIOBO(KIOBO) TK11A"
  },
  {
    "code" : "1494",
    "display" : "KIOBO(NAMARA) TK190"
  },
  {
    "code" : "2746",
    "display" : "KISOKISO"
  },
  {
    "code" : "2961",
    "display" : "KIVIKIVI(WAVUWAVU) TK178179"
  },
  {
    "code" : "1365",
    "display" : "KORO"
  },
  {
    "code" : "349",
    "display" : "KORO"
  },
  {
    "code" : "1586",
    "display" : "KORO(DAVIQELE) TK1011"
  },
  {
    "code" : "508",
    "display" : "KORO(MALEVU) TK80-82"
  },
  {
    "code" : "510",
    "display" : "KORO(MAROU) TK77-79"
  },
  {
    "code" : "471",
    "display" : "KORO(TAMUSUA) TK123124"
  },
  {
    "code" : "1199",
    "display" : "KOROALAU(VUINADI)TK126-129"
  },
  {
    "code" : "256",
    "display" : "KOROBA"
  },
  {
    "code" : "2289",
    "display" : "KOROBABA"
  },
  {
    "code" : "3989",
    "display" : "KOROBASILELE"
  },
  {
    "code" : "4002",
    "display" : "KOROBASILELE(NAMATAKULA)TK 171"
  },
  {
    "code" : "2971",
    "display" : "KOROBUGANI(NAKAMA) TK52"
  },
  {
    "code" : "2972",
    "display" : "KOROBUGANI(VATULOVONA) TK38"
  },
  {
    "code" : "5105",
    "display" : "KOROBUKENI(NABALABALA)TK377"
  },
  {
    "code" : "2943",
    "display" : "KOROCA"
  },
  {
    "code" : "2711",
    "display" : "KOROCAKAU(NABAVATU) TK685686"
  },
  {
    "code" : "2270",
    "display" : "KOROI"
  },
  {
    "code" : "3959",
    "display" : "KOROIBULU"
  },
  {
    "code" : "244",
    "display" : "KOROIBURE"
  },
  {
    "code" : "1604",
    "display" : "KOROIDAGA TK1718"
  },
  {
    "code" : "1234",
    "display" : "KOROIDALI"
  },
  {
    "code" : "3133",
    "display" : "KOROIDRANO TK762763"
  },
  {
    "code" : "4913",
    "display" : "KOROIGETI(YAV.KOROIGEETI)"
  },
  {
    "code" : "4224",
    "display" : "KOROILAGI(NAUSORI) TK 139"
  },
  {
    "code" : "351",
    "display" : "KOROILAGI(NAVALA) TK133"
  },
  {
    "code" : "1469",
    "display" : "KOROILIKU(NASEGAI) TK134-140"
  },
  {
    "code" : "1549",
    "display" : "KOROILUTUA(SOLOTAVUI) TK369"
  },
  {
    "code" : "2896",
    "display" : "KOROIMANUMANU"
  },
  {
    "code" : "4003",
    "display" : "KOROINABURUA TK:169"
  },
  {
    "code" : "4013",
    "display" : "KOROINABURUA(VUNAMARAVU) TK180"
  },
  {
    "code" : "4030",
    "display" : "KOROINASAU"
  },
  {
    "code" : "4295",
    "display" : "KOROINASAU"
  },
  {
    "code" : "4001",
    "display" : "KOROINASAU(BIAUSEVU)TK162"
  },
  {
    "code" : "4232",
    "display" : "KOROIRA(TAWALEKA) TK89"
  },
  {
    "code" : "2688",
    "display" : "KOROISAQAWA(RAVIRAVI)TK592593"
  },
  {
    "code" : "2689",
    "display" : "KOROISATU(RAVIRAVI) TK598599"
  },
  {
    "code" : "1067",
    "display" : "KOROISAVUKA(WAINIIKA)TK160-162"
  },
  {
    "code" : "5787",
    "display" : "KOROISAWAKKULU"
  },
  {
    "code" : "5804",
    "display" : "KOROISAWAKULU TK269"
  },
  {
    "code" : "5713",
    "display" : "KOROISOVIVI TK1189-1191"
  },
  {
    "code" : "2116",
    "display" : "KOROISUTU(VUMA) TK:37-39"
  },
  {
    "code" : "1512",
    "display" : "KOROITAUVA(LAWAKI) TK402403"
  },
  {
    "code" : "6012",
    "display" : "KOROITOSE(MATAINOCO) TK505"
  },
  {
    "code" : "5920",
    "display" : "KOROITOSE(MUANA)EXTINCT TK47"
  },
  {
    "code" : "5938",
    "display" : "KOROITOSE(NAULUVATU) TK7"
  },
  {
    "code" : "5169",
    "display" : "KOROITU(NAYAULEVU) TK289"
  },
  {
    "code" : "4408",
    "display" : "KOROITU(WAIVEISO)"
  },
  {
    "code" : "4241",
    "display" : "KOROIVAKABEKA"
  },
  {
    "code" : "1066",
    "display" : "KOROIVOCO(TAWAKE) TK148-150"
  },
  {
    "code" : "6486",
    "display" : "KOROIVULA (NASAUTOKA) TK85"
  },
  {
    "code" : "1192",
    "display" : "KOROIWAVU(VUINADI) TK125"
  },
  {
    "code" : "4147",
    "display" : "KOROIYATA(NAKABUTA) TK 383"
  },
  {
    "code" : "2723",
    "display" : "KOROKALOU(NAKANACAGI)TK715716"
  },
  {
    "code" : "5183",
    "display" : "KOROKARUA(NAYAULEVU)TK299300"
  },
  {
    "code" : "100",
    "display" : "KOROKORO"
  },
  {
    "code" : "29",
    "display" : "KOROKORO"
  },
  {
    "code" : "4",
    "display" : "KOROKORO TK550615645677"
  },
  {
    "code" : "476",
    "display" : "KOROKORO(TECI) TK151-154"
  },
  {
    "code" : "1810",
    "display" : "KOROKULA(TAIRA) TK10621063"
  },
  {
    "code" : "1241",
    "display" : "KOROLEKA"
  },
  {
    "code" : "3008",
    "display" : "KOROLEKA(RAURIKO) TK799800"
  },
  {
    "code" : "246",
    "display" : "KOROLEVU"
  },
  {
    "code" : "3178",
    "display" : "KOROLEVU"
  },
  {
    "code" : "4905",
    "display" : "KOROLEVU"
  },
  {
    "code" : "6429",
    "display" : "KOROLEVU (WAILEVU) TK36"
  },
  {
    "code" : "4906",
    "display" : "KOROLEVU(DAUSIGA) TK802"
  },
  {
    "code" : "5717",
    "display" : "KOROLEVU(DROMUNA) TK1215-1218"
  },
  {
    "code" : "2642",
    "display" : "KOROLEVU(NABUKADOGO) TK610"
  },
  {
    "code" : "1072",
    "display" : "KOROLEVU(NAGIGI) TK610611"
  },
  {
    "code" : "2923",
    "display" : "KOROLEVU(NAKELIKOSO) TK100101"
  },
  {
    "code" : "4984",
    "display" : "KOROLEVU(NAMARAI) TK969"
  },
  {
    "code" : "3918",
    "display" : "KOROLEVU(NASOQO) TK123"
  },
  {
    "code" : "1130",
    "display" : "KOROLEVU(NASOQO) TK420-426"
  },
  {
    "code" : "4225",
    "display" : "KOROLEVU(NAUSORI) TK 140"
  },
  {
    "code" : "3653",
    "display" : "KOROLEVU(WAIBASAGA) TK:310"
  },
  {
    "code" : "2077",
    "display" : "KOROLEVU(YAV.RUKURUKU)"
  },
  {
    "code" : "294",
    "display" : "KOROLOLO TK242243347348"
  },
  {
    "code" : "4157",
    "display" : "KOROLOLO TK242243347348"
  },
  {
    "code" : "1036",
    "display" : "KOROLOLO(NATUVU) TK295"
  },
  {
    "code" : "2690",
    "display" : "KOROMA(RAVIRAVI) TK596597"
  },
  {
    "code" : "570",
    "display" : "KOROMALEVU"
  },
  {
    "code" : "4203",
    "display" : "KOROMASINA TK441441A"
  },
  {
    "code" : "4960",
    "display" : "KOROMOTO(NAMARAI) TK974-976"
  },
  {
    "code" : "3942",
    "display" : "KOROMUMU"
  },
  {
    "code" : "5323",
    "display" : "KORONI"
  },
  {
    "code" : "2781",
    "display" : "KORONI(BATINIKAMA) TK439440"
  },
  {
    "code" : "1300",
    "display" : "KORONI(BATIRI) TK59"
  },
  {
    "code" : "5714",
    "display" : "KORONI(CAUTATA) TK1181A-1185"
  },
  {
    "code" : "956",
    "display" : "KORONICIVACIVA(NAWI) TK884"
  },
  {
    "code" : "3951",
    "display" : "KORONIKULA"
  },
  {
    "code" : "4209",
    "display" : "KORONISIGALEVU(NASAUCOKO)TK135"
  },
  {
    "code" : "2078",
    "display" : "KORONITAURUA(YAV.RUBE)"
  },
  {
    "code" : "160",
    "display" : "KORONIU"
  },
  {
    "code" : "2807",
    "display" : "KORONIVARAVARA"
  },
  {
    "code" : "2914",
    "display" : "KOROQATO"
  },
  {
    "code" : "4807",
    "display" : "KOROQELE"
  },
  {
    "code" : "4839",
    "display" : "KOROQELE"
  },
  {
    "code" : "3290",
    "display" : "KOROQELE TK178179"
  },
  {
    "code" : "1515",
    "display" : "KOROQELE(LOMANIKORO)TK416-417"
  },
  {
    "code" : "4840",
    "display" : "KOROQELE(YAV.BURENITU)"
  },
  {
    "code" : "4486",
    "display" : "KOROQELE(YAV.KOROQELE)"
  },
  {
    "code" : "6399",
    "display" : "KOROSARAU(NAIBITA) TK52"
  },
  {
    "code" : "6404",
    "display" : "KOROSARAU(VATUVALE) TK67"
  },
  {
    "code" : "5092",
    "display" : "KOROSAVAULEVU(YAV.KOROSOVAULEVU)"
  },
  {
    "code" : "10",
    "display" : "KOROSEVAU"
  },
  {
    "code" : "4288",
    "display" : "KOROSILA"
  },
  {
    "code" : "3990",
    "display" : "KOROSOKAI(VOTUA) TK 306"
  },
  {
    "code" : "3156",
    "display" : "KOROSOLO(MATAILOBAU)TK172173"
  },
  {
    "code" : "5284",
    "display" : "KOROSOMO"
  },
  {
    "code" : "3099",
    "display" : "KOROSOMO(NAVAKASOBU) TK480-482"
  },
  {
    "code" : "3635",
    "display" : "KOROSOVAU"
  },
  {
    "code" : "5084",
    "display" : "KOROSOVAULEVU(YAV.KOROSOVAULEVU)"
  },
  {
    "code" : "339",
    "display" : "KOROSOVIVI(LEWA) TK175-177"
  },
  {
    "code" : "1109",
    "display" : "KOROTIKI(NAWENI) TK628"
  },
  {
    "code" : "1298",
    "display" : "KOROULUTU(BATIRI) TK1819"
  },
  {
    "code" : "4548",
    "display" : "KOROVATU"
  },
  {
    "code" : "222",
    "display" : "KOROVAU"
  },
  {
    "code" : "4529",
    "display" : "KOROVOU"
  },
  {
    "code" : "62",
    "display" : "KOROVOU"
  },
  {
    "code" : "1842",
    "display" : "KOROVOU(KETEIRA) TK428429"
  },
  {
    "code" : "4148",
    "display" : "KOROVOU(NAKABUTA) TK 384"
  },
  {
    "code" : "3692",
    "display" : "KOROVOU(NASOQO) TK116117"
  },
  {
    "code" : "2694",
    "display" : "KOROWAIWAI"
  },
  {
    "code" : "4096",
    "display" : "KOROWAIWAI"
  },
  {
    "code" : "2174",
    "display" : "KOROWAIWAI TK146-148"
  },
  {
    "code" : "1447",
    "display" : "KOROWAIWAI(WAISOMO) TK566"
  },
  {
    "code" : "3926",
    "display" : "KOROYANITU(WAINIYAVU)TK130-132"
  },
  {
    "code" : "3028",
    "display" : "KOTOLEVULEVU(DRUADRUA) TK884"
  },
  {
    "code" : "406",
    "display" : "KUBULAU"
  },
  {
    "code" : "4084",
    "display" : "KUBULAU"
  },
  {
    "code" : "4519",
    "display" : "KUBULAU(LAWAKI) TK474474A"
  },
  {
    "code" : "4487",
    "display" : "KUBULAU(MATAIWAILEVU) TK604"
  },
  {
    "code" : "4510",
    "display" : "KUBULAU(YAV.NABOTINI)"
  },
  {
    "code" : "1133",
    "display" : "KUBUNA(NASOQO) TK429430"
  },
  {
    "code" : "5602",
    "display" : "KULU(NACEVA) TK511512"
  },
  {
    "code" : "1332",
    "display" : "KULUCUVU(LAUCALA) TK109110"
  },
  {
    "code" : "5106",
    "display" : "KULUVOTU"
  },
  {
    "code" : "4883",
    "display" : "KUMI"
  },
  {
    "code" : "1927",
    "display" : "KUNEABOTO(URUONE) TK1819"
  },
  {
    "code" : "4017",
    "display" : "KUYAWA(BALENABELO) TK273274"
  },
  {
    "code" : "4897",
    "display" : "LABA(BURELOA) TK782-784"
  },
  {
    "code" : "4402",
    "display" : "LABASA"
  },
  {
    "code" : "3205",
    "display" : "LABASA TK45"
  },
  {
    "code" : "2579",
    "display" : "LABOA(YAV.VUSAIRAMA)"
  },
  {
    "code" : "3226",
    "display" : "LACAYA(NUBUMAKITA) TK:423"
  },
  {
    "code" : "3002",
    "display" : "LAGI(LAGI) TK792793"
  },
  {
    "code" : "4863",
    "display" : "LAGILEVU(NAYAVUIRA) TK541542"
  },
  {
    "code" : "4864",
    "display" : "LAGILEVU(YAV.LAGILEVU)"
  },
  {
    "code" : "5064",
    "display" : "LAITOA(YAV.LAITOA)"
  },
  {
    "code" : "3036",
    "display" : "LAKEBA(LAKEBA) TK850-852"
  },
  {
    "code" : "668",
    "display" : "LAKEBA(VUYA) TK243243A"
  },
  {
    "code" : "4234",
    "display" : "LAKEBA(WAIBASAGA) TK 77"
  },
  {
    "code" : "2673",
    "display" : "LALAKORO(NASEA) TK650"
  },
  {
    "code" : "477",
    "display" : "LALALO(TECI) TK147-150"
  },
  {
    "code" : "1399",
    "display" : "LALAVATU(VATUVONU) TK58"
  },
  {
    "code" : "3037",
    "display" : "LALINI(LAKEBA) TK855-857"
  },
  {
    "code" : "681",
    "display" : "LALO(DAMA) TK266"
  },
  {
    "code" : "2179",
    "display" : "LAMUDU"
  },
  {
    "code" : "2185",
    "display" : "LAMUDU"
  },
  {
    "code" : "2180",
    "display" : "LAMUDU TK179180A"
  },
  {
    "code" : "1085",
    "display" : "LANIBEKA(SAVUIQALI) TK574575"
  },
  {
    "code" : "1516",
    "display" : "LAORA(LOMANIKORO) TK418419"
  },
  {
    "code" : "5475",
    "display" : "LASAKAU(MATANIMOLI) TK246-249"
  },
  {
    "code" : "3254",
    "display" : "LASE TK359"
  },
  {
    "code" : "2405",
    "display" : "LASEA"
  },
  {
    "code" : "3022",
    "display" : "LASEA(VUNIKODI) TK752752A"
  },
  {
    "code" : "5184",
    "display" : "LASELASE(NAYAULEVU)TK301"
  },
  {
    "code" : "4700",
    "display" : "LASELASE(SOWA) TK820"
  },
  {
    "code" : "5588",
    "display" : "LASELASE(WAIQANAKE) TK578"
  },
  {
    "code" : "5040",
    "display" : "LASELASE(YAV.NAKASEGA)"
  },
  {
    "code" : "867",
    "display" : "LATO(NAVAKASALI) TK143"
  },
  {
    "code" : "4462",
    "display" : "LAU(BURENITU) TK638-641"
  },
  {
    "code" : "4961",
    "display" : "LAU(YAV.BURENITU)"
  },
  {
    "code" : "5008",
    "display" : "LAU(YAV.BURENITU)"
  },
  {
    "code" : "5041",
    "display" : "LAU(YAV.BURENITU)"
  },
  {
    "code" : "5170",
    "display" : "LAUKINAMOTO"
  },
  {
    "code" : "5171",
    "display" : "LAUKINAMOTO(YAV.NAVEISO)"
  },
  {
    "code" : "1610",
    "display" : "LAULANA(QALIIRA) TK2122"
  },
  {
    "code" : "1038",
    "display" : "LAUMATA(NAVETAU) TK280281"
  },
  {
    "code" : "3927",
    "display" : "LAUNIU(WAINIYAVU) TK118"
  },
  {
    "code" : "524",
    "display" : "LAUVATU(LOMATI)-TK29"
  },
  {
    "code" : "1820",
    "display" : "LAUWAKI(LEVUKAIDAKU) TK738739"
  },
  {
    "code" : "1658",
    "display" : "LAUWAKI(SOSO) TK232233"
  },
  {
    "code" : "3651",
    "display" : "LAUWAKI(WAIBASAGA) TK277"
  },
  {
    "code" : "5560",
    "display" : "LAWACIKASI TK581"
  },
  {
    "code" : "5403",
    "display" : "LAWAKI"
  },
  {
    "code" : "6100",
    "display" : "LAWAKI TK167"
  },
  {
    "code" : "5603",
    "display" : "LAWAKI TK507-509"
  },
  {
    "code" : "939",
    "display" : "LAWAKI(LOVONIVONU) TK836"
  },
  {
    "code" : "4233",
    "display" : "LAWAVOLO"
  },
  {
    "code" : "5641",
    "display" : "LAWAVOLO"
  },
  {
    "code" : "4172",
    "display" : "LAWAVOLO(SOLEVU) TK394395"
  },
  {
    "code" : "1909",
    "display" : "LAWEGA (LOMALOMA) TK12"
  },
  {
    "code" : "3453",
    "display" : "LAWENA"
  },
  {
    "code" : "3454",
    "display" : "LAWENA TK310"
  },
  {
    "code" : "5554",
    "display" : "LAWENA(EXTINCT) TK588"
  },
  {
    "code" : "4115",
    "display" : "LAWESA"
  },
  {
    "code" : "337",
    "display" : "LEGA(NAGATAGATA) TK151-155"
  },
  {
    "code" : "3967",
    "display" : "LEIDELE"
  },
  {
    "code" : "144",
    "display" : "LEINAKULA"
  },
  {
    "code" : "3968",
    "display" : "LEINAMUKA"
  },
  {
    "code" : "1690",
    "display" : "LEIYA(LEVUKA) TK519-521"
  },
  {
    "code" : "5195",
    "display" : "LEKANAVUDA(NAYAULEVU) TK295"
  },
  {
    "code" : "2550",
    "display" : "LEKUTU"
  },
  {
    "code" : "1006",
    "display" : "LEKUTU(BOUMA) TK749-752"
  },
  {
    "code" : "2551",
    "display" : "LEKUTU(NASAU) TK537-539"
  },
  {
    "code" : "2537",
    "display" : "LEKUTU(YAV.NASAU)"
  },
  {
    "code" : "667",
    "display" : "LEKUTUCUABE TK246246A"
  },
  {
    "code" : "564",
    "display" : "LEKUTUCUABE(DENIMANU) TK379"
  },
  {
    "code" : "1174",
    "display" : "LEKUTULEVU(LEKUTULEV)TK205-208"
  },
  {
    "code" : "5277",
    "display" : "LELEYAWA TK147148"
  },
  {
    "code" : "5190",
    "display" : "LELEYAWA(NAYAULEVU)TK275276"
  },
  {
    "code" : "4340",
    "display" : "LELEYAWA(YAV.VAIKITU)"
  },
  {
    "code" : "2290",
    "display" : "LENISAU"
  },
  {
    "code" : "1421",
    "display" : "LENISAU (NAMALATA) TK600601"
  },
  {
    "code" : "5815",
    "display" : "LENISAU TK253-255"
  },
  {
    "code" : "4962",
    "display" : "LENIVATU(YAV.LENIVATU)"
  },
  {
    "code" : "3455",
    "display" : "LEQAYA TK300301"
  },
  {
    "code" : "1748",
    "display" : "LEVUKA"
  },
  {
    "code" : "2424",
    "display" : "LEVUKA"
  },
  {
    "code" : "5764",
    "display" : "LEVUKA"
  },
  {
    "code" : "980",
    "display" : "LEVUKA"
  },
  {
    "code" : "6027",
    "display" : "LEVUKA (DRAUBUTA) TK:459"
  },
  {
    "code" : "1110",
    "display" : "LEVUKA (YAV.LEVUKA)"
  },
  {
    "code" : "5771",
    "display" : "LEVUKA TK10161017"
  },
  {
    "code" : "1325",
    "display" : "LEVUKA(DAWARA) TK69"
  },
  {
    "code" : "1333",
    "display" : "LEVUKA(LAUCALA) TK108"
  },
  {
    "code" : "5730",
    "display" : "LEVUKA(MUANAIRA) TK12611262"
  },
  {
    "code" : "1596",
    "display" : "LEVUKA(MUANINUKU) TK5960"
  },
  {
    "code" : "1111",
    "display" : "LEVUKA(NAWENI) TK626627"
  },
  {
    "code" : "2192",
    "display" : "LEVUKA(YAV.QARANI)"
  },
  {
    "code" : "5889",
    "display" : "LEVUKAIBAU TK357"
  },
  {
    "code" : "2079",
    "display" : "LEVUKAIKELA TK9294"
  },
  {
    "code" : "1832",
    "display" : "LEVUKANA"
  },
  {
    "code" : "2473",
    "display" : "LEVUKANA"
  },
  {
    "code" : "5783",
    "display" : "LEVUKANA TK10361037"
  },
  {
    "code" : "2538",
    "display" : "LEVUKANA TK518519"
  },
  {
    "code" : "2489",
    "display" : "LEVUKANA(MUDU) TK442443"
  },
  {
    "code" : "5632",
    "display" : "LEVUKANA(RUKUA) TK:534-537"
  },
  {
    "code" : "3280",
    "display" : "LEVUKANA(WAIRUARUA) TK405"
  },
  {
    "code" : "1813",
    "display" : "LEVUKANAILOMA(TOVU) TK966-970"
  },
  {
    "code" : "5009",
    "display" : "LEVUKANIWAI"
  },
  {
    "code" : "5010",
    "display" : "LEVUKANIWAI(VEREVERE) TK1004"
  },
  {
    "code" : "4113",
    "display" : "LEWEIBEKA"
  },
  {
    "code" : "4057",
    "display" : "LEWEIDARATA"
  },
  {
    "code" : "4159",
    "display" : "LEWEIDRANU(NARATA) TK 370"
  },
  {
    "code" : "4097",
    "display" : "LEWEIEKUBU"
  },
  {
    "code" : "4053",
    "display" : "LEWEIKELI"
  },
  {
    "code" : "3758",
    "display" : "LEWEIKORO TK128129"
  },
  {
    "code" : "163",
    "display" : "LEWEIKOROWAIWAI TK:2020B"
  },
  {
    "code" : "4100",
    "display" : "LEWEILOLO"
  },
  {
    "code" : "3945",
    "display" : "LEWEINADROGA"
  },
  {
    "code" : "3964",
    "display" : "LEWEINADROGA"
  },
  {
    "code" : "3966",
    "display" : "LEWEINADROGA"
  },
  {
    "code" : "4063",
    "display" : "LEWEINADROGA"
  },
  {
    "code" : "4121",
    "display" : "LEWEINADROGA(NASAMA) TK 29-31"
  },
  {
    "code" : "4126",
    "display" : "LEWEINADROGA(NASIGATOKA) TK12"
  },
  {
    "code" : "4138",
    "display" : "LEWEINADROGA(VUNAVUTU) TK2324"
  },
  {
    "code" : "4039",
    "display" : "LEWEINAKAVU"
  },
  {
    "code" : "4094",
    "display" : "LEWEINAKAVU"
  },
  {
    "code" : "4070",
    "display" : "LEWEINANUBU"
  },
  {
    "code" : "4058",
    "display" : "LEWEINANUKUNUKU"
  },
  {
    "code" : "164",
    "display" : "LEWEINAQARAVATU-TK1919A"
  },
  {
    "code" : "4040",
    "display" : "LEWEINAQAVUI"
  },
  {
    "code" : "4060",
    "display" : "LEWEINASALAVADRA"
  },
  {
    "code" : "3965",
    "display" : "LEWEINASAU"
  },
  {
    "code" : "4098",
    "display" : "LEWEINASESE"
  },
  {
    "code" : "4059",
    "display" : "LEWEINASONI"
  },
  {
    "code" : "4054",
    "display" : "LEWEINATUA"
  },
  {
    "code" : "4050",
    "display" : "LEWEINAVIVASA"
  },
  {
    "code" : "4092",
    "display" : "LEWEINAVIVASA"
  },
  {
    "code" : "4041",
    "display" : "LEWEINAVOKOVOKO"
  },
  {
    "code" : "4046",
    "display" : "LEWEINAWEIYA"
  },
  {
    "code" : "4099",
    "display" : "LEWEIONO"
  },
  {
    "code" : "4071",
    "display" : "LEWEIOSUNA"
  },
  {
    "code" : "4152",
    "display" : "LEWEIQAMU(VUNATOVAU)TK386A-387"
  },
  {
    "code" : "4061",
    "display" : "LEWEIQERE"
  },
  {
    "code" : "4051",
    "display" : "LEWEISAVUSAVU"
  },
  {
    "code" : "4044",
    "display" : "LEWEITAGINA"
  },
  {
    "code" : "4155",
    "display" : "LEWEITALI(NARATA) TK 365"
  },
  {
    "code" : "4072",
    "display" : "LEWEITAVATAVA"
  },
  {
    "code" : "4042",
    "display" : "LEWEITOGALEKA"
  },
  {
    "code" : "4093",
    "display" : "LEWEITOKA"
  },
  {
    "code" : "268",
    "display" : "LEWEITOKO"
  },
  {
    "code" : "4102",
    "display" : "LEWEIVALAGA"
  },
  {
    "code" : "4076",
    "display" : "LEWEIVARAGA"
  },
  {
    "code" : "4111",
    "display" : "LEWEIVARAGAIMAQA"
  },
  {
    "code" : "501",
    "display" : "LEWEIVAWA(GUNU) TK101-105"
  },
  {
    "code" : "504",
    "display" : "LEWEIVAWA(KESE) TK52-56"
  },
  {
    "code" : "511",
    "display" : "LEWEIVAWA(MUAIRA) TT7576"
  },
  {
    "code" : "4062",
    "display" : "LEWEIVEDRALA"
  },
  {
    "code" : "159",
    "display" : "LEWEIVISI(TOGE) TK29"
  },
  {
    "code" : "4114",
    "display" : "LEWEIVUNANIU"
  },
  {
    "code" : "4103",
    "display" : "LEWEIWAI"
  },
  {
    "code" : "126",
    "display" : "LEWEIWAQALI(NASIVIKOSO)TK1011"
  },
  {
    "code" : "4106",
    "display" : "LEWEIWEDANU"
  },
  {
    "code" : "4091",
    "display" : "LEWEIYAVURUA"
  },
  {
    "code" : "4244",
    "display" : "LEWENIKAYA"
  },
  {
    "code" : "5570",
    "display" : "LEWENISAU"
  },
  {
    "code" : "3876",
    "display" : "LEWENISAU TK3940"
  },
  {
    "code" : "2310",
    "display" : "LEWENISAU TK783-784A"
  },
  {
    "code" : "1701",
    "display" : "LEWENISAU(RAKIRAKI) TK505-510"
  },
  {
    "code" : "1803",
    "display" : "LIGAU(NAIVIDAMU) TK946947"
  },
  {
    "code" : "3141",
    "display" : "LIGAU(NATOVUTOVU) TK776-779"
  },
  {
    "code" : "3047",
    "display" : "LIGAUKITIKITI TK848849"
  },
  {
    "code" : "2477",
    "display" : "LIGAULEVU"
  },
  {
    "code" : "2647",
    "display" : "LIGAULEVU(NADURI) TK565566"
  },
  {
    "code" : "2680",
    "display" : "LIGAULEVU(NAVIDAMU) TK600601"
  },
  {
    "code" : "2840",
    "display" : "LIGAULEVU(VUO) TK393"
  },
  {
    "code" : "1763",
    "display" : "LIKU(DOI) TK1212"
  },
  {
    "code" : "4081",
    "display" : "LIODRE"
  },
  {
    "code" : "407",
    "display" : "LITOVIA"
  },
  {
    "code" : "427",
    "display" : "LITOVIA"
  },
  {
    "code" : "6270",
    "display" : "LM-VUNIVALU (NAIGANI)"
  },
  {
    "code" : "1118",
    "display" : "LOA(DREKENIWAI) TK412413"
  },
  {
    "code" : "478",
    "display" : "LOA(TECI) TK155-158"
  },
  {
    "code" : "1483",
    "display" : "LOBAU(MATASO) TK199200"
  },
  {
    "code" : "2291",
    "display" : "LOBAU(ULUIBAU) TK347348"
  },
  {
    "code" : "2728",
    "display" : "LOGAI(NASIGASIGA) TK736"
  },
  {
    "code" : "3094",
    "display" : "LOGANI(NASEALEVU) TK502"
  },
  {
    "code" : "3206",
    "display" : "LOKIA (LUTU) TK:1213"
  },
  {
    "code" : "2046",
    "display" : "LOLOBU"
  },
  {
    "code" : "2552",
    "display" : "LOLOLO"
  },
  {
    "code" : "1509",
    "display" : "LOLOLO(LAVIDI) TK362363"
  },
  {
    "code" : "1537",
    "display" : "LOLOLO(NAKORONAWA) TK336-338"
  },
  {
    "code" : "1545",
    "display" : "LOLOLO(NUKUVOU) TK348-350"
  },
  {
    "code" : "1557",
    "display" : "LOLOLO(VACALEA) TK356357"
  },
  {
    "code" : "5915",
    "display" : "LOMA (NAISOGOVAU) TK308309"
  },
  {
    "code" : "3910",
    "display" : "LOMA TK95-97"
  },
  {
    "code" : "3243",
    "display" : "LOMA(NAKOROSULE) TK:377"
  },
  {
    "code" : "1711",
    "display" : "LOMA(NASAQALAU) TK1272-1274"
  },
  {
    "code" : "2808",
    "display" : "LOMA(NASEKULA) TK297298"
  },
  {
    "code" : "3587",
    "display" : "LOMA(SEREA)EXTINCT TK347"
  },
  {
    "code" : "3507",
    "display" : "LOMA(YAV.NAVEIVICO)"
  },
  {
    "code" : "2333",
    "display" : "LOMAICUKU"
  },
  {
    "code" : "1878",
    "display" : "LOMAINADAWA(MALAKA)TK94"
  },
  {
    "code" : "4367",
    "display" : "LOMAIWAI (YAV.NATOKEA)"
  },
  {
    "code" : "1616",
    "display" : "LOMAIYAWE(NALOTU) TK8485"
  },
  {
    "code" : "1749",
    "display" : "LOMAJI(LOMAJI)TK2264"
  },
  {
    "code" : "1885",
    "display" : "LOMAJI(MUALEVU)TK58"
  },
  {
    "code" : "6466",
    "display" : "LOMALAGI(NASAIBITU) TK887888"
  },
  {
    "code" : "2995",
    "display" : "LOMALOMA(WAILEVU) TK34"
  },
  {
    "code" : "590",
    "display" : "LOMANA(BUA) TK331"
  },
  {
    "code" : "4463",
    "display" : "LOMANA(BURENITU) TK646"
  },
  {
    "code" : "4884",
    "display" : "LOMANA(YAV.KOROTIKI)"
  },
  {
    "code" : "4759",
    "display" : "LOMANA(YAV.LOMANA)"
  },
  {
    "code" : "4464",
    "display" : "LOMANA(YAV.VITI)"
  },
  {
    "code" : "1844",
    "display" : "LOMANI(MALOKU) TK430431"
  },
  {
    "code" : "2055",
    "display" : "LOMANI(YAV.NAKOROTU)"
  },
  {
    "code" : "2062",
    "display" : "LOMANI(YAV.NAKOROTU)"
  },
  {
    "code" : "2103",
    "display" : "LOMANI(YAV.NAKOROTU)"
  },
  {
    "code" : "4204",
    "display" : "LOMANIKAYA TK442443"
  },
  {
    "code" : "1788",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "2027",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "2596",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "933",
    "display" : "LOMANIKORO"
  },
  {
    "code" : "2597",
    "display" : "LOMANIKORO  TK566-568"
  },
  {
    "code" : "5906",
    "display" : "LOMANIKORO TK315316"
  },
  {
    "code" : "3434",
    "display" : "LOMANIKORO TK390391"
  },
  {
    "code" : "1517",
    "display" : "LOMANIKORO TK413-415"
  },
  {
    "code" : "1873",
    "display" : "LOMANIKORO(DALICONI)TK6768"
  },
  {
    "code" : "1717",
    "display" : "LOMANIKORO(NUKUNUKU) TK1275"
  },
  {
    "code" : "1435",
    "display" : "LOMANIKORO(NUKUNUKU) TK580-583"
  },
  {
    "code" : "2622",
    "display" : "LOMANIKORO(TAVUA) TK577578"
  },
  {
    "code" : "2434",
    "display" : "LOMANIKORO(VIONE) TK862862A"
  },
  {
    "code" : "2138",
    "display" : "LOMANIKORO(YAV.YATUKORO)"
  },
  {
    "code" : "5622",
    "display" : "LOMANIVANUA TK560561"
  },
  {
    "code" : "1971",
    "display" : "LOMANIVANUA(YAV.VUVU)"
  },
  {
    "code" : "2201",
    "display" : "LOMANIWAI"
  },
  {
    "code" : "2223",
    "display" : "LOMANIWAI(YAV.LOVONI)"
  },
  {
    "code" : "2648",
    "display" : "LOMATE(NADURI) TK569"
  },
  {
    "code" : "636",
    "display" : "LOMATE(NASAU) TK400401"
  },
  {
    "code" : "525",
    "display" : "LOMATI(NASAU) TK37-39"
  },
  {
    "code" : "4409",
    "display" : "LOMATI(TOGOVERE) TK5759"
  },
  {
    "code" : "4436",
    "display" : "LOMATI(YAV.NAMACUKU)"
  },
  {
    "code" : "1727",
    "display" : "LOMATILOU(WAITABU) TK12611262"
  },
  {
    "code" : "4374",
    "display" : "LOMAWAI(NAVOLAU) TK110"
  },
  {
    "code" : "4104",
    "display" : "LOMO"
  },
  {
    "code" : "14",
    "display" : "LOMOLOMO"
  },
  {
    "code" : "599",
    "display" : "LOMOLOMO(GALOA) TK429"
  },
  {
    "code" : "2831",
    "display" : "LOMOLOMO(NASEKULA) TK278"
  },
  {
    "code" : "2565",
    "display" : "LOMU(SINUVACA) TK515"
  },
  {
    "code" : "4963",
    "display" : "LOSIKALA"
  },
  {
    "code" : "4964",
    "display" : "LOSIKALA(NAMARAI) TK977977A"
  },
  {
    "code" : "4384",
    "display" : "LOTIA(NADRAUNIIVI)TK4O41"
  },
  {
    "code" : "4089",
    "display" : "LOUKAI"
  },
  {
    "code" : "1782",
    "display" : "LOVA(MABULA) TK:294"
  },
  {
    "code" : "4345",
    "display" : "LOVEKAVEKA(YAV.NAMOTUTU)"
  },
  {
    "code" : "1366",
    "display" : "LOVO"
  },
  {
    "code" : "5175",
    "display" : "LOVO"
  },
  {
    "code" : "5294",
    "display" : "LOVO"
  },
  {
    "code" : "5295",
    "display" : "LOVO(NABAQA)TK428429"
  },
  {
    "code" : "1131",
    "display" : "LOVOMOLI(NASOQO) TK431432"
  },
  {
    "code" : "228",
    "display" : "LOVONAKOTO"
  },
  {
    "code" : "180",
    "display" : "LOVONATAKUBU"
  },
  {
    "code" : "4153",
    "display" : "LOVONAWAQE TK385385A"
  },
  {
    "code" : "2202",
    "display" : "LOVONI"
  },
  {
    "code" : "942",
    "display" : "LOVONI(NAKOBO) TK861-863"
  },
  {
    "code" : "1771",
    "display" : "LOVONI(ONOLEVU) TK1201-1204"
  },
  {
    "code" : "2874",
    "display" : "LOVONIYABIA"
  },
  {
    "code" : "2311",
    "display" : "LOVU TK781782"
  },
  {
    "code" : "740",
    "display" : "LOVU(KIOBO) TK12"
  },
  {
    "code" : "791",
    "display" : "LOVU(WAISA) TK17"
  },
  {
    "code" : "5433",
    "display" : "LUKALUKA(MUANAICAKE) TK326-328"
  },
  {
    "code" : "464",
    "display" : "LUMUNI"
  },
  {
    "code" : "3388",
    "display" : "LUTU"
  },
  {
    "code" : "3217",
    "display" : "LUTU 1(LUTU) TK1"
  },
  {
    "code" : "3207",
    "display" : "LUTU 2 TK11"
  },
  {
    "code" : "1470",
    "display" : "LUTUIQELE(NASEGAI) TK131-133"
  },
  {
    "code" : "2736",
    "display" : "LUTUKINA(VUNISEA) TK699700"
  },
  {
    "code" : "4553",
    "display" : "LUTUKINADREGA(SOWERI) TK435"
  },
  {
    "code" : "4947",
    "display" : "LUTUKINAKODRO"
  },
  {
    "code" : "4890",
    "display" : "LUTUKINAKODRO TK 807809"
  },
  {
    "code" : "1310",
    "display" : "LUTULEVU(DAWARA) TK78"
  },
  {
    "code" : "2905",
    "display" : "LUTUMA"
  },
  {
    "code" : "408",
    "display" : "LUTUYA"
  },
  {
    "code" : "428",
    "display" : "LUTUYA"
  },
  {
    "code" : "5651",
    "display" : "LUTUYA TK11-14"
  },
  {
    "code" : "3982",
    "display" : "LUVENIMASI(VATUKARASA) TK 203"
  },
  {
    "code" : "2213",
    "display" : "LUVENIMATE(YAV.WAIMARO)"
  },
  {
    "code" : "505",
    "display" : "LUVUKA(KESE) TK46-51"
  },
  {
    "code" : "3095",
    "display" : "LUVUTU(NASEALEVU) TK501"
  },
  {
    "code" : "2206",
    "display" : "MABUCA TK160161"
  },
  {
    "code" : "2139",
    "display" : "MABUCA(YAV.NAVUIVULA)"
  },
  {
    "code" : "138",
    "display" : "MACAGA"
  },
  {
    "code" : "1287",
    "display" : "MACAVU(WAILEVU) TK462-464"
  },
  {
    "code" : "2917",
    "display" : "MADA(NABUTUBUTU) TK110111"
  },
  {
    "code" : "5445",
    "display" : "MADADREDRE TK388"
  },
  {
    "code" : "6420",
    "display" : "MADRA(WAILEVU) TK31"
  },
  {
    "code" : "3607",
    "display" : "MAGODRO(NAIVUCINI) TK465"
  },
  {
    "code" : "6310",
    "display" : "MAICOLONA(NAVUNISOLE)TK792793"
  },
  {
    "code" : "1432",
    "display" : "MAKAWE(NATUMUA) TK611612"
  },
  {
    "code" : "4504",
    "display" : "MAKODRAGA(NAUSORI) TK618619"
  },
  {
    "code" : "3344",
    "display" : "MAKOI TK193"
  },
  {
    "code" : "6343",
    "display" : "MAKUBUNIGONE TK1101"
  },
  {
    "code" : "2266",
    "display" : "MAKUBUNIMATE"
  },
  {
    "code" : "2272",
    "display" : "MAKUBUNIMATE TK296297"
  },
  {
    "code" : "2145",
    "display" : "MAKULUVA"
  },
  {
    "code" : "2146",
    "display" : "MAKULUVA TK374375"
  },
  {
    "code" : "1436",
    "display" : "MALABE(NUKUNUKU) TK587588"
  },
  {
    "code" : "5597",
    "display" : "MALABI(LALATI)EXT TK498-500"
  },
  {
    "code" : "1723",
    "display" : "MALAKA(VAKANO) TK12951296"
  },
  {
    "code" : "4823",
    "display" : "MALAKE(YAV.MALAKE)"
  },
  {
    "code" : "1090",
    "display" : "MALI(SAVUDRODRO) TK597"
  },
  {
    "code" : "4385",
    "display" : "MALI(YAV.MALI)"
  },
  {
    "code" : "1931",
    "display" : "MALIVU(DAKUILOA) TK879880"
  },
  {
    "code" : "2604",
    "display" : "MALOKU TK608-610"
  },
  {
    "code" : "5638",
    "display" : "MALUGU (SULIYAGA) TK551"
  },
  {
    "code" : "4283",
    "display" : "MALUIYATA TK 161"
  },
  {
    "code" : "4272",
    "display" : "MALUIYATA(RAIWAQA) TK195"
  },
  {
    "code" : "2368",
    "display" : "MALUKUTA(SAWAIEKE) TK718719"
  },
  {
    "code" : "436",
    "display" : "MANU"
  },
  {
    "code" : "6393",
    "display" : "MANU (NAIBITA) TK72"
  },
  {
    "code" : "1679",
    "display" : "MANUKALOU(VUKAVU) TK250"
  },
  {
    "code" : "1807",
    "display" : "MANUKUICAKE(KETEI) TK974-977"
  },
  {
    "code" : "1814",
    "display" : "MANUKUIRA"
  },
  {
    "code" : "1972",
    "display" : "MANUKUISAU(YAV.VUVU)"
  },
  {
    "code" : "989",
    "display" : "MANUTE(NAIVIIVI) TK741742"
  },
  {
    "code" : "4581",
    "display" : "MARA(LAU) TK704-706"
  },
  {
    "code" : "4583",
    "display" : "MARA(YAV.NAKATUTU)"
  },
  {
    "code" : "1410",
    "display" : "MARAI(BAIDAMUDAMU) TK622"
  },
  {
    "code" : "5903",
    "display" : "MARAKI (NAILA) TK333334"
  },
  {
    "code" : "5451",
    "display" : "MARAKI TK367"
  },
  {
    "code" : "6105",
    "display" : "MARAKI(NASELAI) TK172173"
  },
  {
    "code" : "6117",
    "display" : "MARAKI(NATOGADRAVU) TK165"
  },
  {
    "code" : "6094",
    "display" : "MARAKIBIU (VUCI) TK412413"
  },
  {
    "code" : "6106",
    "display" : "MARAKILEVU TK176"
  },
  {
    "code" : "6035",
    "display" : "MARAKIRUA"
  },
  {
    "code" : "6036",
    "display" : "MARAKIRUA TK445-449"
  },
  {
    "code" : "3717",
    "display" : "MARAKIVELI TK1011"
  },
  {
    "code" : "1894",
    "display" : "MARAMA(YAVEA)TK8485"
  },
  {
    "code" : "5555",
    "display" : "MARANIBA TK584"
  },
  {
    "code" : "6049",
    "display" : "MAROKOMEDE TK388-392"
  },
  {
    "code" : "5686",
    "display" : "MAROU TK118119"
  },
  {
    "code" : "1471",
    "display" : "MAROVI(NASEGAI) TK141142"
  },
  {
    "code" : "1422",
    "display" : "MASA(NAMALATA) TK602-604"
  },
  {
    "code" : "5217",
    "display" : "MASIRAITENA(YAV.SAIVOU)"
  },
  {
    "code" : "5247",
    "display" : "MASIRAITENA(YAV.SAIVOU)"
  },
  {
    "code" : "5265",
    "display" : "MASIRAITENA(YAV.SAIVOU)"
  },
  {
    "code" : "4865",
    "display" : "MASIRAITENA(YAV.VATUVOKA)"
  },
  {
    "code" : "4326",
    "display" : "MASIRATU(NAVUAVUA) TK7071"
  },
  {
    "code" : "6400",
    "display" : "MASUTULAGI"
  },
  {
    "code" : "5608",
    "display" : "MAT DAURAVIRAVI TK496497"
  },
  {
    "code" : "741",
    "display" : "MAT NAKOROWAIWAI(KIOBO) TK 10"
  },
  {
    "code" : "6325",
    "display" : "MAT NAVITILEVU TK 734735"
  },
  {
    "code" : "3834",
    "display" : "MAT TOKACOVUCOVU(NAVUTU) TK101"
  },
  {
    "code" : "1665",
    "display" : "MATACAKA"
  },
  {
    "code" : "403",
    "display" : "MATACAWANIGANA"
  },
  {
    "code" : "4549",
    "display" : "MATADAWASAMU TK465466"
  },
  {
    "code" : "2623",
    "display" : "MATADRE"
  },
  {
    "code" : "1990",
    "display" : "MATAI"
  },
  {
    "code" : "4309",
    "display" : "MATAI"
  },
  {
    "code" : "1991",
    "display" : "MATAI(WAITOGA) TK682683"
  },
  {
    "code" : "6367",
    "display" : "MATAIBE TK1066"
  },
  {
    "code" : "4634",
    "display" : "MATAIDAMU"
  },
  {
    "code" : "1093",
    "display" : "MATAIDEKE(WAIVUNIA) TK583585"
  },
  {
    "code" : "4678",
    "display" : "MATAIDREKE TK929-931"
  },
  {
    "code" : "4718",
    "display" : "MATAIDREKE(SOWA) TK832"
  },
  {
    "code" : "4679",
    "display" : "MATAIDREKE(YAV.BURENITU)"
  },
  {
    "code" : "2649",
    "display" : "MATAIDROUDROU TK567568"
  },
  {
    "code" : "6460",
    "display" : "MATAIELA TK907907C"
  },
  {
    "code" : "6242",
    "display" : "MATAIGAU TK989"
  },
  {
    "code" : "4541",
    "display" : "MATAIKARA TK454454A"
  },
  {
    "code" : "962",
    "display" : "MATAIKORO TK811-818"
  },
  {
    "code" : "773",
    "display" : "MATAIKORO(NAMATARI) TK52"
  },
  {
    "code" : "5209",
    "display" : "MATAIKURO"
  },
  {
    "code" : "5210",
    "display" : "MATAIKURO(BUKA) TK196C"
  },
  {
    "code" : "3148",
    "display" : "MATAILOBAU(DELAITOGA) TK154"
  },
  {
    "code" : "3157",
    "display" : "MATAILOBAU(MATAILOBAU) TK162"
  },
  {
    "code" : "3602",
    "display" : "MATAIQEREQERE TK466467"
  },
  {
    "code" : "3860",
    "display" : "MATAIQEREQERE(NASIGATOKA) TK64"
  },
  {
    "code" : "4613",
    "display" : "MATAIROKO(NASUKAMAI) TK4344"
  },
  {
    "code" : "2038",
    "display" : "MATAISAU"
  },
  {
    "code" : "5939",
    "display" : "MATAISAU (NAULUVATU) TK20"
  },
  {
    "code" : "5598",
    "display" : "MATAISAU(LALATI)-TK505"
  },
  {
    "code" : "3395",
    "display" : "MATAISAU(YAV.NAISAKI)"
  },
  {
    "code" : "3547",
    "display" : "MATAITOGA TK260"
  },
  {
    "code" : "3598",
    "display" : "MATAITOGA(SEREA) TK:321"
  },
  {
    "code" : "953",
    "display" : "MATAITOGA(SOMOSOMO) TK826"
  },
  {
    "code" : "1923",
    "display" : "MATAIVI(SUSUI) TK38"
  },
  {
    "code" : "5722",
    "display" : "MATAIVUGA (KIUVA) TK12401241"
  },
  {
    "code" : "1707",
    "display" : "MATAIVUGALEI(WACIWACI) TK1248"
  },
  {
    "code" : "1683",
    "display" : "MATAIWELAGI"
  },
  {
    "code" : "1684",
    "display" : "MATAIWELAGI(VUNISEI) TK276277"
  },
  {
    "code" : "6281",
    "display" : "MATAKALOKALO TK761762"
  },
  {
    "code" : "3404",
    "display" : "MATAKANASULO"
  },
  {
    "code" : "1715",
    "display" : "MATAKEI(NUKUNUKU) TK12761277"
  },
  {
    "code" : "5769",
    "display" : "MATAKIBAU (NAISAUSAU) TK1014"
  },
  {
    "code" : "5746",
    "display" : "MATAKIBAU TK1138"
  },
  {
    "code" : "5289",
    "display" : "MATAKIWAI(NABALESERE)409410"
  },
  {
    "code" : "987",
    "display" : "MATAKURO(LAVENA) TK759760"
  },
  {
    "code" : "1890",
    "display" : "MATAKURO(MUAMUA)EXT TK101102"
  },
  {
    "code" : "2797",
    "display" : "MATAKUTA(LOVELOVE) TK366367"
  },
  {
    "code" : "4511",
    "display" : "MATALAWAKI"
  },
  {
    "code" : "6228",
    "display" : "MATALEVU TK970-974"
  },
  {
    "code" : "4453",
    "display" : "MATALEVU(VUNITOGOLOA) TK13"
  },
  {
    "code" : "3563",
    "display" : "MATANA TK317"
  },
  {
    "code" : "546",
    "display" : "MATANABUA(BUA) TK325"
  },
  {
    "code" : "1924",
    "display" : "MATANADONU(SUSUI) TK35"
  },
  {
    "code" : "1804",
    "display" : "MATANAICAKE(TOTOYA)TK 995-999"
  },
  {
    "code" : "1805",
    "display" : "MATANAIRA"
  },
  {
    "code" : "1977",
    "display" : "MATANAIRAI(YAV.VUVU)"
  },
  {
    "code" : "2264",
    "display" : "MATANAIREVU TK310"
  },
  {
    "code" : "2945",
    "display" : "MATANAKEREI"
  },
  {
    "code" : "4537",
    "display" : "MATANASAU(NAMARA) TK449"
  },
  {
    "code" : "4985",
    "display" : "MATANAVATU(YAV.NAKOROTUBU)"
  },
  {
    "code" : "110",
    "display" : "MATANIBOLA"
  },
  {
    "code" : "2",
    "display" : "MATANIBOLA TK545-642"
  },
  {
    "code" : "5739",
    "display" : "MATANIBULU TK1162-1164"
  },
  {
    "code" : "2080",
    "display" : "MATANIBURE(YAV.VIRO)"
  },
  {
    "code" : "4739",
    "display" : "MATANIDAU(NADOGOLOA) TK920"
  },
  {
    "code" : "6229",
    "display" : "MATANIIKA TK966-969"
  },
  {
    "code" : "2792",
    "display" : "MATANIIKADROKA TK364365"
  },
  {
    "code" : "2254",
    "display" : "MATANIKORO"
  },
  {
    "code" : "2891",
    "display" : "MATANIKORO"
  },
  {
    "code" : "6017",
    "display" : "MATANIKORO TK536537"
  },
  {
    "code" : "1640",
    "display" : "MATANIKORO(JIOMA) TK298299"
  },
  {
    "code" : "5489",
    "display" : "MATANIKORO(NACURU) TK223224"
  },
  {
    "code" : "1641",
    "display" : "MATANIKORO(YAV.MATANIKORO)"
  },
  {
    "code" : "2109",
    "display" : "MATANIKOROIRA"
  },
  {
    "code" : "3345",
    "display" : "MATANIKOROVATU TK188"
  },
  {
    "code" : "3396",
    "display" : "MATANIKUTU"
  },
  {
    "code" : "3410",
    "display" : "MATANIKUTU TK177-179"
  },
  {
    "code" : "4156",
    "display" : "MATANIQARA"
  },
  {
    "code" : "4584",
    "display" : "MATANIQARA TK717718"
  },
  {
    "code" : "292",
    "display" : "MATANIQARA(TORE)-TK260374"
  },
  {
    "code" : "4585",
    "display" : "MATANIQARA(YAV.NAWAYAGA)"
  },
  {
    "code" : "2171",
    "display" : "MATANISAVA(EXTINCT) TK197198"
  },
  {
    "code" : "3940",
    "display" : "MATANISIGA"
  },
  {
    "code" : "3974",
    "display" : "MATANISIGA"
  },
  {
    "code" : "5136",
    "display" : "MATANITUBA(NAILAWA) TK245246"
  },
  {
    "code" : "1978",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "2039",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "2503",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "2566",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "4574",
    "display" : "MATANIVANUA"
  },
  {
    "code" : "5609",
    "display" : "MATANIVANUA TK494495"
  },
  {
    "code" : "2539",
    "display" : "MATANIVANUA TK520521"
  },
  {
    "code" : "1992",
    "display" : "MATANIVANUA TK681"
  },
  {
    "code" : "5704",
    "display" : "MATANIVANUA(BAU) TK1117-1119"
  },
  {
    "code" : "1499",
    "display" : "MATANIVANUA(NAMARA) TK195196"
  },
  {
    "code" : "5633",
    "display" : "MATANIVANUA(RUKUA) TK538-540"
  },
  {
    "code" : "2156",
    "display" : "MATANIVANUA(YAV.KAVULA)"
  },
  {
    "code" : "2490",
    "display" : "MATANIVANUA(YAV.KUBUNA)"
  },
  {
    "code" : "2567",
    "display" : "MATANIVANUA(YAV.KUBUNA)"
  },
  {
    "code" : "2244",
    "display" : "MATANIVUNUKU"
  },
  {
    "code" : "2245",
    "display" : "MATANIVUNUKU (DAKU) TK359"
  },
  {
    "code" : "2588",
    "display" : "MATANIWAI"
  },
  {
    "code" : "3142",
    "display" : "MATANIWAI(DELAITOGA) TK:160"
  },
  {
    "code" : "1670",
    "display" : "MATANIWAI(JIOMA) TK305306"
  },
  {
    "code" : "1784",
    "display" : "MATANIWAI(NACEVA) TK328"
  },
  {
    "code" : "865",
    "display" : "MATANIWAI(NAVAKASALI)TK152"
  },
  {
    "code" : "1219",
    "display" : "MATANIWAI(NAVAKURU) TK974975"
  },
  {
    "code" : "1288",
    "display" : "MATANIWAI(WAILEVU) TK475"
  },
  {
    "code" : "2504",
    "display" : "MATANIWAI(YAV.KADE)"
  },
  {
    "code" : "5907",
    "display" : "MATANIYAVU TK314"
  },
  {
    "code" : "3922",
    "display" : "MATAONO TK126127"
  },
  {
    "code" : "116",
    "display" : "MATAONO(NASAUCOKO) TK1213"
  },
  {
    "code" : "5728",
    "display" : "MATAQALIKIRA(NADRUKUTA)"
  },
  {
    "code" : "1439",
    "display" : "MATAQALIVUKA"
  },
  {
    "code" : "4544",
    "display" : "MATARAVUA(NAWAIRUKU)TK456456A"
  },
  {
    "code" : "2650",
    "display" : "MATARICAGI(NADURI) TK570"
  },
  {
    "code" : "409",
    "display" : "MATARISIGA"
  },
  {
    "code" : "429",
    "display" : "MATARISIGA"
  },
  {
    "code" : "5278",
    "display" : "MATARISIGA TK149150"
  },
  {
    "code" : "5218",
    "display" : "MATARISIGA(NAVILACA) TK184"
  },
  {
    "code" : "5196",
    "display" : "MATARISIGA(NAYAULEVU)294294A"
  },
  {
    "code" : "5197",
    "display" : "MATARISIGA(YAV.SAIVOU)"
  },
  {
    "code" : "3481",
    "display" : "MATARUA"
  },
  {
    "code" : "5604",
    "display" : "MATARUA TK518519"
  },
  {
    "code" : "5068",
    "display" : "MATARUA(NANUKULOA) TK504"
  },
  {
    "code" : "4586",
    "display" : "MATARUA(NAVITILEVU) TK714"
  },
  {
    "code" : "3369",
    "display" : "MATASAU"
  },
  {
    "code" : "3397",
    "display" : "MATASAU"
  },
  {
    "code" : "5578",
    "display" : "MATASAU"
  },
  {
    "code" : "5833",
    "display" : "MATASAU"
  },
  {
    "code" : "5869",
    "display" : "MATASAU"
  },
  {
    "code" : "6004",
    "display" : "MATASAU"
  },
  {
    "code" : "6013",
    "display" : "MATASAU"
  },
  {
    "code" : "3411",
    "display" : "MATASAU TK181"
  },
  {
    "code" : "3438",
    "display" : "MATASAU TK383384"
  },
  {
    "code" : "3422",
    "display" : "MATASAU(EXT) TK198"
  },
  {
    "code" : "3373",
    "display" : "MATASAU(NAKINI) TK:250"
  },
  {
    "code" : "5737",
    "display" : "MATASAU(NAMUKA) TK1141"
  },
  {
    "code" : "3380",
    "display" : "MATASAU(NATOAIKA) TK235"
  },
  {
    "code" : "3419",
    "display" : "MATASAU(TOVUTOVU) TK247"
  },
  {
    "code" : "2081",
    "display" : "MATASAU(YAV.KOROVOU)"
  },
  {
    "code" : "2540",
    "display" : "MATASAWA(NAQAIDAMU) TK526-528"
  },
  {
    "code" : "2541",
    "display" : "MATASAWA(YAV.SAUTURAGA)"
  },
  {
    "code" : "1592",
    "display" : "MATASAWALEVU(KABARIKI) TK4546"
  },
  {
    "code" : "2666",
    "display" : "MATASAWALEVU(NAQUMU) TK643"
  },
  {
    "code" : "3691",
    "display" : "MATASO TK9394"
  },
  {
    "code" : "4787",
    "display" : "MATASO(NAKOROVOU) TK10421043"
  },
  {
    "code" : "4965",
    "display" : "MATASO(NAMARAI) TK966"
  },
  {
    "code" : "1759",
    "display" : "MATASOATA"
  },
  {
    "code" : "4026",
    "display" : "MATATINI"
  },
  {
    "code" : "4215",
    "display" : "MATATINI"
  },
  {
    "code" : "4107",
    "display" : "MATATOLU"
  },
  {
    "code" : "1702",
    "display" : "MATATUBA(RAKIRAKI) TK499-504"
  },
  {
    "code" : "6037",
    "display" : "MATAUTA TK455455A"
  },
  {
    "code" : "3957",
    "display" : "MATAVIAVIA"
  },
  {
    "code" : "6084",
    "display" : "MATAVUKICA (VUCI) TK420421"
  },
  {
    "code" : "2542",
    "display" : "MATAVULE"
  },
  {
    "code" : "6259",
    "display" : "MATAVULE (UCUNIVANUA) TK938"
  },
  {
    "code" : "1518",
    "display" : "MATAVULI(LOMANIKORO) TK420"
  },
  {
    "code" : "1868",
    "display" : "MATAVURALEVU(BOITACI)TK7576"
  },
  {
    "code" : "1581",
    "display" : "MATAVUTO(DAGAI) TK3637"
  },
  {
    "code" : "4496",
    "display" : "MATAWAILEVU TK 613 614"
  },
  {
    "code" : "4403",
    "display" : "MATAWAQA(VITAWA) TK4I"
  },
  {
    "code" : "4437",
    "display" : "MATAWAQA(YAV.NACOLO)"
  },
  {
    "code" : "5610",
    "display" : "MATAYALEVU TK490-492"
  },
  {
    "code" : "1464",
    "display" : "MATEI(NAMANUSA) TK125"
  },
  {
    "code" : "3187",
    "display" : "MATI TK139140"
  },
  {
    "code" : "2946",
    "display" : "MATIAVAI(VUNIVUTU) TK160161"
  },
  {
    "code" : "3670",
    "display" : "MATUKU(NAKOROVOU) TK225226"
  },
  {
    "code" : "1278",
    "display" : "MATUKU(VUADOMO) TK532533"
  },
  {
    "code" : "1014",
    "display" : "MAUMI"
  },
  {
    "code" : "2072",
    "display" : "MAUMI"
  },
  {
    "code" : "4270",
    "display" : "MAVUA(RAIWAQA) TK 186187"
  },
  {
    "code" : "5107",
    "display" : "MAWA(NABALABALA)TK374375"
  },
  {
    "code" : "4885",
    "display" : "MAWA(YAV.MAWA)"
  },
  {
    "code" : "959",
    "display" : "MIDRI(SOMOSOMO) TK839"
  },
  {
    "code" : "1456",
    "display" : "MOKOISA(MOKOISA) TK154-156"
  },
  {
    "code" : "2047",
    "display" : "MOKOTU"
  },
  {
    "code" : "804",
    "display" : "MOLI(COGEA) TK125"
  },
  {
    "code" : "3588",
    "display" : "MOLIMAKETE TK336337"
  },
  {
    "code" : "2631",
    "display" : "MOLINAIYARA(BUAVOU) TK659"
  },
  {
    "code" : "5877",
    "display" : "MOMO TK299300"
  },
  {
    "code" : "1999",
    "display" : "MONALAU"
  },
  {
    "code" : "5351",
    "display" : "MONIA"
  },
  {
    "code" : "5701",
    "display" : "MOROMOROILAGI TK189189A"
  },
  {
    "code" : "6373",
    "display" : "MOSI"
  },
  {
    "code" : "20",
    "display" : "MOTA"
  },
  {
    "code" : "23",
    "display" : "MOTA"
  },
  {
    "code" : "4247",
    "display" : "MOTA(NUKUILAU) TK54"
  },
  {
    "code" : "2217",
    "display" : "MOTOIKINI TK236-238"
  },
  {
    "code" : "3838",
    "display" : "MOTOIRATU"
  },
  {
    "code" : "3315",
    "display" : "MOTONOKA"
  },
  {
    "code" : "5605",
    "display" : "MOWARO(NACEVA) TK513514"
  },
  {
    "code" : "5248",
    "display" : "MUA(REWASA) TK135C"
  },
  {
    "code" : "1279",
    "display" : "MUA(VUADOMO) TK524-526"
  },
  {
    "code" : "5234",
    "display" : "MUA(YAV.MUA)"
  },
  {
    "code" : "5249",
    "display" : "MUA(YAV.MUA)"
  },
  {
    "code" : "2369",
    "display" : "MUA(YAV.TAUTU)"
  },
  {
    "code" : "1459",
    "display" : "MUAICAKAU(MUANI) TK162163"
  },
  {
    "code" : "1482",
    "display" : "MUAICAKAU(NAMARA) TK191"
  },
  {
    "code" : "5490",
    "display" : "MUAICAKE(NACURU) TK226-228"
  },
  {
    "code" : "3795",
    "display" : "MUAICOLO TK124"
  },
  {
    "code" : "3412",
    "display" : "MUAICOLO TK184"
  },
  {
    "code" : "3608",
    "display" : "MUAICOLO TK474475"
  },
  {
    "code" : "3374",
    "display" : "MUAICOLO(NAKINI) TK251"
  },
  {
    "code" : "3609",
    "display" : "MUAICOLO(YAV.MUAICOLO)"
  },
  {
    "code" : "5718",
    "display" : "MUAIKABA(DROMUNA) TK1210-1214"
  },
  {
    "code" : "5639",
    "display" : "MUAILEVUKA(SULIYAGA) TK552"
  },
  {
    "code" : "5994",
    "display" : "MUAINABAKA"
  },
  {
    "code" : "2782",
    "display" : "MUAINACULA(BATINIKAMA) TK437"
  },
  {
    "code" : "6401",
    "display" : "MUAIRA (NAIBITA) TK4950"
  },
  {
    "code" : "3610",
    "display" : "MUAIRA TK454-456"
  },
  {
    "code" : "1599",
    "display" : "MUAIRA(LOMAJI) TK2829"
  },
  {
    "code" : "3611",
    "display" : "MUAIRA(YAV.MUAIRA)"
  },
  {
    "code" : "4075",
    "display" : "MUAIYATA"
  },
  {
    "code" : "1819",
    "display" : "MUALEVU(MAKADRU) TK744-749"
  },
  {
    "code" : "1887",
    "display" : "MUALEVU(MUALEVU)TK 46-50"
  },
  {
    "code" : "1891",
    "display" : "MUAMUAICAKE(MUAMUA)TK97-99"
  },
  {
    "code" : "2516",
    "display" : "MUANA"
  },
  {
    "code" : "6118",
    "display" : "MUANA"
  },
  {
    "code" : "5372",
    "display" : "MUANA (NADOI) TK1314"
  },
  {
    "code" : "5347",
    "display" : "MUANA(LEVUKA) TK48"
  },
  {
    "code" : "5378",
    "display" : "MUANA(NAROCIVO) TK44"
  },
  {
    "code" : "1355",
    "display" : "MUANA(VUNIDAWAMOLI) TK9596"
  },
  {
    "code" : "5408",
    "display" : "MUANA(VUNUKU) TK3435"
  },
  {
    "code" : "1760",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "981",
    "display" : "MUANAICAKE"
  },
  {
    "code" : "657",
    "display" : "MUANAICAKE TK250-252"
  },
  {
    "code" : "2636",
    "display" : "MUANAICAKE(DAKU) TK622623"
  },
  {
    "code" : "809",
    "display" : "MUANAICAKE(DARIA) TK155"
  },
  {
    "code" : "1569",
    "display" : "MUANAICAKE(NARIKOSO) TK474475"
  },
  {
    "code" : "1063",
    "display" : "MUANAICAKE(WAINIIKA)TK157-159"
  },
  {
    "code" : "969",
    "display" : "MUANAICAKE(WELAGI) TK856"
  },
  {
    "code" : "1214",
    "display" : "MUANAIRA"
  },
  {
    "code" : "2478",
    "display" : "MUANAIRA"
  },
  {
    "code" : "2695",
    "display" : "MUANAIRA"
  },
  {
    "code" : "2869",
    "display" : "MUANAIRA"
  },
  {
    "code" : "2793",
    "display" : "MUANAIRA TK360361"
  },
  {
    "code" : "982",
    "display" : "MUANAIRA(KOCOMA) TK683-686"
  },
  {
    "code" : "3121",
    "display" : "MUANICULA(NAREQALI) TK548"
  },
  {
    "code" : "5470",
    "display" : "MUANIVANUA TK380-381A"
  },
  {
    "code" : "4346",
    "display" : "MUANIVANUAS(YAV.BUA)"
  },
  {
    "code" : "5656",
    "display" : "MUASARA TK29-33"
  },
  {
    "code" : "786",
    "display" : "MUDU"
  },
  {
    "code" : "5814",
    "display" : "MUWAI"
  },
  {
    "code" : "1211",
    "display" : "NABA"
  },
  {
    "code" : "4316",
    "display" : "NABA(NABUKE) TK848586"
  },
  {
    "code" : "583",
    "display" : "NABA(TILIVA) TK350"
  },
  {
    "code" : "4368",
    "display" : "NABA(YAV.MALAKE)"
  },
  {
    "code" : "1136",
    "display" : "NABABA(NASINU) TK448-450"
  },
  {
    "code" : "1270",
    "display" : "NABACI(URATA) TK545546"
  },
  {
    "code" : "2691",
    "display" : "NABADOVU(RAVIRAVI) TK591"
  },
  {
    "code" : "1204",
    "display" : "NABAI(MATALOLO) TK1016"
  },
  {
    "code" : "4601",
    "display" : "NABAIGALA(YAV.NAKATUTU)"
  },
  {
    "code" : "3169",
    "display" : "NABAIGASAU"
  },
  {
    "code" : "3727",
    "display" : "NABAIGASAU"
  },
  {
    "code" : "3603",
    "display" : "NABAIGASAU(NAIVUCINI) TK453"
  },
  {
    "code" : "5549",
    "display" : "NABAIQILI(VUNISINU) TK421422"
  },
  {
    "code" : "6513",
    "display" : "NABAITAVU"
  },
  {
    "code" : "5185",
    "display" : "NABAIVUDI(NAYAULEVU) TK303"
  },
  {
    "code" : "1945",
    "display" : "NABAKA"
  },
  {
    "code" : "1073",
    "display" : "NABAKA(NAGIGI) TK613614"
  },
  {
    "code" : "574",
    "display" : "NABALA(NAVUNIEVU) TK338"
  },
  {
    "code" : "3221",
    "display" : "NABALABALAWA TK25"
  },
  {
    "code" : "3623",
    "display" : "NABALABALAWA TK471472"
  },
  {
    "code" : "4898",
    "display" : "NABALAWA(BURELOA) TK779-781"
  },
  {
    "code" : "1652",
    "display" : "NABALAWA(KADAVU) TK314"
  },
  {
    "code" : "4788",
    "display" : "NABALAWA(NAKOROVOU) TK1049"
  },
  {
    "code" : "6251",
    "display" : "NABALAWAVERE TK981"
  },
  {
    "code" : "2785",
    "display" : "NABALEA (NASEKULA)EXT TK344"
  },
  {
    "code" : "5029",
    "display" : "NABALEBALE"
  },
  {
    "code" : "5030",
    "display" : "NABALEBALE(BAROTU)TK509510"
  },
  {
    "code" : "4465",
    "display" : "NABALEBALE(BURENITU) TK653"
  },
  {
    "code" : "4912",
    "display" : "NABALEBALE(DAUSIGA) TK799"
  },
  {
    "code" : "5093",
    "display" : "NABALEBALE(NAMARA) TK355"
  },
  {
    "code" : "4552",
    "display" : "NABALEBALE(NAWAIRUKU) TK487A"
  },
  {
    "code" : "2674",
    "display" : "NABALEVU(NASEA) TK646-648"
  },
  {
    "code" : "3508",
    "display" : "NABAMA"
  },
  {
    "code" : "3509",
    "display" : "NABAMA(NASIROTU) TK287"
  },
  {
    "code" : "3917",
    "display" : "NABAMA(SALIADRAU) TK109"
  },
  {
    "code" : "3582",
    "display" : "NABAMA(VUNIDAWA) TK:351"
  },
  {
    "code" : "3530",
    "display" : "NABAMA(YAV.NABAMA)"
  },
  {
    "code" : "3877",
    "display" : "NABARAMAI"
  },
  {
    "code" : "5589",
    "display" : "NABARAMAI"
  },
  {
    "code" : "3878",
    "display" : "NABARAMAI TK33A"
  },
  {
    "code" : "2474",
    "display" : "NABARIQI"
  },
  {
    "code" : "357",
    "display" : "NABASARA"
  },
  {
    "code" : "4375",
    "display" : "NABASEISEI(NAVOLAU) TK116"
  },
  {
    "code" : "3074",
    "display" : "NABASIGA(QELEWARA) TK145146"
  },
  {
    "code" : "6199",
    "display" : "NABATI TK651652"
  },
  {
    "code" : "4748",
    "display" : "NABATI(MATAINANANU) TK897"
  },
  {
    "code" : "5865",
    "display" : "NABATIVULAGI (VERATA) TK202"
  },
  {
    "code" : "1495",
    "display" : "NABATIWAI(NAMARA) TK188"
  },
  {
    "code" : "1764",
    "display" : "NABAU"
  },
  {
    "code" : "4217",
    "display" : "NABAU"
  },
  {
    "code" : "4228",
    "display" : "NABAU"
  },
  {
    "code" : "433",
    "display" : "NABAU"
  },
  {
    "code" : "437",
    "display" : "NABAU"
  },
  {
    "code" : "934",
    "display" : "NABAU"
  },
  {
    "code" : "3218",
    "display" : "NABAU TK89"
  },
  {
    "code" : "4466",
    "display" : "NABAU(BURENITU) TK648649"
  },
  {
    "code" : "1642",
    "display" : "NABAU(JIOMA) TK289290"
  },
  {
    "code" : "1767",
    "display" : "NABAU(MUANACULA) TK1215"
  },
  {
    "code" : "2638",
    "display" : "NABAU(NABAUONO) TK662"
  },
  {
    "code" : "4467",
    "display" : "NABAU(YAV.WAI)"
  },
  {
    "code" : "3232",
    "display" : "NABAULEVU TK413414"
  },
  {
    "code" : "4524",
    "display" : "NABAULEVU(NAMARA) TK443-445"
  },
  {
    "code" : "6348",
    "display" : "NABAULEVU(NATOBUNIQIO) TK1054"
  },
  {
    "code" : "1445",
    "display" : "NABAULEVU(TAVUKI) TK599"
  },
  {
    "code" : "5042",
    "display" : "NABAULEVU(YAV.SALAVOLI)"
  },
  {
    "code" : "483",
    "display" : "NABAVATU TK140141"
  },
  {
    "code" : "4710",
    "display" : "NABAVATU(NAQELEQAQA)-TK826"
  },
  {
    "code" : "3796",
    "display" : "NABEI TK123"
  },
  {
    "code" : "274",
    "display" : "NABEKA"
  },
  {
    "code" : "2934",
    "display" : "NABEKA(NUBU) CSA TK:125EXTINCT"
  },
  {
    "code" : "2657",
    "display" : "NABEKAVU(NAKALOU) TK664"
  },
  {
    "code" : "2700",
    "display" : "NABEKAVU(TUVU) TK673"
  },
  {
    "code" : "3193",
    "display" : "NABENA TK148149"
  },
  {
    "code" : "6491",
    "display" : "NABENA(NAMOTO) TK114"
  },
  {
    "code" : "846",
    "display" : "NABENUKIWAI"
  },
  {
    "code" : "1430",
    "display" : "NABENUKIWAI(NATUMUA) TK629630"
  },
  {
    "code" : "3039",
    "display" : "NABEQA(NABUBU) TK835836"
  },
  {
    "code" : "2832",
    "display" : "NABEQA(NASEKULA) TK280"
  },
  {
    "code" : "1267",
    "display" : "NABEQA(NAVATUKAWA) TK516517"
  },
  {
    "code" : "575",
    "display" : "NABEQA(NAVUNIEVU) TK340"
  },
  {
    "code" : "2973",
    "display" : "NABEREI"
  },
  {
    "code" : "2974",
    "display" : "NABEREI(VATULOVONA) TK4546"
  },
  {
    "code" : "2491",
    "display" : "NABETE"
  },
  {
    "code" : "2492",
    "display" : "NABETE(MUDU) TK448450"
  },
  {
    "code" : "333",
    "display" : "NABETOGODROGODRO TK181182"
  },
  {
    "code" : "3761",
    "display" : "NABIAU"
  },
  {
    "code" : "5352",
    "display" : "NABIAU"
  },
  {
    "code" : "3762",
    "display" : "NABIAU TK162"
  },
  {
    "code" : "3803",
    "display" : "NABIAU(VIRIA) TK114115"
  },
  {
    "code" : "3804",
    "display" : "NABIAU(YAV.NABIAU)"
  },
  {
    "code" : "2425",
    "display" : "NABIAUVA TK873874"
  },
  {
    "code" : "261",
    "display" : "NABILA"
  },
  {
    "code" : "5680",
    "display" : "NABILI(DRANUKULA) TK130131"
  },
  {
    "code" : "3983",
    "display" : "NABILI(VATUKARASA) TK200-202"
  },
  {
    "code" : "461",
    "display" : "NABILIA"
  },
  {
    "code" : "6532",
    "display" : "NABILIA"
  },
  {
    "code" : "6410",
    "display" : "NABILIA TK62"
  },
  {
    "code" : "5556",
    "display" : "NABILIA(KALOKOLEVU) TK:586"
  },
  {
    "code" : "5520",
    "display" : "NABILIVATA(TACI) TK204205"
  },
  {
    "code" : "4702",
    "display" : "NABITU(NAKOROWAIWAI)TK843843A"
  },
  {
    "code" : "293",
    "display" : "NABITU-TK:258259"
  },
  {
    "code" : "6468",
    "display" : "NABITUDUA (NASAIBITU) TK884"
  },
  {
    "code" : "3604",
    "display" : "NABITUNIDRODRE TK450451"
  },
  {
    "code" : "5144",
    "display" : "NABOCA"
  },
  {
    "code" : "3805",
    "display" : "NABOCA TK111"
  },
  {
    "code" : "5145",
    "display" : "NABOCA(NAILAWA) TK270"
  },
  {
    "code" : "2378",
    "display" : "NABOCA(SAWAIEKE) TK728729"
  },
  {
    "code" : "2379",
    "display" : "NABOCA(YAV.QALIWAI)"
  },
  {
    "code" : "1839",
    "display" : "NABODUA(CAKOVA) TK452453"
  },
  {
    "code" : "154",
    "display" : "NABOGIKOLO(NADRUGU) TK:22B"
  },
  {
    "code" : "2352",
    "display" : "NABOGINIBOLA"
  },
  {
    "code" : "3972",
    "display" : "NABOKA(KOROTOGO) TK 204-206"
  },
  {
    "code" : "4129",
    "display" : "NABOKA(NAYAWA) TK 37-39"
  },
  {
    "code" : "2743",
    "display" : "NABOLABOLA(VUNISEA) TK712"
  },
  {
    "code" : "4218",
    "display" : "NABONIU(NASAUCOKO) TK127128"
  },
  {
    "code" : "5043",
    "display" : "NABONUBONU TK493A"
  },
  {
    "code" : "5044",
    "display" : "NABONUBONU(OF KOROTIKI)"
  },
  {
    "code" : "5045",
    "display" : "NABONUBONU(YAV.DUGUDUGUTINAWAI)"
  },
  {
    "code" : "2459",
    "display" : "NABONUBONU(YAV.LOMANA)"
  },
  {
    "code" : "6156",
    "display" : "NABORO TK588-590"
  },
  {
    "code" : "4944",
    "display" : "NABORO(DRAUNALEKA) TK762"
  },
  {
    "code" : "4966",
    "display" : "NABORO(NADEVACIA) TK978"
  },
  {
    "code" : "4681",
    "display" : "NABORO(NANUYA) TK923"
  },
  {
    "code" : "3650",
    "display" : "NABORO(SAWANIKULA) TK:292293"
  },
  {
    "code" : "4682",
    "display" : "NABORO(VATUKIA) TK934"
  },
  {
    "code" : "4952",
    "display" : "NABORO(VOTA) TK997"
  },
  {
    "code" : "4749",
    "display" : "NABORO(YAV.WAILADA)"
  },
  {
    "code" : "4762",
    "display" : "NABORO(YAV.WAILADA)"
  },
  {
    "code" : "4953",
    "display" : "NABORO(YAV.WAILADA)"
  },
  {
    "code" : "1587",
    "display" : "NABORUA(DAVIQELE) TK12"
  },
  {
    "code" : "4921",
    "display" : "NABOTINI(LABA) TK766"
  },
  {
    "code" : "4518",
    "display" : "NABOTINI(LAWAKI) TK471"
  },
  {
    "code" : "5123",
    "display" : "NABOTINI(YAV.SALILI)"
  },
  {
    "code" : "6123",
    "display" : "NABOU"
  },
  {
    "code" : "1699",
    "display" : "NABOU(RAKIRAKI) TK493-497"
  },
  {
    "code" : "1394",
    "display" : "NABOU(VATUVONU) TK46"
  },
  {
    "code" : "271",
    "display" : "NABOUCAWA"
  },
  {
    "code" : "419",
    "display" : "NABOUDAMAMU"
  },
  {
    "code" : "1473",
    "display" : "NABOUDUA(SOLOVALA) TK143144"
  },
  {
    "code" : "970",
    "display" : "NABOULAILAI(WELAGI) TK854855"
  },
  {
    "code" : "5103",
    "display" : "NABOULAWA(BURELEVU) TK373"
  },
  {
    "code" : "5094",
    "display" : "NABOULAWA(NABOKA) TK346"
  },
  {
    "code" : "4620",
    "display" : "NABOULAWA(VANUAKULA) TK5859"
  },
  {
    "code" : "5095",
    "display" : "NABOULAWA(YAV.NAVUSAKA)"
  },
  {
    "code" : "4205",
    "display" : "NABOUNAWA(LOMANIKAYA) TK444"
  },
  {
    "code" : "5299",
    "display" : "NABOUNIU(NAILUVA) TK402"
  },
  {
    "code" : "2639",
    "display" : "NABOUONO(NABOUONO) TK660"
  },
  {
    "code" : "1220",
    "display" : "NABOUTINI"
  },
  {
    "code" : "1221",
    "display" : "NABOUTINI(EXTINCT) TK976976A"
  },
  {
    "code" : "1183",
    "display" : "NABOUTINI(KOROTASERE)TK169-173"
  },
  {
    "code" : "5096",
    "display" : "NABOUTINI(NAMARA) TK347348"
  },
  {
    "code" : "1289",
    "display" : "NABOUTINI(WAILEVU) TK465-468"
  },
  {
    "code" : "5306",
    "display" : "NABOUTINI(YAV.NABOUTINI)"
  },
  {
    "code" : "1538",
    "display" : "NABOUVUA(NAKORONAWA) TK339-342"
  },
  {
    "code" : "1559",
    "display" : "NABOUVUA(VACALEYA) TK359-361"
  },
  {
    "code" : "245",
    "display" : "NABOUVUGA"
  },
  {
    "code" : "449",
    "display" : "NABOUWALU"
  },
  {
    "code" : "6232",
    "display" : "NABOUWAQA TK953954"
  },
  {
    "code" : "2737",
    "display" : "NABOUWAQA(VUNISEA) TK701702"
  },
  {
    "code" : "2498",
    "display" : "NABOVESI(YAV.NACEVA)"
  },
  {
    "code" : "1510",
    "display" : "NABOVUA(LAVIDI) TK364365"
  },
  {
    "code" : "1546",
    "display" : "NABOVUA(NUKUVOU) TK351-353"
  },
  {
    "code" : "1553",
    "display" : "NABOVUA(TILIVA) TK377"
  },
  {
    "code" : "2028",
    "display" : "NABOWAI(YAV.VUVU)"
  },
  {
    "code" : "2255",
    "display" : "NABUA"
  },
  {
    "code" : "5324",
    "display" : "NABUA"
  },
  {
    "code" : "6475",
    "display" : "NABUA (BURENITU) TK98"
  },
  {
    "code" : "5979",
    "display" : "NABUA TK3435"
  },
  {
    "code" : "2256",
    "display" : "NABUA(NAIVITIRO) TK:334335"
  },
  {
    "code" : "3138",
    "display" : "NABUA(NATOVUTOVU) TK768769"
  },
  {
    "code" : "2285",
    "display" : "NABUA(SAVUNA) TK340341"
  },
  {
    "code" : "5476",
    "display" : "NABUABUA(MATANIMOLI) TK250-252"
  },
  {
    "code" : "3872",
    "display" : "NABUACOKO(WAIVAKA) TK6566"
  },
  {
    "code" : "8",
    "display" : "NABUASA TK542596613633A"
  },
  {
    "code" : "6055",
    "display" : "NABUATOKA TK368"
  },
  {
    "code" : "2658",
    "display" : "NABUBU(NAKALOU) TK670"
  },
  {
    "code" : "3163",
    "display" : "NABUBUCO(NAIRUKURUKU) TK:130"
  },
  {
    "code" : "3250",
    "display" : "NABUCA(NAKOROSULE) TK365"
  },
  {
    "code" : "1030",
    "display" : "NABUCAKOTO(NAVETAU) TK293294"
  },
  {
    "code" : "3179",
    "display" : "NABUDRAU(NAVUNIYASI) TK:133"
  },
  {
    "code" : "5204",
    "display" : "NABUILUVA(BUKA) TK204"
  },
  {
    "code" : "669",
    "display" : "NABUKAI(VUYA) TK237238"
  },
  {
    "code" : "1496",
    "display" : "NABUKALOU(NAMARA) TK192"
  },
  {
    "code" : "466",
    "display" : "NABUKAMA(NABUKAMA) TK167-170"
  },
  {
    "code" : "5966",
    "display" : "NABUKANI TK6162"
  },
  {
    "code" : "2965",
    "display" : "NABUKARABE(NAKAMA) TK49"
  },
  {
    "code" : "1175",
    "display" : "NABUKARABE(SEVACI) TK216"
  },
  {
    "code" : "3943",
    "display" : "NABUKAVUTU"
  },
  {
    "code" : "2073",
    "display" : "NABUKE"
  },
  {
    "code" : "4886",
    "display" : "NABUKE(NAVEIDRALA) TK568-570"
  },
  {
    "code" : "2340",
    "display" : "NABUKE(NUKULOA) TK831-833"
  },
  {
    "code" : "4376",
    "display" : "NABUKE(YAV.NAVATUSA)"
  },
  {
    "code" : "2051",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "5439",
    "display" : "NABUKEBUKE"
  },
  {
    "code" : "2063",
    "display" : "NABUKEBUKE&OTHERS TK12367"
  },
  {
    "code" : "3900",
    "display" : "NABUKEBUKE(LASELASE) TK8687"
  },
  {
    "code" : "876",
    "display" : "NABUKEBUKE(MAKOLEI) TK219"
  },
  {
    "code" : "3884",
    "display" : "NABUKEBUKE(NAKAVU) TK1516"
  },
  {
    "code" : "3857",
    "display" : "NABUKEBUKE(NAMOSI) TK45-51"
  },
  {
    "code" : "3904",
    "display" : "NABUKEBUKE(NAMUAMUA) TK78-80"
  },
  {
    "code" : "3861",
    "display" : "NABUKEBUKE(NASIGATOKA) TK63"
  },
  {
    "code" : "3864",
    "display" : "NABUKEBUKE(NAVUNIBUA) TK:52"
  },
  {
    "code" : "3907",
    "display" : "NABUKEBUKE(NAVUNIKABI) TK94"
  },
  {
    "code" : "3892",
    "display" : "NABUKEBUKE(QILAI) TK9"
  },
  {
    "code" : "918",
    "display" : "NABUKEBUKE(SAOLO) TK197"
  },
  {
    "code" : "924",
    "display" : "NABUKEBUKE(SAWANI) TK173"
  },
  {
    "code" : "547",
    "display" : "NABUKEIWAIRUA(NAVOTUA)TK368"
  },
  {
    "code" : "2033",
    "display" : "NABUKELEVU"
  },
  {
    "code" : "3633",
    "display" : "NABUKELEVU(LUTU) TK:306"
  },
  {
    "code" : "692",
    "display" : "NABUKUMOTU(NAGADOA) TK295"
  },
  {
    "code" : "852",
    "display" : "NABUKUNI"
  },
  {
    "code" : "853",
    "display" : "NABUKUNI(DARIA) TK8383A84"
  },
  {
    "code" : "5878",
    "display" : "NABULA TK285-287"
  },
  {
    "code" : "1189",
    "display" : "NABULEBULEWA TK119-122"
  },
  {
    "code" : "5529",
    "display" : "NABULI TK428429"
  },
  {
    "code" : "1484",
    "display" : "NABULI(MATASO) TK204205"
  },
  {
    "code" : "5440",
    "display" : "NABULIGERA(WAISALULU)TK338-340"
  },
  {
    "code" : "4514",
    "display" : "NABULINI"
  },
  {
    "code" : "5031",
    "display" : "NABULINI(BAROTU) TK511512"
  },
  {
    "code" : "4515",
    "display" : "NABULINI(KOROVOU) TK476"
  },
  {
    "code" : "4808",
    "display" : "NABULINI(YAV.KOROLEVU)"
  },
  {
    "code" : "2837",
    "display" : "NABULIYAGA"
  },
  {
    "code" : "2966",
    "display" : "NABULOU"
  },
  {
    "code" : "311",
    "display" : "NABULOU(KOROVOU) TK209210"
  },
  {
    "code" : "3518",
    "display" : "NABULOUTINI"
  },
  {
    "code" : "3665",
    "display" : "NABULOUTINI TK247"
  },
  {
    "code" : "3519",
    "display" : "NABULOUTINI TK359"
  },
  {
    "code" : "139",
    "display" : "NABULU"
  },
  {
    "code" : "6349",
    "display" : "NABULULA TK10521053"
  },
  {
    "code" : "6356",
    "display" : "NABULULA TK1077"
  },
  {
    "code" : "5032",
    "display" : "NABULUNI"
  },
  {
    "code" : "644",
    "display" : "NABUNA(AILEYA) TK:385"
  },
  {
    "code" : "1892",
    "display" : "NABUNA(MUAMUA)TK9596"
  },
  {
    "code" : "2729",
    "display" : "NABUNA(NASIGASIGA) TK730731"
  },
  {
    "code" : "645",
    "display" : "NABUNA(NAVIQIRI) TK380"
  },
  {
    "code" : "4638",
    "display" : "NABUNA(VANUAKULA) TK38"
  },
  {
    "code" : "1334",
    "display" : "NABUNABUNA"
  },
  {
    "code" : "890",
    "display" : "NABUNAWAI(NALEVU)TK168"
  },
  {
    "code" : "674",
    "display" : "NABUNAWAI(NAMOTIA) TK258"
  },
  {
    "code" : "891",
    "display" : "NABUNAWAI(NASAVU) TK162163"
  },
  {
    "code" : "914",
    "display" : "NABUNAWAI(NASOLO) TK192"
  },
  {
    "code" : "892",
    "display" : "NABUNAWAI(YAV.NAVUAIKASO)"
  },
  {
    "code" : "2452",
    "display" : "NABUNI"
  },
  {
    "code" : "2453",
    "display" : "NABUNI(MALAWAI) TK929930"
  },
  {
    "code" : "2140",
    "display" : "NABUNIIKA"
  },
  {
    "code" : "6028",
    "display" : "NABUNITU (DRAUBUTA) TK:458"
  },
  {
    "code" : "4791",
    "display" : "NABUQELE(WAITURUTURU)10311032"
  },
  {
    "code" : "4792",
    "display" : "NABUQELE(YAV.TOGA)"
  },
  {
    "code" : "3975",
    "display" : "NABURE(NADRALA) TK 232233"
  },
  {
    "code" : "3273",
    "display" : "NABUREKULA(WAIBALAVU) TK:386"
  },
  {
    "code" : "703",
    "display" : "NABUREKUTA(NARUWAI) TK303304"
  },
  {
    "code" : "2855",
    "display" : "NABURENI"
  },
  {
    "code" : "3001",
    "display" : "NABURENI(EXTINCT)TK2"
  },
  {
    "code" : "3331",
    "display" : "NABURENIGADRO (WAISA) TK:198"
  },
  {
    "code" : "4902",
    "display" : "NABURENIMASI(BURELOA) TK763"
  },
  {
    "code" : "4967",
    "display" : "NABURENIVONU(NAMARAI)TK960961"
  },
  {
    "code" : "3424",
    "display" : "NABURETUIWAI TK212"
  },
  {
    "code" : "3144",
    "display" : "NABUREVAKULA"
  },
  {
    "code" : "4029",
    "display" : "NABUROKO"
  },
  {
    "code" : "3962",
    "display" : "NABURUA"
  },
  {
    "code" : "2449",
    "display" : "NABUSAIA"
  },
  {
    "code" : "343",
    "display" : "NABUTO(NAGATAGATA) TK160"
  },
  {
    "code" : "3439",
    "display" : "NABUTU(SAWANI) TK389"
  },
  {
    "code" : "4977",
    "display" : "NABUTUBOLA"
  },
  {
    "code" : "4978",
    "display" : "NABUTUBOLA(VEREVERE) TK1005"
  },
  {
    "code" : "868",
    "display" : "NABUTUBUTU(NAVAKASALI) TK142"
  },
  {
    "code" : "489",
    "display" : "NABUYA(MATACAWALEVU) TK249-251"
  },
  {
    "code" : "516",
    "display" : "NABUYA(SOSO) TK61-63"
  },
  {
    "code" : "3853",
    "display" : "NACAQARU TK106"
  },
  {
    "code" : "6461",
    "display" : "NACARA TK901902"
  },
  {
    "code" : "5856",
    "display" : "NACARATA"
  },
  {
    "code" : "5333",
    "display" : "NACARATA (DOROKAVU) TK96121"
  },
  {
    "code" : "1021",
    "display" : "NACAU"
  },
  {
    "code" : "2721",
    "display" : "NACAU(NABAVATU) TK693"
  },
  {
    "code" : "4621",
    "display" : "NACAU(VANUAKULA) TK6162"
  },
  {
    "code" : "1864",
    "display" : "NACAU(VUNUKU) TK445"
  },
  {
    "code" : "3548",
    "display" : "NACAUBUTA TK261262"
  },
  {
    "code" : "3510",
    "display" : "NACAUBUTA TK284"
  },
  {
    "code" : "3520",
    "display" : "NACAUBUTA TK352353"
  },
  {
    "code" : "3490",
    "display" : "NACAUBUTA(NADAKUNI) TK336337"
  },
  {
    "code" : "3599",
    "display" : "NACAUBUTA(SEREA) TK324325"
  },
  {
    "code" : "3693",
    "display" : "NACAVODO (NASOQO) TK108109"
  },
  {
    "code" : "4498",
    "display" : "NACBICIBICI(OF VUSUKINAWAQA)"
  },
  {
    "code" : "3709",
    "display" : "NACEBA TK26"
  },
  {
    "code" : "1071",
    "display" : "NACEKORO TK560561"
  },
  {
    "code" : "6111",
    "display" : "NACERECERE-TK 156"
  },
  {
    "code" : "2985",
    "display" : "NACEREKACEWA(WAILEVU) TK27"
  },
  {
    "code" : "3078",
    "display" : "NACEREKACEWA(YALAWA) TK531"
  },
  {
    "code" : "6058",
    "display" : "NACERUKU (NABITU) TK364"
  },
  {
    "code" : "4955",
    "display" : "NACEVA"
  },
  {
    "code" : "5583",
    "display" : "NACEVA"
  },
  {
    "code" : "1768",
    "display" : "NACEVA(MATOKANA) TK12071208"
  },
  {
    "code" : "3040",
    "display" : "NACEVA(NABUBU) TK837838"
  },
  {
    "code" : "4956",
    "display" : "NACEVA(VEREVERE) TK1006"
  },
  {
    "code" : "3197",
    "display" : "NACEWA"
  },
  {
    "code" : "5995",
    "display" : "NACIBAWALE(BURENITU) TK487488"
  },
  {
    "code" : "5734",
    "display" : "NACIKA(NAKOROIVAU) TK11421143"
  },
  {
    "code" : "119",
    "display" : "NACIRI(NAVAGA) TK16"
  },
  {
    "code" : "3536",
    "display" : "NACIRI(NAVUREVURE) TK295"
  },
  {
    "code" : "387",
    "display" : "NACIRIYAWA"
  },
  {
    "code" : "1000",
    "display" : "NACIVACIVA(QELENI) TK734-736"
  },
  {
    "code" : "2929",
    "display" : "NACIVOCIVO"
  },
  {
    "code" : "2095",
    "display" : "NACO"
  },
  {
    "code" : "960",
    "display" : "NACO(SOMOSOMO) TK837838"
  },
  {
    "code" : "4488",
    "display" : "NACOBICIBI(YAV.NABULIBULIGONE)"
  },
  {
    "code" : "4489",
    "display" : "NACOBICIBICI(NAMEGAI) TK603A"
  },
  {
    "code" : "4499",
    "display" : "NACOBICIBICI(OF NAMEGAI)"
  },
  {
    "code" : "2752",
    "display" : "NACOBOCOBO"
  },
  {
    "code" : "6449",
    "display" : "NACOBOGI TK823824"
  },
  {
    "code" : "2906",
    "display" : "NACODILO"
  },
  {
    "code" : "3763",
    "display" : "NACOKADI"
  },
  {
    "code" : "3764",
    "display" : "NACOKADI(NAQALI) TK163"
  },
  {
    "code" : "3694",
    "display" : "NACOKAIBILI"
  },
  {
    "code" : "5530",
    "display" : "NACOKAMUNAGA"
  },
  {
    "code" : "4150",
    "display" : "NACOKAWA(NAKABUTA) TK 380380A"
  },
  {
    "code" : "491",
    "display" : "NACOKOBASAGA(NACULA) TK227-234"
  },
  {
    "code" : "497",
    "display" : "NACOKOBASAGA(NAVOTUA)TK242-245"
  },
  {
    "code" : "4196",
    "display" : "NACOKOCOKOBALAVU TK437438"
  },
  {
    "code" : "272",
    "display" : "NACOKULA"
  },
  {
    "code" : "5219",
    "display" : "NACOKULA(NOKONOKO) TK177"
  },
  {
    "code" : "1442",
    "display" : "NACOLASE(TAVUKI) TK538-541"
  },
  {
    "code" : "3333",
    "display" : "NACOLAWE"
  },
  {
    "code" : "6533",
    "display" : "NACOLAWE"
  },
  {
    "code" : "5147",
    "display" : "NACOLO(YAV.NACOLO)"
  },
  {
    "code" : "5214",
    "display" : "NACOLO(YAV.NACOLO)"
  },
  {
    "code" : "5046",
    "display" : "NACOQAVOTA(NANUKULOA)TK501"
  },
  {
    "code" : "3091",
    "display" : "NACOQE(NAVAKASOBU) TK483484"
  },
  {
    "code" : "4275",
    "display" : "NACOVA(RAIWAQA) TK196-197"
  },
  {
    "code" : "3476",
    "display" : "NACOVONO"
  },
  {
    "code" : "3334",
    "display" : "NACOVU"
  },
  {
    "code" : "3843",
    "display" : "NACOVU"
  },
  {
    "code" : "6171",
    "display" : "NACOVU(VOROVORO) TK621622"
  },
  {
    "code" : "2048",
    "display" : "NACOVU(YAV.NACOVU)"
  },
  {
    "code" : "3440",
    "display" : "NACOWALIVA TK388"
  },
  {
    "code" : "3799",
    "display" : "NACOWALIVA(VIRIA) TK118"
  },
  {
    "code" : "1127",
    "display" : "NACUBU(NASOQO) TK433-436"
  },
  {
    "code" : "1160",
    "display" : "NACULA(VUSARATU) TK317-320"
  },
  {
    "code" : "3994",
    "display" : "NACULAVA"
  },
  {
    "code" : "252",
    "display" : "NACULE"
  },
  {
    "code" : "1344",
    "display" : "NACUMU"
  },
  {
    "code" : "5462",
    "display" : "NACURUICAKE"
  },
  {
    "code" : "5458",
    "display" : "NACURUICAKE(NAVATUYABA) TK405"
  },
  {
    "code" : "2353",
    "display" : "NACURUTUTU(YAV.KETEIRA)"
  },
  {
    "code" : "3080",
    "display" : "NACUWAQA(KOROVULI)TK 506-507"
  },
  {
    "code" : "3639",
    "display" : "NADAGADAGA"
  },
  {
    "code" : "170",
    "display" : "NADAKIA"
  },
  {
    "code" : "6505",
    "display" : "NADAKUA"
  },
  {
    "code" : "6514",
    "display" : "NADAKUA"
  },
  {
    "code" : "5590",
    "display" : "NADAKUNI TK575"
  },
  {
    "code" : "3456",
    "display" : "NADAKUNIBURE TK297298"
  },
  {
    "code" : "3875",
    "display" : "NADAKUNIBURE TK3031"
  },
  {
    "code" : "3612",
    "display" : "NADAKUNIBURE TK443444"
  },
  {
    "code" : "3885",
    "display" : "NADAKUNIBURE(NAKAVU) TK23-25"
  },
  {
    "code" : "399",
    "display" : "NADAKUNIVATU"
  },
  {
    "code" : "197",
    "display" : "NADALA"
  },
  {
    "code" : "338",
    "display" : "NADALA(NAGATAGATA) TK161161A"
  },
  {
    "code" : "323",
    "display" : "NADALA(TAVUA) TK198"
  },
  {
    "code" : "6405",
    "display" : "NADALAKOSO"
  },
  {
    "code" : "6402",
    "display" : "NADALAKOSO (NAIBITA) TK51"
  },
  {
    "code" : "731",
    "display" : "NADALI(TAVULOMO) TK275-277"
  },
  {
    "code" : "5890",
    "display" : "NADALICAMA(MAUMI) TK359360"
  },
  {
    "code" : "4589",
    "display" : "NADALIKAWA"
  },
  {
    "code" : "4590",
    "display" : "NADALIKAWA TK721722"
  },
  {
    "code" : "5723",
    "display" : "NADAMANU TK1242"
  },
  {
    "code" : "704",
    "display" : "NADAMANU(NARUWAI) TK296-297B"
  },
  {
    "code" : "3718",
    "display" : "NADANUYA(NALUWAI) TK56"
  },
  {
    "code" : "3511",
    "display" : "NADANUYA(NASIROTU) TK281"
  },
  {
    "code" : "3537",
    "display" : "NADANUYA(NAVUREVURE) TK291"
  },
  {
    "code" : "3586",
    "display" : "NADANUYA(SEREA) TK349"
  },
  {
    "code" : "5898",
    "display" : "NADAORO TK341"
  },
  {
    "code" : "4454",
    "display" : "NADARAUNIIVI(YAV.RAVIRAVI)"
  },
  {
    "code" : "4525",
    "display" : "NADARO(NAMARA)TK437438439"
  },
  {
    "code" : "1910",
    "display" : "NADAVE(LOMALOMA) TK1415"
  },
  {
    "code" : "4566",
    "display" : "NADAVETA"
  },
  {
    "code" : "4557",
    "display" : "NADAVETA(OF LAGILEVU)"
  },
  {
    "code" : "3158",
    "display" : "NADAVUKE"
  },
  {
    "code" : "1946",
    "display" : "NADAWA"
  },
  {
    "code" : "2370",
    "display" : "NADAWA"
  },
  {
    "code" : "3496",
    "display" : "NADAWA"
  },
  {
    "code" : "3787",
    "display" : "NADAWA"
  },
  {
    "code" : "3788",
    "display" : "NADAWA(GUSUISAVU) TK167"
  },
  {
    "code" : "5496",
    "display" : "NADAWA(NAKURIWAI) TK210-212"
  },
  {
    "code" : "1197",
    "display" : "NADAWA(VUINADI) TK130131"
  },
  {
    "code" : "4445",
    "display" : "NADAWA(VUNITOGOLOA) TK26"
  },
  {
    "code" : "2294",
    "display" : "NADAWA(WAWA) TK317-319"
  },
  {
    "code" : "2317",
    "display" : "NADAWA(YAV.SAWAIEKE)"
  },
  {
    "code" : "1879",
    "display" : "NADAWAICAKE(MALAKA)TK93"
  },
  {
    "code" : "705",
    "display" : "NADAWAKACA(NARUWAI) TK311"
  },
  {
    "code" : "646",
    "display" : "NADAWAMOLI(NAVIQIRI) TK381"
  },
  {
    "code" : "2371",
    "display" : "NADAWAQURUQURU(YAV.NAILAVOCE)"
  },
  {
    "code" : "2207",
    "display" : "NADAWAUTO(EXTINCT) TK168169"
  },
  {
    "code" : "1913",
    "display" : "NADAWAVULA(LOMALOMA) TK4"
  },
  {
    "code" : "6476",
    "display" : "NADELE(BURENITU) TK9697"
  },
  {
    "code" : "4591",
    "display" : "NADENAIVALU TK719720"
  },
  {
    "code" : "6145",
    "display" : "NADEREIVALU TK545"
  },
  {
    "code" : "6282",
    "display" : "NADEREIVALU TK721"
  },
  {
    "code" : "1769",
    "display" : "NADEVO(MATOKANA)-TK1209"
  },
  {
    "code" : "2364",
    "display" : "NADEVODEVO"
  },
  {
    "code" : "3497",
    "display" : "NADEVOTU TK375"
  },
  {
    "code" : "1167",
    "display" : "NADI(KOROTASERE) TK179-184"
  },
  {
    "code" : "759",
    "display" : "NADICAKE (KILAKA)TK74"
  },
  {
    "code" : "748",
    "display" : "NADICAKE(NADIVAKARUA) TK6667"
  },
  {
    "code" : "760",
    "display" : "NADICAKE(YAV.REWA)"
  },
  {
    "code" : "749",
    "display" : "NADICAKE(YAV.VATUSUGU)"
  },
  {
    "code" : "6056",
    "display" : "NADIDIMOCE"
  },
  {
    "code" : "6506",
    "display" : "NADIGILODAMU"
  },
  {
    "code" : "4622",
    "display" : "NADIGILODAMU TK6768"
  },
  {
    "code" : "5424",
    "display" : "NADILO (MUANAIRA) TK356356A"
  },
  {
    "code" : "3930",
    "display" : "NADINA"
  },
  {
    "code" : "5967",
    "display" : "NADINA TK69-71"
  },
  {
    "code" : "3661",
    "display" : "NADINA(NAKOROVOU) TK218219"
  },
  {
    "code" : "3662",
    "display" : "NADINA(VATUKUBU) TK230"
  },
  {
    "code" : "5313",
    "display" : "NADINADINA(NARIRI)TK387388"
  },
  {
    "code" : "6029",
    "display" : "NADIO"
  },
  {
    "code" : "6374",
    "display" : "NADIOKA (NASEVA) TK1309-1311"
  },
  {
    "code" : "4772",
    "display" : "NADIOKA(NAIVOCO) TK889"
  },
  {
    "code" : "4468",
    "display" : "NADITACI(BURENITU) TK642"
  },
  {
    "code" : "4803",
    "display" : "NADITACI(NAKOROVOU) TK1053"
  },
  {
    "code" : "4866",
    "display" : "NADITACI(NAYAVUIRA) TK545"
  },
  {
    "code" : "5047",
    "display" : "NADITACI(YAV.KOROLEVU)"
  },
  {
    "code" : "5129",
    "display" : "NADITI(NAMARA) TK359"
  },
  {
    "code" : "5120",
    "display" : "NADITI(YAV.SALILI)"
  },
  {
    "code" : "4639",
    "display" : "NADITI(YAVUSA SALILI)"
  },
  {
    "code" : "5434",
    "display" : "NADIVIA(MUANAICAKE) TK319320"
  },
  {
    "code" : "2580",
    "display" : "NADOGO"
  },
  {
    "code" : "2730",
    "display" : "NADOGO(NASIGASIGA) TK738739"
  },
  {
    "code" : "1031",
    "display" : "NADOGO(NAVETAU) TK287-289"
  },
  {
    "code" : "2986",
    "display" : "NADOGO(WAILEVU) TK31"
  },
  {
    "code" : "3899",
    "display" : "NADOI TK4243"
  },
  {
    "code" : "6444",
    "display" : "NADOI(NASAU) TK836"
  },
  {
    "code" : "2581",
    "display" : "NADOI(YAV.VUSAIRAMA)"
  },
  {
    "code" : "320",
    "display" : "NADOKANA"
  },
  {
    "code" : "4394",
    "display" : "NADOKANA(YAV.NADOKANA)"
  },
  {
    "code" : "3592",
    "display" : "NADOLOI TK342"
  },
  {
    "code" : "3521",
    "display" : "NADOLOI TK358"
  },
  {
    "code" : "3470",
    "display" : "NADOLOI(NADAKUNI) TK348"
  },
  {
    "code" : "1229",
    "display" : "NADOLOWA(SATULAKI) TK982"
  },
  {
    "code" : "6061",
    "display" : "NADOMIA"
  },
  {
    "code" : "3660",
    "display" : "NADOMOCA TK253254"
  },
  {
    "code" : "3501",
    "display" : "NADOMOCA(YAV.NALEYA)"
  },
  {
    "code" : "943",
    "display" : "NADOMOLE (DAKUNIBA) TK:878"
  },
  {
    "code" : "929",
    "display" : "NADOMOLE(DAKUNIBA) TK878"
  },
  {
    "code" : "6445",
    "display" : "NADOMONIA"
  },
  {
    "code" : "6446",
    "display" : "NADOMONIA(NASAU) TK834B"
  },
  {
    "code" : "4789",
    "display" : "NADONUMAI"
  },
  {
    "code" : "4783",
    "display" : "NADONUMAI(NAKOROVOU) 1044-1048"
  },
  {
    "code" : "3681",
    "display" : "NADONUMAI(NASAUVERE) TK233234"
  },
  {
    "code" : "5524",
    "display" : "NADONUYA(VISINU) TK:312-314"
  },
  {
    "code" : "4635",
    "display" : "NADOTADRA(NUKULAU) TK84"
  },
  {
    "code" : "4446",
    "display" : "NADRAKUMA(YAV.NACOLO)"
  },
  {
    "code" : "6478",
    "display" : "NADRAMAI"
  },
  {
    "code" : "6521",
    "display" : "NADRAMAI"
  },
  {
    "code" : "6479",
    "display" : "NADRAMAI (NASAUTOKA) TK8990"
  },
  {
    "code" : "4116",
    "display" : "NADRANI"
  },
  {
    "code" : "1284",
    "display" : "NADRANO(VUNIVESI) TK509510"
  },
  {
    "code" : "5109",
    "display" : "NADRANU"
  },
  {
    "code" : "5110",
    "display" : "NADRANU(NAMARA) TK338339"
  },
  {
    "code" : "4505",
    "display" : "NADRANU(NAUSORI) TK623-625"
  },
  {
    "code" : "3673",
    "display" : "NADRAUNIMASI TK273274"
  },
  {
    "code" : "368",
    "display" : "NADRAVUA"
  },
  {
    "code" : "1010",
    "display" : "NADRE(BIAUGUNU) TK279"
  },
  {
    "code" : "974",
    "display" : "NADRODRODRO(YACATA) TK888889"
  },
  {
    "code" : "4255",
    "display" : "NADROGO(NADRAU) TK 56"
  },
  {
    "code" : "3646",
    "display" : "NADROU TK287"
  },
  {
    "code" : "161",
    "display" : "NADRUGU"
  },
  {
    "code" : "5765",
    "display" : "NADRUGUIVALU TK10281029"
  },
  {
    "code" : "2432",
    "display" : "NADRUGUIVALU TK867867A"
  },
  {
    "code" : "4137",
    "display" : "NADRUKUBOTO"
  },
  {
    "code" : "4119",
    "display" : "NADRUKUBOTO(LASELASE) TK 4142"
  },
  {
    "code" : "1848",
    "display" : "NADRUKUTA"
  },
  {
    "code" : "1849",
    "display" : "NADRUKUTA(NAROI) TK417418"
  },
  {
    "code" : "5485",
    "display" : "NADRUKUWALE(NABUDRAU)TK175176"
  },
  {
    "code" : "3573",
    "display" : "NADRUMA(SEREA) TK322323"
  },
  {
    "code" : "269",
    "display" : "NADUA"
  },
  {
    "code" : "57",
    "display" : "NADUA"
  },
  {
    "code" : "1624",
    "display" : "NADUA(NAQALOTU) TK8990"
  },
  {
    "code" : "495",
    "display" : "NADUA(YAQETA) TK259-263"
  },
  {
    "code" : "3710",
    "display" : "NADUADUA"
  },
  {
    "code" : "4750",
    "display" : "NADUADUA"
  },
  {
    "code" : "6421",
    "display" : "NADUADUA (YAVUSA NADUADUA)"
  },
  {
    "code" : "4751",
    "display" : "NADUADUA TK898898A"
  },
  {
    "code" : "4698",
    "display" : "NADUADUA(SOWA) TK821"
  },
  {
    "code" : "6422",
    "display" : "NADUADUA(WAILEVU) TK3334"
  },
  {
    "code" : "4930",
    "display" : "NADUADUA(YAV.NAILEGA)"
  },
  {
    "code" : "4526",
    "display" : "NADUADUA(YAV.ULALAWA)"
  },
  {
    "code" : "1617",
    "display" : "NADUAITINI(NALOTU) TK7677"
  },
  {
    "code" : "3286",
    "display" : "NADUAIYABE TK183"
  },
  {
    "code" : "142",
    "display" : "NADUANIWAI"
  },
  {
    "code" : "5452",
    "display" : "NADUAVATU"
  },
  {
    "code" : "5078",
    "display" : "NADUGU"
  },
  {
    "code" : "4347",
    "display" : "NADUGU 97 NAIBALEBALE 100-101"
  },
  {
    "code" : "5083",
    "display" : "NADUGU TK:371"
  },
  {
    "code" : "5079",
    "display" : "NADUGU(BURELEVU)TK360362"
  },
  {
    "code" : "4362",
    "display" : "NADUGU(NAMUAIMADA) TK9798"
  },
  {
    "code" : "3574",
    "display" : "NADUGU(SEREA) TK:332"
  },
  {
    "code" : "4824",
    "display" : "NADUGU(YAV.LAGI)"
  },
  {
    "code" : "5435",
    "display" : "NADUGUBIA(MUANAICAKE)TK331332"
  },
  {
    "code" : "3389",
    "display" : "NADUGUCA"
  },
  {
    "code" : "6283",
    "display" : "NADUGUCA TK724725"
  },
  {
    "code" : "1391",
    "display" : "NADUGUMOIMOI(VATUVONU) TK50"
  },
  {
    "code" : "2260",
    "display" : "NADUGUVATU"
  },
  {
    "code" : "5884",
    "display" : "NADUGUVOLI"
  },
  {
    "code" : "4027",
    "display" : "NADUKECE(RAUNISOSOLE)TK281282"
  },
  {
    "code" : "6066",
    "display" : "NADUKU TK469"
  },
  {
    "code" : "376",
    "display" : "NADUKUCAVA"
  },
  {
    "code" : "4162",
    "display" : "NADUKUKAYA"
  },
  {
    "code" : "514",
    "display" : "NADULA(SOMOSOMO) TK96-100"
  },
  {
    "code" : "1628",
    "display" : "NADULE(TAWAVA) TK109110"
  },
  {
    "code" : "1681",
    "display" : "NADULEWALU(VUKAVU) TK238-243"
  },
  {
    "code" : "5996",
    "display" : "NADULUMI(BURETU) TK489"
  },
  {
    "code" : "2467",
    "display" : "NADURATOKA"
  },
  {
    "code" : "2479",
    "display" : "NADURATOKA(YAV.NAUTU)"
  },
  {
    "code" : "3695",
    "display" : "NADUREDAVUI(NASOQO) TK114115"
  },
  {
    "code" : "3555",
    "display" : "NADURENI(VANUAKULA) TK365366"
  },
  {
    "code" : "6172",
    "display" : "NADURENI(VOROVORO) TK629630"
  },
  {
    "code" : "1395",
    "display" : "NADURI(VATUVONU) TK42"
  },
  {
    "code" : "2104",
    "display" : "NADURU"
  },
  {
    "code" : "5916",
    "display" : "NADURU TK312313"
  },
  {
    "code" : "3006",
    "display" : "NADURU(NAMUKALAU) TK781782"
  },
  {
    "code" : "2493",
    "display" : "NADURU(YAV.NABUNA)"
  },
  {
    "code" : "5497",
    "display" : "NADURUBALABALA TK216217"
  },
  {
    "code" : "1833",
    "display" : "NADURUBUA(QALIKARUA) TK721-723"
  },
  {
    "code" : "3778",
    "display" : "NADURUDABI(NATAVEA) TK141142"
  },
  {
    "code" : "5300",
    "display" : "NADURUDUA"
  },
  {
    "code" : "4614",
    "display" : "NADURUDUA(NASUKAMAI) TK4748"
  },
  {
    "code" : "1854",
    "display" : "NADURULAGI(NAROI) TK410411"
  },
  {
    "code" : "168",
    "display" : "NADURUNIU"
  },
  {
    "code" : "2605",
    "display" : "NADURUNIU TK618-620"
  },
  {
    "code" : "2598",
    "display" : "NADURUNIU(YAV.NABUNA)"
  },
  {
    "code" : "810",
    "display" : "NADURUSAGALE"
  },
  {
    "code" : "6337",
    "display" : "NADURUSAGALE TK1078-1080"
  },
  {
    "code" : "811",
    "display" : "NADURUSAGALE(DARIA) TK156"
  },
  {
    "code" : "6526",
    "display" : "NADURUSEI"
  },
  {
    "code" : "1675",
    "display" : "NADURUSOLO(SOSO) TK217-219"
  },
  {
    "code" : "6062",
    "display" : "NADURUTABUA (NABITU) TK370-372"
  },
  {
    "code" : "5917",
    "display" : "NADURUTAVOLA TK310311"
  },
  {
    "code" : "235",
    "display" : "NADURUVATU"
  },
  {
    "code" : "2755",
    "display" : "NADURUVATU"
  },
  {
    "code" : "3482",
    "display" : "NADURUVATU"
  },
  {
    "code" : "440",
    "display" : "NADURUVATU"
  },
  {
    "code" : "2756",
    "display" : "NADURUVATU(MUANAIRA) TK198199"
  },
  {
    "code" : "3531",
    "display" : "NADURUVATU(NAULUVATU)TK276277"
  },
  {
    "code" : "3441",
    "display" : "NADURUVATU(SAWANI) TK379380"
  },
  {
    "code" : "2326",
    "display" : "NADURUVESI"
  },
  {
    "code" : "2342",
    "display" : "NADURUVESI"
  },
  {
    "code" : "6330",
    "display" : "NADURUVESI"
  },
  {
    "code" : "6430",
    "display" : "NADURUVESI"
  },
  {
    "code" : "1708",
    "display" : "NADURUVESI TK1249-1251"
  },
  {
    "code" : "5498",
    "display" : "NADURUVESI TK209"
  },
  {
    "code" : "2606",
    "display" : "NADURUVESI TK605-607"
  },
  {
    "code" : "5968",
    "display" : "NADURUVESI TK91-93"
  },
  {
    "code" : "5627",
    "display" : "NADURUVESI(DAKUNI) TK557558"
  },
  {
    "code" : "6292",
    "display" : "NADURUVESI(MATACULA) TK771772"
  },
  {
    "code" : "6294",
    "display" : "NADURUVESI(NAILEGA) TK743-745"
  },
  {
    "code" : "6252",
    "display" : "NADURUVESI(NAVUNIMONO) TK982"
  },
  {
    "code" : "5634",
    "display" : "NADURUVESI(RUKUA) TK532533"
  },
  {
    "code" : "6368",
    "display" : "NADURUVESI(VISA) TK1065"
  },
  {
    "code" : "93",
    "display" : "NADURUWAQA"
  },
  {
    "code" : "2460",
    "display" : "NADURUYARAGA"
  },
  {
    "code" : "1736",
    "display" : "NADUTA(LIKU) TK10871088"
  },
  {
    "code" : "2990",
    "display" : "NADUTA(WAILEVU) TK17"
  },
  {
    "code" : "2450",
    "display" : "NADUVUNIQELE"
  },
  {
    "code" : "3302",
    "display" : "NADUVUNISILI"
  },
  {
    "code" : "3202",
    "display" : "NADUVUNISILI TK138"
  },
  {
    "code" : "3298",
    "display" : "NADUVUNISILI(NAKOROVATU) TK185"
  },
  {
    "code" : "4328",
    "display" : "NADUWAI"
  },
  {
    "code" : "687",
    "display" : "NAGADOWA(NAGADOA) TK290-291"
  },
  {
    "code" : "251",
    "display" : "NAGAGA"
  },
  {
    "code" : "5273",
    "display" : "NAGAGA(VATUKACEVACEVA) TK156A"
  },
  {
    "code" : "122",
    "display" : "NAGAGALE"
  },
  {
    "code" : "2825",
    "display" : "NAGALU"
  },
  {
    "code" : "4181",
    "display" : "NAGARU(TAVUA) TK420"
  },
  {
    "code" : "5954",
    "display" : "NAGASAIVALU TK29"
  },
  {
    "code" : "2757",
    "display" : "NAGASAUDRAU"
  },
  {
    "code" : "2758",
    "display" : "NAGASAUDRAU TK195197"
  },
  {
    "code" : "715",
    "display" : "NAGASAUVULAVULA"
  },
  {
    "code" : "614",
    "display" : "NAGASAUVULAVULA TK473474"
  },
  {
    "code" : "158",
    "display" : "NAGATA (TOGE) TK:33-35"
  },
  {
    "code" : "216",
    "display" : "NAGATAGATA"
  },
  {
    "code" : "3739",
    "display" : "NAGATALEMAI"
  },
  {
    "code" : "6527",
    "display" : "NAGAVUGAVU"
  },
  {
    "code" : "571",
    "display" : "NAGI"
  },
  {
    "code" : "5325",
    "display" : "NAGIDUADUA"
  },
  {
    "code" : "2461",
    "display" : "NAGILOGILO(NACAVANADI)909910"
  },
  {
    "code" : "6435",
    "display" : "NAGILOGILO(WAINITABUA) TK41"
  },
  {
    "code" : "2301",
    "display" : "NAGUSU TK839-841"
  },
  {
    "code" : "2305",
    "display" : "NAGUSU(YAV.LEVUKAIGAU)"
  },
  {
    "code" : "5776",
    "display" : "NAGUSUISIVO"
  },
  {
    "code" : "5777",
    "display" : "NAGUSUISIVO TK1046B"
  },
  {
    "code" : "5606",
    "display" : "NAIBALE TK515-517"
  },
  {
    "code" : "4355",
    "display" : "NAIBALEBALE TK100101"
  },
  {
    "code" : "1636",
    "display" : "NAIBALEBALE(DRAVUWALU) TK260"
  },
  {
    "code" : "1485",
    "display" : "NAIBALEBALE(MATASO) TK201-203"
  },
  {
    "code" : "5521",
    "display" : "NAIBALEBALE(TACI) TK202203"
  },
  {
    "code" : "4356",
    "display" : "NAIBALEBALE(YAV.BURENITU)"
  },
  {
    "code" : "5950",
    "display" : "NAIBATI"
  },
  {
    "code" : "5951",
    "display" : "NAIBATI (TUMAVIA) TK24"
  },
  {
    "code" : "1448",
    "display" : "NAIBATI(WAISOMO) TK562-565"
  },
  {
    "code" : "2017",
    "display" : "NAIBILI"
  },
  {
    "code" : "5365",
    "display" : "NAIBILI (LOMANIKORO) TK109110"
  },
  {
    "code" : "5816",
    "display" : "NAIBILI TK257258"
  },
  {
    "code" : "2118",
    "display" : "NAIBILI TK3334"
  },
  {
    "code" : "1588",
    "display" : "NAIBILI(DAVIQELE) TK89"
  },
  {
    "code" : "1779",
    "display" : "NAIBILI(MABULA) TK298299"
  },
  {
    "code" : "1880",
    "display" : "NAIBILI(MALAKA)TK9192"
  },
  {
    "code" : "5540",
    "display" : "NAIBILI(NAKOROVOU) TK470471"
  },
  {
    "code" : "5647",
    "display" : "NAIBILI(YAV.BURENITU)"
  },
  {
    "code" : "6005",
    "display" : "NAIBILIMALO"
  },
  {
    "code" : "1637",
    "display" : "NAIBOLETAKI TK264265"
  },
  {
    "code" : "2238",
    "display" : "NAIBUKABUKA"
  },
  {
    "code" : "5997",
    "display" : "NAIBUKENI"
  },
  {
    "code" : "5662",
    "display" : "NAIBUKUTUA(SAUNIVIUTO) TK73-75"
  },
  {
    "code" : "579",
    "display" : "NAIBULU(NAWAILEVU) TK361"
  },
  {
    "code" : "5148",
    "display" : "NAICARA(NAIVUTU) TK307308"
  },
  {
    "code" : "5307",
    "display" : "NAICARA(NARARAVOU) TK415-417"
  },
  {
    "code" : "1554",
    "display" : "NAICAVACAVA TK371372375"
  },
  {
    "code" : "3765",
    "display" : "NAICAVU TK158"
  },
  {
    "code" : "3792",
    "display" : "NAICAVU(VIRIA) TK116"
  },
  {
    "code" : "5571",
    "display" : "NAICAVUDRAUDRAU"
  },
  {
    "code" : "1947",
    "display" : "NAICAVUWAGA"
  },
  {
    "code" : "2219",
    "display" : "NAICIBAYAGA"
  },
  {
    "code" : "6301",
    "display" : "NAICOBA (NAITUTU) TK817"
  },
  {
    "code" : "6338",
    "display" : "NAICOBO TK1085-1087"
  },
  {
    "code" : "1139",
    "display" : "NAICOBO(DREKENIWAI) TK399400"
  },
  {
    "code" : "580",
    "display" : "NAICOBO(NAWAILEVU) TK358"
  },
  {
    "code" : "3084",
    "display" : "NAICOBO(SASA) TK472473"
  },
  {
    "code" : "625",
    "display" : "NAICOBO(YAQAGA) TK446"
  },
  {
    "code" : "3287",
    "display" : "NAICOLAVESI TK182"
  },
  {
    "code" : "779",
    "display" : "NAICOVUAKA(NAMATARI) TK55"
  },
  {
    "code" : "6515",
    "display" : "NAICUNA"
  },
  {
    "code" : "5464",
    "display" : "NAICUVA TK400"
  },
  {
    "code" : "4760",
    "display" : "NAIDABA"
  },
  {
    "code" : "4369",
    "display" : "NAIDABA(YAV.NAVATU)"
  },
  {
    "code" : "4741",
    "display" : "NAIDABA(YAV.NAVATU)"
  },
  {
    "code" : "2724",
    "display" : "NAIDIRI(NAKANACAGI) TK717718"
  },
  {
    "code" : "4182",
    "display" : "NAIDIRI(TAVUA) TK418419"
  },
  {
    "code" : "1520",
    "display" : "NAIDROMUA(LOMANIKORO)TK432-434"
  },
  {
    "code" : "1626",
    "display" : "NAIGANI(NATOKALAU) TK104-106"
  },
  {
    "code" : "2049",
    "display" : "NAIKABULA(YAV.TUNI)"
  },
  {
    "code" : "3126",
    "display" : "NAIKADRA(NATUA) TK553"
  },
  {
    "code" : "3198",
    "display" : "NAIKASAGA(VUNIDUBA) TK145"
  },
  {
    "code" : "3783",
    "display" : "NAIKASAKASA TK139140"
  },
  {
    "code" : "5279",
    "display" : "NAIKASARUA TK145146"
  },
  {
    "code" : "4348",
    "display" : "NAIKASO"
  },
  {
    "code" : "3164",
    "display" : "NAIKAUKAU"
  },
  {
    "code" : "6095",
    "display" : "NAIKAWA (VUCI) TK:414"
  },
  {
    "code" : "3491",
    "display" : "NAIKAWAGA"
  },
  {
    "code" : "5541",
    "display" : "NAIKAWAGA(NAKOROVOU) TK478-481"
  },
  {
    "code" : "3522",
    "display" : "NAIKAWAGA(NATODRE) TK354"
  },
  {
    "code" : "2462",
    "display" : "NAIKAWAKAWAVESI TK911912"
  },
  {
    "code" : "2172",
    "display" : "NAIKELEKELE"
  },
  {
    "code" : "5266",
    "display" : "NAIKELI(NOKONOKO) TK176A"
  },
  {
    "code" : "5267",
    "display" : "NAIKELI(YAV.NAULUNIWAI)"
  },
  {
    "code" : "2279",
    "display" : "NAIKINIKINI"
  },
  {
    "code" : "5891",
    "display" : "NAIKOROKORO"
  },
  {
    "code" : "3240",
    "display" : "NAIKOROKORO TK370371"
  },
  {
    "code" : "3890",
    "display" : "NAIKOROKORO TK41"
  },
  {
    "code" : "2716",
    "display" : "NAIKOROKORO(NABITI) TK727"
  },
  {
    "code" : "1519",
    "display" : "NAILAGO(LOMANIKORO) TK421422"
  },
  {
    "code" : "5778",
    "display" : "NAILAGO(NAKALAWACA) TK1047"
  },
  {
    "code" : "3457",
    "display" : "NAILAGO(NASELE) TK303"
  },
  {
    "code" : "3870",
    "display" : "NAILAGO(WAIVAKA) TK77"
  },
  {
    "code" : "3538",
    "display" : "NAILAGO(YAV.NADAKUNI)"
  },
  {
    "code" : "5857",
    "display" : "NAILAGOBOKOLA TK180"
  },
  {
    "code" : "3640",
    "display" : "NAILAGOMUSU"
  },
  {
    "code" : "1425",
    "display" : "NAILAGOTABUA"
  },
  {
    "code" : "3766",
    "display" : "NAILAGOWAI"
  },
  {
    "code" : "5963",
    "display" : "NAILAGOWAI TK116117&119"
  },
  {
    "code" : "2526",
    "display" : "NAILAKE"
  },
  {
    "code" : "2029",
    "display" : "NAILAMUDU(YAV.VUVU)"
  },
  {
    "code" : "5752",
    "display" : "NAILATILATINIKA"
  },
  {
    "code" : "5940",
    "display" : "NAILATIVULA TK1819"
  },
  {
    "code" : "42",
    "display" : "NAILAWA TK535536 & 665"
  },
  {
    "code" : "2856",
    "display" : "NAILAWA(NASEKULA) TK247248"
  },
  {
    "code" : "1339",
    "display" : "NAILAWALAWA"
  },
  {
    "code" : "6379",
    "display" : "NAILEGA TK13001301"
  },
  {
    "code" : "6411",
    "display" : "NAILEGA(NAILEGA) TK59"
  },
  {
    "code" : "4611",
    "display" : "NAILEGA(NASAU) TK3132"
  },
  {
    "code" : "1462",
    "display" : "NAILEVOGA(NAMANUSA) TK115-118"
  },
  {
    "code" : "6280",
    "display" : "NAILIKOWAI TK767768"
  },
  {
    "code" : "5957",
    "display" : "NAILIU(VADRAI) TK114115"
  },
  {
    "code" : "5230",
    "display" : "NAILOILOWA(NARARA) TK141142"
  },
  {
    "code" : "1738",
    "display" : "NAILOLI(NAROCIVO) TK10761077"
  },
  {
    "code" : "1032",
    "display" : "NAILOU"
  },
  {
    "code" : "2224",
    "display" : "NAILOVOLOVO(NASAGA) TK246-248"
  },
  {
    "code" : "5724",
    "display" : "NAILUTUYAGA TK12381239"
  },
  {
    "code" : "5925",
    "display" : "NAIMALAVAU"
  },
  {
    "code" : "5926",
    "display" : "NAIMALAVAU TK75-77"
  },
  {
    "code" : "5780",
    "display" : "NAIMILA TK10211022"
  },
  {
    "code" : "6522",
    "display" : "NAIMOKO"
  },
  {
    "code" : "6032",
    "display" : "NAIMOTOMOTO"
  },
  {
    "code" : "484",
    "display" : "NAINASO(YASAWAIRARA) TK134-136"
  },
  {
    "code" : "485",
    "display" : "NAINASOIYATA TK139"
  },
  {
    "code" : "6045",
    "display" : "NAINOKANIDUA"
  },
  {
    "code" : "5085",
    "display" : "NAIOVA(YAV.NAIOVA)"
  },
  {
    "code" : "5097",
    "display" : "NAIOVA(YAV.NAIOVA)"
  },
  {
    "code" : "1486",
    "display" : "NAIQAVITINA(NAIKOROKORO) TK215"
  },
  {
    "code" : "5755",
    "display" : "NAIQORO&BETE(VIWA) TK1222-1226"
  },
  {
    "code" : "2147",
    "display" : "NAIQORO(YAV.ROKOTUIVIWA)"
  },
  {
    "code" : "283",
    "display" : "NAIRAI"
  },
  {
    "code" : "6072",
    "display" : "NAIRAI(VANUADINA) TK399-401"
  },
  {
    "code" : "3199",
    "display" : "NAIRAI(VUNIDUBA) TK:144"
  },
  {
    "code" : "3341",
    "display" : "NAIRAIRAI TK254254A"
  },
  {
    "code" : "4349",
    "display" : "NAIRARA EXTINCT TK 111112"
  },
  {
    "code" : "2265",
    "display" : "NAIREVULAIRA TK312313"
  },
  {
    "code" : "5756",
    "display" : "NAIRORO (VIWA) TK1231-1233"
  },
  {
    "code" : "5757",
    "display" : "NAIRORO(YAV.MATAISAU)"
  },
  {
    "code" : "129",
    "display" : "NAIROSO"
  },
  {
    "code" : "647",
    "display" : "NAISA(NAVIQIRI) TK384"
  },
  {
    "code" : "2348",
    "display" : "NAISABE"
  },
  {
    "code" : "2398",
    "display" : "NAISABE(YAV.MATANIWAI)"
  },
  {
    "code" : "5334",
    "display" : "NAISADOGO(DOROKAVU) TK122-124"
  },
  {
    "code" : "3413",
    "display" : "NAISAGAVAKI TK185"
  },
  {
    "code" : "3793",
    "display" : "NAISAKI"
  },
  {
    "code" : "3767",
    "display" : "NAISAKI TK155"
  },
  {
    "code" : "3425",
    "display" : "NAISAKI(VUNINIUDROVU) TK:214"
  },
  {
    "code" : "3346",
    "display" : "NAISAKI(YAV.MATASAU)"
  },
  {
    "code" : "3768",
    "display" : "NAISAMOKOSOI"
  },
  {
    "code" : "3769",
    "display" : "NAISAMOKOSOI(YAV.NATOA)"
  },
  {
    "code" : "5124",
    "display" : "NAISAMUNIBETA(YAV.NAWAQALIVA)"
  },
  {
    "code" : "3045",
    "display" : "NAISAMUWAQA TK827828"
  },
  {
    "code" : "1311",
    "display" : "NAISAMUWAQA(DAWARA) TK73"
  },
  {
    "code" : "2399",
    "display" : "NAISANOKONOKO"
  },
  {
    "code" : "6260",
    "display" : "NAISANOKONOKO TK931932"
  },
  {
    "code" : "1282",
    "display" : "NAISATITI(VUNIVESI) TK514515"
  },
  {
    "code" : "3266",
    "display" : "NAISAUSAU TK400401"
  },
  {
    "code" : "3697",
    "display" : "NAISAUSAU(NASOQO) TK105106"
  },
  {
    "code" : "3784",
    "display" : "NAISAUTO TK134135"
  },
  {
    "code" : "3785",
    "display" : "NAISAUTO(YAV.VERATA/DELAI)"
  },
  {
    "code" : "2870",
    "display" : "NAISAVAU (VUO) EXTINCT TK:402"
  },
  {
    "code" : "1356",
    "display" : "NAISAVAU(EXTINCT) TK9798"
  },
  {
    "code" : "2652",
    "display" : "NAISAWAQA(NADURI) TK574"
  },
  {
    "code" : "3222",
    "display" : "NAISEVUSEVU TK27"
  },
  {
    "code" : "2692",
    "display" : "NAISEYAGA(RAVIRAVI) TK594"
  },
  {
    "code" : "4410",
    "display" : "NAISGOGOLIKU(YAV.NAISOGOLIKU)"
  },
  {
    "code" : "5941",
    "display" : "NAISIRINI TK1011"
  },
  {
    "code" : "2847",
    "display" : "NAISOGO"
  },
  {
    "code" : "3354",
    "display" : "NAISOGO"
  },
  {
    "code" : "1671",
    "display" : "NAISOGO(NIUDUA) TK307308"
  },
  {
    "code" : "3589",
    "display" : "NAISOGOBENU"
  },
  {
    "code" : "6101",
    "display" : "NAISOGOBOKOLA TK170"
  },
  {
    "code" : "2064",
    "display" : "NAISOGOBULI"
  },
  {
    "code" : "1274",
    "display" : "NAISOGOCAUCAU TK485-487"
  },
  {
    "code" : "3820",
    "display" : "NAISOGOCIVA TK4748"
  },
  {
    "code" : "3723",
    "display" : "NAISOGODAVETA TK21"
  },
  {
    "code" : "5425",
    "display" : "NAISOGODAVETA TK365366"
  },
  {
    "code" : "2193",
    "display" : "NAISOGOI"
  },
  {
    "code" : "3013",
    "display" : "NAISOGOLACA(VITINA) TK809-812"
  },
  {
    "code" : "4438",
    "display" : "NAISOGOLIKU"
  },
  {
    "code" : "4443",
    "display" : "NAISOGOLIKU(C.S.A.) TK22"
  },
  {
    "code" : "5280",
    "display" : "NAISOGOLIKU(YAV.NAISOGOLIKU)"
  },
  {
    "code" : "3732",
    "display" : "NAISOGOLOKU TK34"
  },
  {
    "code" : "2426",
    "display" : "NAISOGOVONO(QARANI) TK870871"
  },
  {
    "code" : "2372",
    "display" : "NAISOGOVONO(YAV.QARANI)"
  },
  {
    "code" : "1028",
    "display" : "NAISOGOWAI(VALOVONI) TK264265"
  },
  {
    "code" : "2892",
    "display" : "NAISOGOYAQONA"
  },
  {
    "code" : "3355",
    "display" : "NAISOKULA(KASAVU) TK219"
  },
  {
    "code" : "4377",
    "display" : "NAISOKULA(YAV.NAMOTUTU)"
  },
  {
    "code" : "4395",
    "display" : "NAISOKULA(YAV.NAMOTUTU)"
  },
  {
    "code" : "6205",
    "display" : "NAISORO"
  },
  {
    "code" : "6357",
    "display" : "NAISORO"
  },
  {
    "code" : "5988",
    "display" : "NAISORO (BURETU) TK497A-499"
  },
  {
    "code" : "5788",
    "display" : "NAISORONICIKA TK261"
  },
  {
    "code" : "111",
    "display" : "NAISOROSORO"
  },
  {
    "code" : "26",
    "display" : "NAISOROSORO TK555556637694"
  },
  {
    "code" : "3307",
    "display" : "NAISOSO"
  },
  {
    "code" : "4703",
    "display" : "NAISOWALU"
  },
  {
    "code" : "622",
    "display" : "NAITA(VOTUA) TK408-410"
  },
  {
    "code" : "1703",
    "display" : "NAITABANIVONO TK511-512C"
  },
  {
    "code" : "1504",
    "display" : "NAITABANIVONO(KAVALA)TK393-396"
  },
  {
    "code" : "6203",
    "display" : "NAITAKA TK647-649"
  },
  {
    "code" : "2130",
    "display" : "NAITAKA(YAV.TOTOGO)"
  },
  {
    "code" : "1568",
    "display" : "NAITARA(NABOUWALU) TK460461"
  },
  {
    "code" : "1578",
    "display" : "NAITARATARA(WAISOMO) TK472"
  },
  {
    "code" : "3347",
    "display" : "NAITASIRI TK196"
  },
  {
    "code" : "6423",
    "display" : "NAITASIRI(BOLE) TK29"
  },
  {
    "code" : "1914",
    "display" : "NAITASIRI(LOMALOMA) TK55A"
  },
  {
    "code" : "6427",
    "display" : "NAITASIRI(NABURENICAGI) TK40"
  },
  {
    "code" : "3426",
    "display" : "NAITASIRI(VUNINIUDROVU) TK208"
  },
  {
    "code" : "6018",
    "display" : "NAITAU (NABOUCIWA) TK540540A"
  },
  {
    "code" : "750",
    "display" : "NAITAUBA(NADIVAKARUA) TK56 57"
  },
  {
    "code" : "751",
    "display" : "NAITAUBA(NADIVAKARUA) TK75"
  },
  {
    "code" : "761",
    "display" : "NAITAUBA(NAKOROVOU) TK70"
  },
  {
    "code" : "752",
    "display" : "NAITAUBA(NAKOROVOU) TK77C"
  },
  {
    "code" : "762",
    "display" : "NAITAUBA(YAV.REWA)"
  },
  {
    "code" : "3259",
    "display" : "NAITAUTAUNIDRAWE TK417418"
  },
  {
    "code" : "3445",
    "display" : "NAITAVUNI TK321-323"
  },
  {
    "code" : "5673",
    "display" : "NAITAVUNI(NUKU) TK9596"
  },
  {
    "code" : "1480",
    "display" : "NAITENA(DRUE) TK173174"
  },
  {
    "code" : "5544",
    "display" : "NAITINI"
  },
  {
    "code" : "3754",
    "display" : "NAITIQATIQA"
  },
  {
    "code" : "1911",
    "display" : "NAITOKADAMU(LOMALOMA) TK10"
  },
  {
    "code" : "6261",
    "display" : "NAITOTOKAU (UCUNIVANUA) TK937"
  },
  {
    "code" : "4648",
    "display" : "NAITOVO(YAV.NACOVU)"
  },
  {
    "code" : "6487",
    "display" : "NAITUITUI TK8384"
  },
  {
    "code" : "995",
    "display" : "NAITUKU(KOROVOU) TK746-748"
  },
  {
    "code" : "5507",
    "display" : "NAIVAGALU(NAQARANI) TK280281"
  },
  {
    "code" : "1034",
    "display" : "NAIVAKA"
  },
  {
    "code" : "4439",
    "display" : "NAIVAKACABE"
  },
  {
    "code" : "6222",
    "display" : "NAIVAKACABE(QOMA) TK709-711"
  },
  {
    "code" : "5355",
    "display" : "NAIVAKACAU TK45"
  },
  {
    "code" : "1860",
    "display" : "NAIVAKACOKO(VADRA) TK438"
  },
  {
    "code" : "1676",
    "display" : "NAIVAKACURU"
  },
  {
    "code" : "2105",
    "display" : "NAIVAKACURU"
  },
  {
    "code" : "5866",
    "display" : "NAIVAKACURU TK198"
  },
  {
    "code" : "1677",
    "display" : "NAIVAKACURU(SOSO) TK224-227"
  },
  {
    "code" : "2096",
    "display" : "NAIVAKADULA(TOKI) TK55-57"
  },
  {
    "code" : "2148",
    "display" : "NAIVAKADULA(YAV.NAVUVULO)"
  },
  {
    "code" : "3466",
    "display" : "NAIVAKARAUNIQIO"
  },
  {
    "code" : "6253",
    "display" : "NAIVAKARURU(NAVUNIMONO) TK980"
  },
  {
    "code" : "6096",
    "display" : "NAIVAKASA (VUCI) TK:409410"
  },
  {
    "code" : "5945",
    "display" : "NAIVAKASALI (MUANA) TK4-6"
  },
  {
    "code" : "1427",
    "display" : "NAIVAKASESE"
  },
  {
    "code" : "2345",
    "display" : "NAIVAKAVI"
  },
  {
    "code" : "2248",
    "display" : "NAIVAKAVUA"
  },
  {
    "code" : "1534",
    "display" : "NAIVAKAWA(NAKORO) TK443"
  },
  {
    "code" : "2082",
    "display" : "NAIVARA(YAV.KOROVOU)"
  },
  {
    "code" : "1433",
    "display" : "NAIVI(NATUMUA) TK618-621"
  },
  {
    "code" : "2427",
    "display" : "NAIVI(QARANI) TK875-877"
  },
  {
    "code" : "5453",
    "display" : "NAIVIBALE TK372"
  },
  {
    "code" : "3794",
    "display" : "NAIVICAGO(YAV.NAILAGOWAI)"
  },
  {
    "code" : "2083",
    "display" : "NAIVIDAGUNU(YAV.NACUBULEI)"
  },
  {
    "code" : "2094",
    "display" : "NAIVIDAGUNU(YAV.NACUBULEI)"
  },
  {
    "code" : "2123",
    "display" : "NAIVIDAGUNU(YAV.NACUBULEI)"
  },
  {
    "code" : "2214",
    "display" : "NAIVIDALADALA"
  },
  {
    "code" : "2358",
    "display" : "NAIVIDAMU"
  },
  {
    "code" : "2359",
    "display" : "NAIVIDAMU TK724725"
  },
  {
    "code" : "1618",
    "display" : "NAIVIDAMU(NALOTU) TK83"
  },
  {
    "code" : "2232",
    "display" : "NAIVIDUGU TK263264"
  },
  {
    "code" : "6038",
    "display" : "NAIVIDUGU TK450451"
  },
  {
    "code" : "1907",
    "display" : "NAIVIKASANI(BUCA) TK9"
  },
  {
    "code" : "1915",
    "display" : "NAIVIKASANI(LOMALOMA) TK6"
  },
  {
    "code" : "5820",
    "display" : "NAIVIKASIA TK233234"
  },
  {
    "code" : "5409",
    "display" : "NAIVIKEIVAI"
  },
  {
    "code" : "5356",
    "display" : "NAIVIKEIVAI (LOMANIKORO) TK12"
  },
  {
    "code" : "5339",
    "display" : "NAIVIKEIVAI(DREKENA) TK113114"
  },
  {
    "code" : "5348",
    "display" : "NAIVIKEIVAI(LEVUKA) TK49"
  },
  {
    "code" : "5410",
    "display" : "NAIVIKEIVAI(NADOI) TK32"
  },
  {
    "code" : "5373",
    "display" : "NAIVIKEIVAI(NADOI)-TK 15"
  },
  {
    "code" : "5340",
    "display" : "NAIVIKEIVAI(NAKURU) TK27-29"
  },
  {
    "code" : "5379",
    "display" : "NAIVIKEIVAI(NAROCIVO) TK45"
  },
  {
    "code" : "5910",
    "display" : "NAIVIKOLI TK321322"
  },
  {
    "code" : "6085",
    "display" : "NAIVIKUTU TK422423"
  },
  {
    "code" : "1478",
    "display" : "NAIVILACA"
  },
  {
    "code" : "2030",
    "display" : "NAIVILACA"
  },
  {
    "code" : "6019",
    "display" : "NAIVILACA TK541542"
  },
  {
    "code" : "1858",
    "display" : "NAIVILACA(NASOKI) TK458459"
  },
  {
    "code" : "1527",
    "display" : "NAIVILAILAI TK383384"
  },
  {
    "code" : "1524",
    "display" : "NAIVILALAI TK410411"
  },
  {
    "code" : "5616",
    "display" : "NAIVILAQATA TK526527"
  },
  {
    "code" : "5624",
    "display" : "NAIVILAQATA(DAKUNI) TK548"
  },
  {
    "code" : "5908",
    "display" : "NAIVILAUCI TK319320"
  },
  {
    "code" : "5528",
    "display" : "NAIVILEWENI(CALIA) TK231232"
  },
  {
    "code" : "5491",
    "display" : "NAIVILEWENI(NACURU) TK220-222"
  },
  {
    "code" : "6233",
    "display" : "NAIVILOA TK956957"
  },
  {
    "code" : "1979",
    "display" : "NAIVINI"
  },
  {
    "code" : "782",
    "display" : "NAIVINIKOKO(NATOKALAU) TK42-44"
  },
  {
    "code" : "2809",
    "display" : "NAIVIQA(NASEKULA) TK305"
  },
  {
    "code" : "2292",
    "display" : "NAIVIQA(ULUIBAU) TK345346"
  },
  {
    "code" : "5927",
    "display" : "NAIVIQILIQILI TK7980"
  },
  {
    "code" : "5946",
    "display" : "NAIVIQUA TK2"
  },
  {
    "code" : "5392",
    "display" : "NAIVIREGUREGU"
  },
  {
    "code" : "2893",
    "display" : "NAIVIREREGA"
  },
  {
    "code" : "6080",
    "display" : "NAIVIRIVOSA (VUCI) TK435436"
  },
  {
    "code" : "5486",
    "display" : "NAIVIROGOROGO TK173174"
  },
  {
    "code" : "1973",
    "display" : "NAIVISERE"
  },
  {
    "code" : "2164",
    "display" : "NAIVISERE"
  },
  {
    "code" : "3398",
    "display" : "NAIVISERE"
  },
  {
    "code" : "2040",
    "display" : "NAIVISERE(YAV.NAMARA)"
  },
  {
    "code" : "2632",
    "display" : "NAIVISOQO(BUAVOU) TK655656"
  },
  {
    "code" : "5735",
    "display" : "NAIVISOU TK1144-1146"
  },
  {
    "code" : "6030",
    "display" : "NAIVITEITEI (DRAUBUTA) TK460"
  },
  {
    "code" : "2315",
    "display" : "NAIVITIROWAQA TK734735"
  },
  {
    "code" : "6050",
    "display" : "NAIVITOKALAU TK381-383"
  },
  {
    "code" : "6124",
    "display" : "NAIVITU TK144145"
  },
  {
    "code" : "3182",
    "display" : "NAIVOCO TK126D"
  },
  {
    "code" : "4735",
    "display" : "NAIVOCO(YAV.NAIVOCO)"
  },
  {
    "code" : "1659",
    "display" : "NAIVOLIVOLI TK280281"
  },
  {
    "code" : "1449",
    "display" : "NAIVOLIVOLI(WAISOMO) TK552-554"
  },
  {
    "code" : "6265",
    "display" : "NAIVONINI (UCUNIVANUA) TK951"
  },
  {
    "code" : "3797",
    "display" : "NAIVORATI TK125"
  },
  {
    "code" : "1751",
    "display" : "NAIVOTAVOTA(NAIKELEYAGA)TK2246"
  },
  {
    "code" : "146",
    "display" : "NAIVUA"
  },
  {
    "code" : "581",
    "display" : "NAIVUA(NAWAILEVU) TK360"
  },
  {
    "code" : "626",
    "display" : "NAIVUA(YAQAGA) TK448"
  },
  {
    "code" : "627",
    "display" : "NAIVUA(YAV.YAQAGA)"
  },
  {
    "code" : "6516",
    "display" : "NAIVUCINI"
  },
  {
    "code" : "4814",
    "display" : "NAIVURU(NAVEIDRALA) TK566M-567"
  },
  {
    "code" : "6014",
    "display" : "NAIWALOMA(MATAINOCO)TK508508A"
  },
  {
    "code" : "1794",
    "display" : "NAIWASEWASE(MUANAIICAKE) TK940"
  },
  {
    "code" : "6073",
    "display" : "NAIWAU(VANUADINA) TK397398"
  },
  {
    "code" : "2875",
    "display" : "NAIYACA(VUNIMOLI) TK436D"
  },
  {
    "code" : "2295",
    "display" : "NAIYACA(WAWA) TK314-316"
  },
  {
    "code" : "1928",
    "display" : "NAIYAKA(URUONE) TK17"
  },
  {
    "code" : "133",
    "display" : "NAIYALAVATU"
  },
  {
    "code" : "2759",
    "display" : "NAIYARATAVA"
  },
  {
    "code" : "2619",
    "display" : "NAKA(NAVAGA) TK585-588"
  },
  {
    "code" : "2097",
    "display" : "NAKABATI"
  },
  {
    "code" : "4220",
    "display" : "NAKABECAKE TK 105"
  },
  {
    "code" : "6314",
    "display" : "NAKABI TK763"
  },
  {
    "code" : "5958",
    "display" : "NAKABILAU (VADRAI) TK111112"
  },
  {
    "code" : "5931",
    "display" : "NAKABILAU TK100-103"
  },
  {
    "code" : "5492",
    "display" : "NAKABU(NACURU) TK225"
  },
  {
    "code" : "462",
    "display" : "NAKABUNIKORO"
  },
  {
    "code" : "3381",
    "display" : "NAKABUTA TK238"
  },
  {
    "code" : "937",
    "display" : "NAKABUTA(NAKOBO) TK864-865"
  },
  {
    "code" : "1712",
    "display" : "NAKABUTA(NASAQALAU)TK1265-1267"
  },
  {
    "code" : "1079",
    "display" : "NAKADAMAU(YAROI) TK572573"
  },
  {
    "code" : "1575",
    "display" : "NAKADI(VABEA) TK452453"
  },
  {
    "code" : "6089",
    "display" : "NAKADRU (VUCI) TK429"
  },
  {
    "code" : "1043",
    "display" : "NAKADRUMA(VALOVONI) TK256-261"
  },
  {
    "code" : "1828",
    "display" : "NAKAI(YAROI) TK704-708"
  },
  {
    "code" : "6081",
    "display" : "NAKAIDRAU (VUCI) TK437438"
  },
  {
    "code" : "3260",
    "display" : "NAKAIDRAU(NASALIA) TK410"
  },
  {
    "code" : "1614",
    "display" : "NAKAIE(KOROVOU) TK9697"
  },
  {
    "code" : "1750",
    "display" : "NAKAKA"
  },
  {
    "code" : "4598",
    "display" : "NAKAKAUA(ROKOVUAKA) TK668"
  },
  {
    "code" : "584",
    "display" : "NAKAKOSO"
  },
  {
    "code" : "585",
    "display" : "NAKAKOSO(TILIVA) TK345346"
  },
  {
    "code" : "2568",
    "display" : "NAKALESI TK498499"
  },
  {
    "code" : "3281",
    "display" : "NAKALI(WAIRUARUA) TK:409"
  },
  {
    "code" : "4986",
    "display" : "NAKALOKO(NAMARAI) TK986"
  },
  {
    "code" : "4852",
    "display" : "NAKALOKO(NAYAVUIRA) TK555556"
  },
  {
    "code" : "5984",
    "display" : "NAKALOTO TK56-58"
  },
  {
    "code" : "2918",
    "display" : "NAKALOU&NACULA TK122123"
  },
  {
    "code" : "1041",
    "display" : "NAKALOU(RAURIKO) TK268"
  },
  {
    "code" : "2919",
    "display" : "NAKALOU(YAVUSA NAMEDRO)"
  },
  {
    "code" : "1392",
    "display" : "NAKALOUNIVUAKA(VATUVONU) TK53"
  },
  {
    "code" : "5069",
    "display" : "NAKAMA"
  },
  {
    "code" : "5065",
    "display" : "NAKAMA(NANUKULOA)TK503503A"
  },
  {
    "code" : "1918",
    "display" : "NAKAMA(NAROCIVO) TK30"
  },
  {
    "code" : "1103",
    "display" : "NAKAMA(YAROI) TK602603"
  },
  {
    "code" : "5335",
    "display" : "NAKAMAKAMA TK93120"
  },
  {
    "code" : "3267",
    "display" : "NAKANIQIO TK392394"
  },
  {
    "code" : "3241",
    "display" : "NAKANIUTU"
  },
  {
    "code" : "3244",
    "display" : "NAKARAWA"
  },
  {
    "code" : "2798",
    "display" : "NAKARU(LOVELOVE) TK369370"
  },
  {
    "code" : "3831",
    "display" : "NAKARUKURUKU"
  },
  {
    "code" : "2306",
    "display" : "NAKASA TK844845"
  },
  {
    "code" : "628",
    "display" : "NAKASA(YAQAGA) TK445"
  },
  {
    "code" : "2833",
    "display" : "NAKASABURU"
  },
  {
    "code" : "6243",
    "display" : "NAKASAKASAMIA"
  },
  {
    "code" : "6244",
    "display" : "NAKASAKASAMIA TK986A"
  },
  {
    "code" : "3931",
    "display" : "NAKASAMAI TK239"
  },
  {
    "code" : "3678",
    "display" : "NAKASAMAI(NAKOROVOU) TK222223"
  },
  {
    "code" : "1306",
    "display" : "NAKASANI(BATIRI) TK1112"
  },
  {
    "code" : "3111",
    "display" : "NAKASANI(NARAVUKA) TK537"
  },
  {
    "code" : "6033",
    "display" : "NAKASAWABU (NABITU) TK365"
  },
  {
    "code" : "1166",
    "display" : "NAKASE(KOROTASERE) TK167168"
  },
  {
    "code" : "3011",
    "display" : "NAKASE(NAMUKALAU) TK786-788"
  },
  {
    "code" : "4720",
    "display" : "NAKASE(SOWA) TK835"
  },
  {
    "code" : "2738",
    "display" : "NAKASE(VUNISEA) TK708709"
  },
  {
    "code" : "4742",
    "display" : "NAKASE(WAINIVESI) TK906"
  },
  {
    "code" : "4752",
    "display" : "NAKASE(YAV.NAKASE)"
  },
  {
    "code" : "1301",
    "display" : "NAKASEDAMU(BATIRI) TK64A"
  },
  {
    "code" : "4931",
    "display" : "NAKASEGACI"
  },
  {
    "code" : "4932",
    "display" : "NAKASEGACI(YAV.NAKASIMAI)"
  },
  {
    "code" : "1255",
    "display" : "NAKASEKUKLA"
  },
  {
    "code" : "6015",
    "display" : "NAKASETA(MATANINOCO)TK506506A"
  },
  {
    "code" : "4237",
    "display" : "NAKASI"
  },
  {
    "code" : "4924",
    "display" : "NAKASIMAI(LABA) TK771-773"
  },
  {
    "code" : "3701",
    "display" : "NAKASIVIA TK126"
  },
  {
    "code" : "4907",
    "display" : "NAKATABUA(DAUSIGA) TK801801A"
  },
  {
    "code" : "6206",
    "display" : "NAKATALAUWAQA(QELEKURO) TK670"
  },
  {
    "code" : "5341",
    "display" : "NAKATALEWE (DREKENA) TK115"
  },
  {
    "code" : "5374",
    "display" : "NAKATALEWE (NADOI) TK1617"
  },
  {
    "code" : "5349",
    "display" : "NAKATALEWE(LEVUKA) TK50"
  },
  {
    "code" : "5411",
    "display" : "NAKATALEWE(NADOI) TK33"
  },
  {
    "code" : "5342",
    "display" : "NAKATALEWE(NAKURU) TK3031"
  },
  {
    "code" : "5380",
    "display" : "NAKATALEWE(NAROCIVO) TK46"
  },
  {
    "code" : "5412",
    "display" : "NAKATALEWE(VUNUKU) TK37"
  },
  {
    "code" : "4867",
    "display" : "NAKATUTU(YAV.NAKATUTU)"
  },
  {
    "code" : "1326",
    "display" : "NAKATUWALU(DAWARA) EXT TK72"
  },
  {
    "code" : "2909",
    "display" : "NAKAU(MOUTA) TK76"
  },
  {
    "code" : "4686",
    "display" : "NAKAU(NAVUTOKA) TK957"
  },
  {
    "code" : "4918",
    "display" : "NAKAU(YAV.NAKOROTUBU)"
  },
  {
    "code" : "3735",
    "display" : "NAKAUBASAGA"
  },
  {
    "code" : "5591",
    "display" : "NAKAUBEQA TK573"
  },
  {
    "code" : "2186",
    "display" : "NAKAUDAMU"
  },
  {
    "code" : "2181",
    "display" : "NAKAUDAMU TK175176A178"
  },
  {
    "code" : "5911",
    "display" : "NAKAUDAMU TK326327"
  },
  {
    "code" : "4221",
    "display" : "NAKAUILAGI TK 102103"
  },
  {
    "code" : "5779",
    "display" : "NAKAUKENA TK1048"
  },
  {
    "code" : "2041",
    "display" : "NAKAUKENA(YAV.NAMARA)"
  },
  {
    "code" : "2056",
    "display" : "NAKAUKETENA"
  },
  {
    "code" : "5268",
    "display" : "NAKAUKILAGI TK171172173"
  },
  {
    "code" : "1157",
    "display" : "NAKAULAU(VUSASIVO) TK323-325"
  },
  {
    "code" : "5947",
    "display" : "NAKAULEVU"
  },
  {
    "code" : "5894",
    "display" : "NAKAULEVU TK346347"
  },
  {
    "code" : "3446",
    "display" : "NAKAULEVU(DELAILASAKAU) TK:325"
  },
  {
    "code" : "5694",
    "display" : "NAKAURAKI TK140-143"
  },
  {
    "code" : "3924",
    "display" : "NAKAUSA TK128129"
  },
  {
    "code" : "5471",
    "display" : "NAKAUSOQO TK383-385"
  },
  {
    "code" : "6363",
    "display" : "NAKAUTEBATINA TK10901091"
  },
  {
    "code" : "3471",
    "display" : "NAKAUTUKU(NADAKUNI) TK346347"
  },
  {
    "code" : "2437",
    "display" : "NAKAUVADRA"
  },
  {
    "code" : "4222",
    "display" : "NAKAUVADRA(EREQE)-TK104"
  },
  {
    "code" : "1861",
    "display" : "NAKAUVADRA(VADRA) TK442"
  },
  {
    "code" : "1934",
    "display" : "NAKAUVADRA(YAV.LASAKAU)"
  },
  {
    "code" : "726",
    "display" : "NAKAUVESI"
  },
  {
    "code" : "618",
    "display" : "NAKAUVESI(TAVEYA) TK459-462"
  },
  {
    "code" : "2131",
    "display" : "NAKAUVUKIVUKI(YAV.TOTOGO)"
  },
  {
    "code" : "1589",
    "display" : "NAKAUYAWE(DAVIQELE) TK45"
  },
  {
    "code" : "5725",
    "display" : "NAKAVIKA(KIUVA) TK12341235"
  },
  {
    "code" : "5176",
    "display" : "NAKAVO"
  },
  {
    "code" : "812",
    "display" : "NAKAVU(DARIA) TK157"
  },
  {
    "code" : "3274",
    "display" : "NAKAVUKAVU(WAIBALAVU) TK:385"
  },
  {
    "code" : "4987",
    "display" : "NAKAWAGA(NAMARAI) TK980-982"
  },
  {
    "code" : "4988",
    "display" : "NAKAWAGA(YAV.VEMALA)"
  },
  {
    "code" : "5534",
    "display" : "NAKAWAGOLABA(NADORIA)TK463-465"
  },
  {
    "code" : "4777",
    "display" : "NAKAWAKAWAVESI"
  },
  {
    "code" : "4363",
    "display" : "NAKAWAKAWAVESI(YAV.NAVATU)"
  },
  {
    "code" : "3613",
    "display" : "NAKAYAWA"
  },
  {
    "code" : "5870",
    "display" : "NAKAYAWA"
  },
  {
    "code" : "5837",
    "display" : "NAKAYAWA(MOLITUVA) TK215"
  },
  {
    "code" : "5847",
    "display" : "NAKAYAWA(NADURU) TK207"
  },
  {
    "code" : "5871",
    "display" : "NAKAYAWA(VUNIMONO) TK223"
  },
  {
    "code" : "479",
    "display" : "NAKEAKULU(YASAWAIRARA) TK114"
  },
  {
    "code" : "5393",
    "display" : "NAKELI"
  },
  {
    "code" : "2799",
    "display" : "NAKELI(LOVELOVE) TK379380"
  },
  {
    "code" : "2753",
    "display" : "NAKELI(MATAILABASA) TK235A"
  },
  {
    "code" : "5998",
    "display" : "NAKELIMACAVA(BURETU) TK485486"
  },
  {
    "code" : "4516",
    "display" : "NAKELIQERE(KOROVOU) TK475"
  },
  {
    "code" : "6295",
    "display" : "NAKELITOKA TK746-749"
  },
  {
    "code" : "6008",
    "display" : "NAKELITUINOCO (DAKU) TK527-529"
  },
  {
    "code" : "5942",
    "display" : "NAKELO (NAULUVATU) TK12-14"
  },
  {
    "code" : "5531",
    "display" : "NAKERE(NABULI) TK430-433"
  },
  {
    "code" : "881",
    "display" : "NAKEREKEREDOVU(MOKOLEI)TK225"
  },
  {
    "code" : "919",
    "display" : "NAKEREKEREDOVU(SAOLO) TK203"
  },
  {
    "code" : "358",
    "display" : "NAKETE"
  },
  {
    "code" : "5250",
    "display" : "NAKI(NATUNU) TK129"
  },
  {
    "code" : "5235",
    "display" : "NAKI(NAVUAGA) TK194195"
  },
  {
    "code" : "5251",
    "display" : "NAKI(VATUDAMU) TK125E"
  },
  {
    "code" : "5252",
    "display" : "NAKI(YAV.NAVITINI)"
  },
  {
    "code" : "6492",
    "display" : "NAKIAKIA(NAMOTO) TK117"
  },
  {
    "code" : "2696",
    "display" : "NAKICU"
  },
  {
    "code" : "2841",
    "display" : "NAKICU"
  },
  {
    "code" : "1312",
    "display" : "NAKICU(DAWARA) TK77"
  },
  {
    "code" : "1895",
    "display" : "NAKIE(YAVEA)TK8687"
  },
  {
    "code" : "720",
    "display" : "NAKIKITA(NAWACA) TK318319"
  },
  {
    "code" : "3127",
    "display" : "NAKIKO(NATUA) TK552"
  },
  {
    "code" : "2280",
    "display" : "NAKINIKINI(NAVUTI) TK368369"
  },
  {
    "code" : "6046",
    "display" : "NAKIOVA TK465466"
  },
  {
    "code" : "3134",
    "display" : "NAKIVEKIVEA"
  },
  {
    "code" : "3135",
    "display" : "NAKIVEKIVEA TK765-767"
  },
  {
    "code" : "512",
    "display" : "NAKODROIYAWA(MUAIRA)-TK7274"
  },
  {
    "code" : "3908",
    "display" : "NAKODUA TK9899"
  },
  {
    "code" : "1268",
    "display" : "NAKOKA(NAVATUKAWA) TK521"
  },
  {
    "code" : "6047",
    "display" : "NAKOLATA TK467"
  },
  {
    "code" : "1965",
    "display" : "NAKOQO"
  },
  {
    "code" : "2002",
    "display" : "NAKORO"
  },
  {
    "code" : "2215",
    "display" : "NAKORO"
  },
  {
    "code" : "5328",
    "display" : "NAKORO"
  },
  {
    "code" : "5394",
    "display" : "NAKORO"
  },
  {
    "code" : "5766",
    "display" : "NAKORO"
  },
  {
    "code" : "6102",
    "display" : "NAKORO"
  },
  {
    "code" : "6271",
    "display" : "NAKORO (NAIGANI) TK:1005"
  },
  {
    "code" : "5731",
    "display" : "NAKORO TK1252-12541256"
  },
  {
    "code" : "5918",
    "display" : "NAKORO TK305306"
  },
  {
    "code" : "6097",
    "display" : "NAKORO TK403"
  },
  {
    "code" : "5550",
    "display" : "NAKORO TK416-419"
  },
  {
    "code" : "6076",
    "display" : "NAKORO TK478"
  },
  {
    "code" : "5985",
    "display" : "NAKORO TK55"
  },
  {
    "code" : "800",
    "display" : "NAKORO(COGEA) TK129"
  },
  {
    "code" : "2246",
    "display" : "NAKORO(DAKU) TK356358"
  },
  {
    "code" : "1132",
    "display" : "NAKORO(DREKENIWAI) TK414-417"
  },
  {
    "code" : "2175",
    "display" : "NAKORO(LOVONI) TK142143"
  },
  {
    "code" : "3636",
    "display" : "NAKORO(LUTU) TK314315"
  },
  {
    "code" : "4256",
    "display" : "NAKORO(NADRAU) TK 34"
  },
  {
    "code" : "5301",
    "display" : "NAKORO(NAILUVA) TK401"
  },
  {
    "code" : "5928",
    "display" : "NAKORO(NAIMALAVAU) TK72-74"
  },
  {
    "code" : "1830",
    "display" : "NAKORO(NAKABATI) TK717718"
  },
  {
    "code" : "2527",
    "display" : "NAKORO(NAKODU) TK475476"
  },
  {
    "code" : "4704",
    "display" : "NAKORO(NAKOROWAIWAI) TK846A"
  },
  {
    "code" : "5499",
    "display" : "NAKORO(NAKURIWAI) TK213-215"
  },
  {
    "code" : "2848",
    "display" : "NAKORO(NASEKULA) TK253254"
  },
  {
    "code" : "4615",
    "display" : "NAKORO(NASUKAMAI) TK5152"
  },
  {
    "code" : "5943",
    "display" : "NAKORO(NAULUVATU) TK8-9"
  },
  {
    "code" : "3102",
    "display" : "NAKORO(SASA) TK469"
  },
  {
    "code" : "1935",
    "display" : "NAKORO(YAV.DRAVO)"
  },
  {
    "code" : "2149",
    "display" : "NAKORO(YAV.KAI NAKORO)"
  },
  {
    "code" : "2611",
    "display" : "NAKORO(YAV.NANAMU)"
  },
  {
    "code" : "2194",
    "display" : "NAKORO(YAV.WAILEVU)"
  },
  {
    "code" : "3382",
    "display" : "NAKOROBABA"
  },
  {
    "code" : "4933",
    "display" : "NAKOROBABA"
  },
  {
    "code" : "6321",
    "display" : "NAKOROBABA (NAITUTU) TK814"
  },
  {
    "code" : "6057",
    "display" : "NAKOROBABA TK367"
  },
  {
    "code" : "4934",
    "display" : "NAKOROBABA TK733733A"
  },
  {
    "code" : "3886",
    "display" : "NAKOROBALAVU(NAKAVU) TK19-21"
  },
  {
    "code" : "3898",
    "display" : "NAKOROBALAVU(VEIVATULOA) TK34"
  },
  {
    "code" : "2110",
    "display" : "NAKOROBASAGA(YAV.SILAICOLO)"
  },
  {
    "code" : "4721",
    "display" : "NAKOROBIA"
  },
  {
    "code" : "4722",
    "display" : "NAKOROBIAU(SOWA) TK837"
  },
  {
    "code" : "467",
    "display" : "NAKORODAMU(NABUKAMA) TK171-174"
  },
  {
    "code" : "3251",
    "display" : "NAKORODUADUA TK362363"
  },
  {
    "code" : "6436",
    "display" : "NAKOROGATA"
  },
  {
    "code" : "6394",
    "display" : "NAKOROGATA (NAIBITA) TK70"
  },
  {
    "code" : "6437",
    "display" : "NAKOROGATA TK46"
  },
  {
    "code" : "5205",
    "display" : "NAKOROIBANUVE(BUKA) TK197"
  },
  {
    "code" : "1851",
    "display" : "NAKOROICAKE(NAROI) TK423424"
  },
  {
    "code" : "2834",
    "display" : "NAKOROICAKE(NASEKULA) TK276"
  },
  {
    "code" : "3275",
    "display" : "NAKOROIDUAVESI TK388"
  },
  {
    "code" : "4908",
    "display" : "NAKOROIGETI(DAUSIGA) TK800"
  },
  {
    "code" : "1643",
    "display" : "NAKOROIMUANI(YAV.NAKOROIMUANI)"
  },
  {
    "code" : "4825",
    "display" : "NAKOROIRA"
  },
  {
    "code" : "4570",
    "display" : "NAKOROIRA(LAU) TK674"
  },
  {
    "code" : "4826",
    "display" : "NAKOROIRA(YAV.NAGILOGILO)"
  },
  {
    "code" : "582",
    "display" : "NAKOROKADAVU(NAWAILEVU) TK359"
  },
  {
    "code" : "629",
    "display" : "NAKOROKADAVU(YAQAGA) TK447"
  },
  {
    "code" : "5919",
    "display" : "NAKOROKIUVA"
  },
  {
    "code" : "2569",
    "display" : "NAKOROKORO(YAV.VATUVITI)"
  },
  {
    "code" : "3523",
    "display" : "NAKOROLA TK357"
  },
  {
    "code" : "3575",
    "display" : "NAKOROLA(SEREA) TK:326327"
  },
  {
    "code" : "2386",
    "display" : "NAKOROLAILAI"
  },
  {
    "code" : "6034",
    "display" : "NAKOROLAILAI"
  },
  {
    "code" : "869",
    "display" : "NAKOROLAILAI TK145146"
  },
  {
    "code" : "6067",
    "display" : "NAKOROLAILAI TK471477"
  },
  {
    "code" : "2387",
    "display" : "NAKOROLAILAI TK786-788"
  },
  {
    "code" : "4257",
    "display" : "NAKOROLAKALAKA(NADRAU) TK78"
  },
  {
    "code" : "1983",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "3072",
    "display" : "NAKOROLEVU"
  },
  {
    "code" : "5357",
    "display" : "NAKOROLEVU TK11"
  },
  {
    "code" : "3770",
    "display" : "NAKOROLEVU TK151-153"
  },
  {
    "code" : "651",
    "display" : "NAKOROLEVU TK244244A"
  },
  {
    "code" : "4841",
    "display" : "NAKOROLEVU TK588589"
  },
  {
    "code" : "565",
    "display" : "NAKOROLEVU(DENIMANU) TK377"
  },
  {
    "code" : "3806",
    "display" : "NAKOROLEVU(VIRIA) TK110"
  },
  {
    "code" : "1056",
    "display" : "NAKOROLEVU(VUNIWAI) TK232-234"
  },
  {
    "code" : "4656",
    "display" : "NAKOROLEVU(YAV.DEWALA)"
  },
  {
    "code" : "3659",
    "display" : "NAKOROLO(NASAUVERE) TK231"
  },
  {
    "code" : "3671",
    "display" : "NAKOROLO(TOMUNA) TK227228"
  },
  {
    "code" : "1936",
    "display" : "NAKOROMACA"
  },
  {
    "code" : "3170",
    "display" : "NAKOROMATUA(NAIRUKURUKU) TK129"
  },
  {
    "code" : "2701",
    "display" : "NAKOROMATUA(TUVU) TK676677"
  },
  {
    "code" : "1644",
    "display" : "NAKOROMUANI(JIOMA) TK294296"
  },
  {
    "code" : "2235",
    "display" : "NAKORONAVANAVA"
  },
  {
    "code" : "1541",
    "display" : "NAKORONAWA(NAKORONAWA) TK332"
  },
  {
    "code" : "2343",
    "display" : "NAKORONAYALI"
  },
  {
    "code" : "3159",
    "display" : "NAKORONIBALEI TK168169"
  },
  {
    "code" : "4535",
    "display" : "NAKORONIBEKA(NAMARA) TK467"
  },
  {
    "code" : "1277",
    "display" : "NAKOROQAIVINI(NAKASA) TK502"
  },
  {
    "code" : "5617",
    "display" : "NAKOROQAQA TK521"
  },
  {
    "code" : "5625",
    "display" : "NAKOROQAQA(DAKUNI) TK546"
  },
  {
    "code" : "5630",
    "display" : "NAKOROQAQA(RUKUA) TK554"
  },
  {
    "code" : "5640",
    "display" : "NAKOROQAQA(SULIYAGA) TK550"
  },
  {
    "code" : "2876",
    "display" : "NAKOROQAQA(VUNIMOLI) TK436B"
  },
  {
    "code" : "2975",
    "display" : "NAKOROQARA(YAV.NAKOROQARA)"
  },
  {
    "code" : "5220",
    "display" : "NAKOROQELE(YAV.NAKOROQELE)"
  },
  {
    "code" : "3583",
    "display" : "NAKOROQIQI"
  },
  {
    "code" : "5011",
    "display" : "NAKOROSAGA(YAV.NAKOROTUBU)"
  },
  {
    "code" : "4307",
    "display" : "NAKOROSAGO"
  },
  {
    "code" : "4922",
    "display" : "NAKOROSAGO(LABA) TK770"
  },
  {
    "code" : "4968",
    "display" : "NAKOROSAGO(NAMARAI) TK970"
  },
  {
    "code" : "5012",
    "display" : "NAKOROSAGO(VATURUA)TK1013-1015"
  },
  {
    "code" : "5013",
    "display" : "NAKOROSAGO(YAV.NAKOROTUBU)"
  },
  {
    "code" : "3335",
    "display" : "NAKOROSAITAVA(WAISA) TK:197"
  },
  {
    "code" : "4628",
    "display" : "NAKOROSEA(NUBUMAKITA) TK7677"
  },
  {
    "code" : "4216",
    "display" : "NAKOROSOI(WALA) TK 133134"
  },
  {
    "code" : "3825",
    "display" : "NAKOROSULI"
  },
  {
    "code" : "5014",
    "display" : "NAKOROSUVI(VEREVERE) TK1012"
  },
  {
    "code" : "4943",
    "display" : "NAKOROTABANIVAU TK 755756"
  },
  {
    "code" : "4806",
    "display" : "NAKOROTABU TK 10221023"
  },
  {
    "code" : "4705",
    "display" : "NAKOROTABU TK845845A"
  },
  {
    "code" : "5104",
    "display" : "NAKOROTALA(BURELEVU)365366"
  },
  {
    "code" : "813",
    "display" : "NAKOROTIKI(DARIA) TK154"
  },
  {
    "code" : "827",
    "display" : "NAKOROTIKI(DARIA) TK7879"
  },
  {
    "code" : "4723",
    "display" : "NAKOROTO(SOWA) TK836"
  },
  {
    "code" : "4919",
    "display" : "NAKOROTUBU"
  },
  {
    "code" : "4666",
    "display" : "NAKOROTUBU(NABUKADRA) TK946"
  },
  {
    "code" : "4501",
    "display" : "NAKOROTUBU(NAUSORI) TK626"
  },
  {
    "code" : "4920",
    "display" : "NAKOROTUBU(RARANIVULI) TK749"
  },
  {
    "code" : "4809",
    "display" : "NAKOROTUBU(YAV.NAWAQA)"
  },
  {
    "code" : "1371",
    "display" : "NAKOROTUWA"
  },
  {
    "code" : "1372",
    "display" : "NAKOROTUWA(NAYARAILAGI) TK21B"
  },
  {
    "code" : "1351",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "3616",
    "display" : "NAKOROVATU"
  },
  {
    "code" : "3666",
    "display" : "NAKOROVATU TK249250"
  },
  {
    "code" : "3264",
    "display" : "NAKOROVATU TK430431"
  },
  {
    "code" : "2707",
    "display" : "NAKOROVATU(NABAVATU) TK694695"
  },
  {
    "code" : "4636",
    "display" : "NAKOROVATU(NULULAU)  TK8283"
  },
  {
    "code" : "2744",
    "display" : "NAKOROVATU(VUNISEA) TK711"
  },
  {
    "code" : "3276",
    "display" : "NAKOROVATU(WAIBALAVU) TK383"
  },
  {
    "code" : "5441",
    "display" : "NAKOROVATU(WAISALULU)TK333-335"
  },
  {
    "code" : "5108",
    "display" : "NAKOROVERE(NABALABALA)TK376"
  },
  {
    "code" : "4753",
    "display" : "NAKOROVIA(MATAINANANU) TK894"
  },
  {
    "code" : "4724",
    "display" : "NAKOROVIA(SOWA) TK850"
  },
  {
    "code" : "2857",
    "display" : "NAKOROVOCIA"
  },
  {
    "code" : "2553",
    "display" : "NAKOROVOU"
  },
  {
    "code" : "3208",
    "display" : "NAKOROVOU TK23"
  },
  {
    "code" : "2554",
    "display" : "NAKOROVOU TK530-533"
  },
  {
    "code" : "6296",
    "display" : "NAKOROVOU TK750-752"
  },
  {
    "code" : "963",
    "display" : "NAKOROVOU TK807808810"
  },
  {
    "code" : "1560",
    "display" : "NAKOROVOU(BULIYA) TK491492"
  },
  {
    "code" : "6328",
    "display" : "NAKOROVOU(DRAVUNI) TK912-914"
  },
  {
    "code" : "947",
    "display" : "NAKOROVOU(KOROCAU) TK857"
  },
  {
    "code" : "2468",
    "display" : "NAKOROVOU(NACAVANADI)TK919920"
  },
  {
    "code" : "1262",
    "display" : "NAKOROVOU(NAKASA) TK498499"
  },
  {
    "code" : "6350",
    "display" : "NAKOROVOU(NATOBUNIQIO) TK1060"
  },
  {
    "code" : "4545",
    "display" : "NAKOROVUASE"
  },
  {
    "code" : "4546",
    "display" : "NAKOROVUASE TK457457A"
  },
  {
    "code" : "1201",
    "display" : "NAKOROVURUA TK993994"
  },
  {
    "code" : "3674",
    "display" : "NAKOROVUSO TK268269"
  },
  {
    "code" : "742",
    "display" : "NAKOROWAI"
  },
  {
    "code" : "3242",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "3405",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "3652",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "5821",
    "display" : "NAKOROWAIWAI"
  },
  {
    "code" : "3928",
    "display" : "NAKOROWAIWAI TK116117"
  },
  {
    "code" : "3165",
    "display" : "NAKOROWAIWAI TK131"
  },
  {
    "code" : "1068",
    "display" : "NAKOROWAIWAI(NAGIGI) TK618"
  },
  {
    "code" : "121",
    "display" : "NAKOROWAIWAI(NASIVIKOSO) TK8"
  },
  {
    "code" : "792",
    "display" : "NAKOROWAIWAI(WAISA) TK14"
  },
  {
    "code" : "1630",
    "display" : "NAKOROWAIWAI(YAKITA) TK9899"
  },
  {
    "code" : "1069",
    "display" : "NAKOROWAIWAI(YAV.SORAKI)"
  },
  {
    "code" : "3171",
    "display" : "NAKOROWAQA TK127"
  },
  {
    "code" : "5126",
    "display" : "NAKOROWATALOA(YAV.NAWAQALIVA)"
  },
  {
    "code" : "1283",
    "display" : "NAKOSO(VUADOMO) TK527528"
  },
  {
    "code" : "5948",
    "display" : "NAKOVE (MUANA) TK:3"
  },
  {
    "code" : "3714",
    "display" : "NAKOVESA"
  },
  {
    "code" : "4706",
    "display" : "NAKOVESA TK856856A"
  },
  {
    "code" : "3149",
    "display" : "NAKOVUTE"
  },
  {
    "code" : "176",
    "display" : "NAKOYO"
  },
  {
    "code" : "5388",
    "display" : "NAKUA"
  },
  {
    "code" : "3617",
    "display" : "NAKUA TK463464"
  },
  {
    "code" : "4929",
    "display" : "NAKUAILAVA(BALEKINAGA) 803-806"
  },
  {
    "code" : "4935",
    "display" : "NAKUAILAVA(YAV.NAKUAILAVA)"
  },
  {
    "code" : "3458",
    "display" : "NAKUAVI TK299"
  },
  {
    "code" : "3539",
    "display" : "NAKUAVI(NAVUREVURE) TK294"
  },
  {
    "code" : "1416",
    "display" : "NAKUBALEVU(GALOA) TK634-636"
  },
  {
    "code" : "6497",
    "display" : "NAKUBU"
  },
  {
    "code" : "3987",
    "display" : "NAKUBU(NAMADA) TK295-297"
  },
  {
    "code" : "4274",
    "display" : "NAKUBULEVU(RAIWAQA) TK184185"
  },
  {
    "code" : "1474",
    "display" : "NAKUBURAVI(SOLOVOLA) TK145-147"
  },
  {
    "code" : "5478",
    "display" : "NAKUCUIWASA(NABUDRAU)TK190-192"
  },
  {
    "code" : "5417",
    "display" : "NAKUCUIWASE"
  },
  {
    "code" : "5858",
    "display" : "NAKUITA"
  },
  {
    "code" : "5762",
    "display" : "NAKUITA(WAICOKA) TK1159-1161"
  },
  {
    "code" : "2794",
    "display" : "NAKUKA(DREKETILAILAI) TK358"
  },
  {
    "code" : "5715",
    "display" : "NAKULA(CAUTATA) TK1186-1188"
  },
  {
    "code" : "3132",
    "display" : "NAKULA(NACEREYAGA) TK541"
  },
  {
    "code" : "831",
    "display" : "NAKULA(NADUA) TK132133"
  },
  {
    "code" : "5137",
    "display" : "NAKULA(NAILAWA) TK243244"
  },
  {
    "code" : "3502",
    "display" : "NAKULASA (DELAILASAKAU) TK:326"
  },
  {
    "code" : "3277",
    "display" : "NAKULASA(WAIBALAVU) TK389"
  },
  {
    "code" : "374",
    "display" : "NAKURAKURA"
  },
  {
    "code" : "395",
    "display" : "NAKURAKURA"
  },
  {
    "code" : "4080",
    "display" : "NAKURASIGA"
  },
  {
    "code" : "4194",
    "display" : "NAKURUKILAGI(BOUWAQA)TK446-447"
  },
  {
    "code" : "6431",
    "display" : "NAKURUKURU"
  },
  {
    "code" : "5564",
    "display" : "NAKURUKURU(LAMI) TK592593"
  },
  {
    "code" : "3512",
    "display" : "NAKURUKURU(NASIROTU)"
  },
  {
    "code" : "3915",
    "display" : "NAKURUKURUVAKATINI TK110-112"
  },
  {
    "code" : "3679",
    "display" : "NAKURUKURUVAKATINI TK217217A"
  },
  {
    "code" : "3663",
    "display" : "NAKURUKURUVAKATINI TK229"
  },
  {
    "code" : "3932",
    "display" : "NAKURUKURUVAKATINI TK235236"
  },
  {
    "code" : "5422",
    "display" : "NAKURUKURUVAKATINI TK347"
  },
  {
    "code" : "5290",
    "display" : "NAKURUVERAU TK406-408"
  },
  {
    "code" : "388",
    "display" : "NAKURUYAWA"
  },
  {
    "code" : "4052",
    "display" : "NAKUSA"
  },
  {
    "code" : "2803",
    "display" : "NAKUSIMA"
  },
  {
    "code" : "3513",
    "display" : "NAKUTA (NASIROTU) TK288"
  },
  {
    "code" : "3593",
    "display" : "NAKUTA TK346"
  },
  {
    "code" : "2322",
    "display" : "NAKUTAIRERE TK756757"
  },
  {
    "code" : "5842",
    "display" : "NAKUVUISIGA TK195"
  },
  {
    "code" : "3463",
    "display" : "NAKUVUKUVU"
  },
  {
    "code" : "3464",
    "display" : "NAKUVUKUVU TK329"
  },
  {
    "code" : "6023",
    "display" : "NAKUWATI"
  },
  {
    "code" : "1185",
    "display" : "NAKUWATI(BUCALEVU) TK139140"
  },
  {
    "code" : "5119",
    "display" : "NAKUWEKA(BURELEVU) TK384"
  },
  {
    "code" : "5066",
    "display" : "NALA(YAV.TOKINEKE)"
  },
  {
    "code" : "1654",
    "display" : "NALAGA(KADAVU) TK319-321"
  },
  {
    "code" : "238",
    "display" : "NALAGI"
  },
  {
    "code" : "459",
    "display" : "NALAGI"
  },
  {
    "code" : "872",
    "display" : "NALAGI(CAVAGA) TK216"
  },
  {
    "code" : "902",
    "display" : "NALAGI(NASAWANA) EXT TK187"
  },
  {
    "code" : "883",
    "display" : "NALAGI(NAWAIDO) TK206207"
  },
  {
    "code" : "6024",
    "display" : "NALAKAUCOVU TK512513"
  },
  {
    "code" : "1566",
    "display" : "NALAKE(NABOUWALU) TK465-468"
  },
  {
    "code" : "1500",
    "display" : "NALAKE(NAMARA) TK197198"
  },
  {
    "code" : "706",
    "display" : "NALAKE(NARUWAI) TK305-308"
  },
  {
    "code" : "2640",
    "display" : "NALALAU(NABOUONO) TK661"
  },
  {
    "code" : "1352",
    "display" : "NALALO"
  },
  {
    "code" : "854",
    "display" : "NALALO"
  },
  {
    "code" : "855",
    "display" : "NALALO(DARIA) TK94"
  },
  {
    "code" : "688",
    "display" : "NALALO(NAGADOA) TK289"
  },
  {
    "code" : "1317",
    "display" : "NALASE"
  },
  {
    "code" : "3821",
    "display" : "NALATAU(NABAITAVO) TK4950"
  },
  {
    "code" : "301",
    "display" : "NALAU"
  },
  {
    "code" : "4480",
    "display" : "NALAUBU"
  },
  {
    "code" : "4481",
    "display" : "NALAUBU(MATAWAILEVU) TK608"
  },
  {
    "code" : "5817",
    "display" : "NALAUCI TK256"
  },
  {
    "code" : "5512",
    "display" : "NALAUWA(NAROCAKE) TK290291"
  },
  {
    "code" : "1248",
    "display" : "NALAWA(SUENI) TK1011-1013"
  },
  {
    "code" : "4490",
    "display" : "NALAWE(MATAIWAILEVU) TK610611"
  },
  {
    "code" : "4571",
    "display" : "NALEBA"
  },
  {
    "code" : "743",
    "display" : "NALEBA(KIOBO) TK89"
  },
  {
    "code" : "793",
    "display" : "NALEBA(WAISA) TK13"
  },
  {
    "code" : "3399",
    "display" : "NALECA(EXTINCT) TK172"
  },
  {
    "code" : "6048",
    "display" : "NALECAVA (DRAUBUTA) TK463464"
  },
  {
    "code" : "3139",
    "display" : "NALELE-TK770-772"
  },
  {
    "code" : "6477",
    "display" : "NALESA (BURENITU) TK99100"
  },
  {
    "code" : "4925",
    "display" : "NALESIA(LABA) TK785786"
  },
  {
    "code" : "4667",
    "display" : "NALESIA(YAV.NAVUANISAQIWA)"
  },
  {
    "code" : "4989",
    "display" : "NALESIA(YAV.NAVUNISAQIWA)"
  },
  {
    "code" : "2814",
    "display" : "NALEVA(EXTINCT) TK459-461"
  },
  {
    "code" : "1607",
    "display" : "NALEVA(NASAU) TK5051"
  },
  {
    "code" : "212",
    "display" : "NALEVAKA"
  },
  {
    "code" : "5879",
    "display" : "NALEVUKA"
  },
  {
    "code" : "486",
    "display" : "NALEVUKAYA TK137138"
  },
  {
    "code" : "5770",
    "display" : "NALEWADINA TK10111012"
  },
  {
    "code" : "5743",
    "display" : "NALEWADINA(OVEYA) TK1175"
  },
  {
    "code" : "1345",
    "display" : "NALEWAI"
  },
  {
    "code" : "3686",
    "display" : "NALEYA(MATAIWAILEVU) TK251252"
  },
  {
    "code" : "4629",
    "display" : "NALIA(NUBUMAKITA) TK73"
  },
  {
    "code" : "4068",
    "display" : "NALIKU"
  },
  {
    "code" : "2517",
    "display" : "NALIKUWAI(YAV.NASAU)"
  },
  {
    "code" : "6077",
    "display" : "NALILO(VANUALEVU) TK479"
  },
  {
    "code" : "472",
    "display" : "NALIMAI(TAMUSUA) TK120-122"
  },
  {
    "code" : "4197",
    "display" : "NALIMOULEVU(EKUBU) TK426-431"
  },
  {
    "code" : "5932",
    "display" : "NALIU(YAV.QALISAU)"
  },
  {
    "code" : "1678",
    "display" : "NALIVALIVA(SOSO) TK220-223"
  },
  {
    "code" : "3309",
    "display" : "NALIWA TK205206"
  },
  {
    "code" : "2659",
    "display" : "NALIWALIWA(NAKALOU) TK665-667"
  },
  {
    "code" : "5211",
    "display" : "NALIWANI"
  },
  {
    "code" : "6388",
    "display" : "NALIWANI"
  },
  {
    "code" : "4082",
    "display" : "NALOLO"
  },
  {
    "code" : "5986",
    "display" : "NALOTA TK86"
  },
  {
    "code" : "6161",
    "display" : "NALOTA(NASINU) TK:616617"
  },
  {
    "code" : "277",
    "display" : "NALOTAWA"
  },
  {
    "code" : "4279",
    "display" : "NALOTAWA TK 141142"
  },
  {
    "code" : "3936",
    "display" : "NALOTORO(NAVUEVU) TK 57"
  },
  {
    "code" : "2098",
    "display" : "NALOTU"
  },
  {
    "code" : "2483",
    "display" : "NALOTU"
  },
  {
    "code" : "1018",
    "display" : "NALOTU(NAVETAU) TK282-284"
  },
  {
    "code" : "2484",
    "display" : "NALOTU(VANUASO) TK883884"
  },
  {
    "code" : "2582",
    "display" : "NALOVATU(TUATUA) TK:541543"
  },
  {
    "code" : "2446",
    "display" : "NALOVO"
  },
  {
    "code" : "787",
    "display" : "NALOVO(RAVIRAVI) TK38"
  },
  {
    "code" : "2430",
    "display" : "NALOVO(VIONE) TK863863A"
  },
  {
    "code" : "2485",
    "display" : "NALOVO(YAV.NAMEKETI)"
  },
  {
    "code" : "2505",
    "display" : "NALOVOTU(YAV.LOTO)"
  },
  {
    "code" : "2000",
    "display" : "NALOWAVINI"
  },
  {
    "code" : "217",
    "display" : "NALUBATI"
  },
  {
    "code" : "2373",
    "display" : "NALUKUTA"
  },
  {
    "code" : "2057",
    "display" : "NALULU"
  },
  {
    "code" : "2894",
    "display" : "NALULU"
  },
  {
    "code" : "648",
    "display" : "NALULU (AILEYA) TK387"
  },
  {
    "code" : "566",
    "display" : "NALULU(DENIMANU) TK378"
  },
  {
    "code" : "652",
    "display" : "NALULU(NABOUWALU) TK248B248C"
  },
  {
    "code" : "677",
    "display" : "NALULU(NAMOTIA) TK257257A"
  },
  {
    "code" : "649",
    "display" : "NALULU(NAVIQIRI) TK382"
  },
  {
    "code" : "678",
    "display" : "NALULU(WAIRIKI) TK255255A"
  },
  {
    "code" : "5975",
    "display" : "NALUNA TK40"
  },
  {
    "code" : "1321",
    "display" : "NALUTU(DAWARA) TK83"
  },
  {
    "code" : "3093",
    "display" : "NALUTU(KOROVULI)TK 503504"
  },
  {
    "code" : "2708",
    "display" : "NALUTU(NABAVATU) TK698"
  },
  {
    "code" : "2653",
    "display" : "NALUTU(NADURI) TK576"
  },
  {
    "code" : "639",
    "display" : "NALUTU(NAVIQIRI) TK 389"
  },
  {
    "code" : "6187",
    "display" : "NALUTUNIQELE(NAMENA) TK:661"
  },
  {
    "code" : "4167",
    "display" : "NALUTUQELE(TOGAVERE) TK314-317"
  },
  {
    "code" : "2084",
    "display" : "NALUTUVAKATINI(YAV.VIRO)"
  },
  {
    "code" : "2042",
    "display" : "NALUVENIMATE"
  },
  {
    "code" : "223",
    "display" : "NALUYA"
  },
  {
    "code" : "5191",
    "display" : "NAMACAGA(NAYAULEVU)TK279280"
  },
  {
    "code" : "101",
    "display" : "NAMACUKU"
  },
  {
    "code" : "30",
    "display" : "NAMACUKU"
  },
  {
    "code" : "43",
    "display" : "NAMACUKU"
  },
  {
    "code" : "38",
    "display" : "NAMACUKU TK548-583643644672"
  },
  {
    "code" : "4575",
    "display" : "NAMACUKU(LAU) TK675675A"
  },
  {
    "code" : "127",
    "display" : "NAMACUKU(NATABALEI) TK67"
  },
  {
    "code" : "1377",
    "display" : "NAMADIGI"
  },
  {
    "code" : "5037",
    "display" : "NAMADRA(BAROTU) CSA TK514 EXT"
  },
  {
    "code" : "658",
    "display" : "NAMADRA(NABOUWALU) TK253253A"
  },
  {
    "code" : "4386",
    "display" : "NAMAKITA(NADRAUNIIVI)TK42"
  },
  {
    "code" : "1024",
    "display" : "NAMAKO"
  },
  {
    "code" : "5892",
    "display" : "NAMAKO"
  },
  {
    "code" : "5557",
    "display" : "NAMAKO TK583"
  },
  {
    "code" : "3079",
    "display" : "NAMAKO(TABIA) TK526-529"
  },
  {
    "code" : "3005",
    "display" : "NAMAKO(VITINA) TK813-815"
  },
  {
    "code" : "1039",
    "display" : "NAMALA(NAVETAU) TK290292"
  },
  {
    "code" : "3985",
    "display" : "NAMALESE(KOROTOGO) TK 207"
  },
  {
    "code" : "2349",
    "display" : "NAMALI"
  },
  {
    "code" : "2944",
    "display" : "NAMALUMU"
  },
  {
    "code" : "1776",
    "display" : "NAMAMA(LOMAJI) TK312-314"
  },
  {
    "code" : "2663",
    "display" : "NAMAMA(NAMAMA) TK582-584"
  },
  {
    "code" : "5805",
    "display" : "NAMANAKILAGI TK270"
  },
  {
    "code" : "5789",
    "display" : "NAMANAKILAGI(LOGANI) TK264"
  },
  {
    "code" : "6119",
    "display" : "NAMAQOSA TK160161"
  },
  {
    "code" : "208",
    "display" : "NAMARA"
  },
  {
    "code" : "218",
    "display" : "NAMARA"
  },
  {
    "code" : "257",
    "display" : "NAMARA"
  },
  {
    "code" : "3728",
    "display" : "NAMARA"
  },
  {
    "code" : "5976",
    "display" : "NAMARA TK4445"
  },
  {
    "code" : "4697",
    "display" : "NAMARA(BALEKINAGA) TK842842A"
  },
  {
    "code" : "6051",
    "display" : "NAMARA(LOMAINASAU) TK379380"
  },
  {
    "code" : "1600",
    "display" : "NAMARA(LOMAJI) TK25-27"
  },
  {
    "code" : "5493",
    "display" : "NAMARA(NACURU) TK229230"
  },
  {
    "code" : "6025",
    "display" : "NAMARA(NAIVAKACAU) TK510510A"
  },
  {
    "code" : "4773",
    "display" : "NAMARA(NAIVOCO) TK887"
  },
  {
    "code" : "3868",
    "display" : "NAMARA(NAVUNIBUA) TK59-62"
  },
  {
    "code" : "6173",
    "display" : "NAMARA(VOROVORO) TK625-628"
  },
  {
    "code" : "1869",
    "display" : "NAMARAI(CIKOBIA)TK78"
  },
  {
    "code" : "6157",
    "display" : "NAMARALEVU TK585-587"
  },
  {
    "code" : "4657",
    "display" : "NAMARALEVU(NABUKADRA) TK937"
  },
  {
    "code" : "4261",
    "display" : "NAMARAMA(NUBUTAUTAU) TK 16"
  },
  {
    "code" : "3702",
    "display" : "NAMARAMANIKALAVO TK:122123"
  },
  {
    "code" : "3310",
    "display" : "NAMARANIBALEI(VUISIGA) TK209"
  },
  {
    "code" : "6493",
    "display" : "NAMARANIUCA"
  },
  {
    "code" : "1583",
    "display" : "NAMARATA(DAVIQELE) TK56"
  },
  {
    "code" : "4195",
    "display" : "NAMARAVU(BOUWAQA) TK450"
  },
  {
    "code" : "2877",
    "display" : "NAMARU"
  },
  {
    "code" : "2819",
    "display" : "NAMARU(VUNIMOLI) TK436I"
  },
  {
    "code" : "4424",
    "display" : "NAMASAGA"
  },
  {
    "code" : "5048",
    "display" : "NAMASAGA(YAV.BUA)"
  },
  {
    "code" : "5274",
    "display" : "NAMASASA (VATUKACEVACEVA)TK155"
  },
  {
    "code" : "2307",
    "display" : "NAMASI"
  },
  {
    "code" : "3524",
    "display" : "NAMASI"
  },
  {
    "code" : "5904",
    "display" : "NAMASI"
  },
  {
    "code" : "3525",
    "display" : "NAMASI TK360"
  },
  {
    "code" : "3839",
    "display" : "NAMASI TK90"
  },
  {
    "code" : "1902",
    "display" : "NAMASI(LEVUKANA) TK25"
  },
  {
    "code" : "1457",
    "display" : "NAMASI(MOKOISA) TK152153"
  },
  {
    "code" : "3087",
    "display" : "NAMASI(NAMAKOMAKO) TK491"
  },
  {
    "code" : "2815",
    "display" : "NAMASI(NUBUNIKAVULA) TK462"
  },
  {
    "code" : "3946",
    "display" : "NAMASI(RUKURUKULEVU) TK5960"
  },
  {
    "code" : "2976",
    "display" : "NAMASI(YAV. NAMASI)"
  },
  {
    "code" : "4602",
    "display" : "NAMASIMASI TK678679"
  },
  {
    "code" : "1186",
    "display" : "NAMASUSU(BUCALEVU) TK145"
  },
  {
    "code" : "1286",
    "display" : "NAMASUSU(NAVATUKAWA) TK522523"
  },
  {
    "code" : "2977",
    "display" : "NAMASUSU(YAV.WAINIQEVU)"
  },
  {
    "code" : "6406",
    "display" : "NAMASUTULAGI (NAIBITA) TK68"
  },
  {
    "code" : "2697",
    "display" : "NAMATA"
  },
  {
    "code" : "5822",
    "display" : "NAMATA"
  },
  {
    "code" : "2195",
    "display" : "NAMATA TK210211"
  },
  {
    "code" : "2085",
    "display" : "NAMATA(YAV.NAKIAVATU)"
  },
  {
    "code" : "6452",
    "display" : "NAMATABALEI(NAVEICOVATU)TK839"
  },
  {
    "code" : "6523",
    "display" : "NAMATADORA"
  },
  {
    "code" : "4936",
    "display" : "NAMATAGAI(RARANIVULI)TK729-731"
  },
  {
    "code" : "35",
    "display" : "NAMATAKORIRI"
  },
  {
    "code" : "1162",
    "display" : "NAMATALOA(VUSASIVO) TK326327"
  },
  {
    "code" : "3576",
    "display" : "NAMATANICIRICIRI TK328329"
  },
  {
    "code" : "3321",
    "display" : "NAMATANIMOTO TK212"
  },
  {
    "code" : "3447",
    "display" : "NAMATANIQAVI TK327"
  },
  {
    "code" : "3687",
    "display" : "NAMATANITUBA(REWASAU) TK9798"
  },
  {
    "code" : "3477",
    "display" : "NAMATANIVERE"
  },
  {
    "code" : "6188",
    "display" : "NAMATANIVUGA TK657-659"
  },
  {
    "code" : "3564",
    "display" : "NAMATASIVARO"
  },
  {
    "code" : "5726",
    "display" : "NAMATAUDAMU(KIUVA) TK1243-1245"
  },
  {
    "code" : "1146",
    "display" : "NAMATAVU TK397398"
  },
  {
    "code" : "3245",
    "display" : "NAMATAVURAI TK382"
  },
  {
    "code" : "543",
    "display" : "NAMATOKA(YAKANI) TK181"
  },
  {
    "code" : "366",
    "display" : "NAMATUA"
  },
  {
    "code" : "4186",
    "display" : "NAMATUA(YANUYA) TK407"
  },
  {
    "code" : "4827",
    "display" : "NAMAVA"
  },
  {
    "code" : "5198",
    "display" : "NAMAVA(NAYAULEVU) TK296"
  },
  {
    "code" : "4828",
    "display" : "NAMAVA(YAV.SAIVOU)"
  },
  {
    "code" : "4469",
    "display" : "NAMAYA(BURENITU) TK645"
  },
  {
    "code" : "4470",
    "display" : "NAMAYA(YAV.VITI)"
  },
  {
    "code" : "4640",
    "display" : "NAME(VANUAKULA) TK41"
  },
  {
    "code" : "1042",
    "display" : "NAMEDRO(RAURIKO) TK266267"
  },
  {
    "code" : "1831",
    "display" : "NAMENA(NAKABATI) TK714-716"
  },
  {
    "code" : "2388",
    "display" : "NAMENA(YAV.MATUKU)"
  },
  {
    "code" : "6039",
    "display" : "NAMEREMERE(NADRAUBUT)TK452-454"
  },
  {
    "code" : "6412",
    "display" : "NAMILO(NAILEGA) TK63"
  },
  {
    "code" : "2350",
    "display" : "NAMIRA"
  },
  {
    "code" : "6358",
    "display" : "NAMIRIMIRI TK10721073"
  },
  {
    "code" : "3478",
    "display" : "NAMISIMISI"
  },
  {
    "code" : "6447",
    "display" : "NAMOA(NASAU) TK833"
  },
  {
    "code" : "1958",
    "display" : "NAMOALA"
  },
  {
    "code" : "247",
    "display" : "NAMOCEMOCE"
  },
  {
    "code" : "3316",
    "display" : "NAMOKA(VUISIGA) TK216"
  },
  {
    "code" : "140",
    "display" : "NAMOKO"
  },
  {
    "code" : "4793",
    "display" : "NAMOLAU(WAITURUTURU) TK1030"
  },
  {
    "code" : "3130",
    "display" : "NAMOLEVU(NATUA) TK558"
  },
  {
    "code" : "1271",
    "display" : "NAMOLI(URATA) TK536537"
  },
  {
    "code" : "4728",
    "display" : "NAMOLIBALE(SOWA) TK814815"
  },
  {
    "code" : "2820",
    "display" : "NAMOLIICAKE(KOROWIRI) TK431"
  },
  {
    "code" : "4520",
    "display" : "NAMOLILAULAU"
  },
  {
    "code" : "4210",
    "display" : "NAMOLILEVU(KEASI) TK 108109"
  },
  {
    "code" : "2626",
    "display" : "NAMOLISAWANA TK621-624"
  },
  {
    "code" : "5885",
    "display" : "NAMOMO TK354354B"
  },
  {
    "code" : "5989",
    "display" : "NAMOMORAKA (BURETA) TK504"
  },
  {
    "code" : "336",
    "display" : "NAMORITI(NAGATAGATA) TK144-150"
  },
  {
    "code" : "3624",
    "display" : "NAMOSI(SAUMAKIA) TK470"
  },
  {
    "code" : "6498",
    "display" : "NAMOTO TK101102"
  },
  {
    "code" : "3227",
    "display" : "NAMOTO(NUBUMAKITA) TK:426427"
  },
  {
    "code" : "4578",
    "display" : "NAMOTOI"
  },
  {
    "code" : "3219",
    "display" : "NAMOTOIBANI"
  },
  {
    "code" : "6380",
    "display" : "NAMOTOISUI TK13021303"
  },
  {
    "code" : "5513",
    "display" : "NAMOTU(NAROCAKE) TK296297"
  },
  {
    "code" : "2286",
    "display" : "NAMOTU(SAVUNA) TK342344"
  },
  {
    "code" : "1263",
    "display" : "NAMOUMOU(NAKASA) TK500501"
  },
  {
    "code" : "3233",
    "display" : "NAMUAKIVEI TK432432A"
  },
  {
    "code" : "3826",
    "display" : "NAMUANA TK72"
  },
  {
    "code" : "6277",
    "display" : "NAMUANA(BURERUA) TK784785"
  },
  {
    "code" : "1428",
    "display" : "NAMUANA(NAMUANA) TK589590"
  },
  {
    "code" : "5125",
    "display" : "NAMUANA(YAV.KOROLEVU)"
  },
  {
    "code" : "6517",
    "display" : "NAMUANADUA"
  },
  {
    "code" : "1048",
    "display" : "NAMUANI(SAQANI) TK229229A"
  },
  {
    "code" : "4364",
    "display" : "NAMUATABU(YAV.NAVUDRAU)"
  },
  {
    "code" : "2583",
    "display" : "NAMULOMULO(YAV.WAICA)"
  },
  {
    "code" : "2018",
    "display" : "NAMUMUSARA"
  },
  {
    "code" : "1373",
    "display" : "NAMUNAWAI(NAYARAILAGI) TK20"
  },
  {
    "code" : "6389",
    "display" : "NAMURE"
  },
  {
    "code" : "2712",
    "display" : "NAMURIKEI(NABAVATU) TK691692"
  },
  {
    "code" : "5253",
    "display" : "NANIMA(YAV.NAVUAVUA)"
  },
  {
    "code" : "4447",
    "display" : "NANINOTU(VUNITOGOLOA) TK31"
  },
  {
    "code" : "975",
    "display" : "NANITI(YACATA) TK886887"
  },
  {
    "code" : "2236",
    "display" : "NANIU"
  },
  {
    "code" : "3075",
    "display" : "NANIU"
  },
  {
    "code" : "5358",
    "display" : "NANIU TK10104"
  },
  {
    "code" : "1147",
    "display" : "NANIU(DREKENIWAI) TK418"
  },
  {
    "code" : "6480",
    "display" : "NANIUKALOU TK88"
  },
  {
    "code" : "3278",
    "display" : "NANIUSA TK387"
  },
  {
    "code" : "3268",
    "display" : "NANIUTU TK398399"
  },
  {
    "code" : "3479",
    "display" : "NANOKONOKO"
  },
  {
    "code" : "5522",
    "display" : "NANOKONOKO(TACI) TK198-201"
  },
  {
    "code" : "4623",
    "display" : "NANOKONOKO(VANUAKULA) TK6566"
  },
  {
    "code" : "270",
    "display" : "NANUKU"
  },
  {
    "code" : "2804",
    "display" : "NANUKU"
  },
  {
    "code" : "3514",
    "display" : "NANUKU"
  },
  {
    "code" : "400",
    "display" : "NANUKU"
  },
  {
    "code" : "3515",
    "display" : "NANUKU(NASIROTU) TK:289"
  },
  {
    "code" : "2770",
    "display" : "NANUKU(VESI) TK219"
  },
  {
    "code" : "2302",
    "display" : "NANUKUICAKE TK834-836"
  },
  {
    "code" : "2506",
    "display" : "NANUKUIRA TK561563"
  },
  {
    "code" : "1706",
    "display" : "NANUKUIRA(LEVUKA) TK1243"
  },
  {
    "code" : "2237",
    "display" : "NANUKUSARA(TAI) TK272-274"
  },
  {
    "code" : "3467",
    "display" : "NANUQA"
  },
  {
    "code" : "4707",
    "display" : "NANUQA(NAKOROWAIWAI) TK855"
  },
  {
    "code" : "4567",
    "display" : "NAO(LAU) TK689690"
  },
  {
    "code" : "171",
    "display" : "NAOBEKA"
  },
  {
    "code" : "1431",
    "display" : "NAOCOBA(NATUMUA) TK626-628"
  },
  {
    "code" : "4341",
    "display" : "NAOCOBAU(YAV.NACOLO)"
  },
  {
    "code" : "823",
    "display" : "NAOCOBOKOLA(DARIA) TK159"
  },
  {
    "code" : "5426",
    "display" : "NAOCODOGO(MUANAIRA) TK348-352"
  },
  {
    "code" : "6129",
    "display" : "NAOCODOGO(VUTIA)"
  },
  {
    "code" : "3459",
    "display" : "NAOCOKAVIKA TK302"
  },
  {
    "code" : "3526",
    "display" : "NAOCOKAVIKA TK361"
  },
  {
    "code" : "3871",
    "display" : "NAOCOKAVIKA(WAIVAKA) TK74-76"
  },
  {
    "code" : "3390",
    "display" : "NAOCOKAVIKA(YAV.NADAKUNI)"
  },
  {
    "code" : "2354",
    "display" : "NAOCOMATANA"
  },
  {
    "code" : "3740",
    "display" : "NAOCOQIO"
  },
  {
    "code" : "2442",
    "display" : "NAOCOQOLO TK931932"
  },
  {
    "code" : "4141",
    "display" : "NAOCOSOU(YAVULO) TK 11-13"
  },
  {
    "code" : "4253",
    "display" : "NAOCOTABUA(NAMOLI) TK4949A"
  },
  {
    "code" : "4258",
    "display" : "NAOCOTURAGA(NADRAU) TK11"
  },
  {
    "code" : "3326",
    "display" : "NAOCOVASILI TK204D"
  },
  {
    "code" : "6125",
    "display" : "NAOCOVONU TK147148"
  },
  {
    "code" : "5423",
    "display" : "NAOCOVONU TK344-346"
  },
  {
    "code" : "2747",
    "display" : "NAOCOVONU(LIGAULEVU) TK205"
  },
  {
    "code" : "5843",
    "display" : "NAOCOVONU(NADALI) TK190"
  },
  {
    "code" : "3019",
    "display" : "NAOCOVONU(NUKUSA) TK755-758"
  },
  {
    "code" : "2991",
    "display" : "NAOCOWAI(WAILEVU) TK23"
  },
  {
    "code" : "2884",
    "display" : "NAODAMU TK328329"
  },
  {
    "code" : "2480",
    "display" : "NAOKA"
  },
  {
    "code" : "2433",
    "display" : "NAOLUTU(VIONE) TK866866A"
  },
  {
    "code" : "6184",
    "display" : "NAOMISI(LUVUNAVUAKA) TK692693"
  },
  {
    "code" : "6417",
    "display" : "NAOO"
  },
  {
    "code" : "3327",
    "display" : "NAOOVASILI"
  },
  {
    "code" : "3779",
    "display" : "NAOSONISIGA TK147148"
  },
  {
    "code" : "5269",
    "display" : "NAOSOROI(YAV.NAROKO)"
  },
  {
    "code" : "3654",
    "display" : "NAOTE"
  },
  {
    "code" : "254",
    "display" : "NAOTI"
  },
  {
    "code" : "32",
    "display" : "NAQA"
  },
  {
    "code" : "2939",
    "display" : "NAQA(SOGOBIAU) TK65"
  },
  {
    "code" : "5149",
    "display" : "NAQALAUNIA(NAKOROMATUA)"
  },
  {
    "code" : "3406",
    "display" : "NAQALI"
  },
  {
    "code" : "3480",
    "display" : "NAQALI"
  },
  {
    "code" : "5542",
    "display" : "NAQALI(NAKOROVOU) TK472474"
  },
  {
    "code" : "6078",
    "display" : "NAQALI(VANUALEVU) TK484"
  },
  {
    "code" : "1340",
    "display" : "NAQALIDUDU"
  },
  {
    "code" : "3719",
    "display" : "NAQALIMODRE(NALUWAI) TK7"
  },
  {
    "code" : "1443",
    "display" : "NAQALIMONO(TAVUKI) TK542"
  },
  {
    "code" : "5886",
    "display" : "NAQALISAU TK355356"
  },
  {
    "code" : "3322",
    "display" : "NAQALITA TK211"
  },
  {
    "code" : "298",
    "display" : "NAQALITALA(RARARUA)-TK249250"
  },
  {
    "code" : "1728",
    "display" : "NAQALITOKA"
  },
  {
    "code" : "1754",
    "display" : "NAQALITOKA"
  },
  {
    "code" : "2124",
    "display" : "NAQALITU TK121122"
  },
  {
    "code" : "2494",
    "display" : "NAQALIVANUA"
  },
  {
    "code" : "2495",
    "display" : "NAQALIVANUA(MUDU) TK445447"
  },
  {
    "code" : "2157",
    "display" : "NAQAMULAGI TK415416"
  },
  {
    "code" : "4798",
    "display" : "NAQAMULAGI(NABAU) TK1038"
  },
  {
    "code" : "3835",
    "display" : "NAQANIKAI TK99"
  },
  {
    "code" : "1752",
    "display" : "NAQARA"
  },
  {
    "code" : "231",
    "display" : "NAQARA"
  },
  {
    "code" : "6040",
    "display" : "NAQARA TK443444"
  },
  {
    "code" : "5618",
    "display" : "NAQARA TK524525"
  },
  {
    "code" : "3081",
    "display" : "NAQARA(KOROVULI)TK 505"
  },
  {
    "code" : "3160",
    "display" : "NAQARA(MATAILOBAU) TK164165"
  },
  {
    "code" : "2915",
    "display" : "NAQARA(MOUTA) TK183A183B"
  },
  {
    "code" : "1396",
    "display" : "NAQARA(VATUVONU) TK43"
  },
  {
    "code" : "1405",
    "display" : "NAQARA(VUNIDAWAMOLI) TK86"
  },
  {
    "code" : "2955",
    "display" : "NAQARA(VUNIVUTU) TK149150"
  },
  {
    "code" : "5592",
    "display" : "NAQARAKIRA(EXTINCT) TK574"
  },
  {
    "code" : "753",
    "display" : "NAQARANI(NADIVAKARUA) TK61-64"
  },
  {
    "code" : "763",
    "display" : "NAQARANI(NAKOROVOU) TK72"
  },
  {
    "code" : "764",
    "display" : "NAQARANI(YAV.REWA)"
  },
  {
    "code" : "2739",
    "display" : "NAQARANIGATA(VUNISEA)TK706707"
  },
  {
    "code" : "915",
    "display" : "NAQARANIIKA(NALEVU) TK170"
  },
  {
    "code" : "675",
    "display" : "NAQARANIIKA(NAMOTIA) TK259"
  },
  {
    "code" : "893",
    "display" : "NAQARANIIKA(NASAVU) TK165"
  },
  {
    "code" : "916",
    "display" : "NAQARANIIKA(NASOLO) TK194"
  },
  {
    "code" : "676",
    "display" : "NAQARANIIKA(YAV.NAKORONIVULA)"
  },
  {
    "code" : "2327",
    "display" : "NAQARANIKALOU"
  },
  {
    "code" : "2365",
    "display" : "NAQARANIKALOU"
  },
  {
    "code" : "3733",
    "display" : "NAQARANIKULA"
  },
  {
    "code" : "3724",
    "display" : "NAQARANIKULA TK20"
  },
  {
    "code" : "3747",
    "display" : "NAQARANIKULA TK35"
  },
  {
    "code" : "3844",
    "display" : "NAQARANIKULA TK73-75"
  },
  {
    "code" : "5206",
    "display" : "NAQARANIKULA(BUKA) TK202"
  },
  {
    "code" : "3734",
    "display" : "NAQARANIKULA(NALUWAI) TK12"
  },
  {
    "code" : "3741",
    "display" : "NAQARANIKULA(NASAVU) TK:29"
  },
  {
    "code" : "536",
    "display" : "NAQARANIKULA(NATIA) TK197-202"
  },
  {
    "code" : "5326",
    "display" : "NAQARANINIU"
  },
  {
    "code" : "1307",
    "display" : "NAQARANIQOLI(BATIRI) TK14"
  },
  {
    "code" : "3112",
    "display" : "NAQARANIQOLI(NACEREYAGA) TK534"
  },
  {
    "code" : "3200",
    "display" : "NAQARANISEUSEU"
  },
  {
    "code" : "219",
    "display" : "NAQARANIVUALIKU"
  },
  {
    "code" : "1246",
    "display" : "NAQARAQARA(MATALOLO) TK997"
  },
  {
    "code" : "2924",
    "display" : "NAQARATOKA(NAKELIKOSO) TK9899"
  },
  {
    "code" : "2925",
    "display" : "NAQARATOKA(YAV.VUGALEI)"
  },
  {
    "code" : "1374",
    "display" : "NAQARAVATU TK26 (EXTINCT)"
  },
  {
    "code" : "1318",
    "display" : "NAQAREWA"
  },
  {
    "code" : "4207",
    "display" : "NAQASEVAKATINI"
  },
  {
    "code" : "997",
    "display" : "NAQASIA(NASELESELE) TK725726"
  },
  {
    "code" : "5494",
    "display" : "NAQASIMAI TK237-239"
  },
  {
    "code" : "6499",
    "display" : "NAQATA"
  },
  {
    "code" : "1400",
    "display" : "NAQATO(VATUVONU) TK57"
  },
  {
    "code" : "324",
    "display" : "NAQAUCIA(TAVUA) TK196197"
  },
  {
    "code" : "4095",
    "display" : "NAQAVUI"
  },
  {
    "code" : "4289",
    "display" : "NAQAVUI(NADRALA) TK174"
  },
  {
    "code" : "3800",
    "display" : "NAQAVUQAVU"
  },
  {
    "code" : "177",
    "display" : "NAQAYA"
  },
  {
    "code" : "6507",
    "display" : "NAQELABA(NAMOTO) TK109"
  },
  {
    "code" : "1222",
    "display" : "NAQELE"
  },
  {
    "code" : "1655",
    "display" : "NAQELE(KADAVU) TK316-318"
  },
  {
    "code" : "1697",
    "display" : "NAQELE(NAUCIWAI) TK535"
  },
  {
    "code" : "1223",
    "display" : "NAQELE(NAVAKURU) CSA TK973"
  },
  {
    "code" : "3628",
    "display" : "NAQELEDAMU"
  },
  {
    "code" : "4687",
    "display" : "NAQELEDAMU(KAVULA) TK950"
  },
  {
    "code" : "4668",
    "display" : "NAQELEDAMU(NACEVA) TK941942"
  },
  {
    "code" : "3689",
    "display" : "NAQELEDINA TK9596"
  },
  {
    "code" : "3255",
    "display" : "NAQELEDINA(NAKOROSULE) TK361"
  },
  {
    "code" : "6214",
    "display" : "NAQELEDINA(QELEKURO) TK675676"
  },
  {
    "code" : "3565",
    "display" : "NAQELEDINA(WAINAWAQA) TK:316"
  },
  {
    "code" : "6215",
    "display" : "NAQELEICOLO(QELEKURO) TK681"
  },
  {
    "code" : "6216",
    "display" : "NAQELEIRA(QELEKURO) TK682"
  },
  {
    "code" : "4891",
    "display" : "NAQELEKANIA(BALEKINAGA) TK810"
  },
  {
    "code" : "3882",
    "display" : "NAQELEKAUTIA TK29"
  },
  {
    "code" : "3901",
    "display" : "NAQELEKAUTIA(LASELASE) TK8889"
  },
  {
    "code" : "3887",
    "display" : "NAQELEKAUTIA(NAKAVU) TK22"
  },
  {
    "code" : "3858",
    "display" : "NAQELEKAUTIA(NAMOSI) TK49"
  },
  {
    "code" : "3912",
    "display" : "NAQELEKAUTIA(SALIADRAU) TK106"
  },
  {
    "code" : "3895",
    "display" : "NAQELEKAUTIA(VEIVATULOA) TK5"
  },
  {
    "code" : "4211",
    "display" : "NAQELEKUGA(KEASI) TK 106107"
  },
  {
    "code" : "2463",
    "display" : "NAQELERAGIA TK904905"
  },
  {
    "code" : "155",
    "display" : "NAQELEUSA(NADRUGU) TK:2121A"
  },
  {
    "code" : "5308",
    "display" : "NAQELEUSA(NARARAVOU) TK420-422"
  },
  {
    "code" : "442",
    "display" : "NAQERE"
  },
  {
    "code" : "4587",
    "display" : "NAQERE(NAVITILEVU) TK716"
  },
  {
    "code" : "1650",
    "display" : "NAQEREICAKE(JIOMA) TK310"
  },
  {
    "code" : "1651",
    "display" : "NAQEREIRA(JIOMA) TK311"
  },
  {
    "code" : "3641",
    "display" : "NAQERELEVU"
  },
  {
    "code" : "4507",
    "display" : "NAQEREQERE(CSA) TK617 EXTINCT"
  },
  {
    "code" : "341",
    "display" : "NAQEREQERE(NAGATAGATA) 139-143"
  },
  {
    "code" : "4527",
    "display" : "NAQEREQERE(NAMARA) TK440-442"
  },
  {
    "code" : "1631",
    "display" : "NAQEREQERE(YAKITA) TK100101"
  },
  {
    "code" : "1001",
    "display" : "NAQERU(QELENI) TK730-733"
  },
  {
    "code" : "727",
    "display" : "NAQILAI"
  },
  {
    "code" : "619",
    "display" : "NAQILAI(TAVEYA) TK466-470"
  },
  {
    "code" : "4641",
    "display" : "NAQILAITIA(VANUAKULA) TK39"
  },
  {
    "code" : "4599",
    "display" : "NAQILAQILA(ROKOVUAKA)TK669670"
  },
  {
    "code" : "5314",
    "display" : "NAQILATIA(YAV.WAI)"
  },
  {
    "code" : "576",
    "display" : "NAQILI(NAVUNIEVU) TK339339A"
  },
  {
    "code" : "2086",
    "display" : "NAQILI(YAV.RUBE)"
  },
  {
    "code" : "4245",
    "display" : "NAQIO(NUKUILAU) TK53"
  },
  {
    "code" : "124",
    "display" : "NAQIRI(BUKUYA) TK4"
  },
  {
    "code" : "6068",
    "display" : "NAQISIQISI"
  },
  {
    "code" : "6069",
    "display" : "NAQISIQISI TK470A"
  },
  {
    "code" : "2447",
    "display" : "NAQOLONA"
  },
  {
    "code" : "1230",
    "display" : "NAQORIYA(SATULAKI)CSATK980 EXT"
  },
  {
    "code" : "2996",
    "display" : "NAQOVA(WAILEVU) TK1112"
  },
  {
    "code" : "5479",
    "display" : "NAQUKUWARA(NABUDRAU) TK185186"
  },
  {
    "code" : "6026",
    "display" : "NAQURUTABAKA TK516516A"
  },
  {
    "code" : "3851",
    "display" : "NAQURUTABUA TK103"
  },
  {
    "code" : "6016",
    "display" : "NAQUVA(MATAINOCO) TK509509A"
  },
  {
    "code" : "3468",
    "display" : "NARAICEGAUNA"
  },
  {
    "code" : "5132",
    "display" : "NARAILOTO(NABALABALA)TK264265"
  },
  {
    "code" : "5790",
    "display" : "NARAIRAIVANUA (LOGANI) TK263"
  },
  {
    "code" : "5806",
    "display" : "NARAIRAIVANUA TK271"
  },
  {
    "code" : "2087",
    "display" : "NARAISEKE(YAV.NAKIAVATU)"
  },
  {
    "code" : "2125",
    "display" : "NARAISEKE(YAV.NAKIAVATU)"
  },
  {
    "code" : "5442",
    "display" : "NARAIWAQA(WAISALULU) TK341342"
  },
  {
    "code" : "2771",
    "display" : "NARAIYAWA"
  },
  {
    "code" : "3630",
    "display" : "NARAIYAWA(SAWANIKULA) TK294"
  },
  {
    "code" : "2772",
    "display" : "NARAIYAWA(VESI) TK225227"
  },
  {
    "code" : "5291",
    "display" : "NARARABOTI TK 404405"
  },
  {
    "code" : "4923",
    "display" : "NARARALEKA(LABA) TK767768"
  },
  {
    "code" : "4688",
    "display" : "NARARALEKA(YAV.NABOUTINI)"
  },
  {
    "code" : "3549",
    "display" : "NARARATABUA TK263264"
  },
  {
    "code" : "3532",
    "display" : "NARARATABUA TK278279"
  },
  {
    "code" : "824",
    "display" : "NARARAWAI"
  },
  {
    "code" : "350",
    "display" : "NARATA(NAVALA) TK137138"
  },
  {
    "code" : "4801",
    "display" : "NARAU"
  },
  {
    "code" : "4794",
    "display" : "NARAU(WAITURUTURU)TK1026A-1029"
  },
  {
    "code" : "903",
    "display" : "NARAVUKA(NASAWANA) TK186"
  },
  {
    "code" : "884",
    "display" : "NARAVUKA(NAWAIDO) TK208209"
  },
  {
    "code" : "904",
    "display" : "NARAVUKA(SAWANI) TK182"
  },
  {
    "code" : "905",
    "display" : "NARAVUKA(YAV.NAVUANIU)"
  },
  {
    "code" : "5532",
    "display" : "NAREACOKO TK435-437"
  },
  {
    "code" : "5681",
    "display" : "NAREBA"
  },
  {
    "code" : "5682",
    "display" : "NAREBA(DRANUKULA) TK132133"
  },
  {
    "code" : "5674",
    "display" : "NAREBA(NUKU) TK9798"
  },
  {
    "code" : "4250",
    "display" : "NAREBA(VATUBALAVU) TK 6162"
  },
  {
    "code" : "3448",
    "display" : "NAREBE(YAV.NAKOROWAIWAI)"
  },
  {
    "code" : "2196",
    "display" : "NAREGUTU(YAV.NAMARA)"
  },
  {
    "code" : "166",
    "display" : "NARERE(TOGE) TK2728"
  },
  {
    "code" : "6462",
    "display" : "NAREUTOKA TK897-900"
  },
  {
    "code" : "2182",
    "display" : "NAREWA"
  },
  {
    "code" : "2187",
    "display" : "NAREWA"
  },
  {
    "code" : "5584",
    "display" : "NAREWA"
  },
  {
    "code" : "1521",
    "display" : "NAREWA (LOMANIKORO) TK:438"
  },
  {
    "code" : "4198",
    "display" : "NAREWA(EKUBU) TK440"
  },
  {
    "code" : "3041",
    "display" : "NAREWA(NABUBU) TK832"
  },
  {
    "code" : "2507",
    "display" : "NAREWA(NACAMAKI) TK564565"
  },
  {
    "code" : "3122",
    "display" : "NAREWA(NAREQALI) TK545"
  },
  {
    "code" : "526",
    "display" : "NAREWA(NASAU) TK40"
  },
  {
    "code" : "2188",
    "display" : "NAREWA(NASAUMATUA) TK185186"
  },
  {
    "code" : "998",
    "display" : "NAREWA(NASELESELE) TK727728"
  },
  {
    "code" : "1720",
    "display" : "NAREWADAMU(TUBOU) TK1234-1236"
  },
  {
    "code" : "5887",
    "display" : "NAREWAI TK353"
  },
  {
    "code" : "2664",
    "display" : "NAREYAWA(NAMAMA) TK585"
  },
  {
    "code" : "4154",
    "display" : "NARIA"
  },
  {
    "code" : "1542",
    "display" : "NARIKOSO"
  },
  {
    "code" : "1535",
    "display" : "NARIKOSO(LAWAKI) TK444P444N"
  },
  {
    "code" : "1666",
    "display" : "NARIKOSO(NAVORA) TK236237"
  },
  {
    "code" : "5823",
    "display" : "NARIMATE (RARALEVU) TK238-241"
  },
  {
    "code" : "2176",
    "display" : "NARIOVA(LOVONI) TK:144145"
  },
  {
    "code" : "5186",
    "display" : "NARIQA"
  },
  {
    "code" : "2066",
    "display" : "NARO(YAV.QALIBURE)"
  },
  {
    "code" : "5781",
    "display" : "NAROCAKE"
  },
  {
    "code" : "1744",
    "display" : "NAROCAKE(NASAU) TK913914"
  },
  {
    "code" : "2681",
    "display" : "NAROCAKE(NAVIDAMU) TK604"
  },
  {
    "code" : "1716",
    "display" : "NAROCAKE(NUKUNUKU) TK12791280"
  },
  {
    "code" : "1834",
    "display" : "NAROCAKE(QALIKARUA) TK719720"
  },
  {
    "code" : "1896",
    "display" : "NAROCAKE(YAVEA)TK88"
  },
  {
    "code" : "1049",
    "display" : "NAROGO(SAQANI) TK226-228"
  },
  {
    "code" : "6212",
    "display" : "NAROGOIVALU(QELEKURO)TK683-685"
  },
  {
    "code" : "3180",
    "display" : "NAROGOIVOCE(NAVUNIYASI) TK:134"
  },
  {
    "code" : "3234",
    "display" : "NAROKO TK435"
  },
  {
    "code" : "695",
    "display" : "NAROKO(NAGADOA) TK282-284"
  },
  {
    "code" : "4432",
    "display" : "NAROKO(YAV.NAROKO)"
  },
  {
    "code" : "4259",
    "display" : "NAROKOMAI(NADRAU) TK 12"
  },
  {
    "code" : "5098",
    "display" : "NAROKOMAI(NAMARA) TK352353"
  },
  {
    "code" : "5167",
    "display" : "NAROKOMIA(NARAVIRAVI)TK319320"
  },
  {
    "code" : "4365",
    "display" : "NAROKOROKOSENI(YAV.NAULUNIWAI)"
  },
  {
    "code" : "5270",
    "display" : "NAROKOROKOSENI(YAV.NAULUNIWAI)"
  },
  {
    "code" : "5254",
    "display" : "NAROKOROKOYAWA"
  },
  {
    "code" : "5255",
    "display" : "NAROKOROKOYAWA(REWASA)TK126A"
  },
  {
    "code" : "1627",
    "display" : "NARONA (NATOKALAU) TK107108"
  },
  {
    "code" : "1625",
    "display" : "NAROSA(NAQALOTU) TK9192"
  },
  {
    "code" : "118",
    "display" : "NAROYASI(BUKUYA) TK1-1F"
  },
  {
    "code" : "2599",
    "display" : "NAROYASI(YAV.BUKUYA)"
  },
  {
    "code" : "74",
    "display" : "NARUARUA"
  },
  {
    "code" : "84",
    "display" : "NARUARUA"
  },
  {
    "code" : "85",
    "display" : "NARUARUA"
  },
  {
    "code" : "6182",
    "display" : "NARUARUA TK686687"
  },
  {
    "code" : "661",
    "display" : "NARUARUA(NAVAVE) TK229"
  },
  {
    "code" : "6500",
    "display" : "NARUCIA(NAMOTO) TK106"
  },
  {
    "code" : "4440",
    "display" : "NARUKUNI(VITAWA) TK4E"
  },
  {
    "code" : "6518",
    "display" : "NARUKUNIVESI"
  },
  {
    "code" : "3220",
    "display" : "NARUKUNIVESI(LUTU) TK10"
  },
  {
    "code" : "5049",
    "display" : "NARUKURUKU(NANUKULOA)498498A"
  },
  {
    "code" : "4173",
    "display" : "NARUKUSARA(SOLEVU) TK398"
  },
  {
    "code" : "2725",
    "display" : "NARUWAI(NAKANACAGI) TK723724"
  },
  {
    "code" : "3913",
    "display" : "NASA(SALIADRAU) TK104105"
  },
  {
    "code" : "3303",
    "display" : "NASACAU"
  },
  {
    "code" : "4131",
    "display" : "NASAGASAGA(VOLIVOLI) TK 22"
  },
  {
    "code" : "2778",
    "display" : "NASAGOSAGO(VOROVORO) TK186"
  },
  {
    "code" : "711",
    "display" : "NASAICAKE(NASAU) TK274"
  },
  {
    "code" : "97",
    "display" : "NASAKIKI"
  },
  {
    "code" : "5212",
    "display" : "NASALAKITACI(NOKONOKO) TK187"
  },
  {
    "code" : "4736",
    "display" : "NASALATO(YAV.NAIVOCO)"
  },
  {
    "code" : "284",
    "display" : "NASALAULU"
  },
  {
    "code" : "1196",
    "display" : "NASALI(BUCALEVU) TK142144"
  },
  {
    "code" : "4199",
    "display" : "NASALIA(EKUBU) TK435436"
  },
  {
    "code" : "389",
    "display" : "NASALIVAKARUA"
  },
  {
    "code" : "568",
    "display" : "NASALU(KOROINASALO) TK373374"
  },
  {
    "code" : "633",
    "display" : "NASALU(NAIVAKA) TK397"
  },
  {
    "code" : "3742",
    "display" : "NASAMA"
  },
  {
    "code" : "3836",
    "display" : "NASAMA TK102"
  },
  {
    "code" : "3181",
    "display" : "NASAMA TK135"
  },
  {
    "code" : "3715",
    "display" : "NASAMA(NALUWAI) TK1516"
  },
  {
    "code" : "736",
    "display" : "NASAMATUA(KIOBO) TK5"
  },
  {
    "code" : "5663",
    "display" : "NASAMITA TK75A-80"
  },
  {
    "code" : "4716",
    "display" : "NASAMUTIA"
  },
  {
    "code" : "4658",
    "display" : "NASAMUTIA(YAV.SALADINA)"
  },
  {
    "code" : "3566",
    "display" : "NASANITA TK312"
  },
  {
    "code" : "4090",
    "display" : "NASAQA"
  },
  {
    "code" : "6154",
    "display" : "NASAQIWA TK581-583"
  },
  {
    "code" : "2117",
    "display" : "NASAQIWA(VUMA) TK40-42"
  },
  {
    "code" : "3429",
    "display" : "NASARABIAU TK217"
  },
  {
    "code" : "4420",
    "display" : "NASARO(NADRAUNIIVI) TK39"
  },
  {
    "code" : "1020",
    "display" : "NASARO(RAURIKO) TK269270"
  },
  {
    "code" : "4455",
    "display" : "NASARO(YAV.RAVIRAVI)"
  },
  {
    "code" : "181",
    "display" : "NASARU"
  },
  {
    "code" : "548",
    "display" : "NASARU"
  },
  {
    "code" : "549",
    "display" : "NASARU(BUA) TK321321A"
  },
  {
    "code" : "473",
    "display" : "NASASAU(YASAWAIRARA) TK129-133"
  },
  {
    "code" : "5687",
    "display" : "NASATOGA TK124125"
  },
  {
    "code" : "3947",
    "display" : "NASATOGO(RUKURUKULEVU) TK6162"
  },
  {
    "code" : "1004",
    "display" : "NASAU"
  },
  {
    "code" : "262",
    "display" : "NASAU"
  },
  {
    "code" : "2930",
    "display" : "NASAU"
  },
  {
    "code" : "4763",
    "display" : "NASAU"
  },
  {
    "code" : "5585",
    "display" : "NASAU"
  },
  {
    "code" : "983",
    "display" : "NASAU"
  },
  {
    "code" : "4191",
    "display" : "NASAU (YADRO) TK:415"
  },
  {
    "code" : "3246",
    "display" : "NASAU TK378379"
  },
  {
    "code" : "1870",
    "display" : "NASAU(CIKOBIA)TK7980"
  },
  {
    "code" : "1656",
    "display" : "NASAU(KADAVU) TK315"
  },
  {
    "code" : "4009",
    "display" : "NASAU(KOMAVE) TK175176"
  },
  {
    "code" : "4764",
    "display" : "NASAU(NAIVOCO) TK875-877"
  },
  {
    "code" : "4612",
    "display" : "NASAU(NASAU) TK2526"
  },
  {
    "code" : "1745",
    "display" : "NASAU(NASAU) TK902-906"
  },
  {
    "code" : "2229",
    "display" : "NASAU(NAVULOA) TK252-254"
  },
  {
    "code" : "1835",
    "display" : "NASAU(QALIKARUA) TK729730"
  },
  {
    "code" : "2900",
    "display" : "NASAU(ROKOSAVASE)"
  },
  {
    "code" : "4174",
    "display" : "NASAU(SOLEVU) TK397"
  },
  {
    "code" : "1817",
    "display" : "NASAU(UDU) TK1000-1002"
  },
  {
    "code" : "1576",
    "display" : "NASAU(VABEA) TK449-451"
  },
  {
    "code" : "5033",
    "display" : "NASAU(YAV.NASAU)"
  },
  {
    "code" : "6413",
    "display" : "NASAUBATI"
  },
  {
    "code" : "275",
    "display" : "NASAUCOKO"
  },
  {
    "code" : "117",
    "display" : "NASAUCOKO(NADEVO) TK1415"
  },
  {
    "code" : "1256",
    "display" : "NASAULEVU"
  },
  {
    "code" : "5990",
    "display" : "NASAUMADA (BURETU) TK502503"
  },
  {
    "code" : "4937",
    "display" : "NASAUMAKI"
  },
  {
    "code" : "4938",
    "display" : "NASAUMAKI TK734-734B"
  },
  {
    "code" : "4669",
    "display" : "NASAUMAKI(NABUKADRA) TK947"
  },
  {
    "code" : "4853",
    "display" : "NASAUMAKI(NAYAVUIRA) TK557"
  },
  {
    "code" : "4491",
    "display" : "NASAUMAKI(YAV.NASAUMAKI)"
  },
  {
    "code" : "3567",
    "display" : "NASAUMAKIA(WAINAWAQA) TK:318"
  },
  {
    "code" : "2189",
    "display" : "NASAUMATUA"
  },
  {
    "code" : "2183",
    "display" : "NASAUMATUA(EXTINCT) TK187-190"
  },
  {
    "code" : "2208",
    "display" : "NASAUMATUAICOLO TK171172"
  },
  {
    "code" : "3655",
    "display" : "NASAUNOKONOKO"
  },
  {
    "code" : "3172",
    "display" : "NASAURABO"
  },
  {
    "code" : "5015",
    "display" : "NASAUSAUWAI(VATURUA) TK1010"
  },
  {
    "code" : "5016",
    "display" : "NASAUSAUWAI(VEREVERE) TK999"
  },
  {
    "code" : "6524",
    "display" : "NASAUTOKA"
  },
  {
    "code" : "6481",
    "display" : "NASAUTOKA(BURENITU) TK86"
  },
  {
    "code" : "6488",
    "display" : "NASAUTOKA(DELAI) TK82"
  },
  {
    "code" : "3183",
    "display" : "NASAUTOKA(NAVUNIYASI) TK124"
  },
  {
    "code" : "6534",
    "display" : "NASAUTOKA(YAVUSA NASAUTOKA)"
  },
  {
    "code" : "3194",
    "display" : "NASAUTU(NABENA) TK146147"
  },
  {
    "code" : "3009",
    "display" : "NASAUVOU(RAURIKO) TK796797"
  },
  {
    "code" : "3667",
    "display" : "NASAUVOUVOU TK243244"
  },
  {
    "code" : "3311",
    "display" : "NASAUWEDUA"
  },
  {
    "code" : "2126",
    "display" : "NASAVA"
  },
  {
    "code" : "818",
    "display" : "NASAVA (DARIA)TK107108"
  },
  {
    "code" : "6074",
    "display" : "NASAVA (VANUADINA) TK393394"
  },
  {
    "code" : "4471",
    "display" : "NASAVA(BURENITU) TK652"
  },
  {
    "code" : "682",
    "display" : "NASAVA(DAMA) TK260-262"
  },
  {
    "code" : "3449",
    "display" : "NASAVA(DELAILASAKAU) TK:328"
  },
  {
    "code" : "1795",
    "display" : "NASAVA(MUANAIICAKE) TK933-935"
  },
  {
    "code" : "837",
    "display" : "NASAVA(NAKAWAKAWA) TK115116"
  },
  {
    "code" : "838",
    "display" : "NASAVA(NANAKAWAKAWA) TK:123"
  },
  {
    "code" : "5050",
    "display" : "NASAVA(NANUKULOA) TK497"
  },
  {
    "code" : "866",
    "display" : "NASAVA(NAVAKASALI)TK148149"
  },
  {
    "code" : "4407",
    "display" : "NASAVA(NAVALELAWA)TK2424A"
  },
  {
    "code" : "4396",
    "display" : "NASAVA(NIUYABABA)  TK20"
  },
  {
    "code" : "1086",
    "display" : "NASAVA(SAVUIQALI)TK576577"
  },
  {
    "code" : "2127",
    "display" : "NASAVA(YAROVUDI) TK117119120"
  },
  {
    "code" : "839",
    "display" : "NASAVA(YAV.NAKAWAKAWA)"
  },
  {
    "code" : "4350",
    "display" : "NASAVA(YAV.NAVUAVUA)"
  },
  {
    "code" : "5800",
    "display" : "NASAVALEVU"
  },
  {
    "code" : "3771",
    "display" : "NASAVALEVU TK157"
  },
  {
    "code" : "6302",
    "display" : "NASAVALEVU TK777778"
  },
  {
    "code" : "6329",
    "display" : "NASAVALEVU(DRAVUNI) TK908-911"
  },
  {
    "code" : "5792",
    "display" : "NASAVALEVU(NAISAUSAU) TK259"
  },
  {
    "code" : "5807",
    "display" : "NASAVALEVU(NAQELEDAMU) TK267"
  },
  {
    "code" : "5793",
    "display" : "NASAVALEVU(NAUAUA) TK276"
  },
  {
    "code" : "6316",
    "display" : "NASAVALEVU(VEINUQA) TK801802"
  },
  {
    "code" : "6303",
    "display" : "NASAVALEVU(YAV.KUBULAU)"
  },
  {
    "code" : "6207",
    "display" : "NASAVANIMATAIKARA TK671"
  },
  {
    "code" : "5508",
    "display" : "NASAVANIUTO(NAQARANI) TK282"
  },
  {
    "code" : "1145",
    "display" : "NASAVANIVONU TK405-407"
  },
  {
    "code" : "2702",
    "display" : "NASAVATU(TUVU) TK680"
  },
  {
    "code" : "5991",
    "display" : "NASAVU (BURETU) TK500501"
  },
  {
    "code" : "1182",
    "display" : "NASAVU (LEKUTULEVU) TK212213"
  },
  {
    "code" : "4448",
    "display" : "NASAVU(VUNITOGOLOA)  TK30"
  },
  {
    "code" : "5463",
    "display" : "NASAVUGA TK397"
  },
  {
    "code" : "5459",
    "display" : "NASAVUGA TK404"
  },
  {
    "code" : "5177",
    "display" : "NASAVUSAVU"
  },
  {
    "code" : "1080",
    "display" : "NASAVUSAVU TK558559"
  },
  {
    "code" : "2607",
    "display" : "NASAVUSAVU(YAV.KAI NASAVUSAVU)"
  },
  {
    "code" : "1242",
    "display" : "NASAWA"
  },
  {
    "code" : "3056",
    "display" : "NASAWA"
  },
  {
    "code" : "1202",
    "display" : "NASAWANA(MATALOLO) CSA TK998"
  },
  {
    "code" : "1259",
    "display" : "NASAWANA(VAKATIVA) TK488-492"
  },
  {
    "code" : "5599",
    "display" : "NASAWASAWANA TK503504"
  },
  {
    "code" : "2608",
    "display" : "NASAYA TK614615"
  },
  {
    "code" : "1176",
    "display" : "NASEA"
  },
  {
    "code" : "4729",
    "display" : "NASEA"
  },
  {
    "code" : "2978",
    "display" : "NASEA(VATULOVONA) TK42A43"
  },
  {
    "code" : "3096",
    "display" : "NASEALEVU(NASEALEVU) TK495496"
  },
  {
    "code" : "2952",
    "display" : "NASEALEVU(VUNIVUTU) TK164165"
  },
  {
    "code" : "3007",
    "display" : "NASEAVULA(RAURIKO)CSATK:798EXT"
  },
  {
    "code" : "6395",
    "display" : "NASEBALE"
  },
  {
    "code" : "3682",
    "display" : "NASEBALE TK261262"
  },
  {
    "code" : "5929",
    "display" : "NASEGA (NAIMALAVAU) TK8485"
  },
  {
    "code" : "2589",
    "display" : "NASEI"
  },
  {
    "code" : "5593",
    "display" : "NASEI TK565566"
  },
  {
    "code" : "2590",
    "display" : "NASEI(KADE) TK597599"
  },
  {
    "code" : "3716",
    "display" : "NASEI(NALUWAI) TK17"
  },
  {
    "code" : "3261",
    "display" : "NASEI(NASALIA) TK415416"
  },
  {
    "code" : "1417",
    "display" : "NASEIRA (GALOA) TK643-645"
  },
  {
    "code" : "6450",
    "display" : "NASEKAVO(NAVEICOVATU)TK827-830"
  },
  {
    "code" : "1224",
    "display" : "NASELALA"
  },
  {
    "code" : "6189",
    "display" : "NASELEVAKARUA (NAMENA) TK655"
  },
  {
    "code" : "4850",
    "display" : "NASENIMASALA TK580581(EXT)"
  },
  {
    "code" : "178",
    "display" : "NASESE"
  },
  {
    "code" : "4411",
    "display" : "NASESE(YAV.NASESE)"
  },
  {
    "code" : "3786",
    "display" : "NASEU TK138138A"
  },
  {
    "code" : "6086",
    "display" : "NASEUVOU TK416417"
  },
  {
    "code" : "3401",
    "display" : "NASEUVOU(KALABU) TK197"
  },
  {
    "code" : "5565",
    "display" : "NASEUVOU(LAMI) TK590591"
  },
  {
    "code" : "1444",
    "display" : "NASEUVOU(TAVUKI) TK543"
  },
  {
    "code" : "3407",
    "display" : "NASEUVOU(YAV.NAWAIDINA)"
  },
  {
    "code" : "3082",
    "display" : "NASEVA"
  },
  {
    "code" : "258",
    "display" : "NASEVARAVARA"
  },
  {
    "code" : "2337",
    "display" : "NASEVAUA(NUKULOA) TK815-820"
  },
  {
    "code" : "1865",
    "display" : "NASEVAUA(VUNUKU) TK447448"
  },
  {
    "code" : "1107",
    "display" : "NASEVUBOKOLA(NAWENI) TK622623"
  },
  {
    "code" : "3150",
    "display" : "NASI"
  },
  {
    "code" : "4382",
    "display" : "NASI"
  },
  {
    "code" : "4990",
    "display" : "NASIGA"
  },
  {
    "code" : "4991",
    "display" : "NASIGA(YAV.VEMALA)"
  },
  {
    "code" : "3720",
    "display" : "NASIGADUA"
  },
  {
    "code" : "3550",
    "display" : "NASIGADUA TK265"
  },
  {
    "code" : "4512",
    "display" : "NASIGAIMATA"
  },
  {
    "code" : "3631",
    "display" : "NASIGAIMATA TK295"
  },
  {
    "code" : "6041",
    "display" : "NASIGANADUA TK441442"
  },
  {
    "code" : "1522",
    "display" : "NASIGANIA(LOMANIKORO)TK435-437"
  },
  {
    "code" : "5767",
    "display" : "NASIGASIGA"
  },
  {
    "code" : "1539",
    "display" : "NASIGASIGA TK333-335"
  },
  {
    "code" : "1840",
    "display" : "NASIGASIGA(CAKOVA) TK451"
  },
  {
    "code" : "1511",
    "display" : "NASIGASIGA(LAVIDI) TK366"
  },
  {
    "code" : "4765",
    "display" : "NASIGASIGA(NAIVOCO) TK878"
  },
  {
    "code" : "4701",
    "display" : "NASIGASIGA(SOWA) TK819"
  },
  {
    "code" : "1558",
    "display" : "NASIGASIGA(VACALEA) TK358"
  },
  {
    "code" : "4004",
    "display" : "NASIKAWA(NAMATAKULA) TK168"
  },
  {
    "code" : "4305",
    "display" : "NASIKAWA(NUBUTOLU) TK 65-67"
  },
  {
    "code" : "4014",
    "display" : "NASIKAWA(VUNAMARAVU) TK 179"
  },
  {
    "code" : "1243",
    "display" : "NASIKOWAI"
  },
  {
    "code" : "6020",
    "display" : "NASILAI (NABOUCIWA) TK538539"
  },
  {
    "code" : "4530",
    "display" : "NASILIMAI"
  },
  {
    "code" : "4531",
    "display" : "NASILIMAI(NAMARA)TK458459"
  },
  {
    "code" : "3865",
    "display" : "NASILIME(NAVUNIBUA) TK5455"
  },
  {
    "code" : "3282",
    "display" : "NASIMA(WAIRUARUA) TK:408"
  },
  {
    "code" : "5359",
    "display" : "NASIMITI TK9103"
  },
  {
    "code" : "3048",
    "display" : "NASIO(NASOVIVI) TK847"
  },
  {
    "code" : "500",
    "display" : "NASIVITU(VUAKI) TK252-254"
  },
  {
    "code" : "4378",
    "display" : "NASIWA(YAV.NAVATU)"
  },
  {
    "code" : "1859",
    "display" : "NASOA(NASOKI) TK460461"
  },
  {
    "code" : "6204",
    "display" : "NASOBA TK650"
  },
  {
    "code" : "6009",
    "display" : "NASOCIRI (DAKU) TK534534A"
  },
  {
    "code" : "2389",
    "display" : "NASOCOWATA"
  },
  {
    "code" : "2390",
    "display" : "NASOCOWATA TK789790"
  },
  {
    "code" : "4616",
    "display" : "NASOGANA(NASUKAMAI) TK55 & 56"
  },
  {
    "code" : "1755",
    "display" : "NASOIA"
  },
  {
    "code" : "2088",
    "display" : "NASOKISOKI"
  },
  {
    "code" : "5824",
    "display" : "NASOLETOKA TK231232"
  },
  {
    "code" : "1187",
    "display" : "NASOLEYA(BUCALEVU) TK141"
  },
  {
    "code" : "689",
    "display" : "NASOLO(NAGADOA) TK287287A"
  },
  {
    "code" : "670",
    "display" : "NASOLOVATU(VUYA) TK235236"
  },
  {
    "code" : "1487",
    "display" : "NASOMO(NAIKOROKORO) TK216"
  },
  {
    "code" : "2826",
    "display" : "NASOMOI"
  },
  {
    "code" : "4914",
    "display" : "NASOMOSOMO"
  },
  {
    "code" : "3435",
    "display" : "NASOMOSOMO TK394"
  },
  {
    "code" : "4911",
    "display" : "NASOMOSOMO TK792-793A"
  },
  {
    "code" : "4281",
    "display" : "NASONI"
  },
  {
    "code" : "3707",
    "display" : "NASONINI (REWASAU) TK99100"
  },
  {
    "code" : "6245",
    "display" : "NASONINI(NALOTO) TK:987"
  },
  {
    "code" : "4607",
    "display" : "NASOQAQA(NASAU) TK2728"
  },
  {
    "code" : "5111",
    "display" : "NASOQAQA(YAV.NASOQAQA)"
  },
  {
    "code" : "120",
    "display" : "NASOQO"
  },
  {
    "code" : "3656",
    "display" : "NASOQO"
  },
  {
    "code" : "3815",
    "display" : "NASOQO(NABAITAVO) TK6162"
  },
  {
    "code" : "3698",
    "display" : "NASOQO(NASOQO) TK101102"
  },
  {
    "code" : "4165",
    "display" : "NASOQO(NASOVOTAVA) TK328329"
  },
  {
    "code" : "502",
    "display" : "NASOQO(SOMOSOMO) TK109-111"
  },
  {
    "code" : "5315",
    "display" : "NASOQODINA(YAV.NASOQO)"
  },
  {
    "code" : "2682",
    "display" : "NASORI(NAVIDAMU) TK605-607"
  },
  {
    "code" : "4642",
    "display" : "NASORINIBULA(VANUAKULA) TK40"
  },
  {
    "code" : "5501",
    "display" : "NASORIWACA(NAQARANI) TK267268"
  },
  {
    "code" : "5895",
    "display" : "NASORO TK348349"
  },
  {
    "code" : "6063",
    "display" : "NASOROABATI (NABITU) TK377"
  },
  {
    "code" : "5221",
    "display" : "NASOROI"
  },
  {
    "code" : "5222",
    "display" : "NASOROI(NOKONOKO) TK185"
  },
  {
    "code" : "3556",
    "display" : "NASOROIMATA(VANUAKULA) TK369"
  },
  {
    "code" : "3909",
    "display" : "NASOROIWACA TK100"
  },
  {
    "code" : "5679",
    "display" : "NASOROIWACA TK134-139"
  },
  {
    "code" : "5678",
    "display" : "NASOROIWACA TK99-103"
  },
  {
    "code" : "1215",
    "display" : "NASOROWA(NAKOROTARI) TK961"
  },
  {
    "code" : "2827",
    "display" : "NASOROWAQA"
  },
  {
    "code" : "6052",
    "display" : "NASOROWAQALIQALI TK384-386"
  },
  {
    "code" : "4163",
    "display" : "NASOSO(NASOVATAVA) TK330"
  },
  {
    "code" : "3108",
    "display" : "NASOSO(TABIA) TK524525"
  },
  {
    "code" : "5150",
    "display" : "NASOTO(NAIVUTU) TK311"
  },
  {
    "code" : "5309",
    "display" : "NASOTO(NARARAVOU) TK423"
  },
  {
    "code" : "1367",
    "display" : "NASOVAGA"
  },
  {
    "code" : "6079",
    "display" : "NASOVATA(VANUALEVU) TK480-483"
  },
  {
    "code" : "978",
    "display" : "NASOVU(DREKETI) TK661-663"
  },
  {
    "code" : "5899",
    "display" : "NASOWALE (MOKANI) TK340"
  },
  {
    "code" : "693",
    "display" : "NASOWAWA(NAGADOA) TK293"
  },
  {
    "code" : "2627",
    "display" : "NASUILAU TK630631"
  },
  {
    "code" : "6208",
    "display" : "NASUKU(QELEKURO) TK669"
  },
  {
    "code" : "971",
    "display" : "NASUVA(WELAGI) TK849-852"
  },
  {
    "code" : "2940",
    "display" : "NASUVAI(SOGOBIAU) TK6364"
  },
  {
    "code" : "4766",
    "display" : "NASUVANI(YAV.WAITOBO)"
  },
  {
    "code" : "1170",
    "display" : "NASUWAGA(NAYARABALE) TK200201"
  },
  {
    "code" : "3312",
    "display" : "NASUWEDUA"
  },
  {
    "code" : "278",
    "display" : "NATABU"
  },
  {
    "code" : "6031",
    "display" : "NATABU"
  },
  {
    "code" : "3313",
    "display" : "NATABUAKANA TK207"
  },
  {
    "code" : "3845",
    "display" : "NATABUBAI TK7879"
  },
  {
    "code" : "6390",
    "display" : "NATABUCAGI(NABULINI) TK75"
  },
  {
    "code" : "4067",
    "display" : "NATABUCEMU"
  },
  {
    "code" : "455",
    "display" : "NATABUDEROGO"
  },
  {
    "code" : "3356",
    "display" : "NATABUICOVI TK224"
  },
  {
    "code" : "1638",
    "display" : "NATABUILAVA TK256-259"
  },
  {
    "code" : "4285",
    "display" : "NATABUIVALU TK157-159"
  },
  {
    "code" : "6424",
    "display" : "NATABUIVALU TK32"
  },
  {
    "code" : "5561",
    "display" : "NATABUIVALU(KALOKOLEVU) TK:579"
  },
  {
    "code" : "5569",
    "display" : "NATABUIVALU(MUAIVUSO) TK:564"
  },
  {
    "code" : "3173",
    "display" : "NATABUIVALU(NAIRUKURUKU) TK123"
  },
  {
    "code" : "4370",
    "display" : "NATABUIVALU(NAVOLAU) TK107"
  },
  {
    "code" : "335",
    "display" : "NATABUKANIKANI-TK156158"
  },
  {
    "code" : "4603",
    "display" : "NATABUKARA"
  },
  {
    "code" : "3840",
    "display" : "NATABUKARAWA TK9293"
  },
  {
    "code" : "1920",
    "display" : "NATABUKENA(TUVUCA) TK4041"
  },
  {
    "code" : "4358",
    "display" : "NATABUNIUCA(YAV.BUA)"
  },
  {
    "code" : "4366",
    "display" : "NATABUNIUCA(YAV.BUA)"
  },
  {
    "code" : "5179",
    "display" : "NATABUQAU TK316317"
  },
  {
    "code" : "5086",
    "display" : "NATABUQAU(BURELEVU) TK382"
  },
  {
    "code" : "5292",
    "display" : "NATABUQAU(NABALESERE)TK413414"
  },
  {
    "code" : "4617",
    "display" : "NATABUQAU(NASUKAMAI) TK4546"
  },
  {
    "code" : "5502",
    "display" : "NATABUSERU(NAQARANI) TK271-275"
  },
  {
    "code" : "6291",
    "display" : "NATABUTALE (NAILEGA) TK756-760"
  },
  {
    "code" : "5239",
    "display" : "NATABUUVI(NAWAMAGIMAGI) TK164"
  },
  {
    "code" : "1050",
    "display" : "NATADRA(SAQANI) TK223224"
  },
  {
    "code" : "4608",
    "display" : "NATAGINI(NASAU) TK3536"
  },
  {
    "code" : "329",
    "display" : "NATAKALA(TAVUA) TK204205"
  },
  {
    "code" : "1475",
    "display" : "NATAKALA(WAILEVU) TK168-170"
  },
  {
    "code" : "6331",
    "display" : "NATAKALI"
  },
  {
    "code" : "5487",
    "display" : "NATAKI(NABUDRAU) TK182"
  },
  {
    "code" : "2731",
    "display" : "NATALAU(NASIGASIGA) TK740741"
  },
  {
    "code" : "480",
    "display" : "NATALAU(YASAWAIRARA) TK117-119"
  },
  {
    "code" : "203",
    "display" : "NATALAWA"
  },
  {
    "code" : "6175",
    "display" : "NATALEKOTO TK704"
  },
  {
    "code" : "5772",
    "display" : "NATAMAVAKARUA TK1015"
  },
  {
    "code" : "5969",
    "display" : "NATAQASIQASI(YAV.DRAVUNI OF DREKEINAKELO)"
  },
  {
    "code" : "5811",
    "display" : "NATAQIRI (NAQELEDAMU) TK283"
  },
  {
    "code" : "3151",
    "display" : "NATAQIRITAWA TK158"
  },
  {
    "code" : "5944",
    "display" : "NATARAIROVU TK15-17"
  },
  {
    "code" : "63",
    "display" : "NATARAQIYAWA"
  },
  {
    "code" : "5999",
    "display" : "NATARAWAU (BURETU) TK490491"
  },
  {
    "code" : "5545",
    "display" : "NATAU(TALU) TK440-443"
  },
  {
    "code" : "4170",
    "display" : "NATAUBULA(VATUTOKO) TK319-322"
  },
  {
    "code" : "1322",
    "display" : "NATAULAILAI(DAWARA) TK8485"
  },
  {
    "code" : "5740",
    "display" : "NATAUTE (OVEYA) TK11731174"
  },
  {
    "code" : "450",
    "display" : "NATAUVESI"
  },
  {
    "code" : "5051",
    "display" : "NATAUYA"
  },
  {
    "code" : "5052",
    "display" : "NATAUYA(DUGUDUGUTINAWAI)TK489A"
  },
  {
    "code" : "5053",
    "display" : "NATAUYA(KOROTIKI)TK488489491"
  },
  {
    "code" : "4618",
    "display" : "NATAUYA(NASUKAMAI) TK5354"
  },
  {
    "code" : "5054",
    "display" : "NATAUYA(OF DUGUDUGUTINAWAI)"
  },
  {
    "code" : "5055",
    "display" : "NATAUYA(OF KOROTIKI)"
  },
  {
    "code" : "5256",
    "display" : "NATAUYA(YAV.NATAUYA)"
  },
  {
    "code" : "266",
    "display" : "NATAVACAKE"
  },
  {
    "code" : "4043",
    "display" : "NATAVACOKO"
  },
  {
    "code" : "6391",
    "display" : "NATAVANI(NABULINI) TK76"
  },
  {
    "code" : "5773",
    "display" : "NATAVEA(NAKOROLEVU) TK1027"
  },
  {
    "code" : "6112",
    "display" : "NATAVEYA(EXTINCT) TK152"
  },
  {
    "code" : "5825",
    "display" : "NATAVISAU (RARALEVU) TK235-237"
  },
  {
    "code" : "4550",
    "display" : "NATAVO(NAWAIRUKU) TK463464"
  },
  {
    "code" : "2570",
    "display" : "NATAVO(YAV.NACAWA)"
  },
  {
    "code" : "5180",
    "display" : "NATAVURANI TK314315"
  },
  {
    "code" : "5087",
    "display" : "NATAVURANI TK378378A378C"
  },
  {
    "code" : "5321",
    "display" : "NATAVURANI(NABAQA) TK433"
  },
  {
    "code" : "280",
    "display" : "NATAWATAWADI"
  },
  {
    "code" : "1993",
    "display" : "NATEI(YAV.BATIKI)"
  },
  {
    "code" : "2019",
    "display" : "NATEI(YAV.VUVU)"
  },
  {
    "code" : "5127",
    "display" : "NATEKATEKACA(YAV.NAWAQALIVA)"
  },
  {
    "code" : "3336",
    "display" : "NATERUMAI"
  },
  {
    "code" : "5503",
    "display" : "NATERUMAI(NAQARANI) TK265266"
  },
  {
    "code" : "1029",
    "display" : "NATEWA(VALOVONI) TK262263"
  },
  {
    "code" : "494",
    "display" : "NATIA(COBE) TK235-239"
  },
  {
    "code" : "492",
    "display" : "NATIA(NACULA)TK213-218"
  },
  {
    "code" : "537",
    "display" : "NATIA(NATIA) TK203-204A"
  },
  {
    "code" : "1525",
    "display" : "NATIKO(MATASAWALEVU) TK407-409"
  },
  {
    "code" : "1528",
    "display" : "NATIKO(NAKAUGASELE) TK378382A"
  },
  {
    "code" : "6528",
    "display" : "NATIKOLOA"
  },
  {
    "code" : "5446",
    "display" : "NATIKORIWACA (MUANA) TK389"
  },
  {
    "code" : "6469",
    "display" : "NATIKOTIKO(NASAIBITU) TK882"
  },
  {
    "code" : "4517",
    "display" : "NATIKOVAKASAKEA"
  },
  {
    "code" : "1505",
    "display" : "NATIKOYADUA (KAVALA) TK387388"
  },
  {
    "code" : "1491",
    "display" : "NATIKOYADUA TK211"
  },
  {
    "code" : "1645",
    "display" : "NATIKOYADUA(JIOMA) TK288"
  },
  {
    "code" : "1662",
    "display" : "NATIKOYADUA(NACOMOTO)TK327328"
  },
  {
    "code" : "4441",
    "display" : "NATILIVA(YAV.NATILIVA)"
  },
  {
    "code" : "4336",
    "display" : "NATILIVAICAKE"
  },
  {
    "code" : "4337",
    "display" : "NATILIVAIRA(NAVUTULEVU)TK7677"
  },
  {
    "code" : "3736",
    "display" : "NATIROVE"
  },
  {
    "code" : "4804",
    "display" : "NATITIRO TK1024-1026"
  },
  {
    "code" : "2571",
    "display" : "NATIVA(YAV.NACAWA)"
  },
  {
    "code" : "5138",
    "display" : "NATIVI"
  },
  {
    "code" : "640",
    "display" : "NATIVI"
  },
  {
    "code" : "5139",
    "display" : "NATIVI(NAILAWA) TK268"
  },
  {
    "code" : "5112",
    "display" : "NATIVI(NAMARA) TK340340A"
  },
  {
    "code" : "1465",
    "display" : "NATO(NAMANUSA) TK119"
  },
  {
    "code" : "3772",
    "display" : "NATOA TK160"
  },
  {
    "code" : "3288",
    "display" : "NATOAIKA TK181"
  },
  {
    "code" : "1285",
    "display" : "NATOAIKA(VUNIVESI) TK511-513"
  },
  {
    "code" : "1341",
    "display" : "NATOBA"
  },
  {
    "code" : "1216",
    "display" : "NATOBU"
  },
  {
    "code" : "2748",
    "display" : "NATOBU"
  },
  {
    "code" : "6384",
    "display" : "NATOBULA(NABULINI) TK78"
  },
  {
    "code" : "5223",
    "display" : "NATOBUNIUCA(YAV.BUA)"
  },
  {
    "code" : "4939",
    "display" : "NATODAMU TK738739"
  },
  {
    "code" : "4901",
    "display" : "NATODAMU(NAOCOWASARA)TK796(EXT"
  },
  {
    "code" : "4940",
    "display" : "NATODAMU(YAV.NATODAMU)"
  },
  {
    "code" : "4659",
    "display" : "NATODAMU(YAV.NAWAIDINA)"
  },
  {
    "code" : "2703",
    "display" : "NATODO(TUVU) TK678"
  },
  {
    "code" : "5594",
    "display" : "NATODRE TK576577"
  },
  {
    "code" : "2863",
    "display" : "NATOGA"
  },
  {
    "code" : "6126",
    "display" : "NATOGADRAVU"
  },
  {
    "code" : "281",
    "display" : "NATOGO"
  },
  {
    "code" : "321",
    "display" : "NATOGO"
  },
  {
    "code" : "5551",
    "display" : "NATOKABAU(VUNISINU) TK420"
  },
  {
    "code" : "5310",
    "display" : "NATOKAIBURE TK418419"
  },
  {
    "code" : "5611",
    "display" : "NATOKALAU"
  },
  {
    "code" : "1488",
    "display" : "NATOKALAU(NAIKOROKORO) TK214"
  },
  {
    "code" : "3846",
    "display" : "NATOKALAU(NAVUTU) TK8283"
  },
  {
    "code" : "5465",
    "display" : "NATOKANI (SAVACA) TK401"
  },
  {
    "code" : "4532",
    "display" : "NATOKORIRI"
  },
  {
    "code" : "319",
    "display" : "NATOLEVU(NATOLEVU) TK247-249"
  },
  {
    "code" : "5281",
    "display" : "NATOLEVU(YAV.NATOLEVU)"
  },
  {
    "code" : "3721",
    "display" : "NATORAU TK1213"
  },
  {
    "code" : "4404",
    "display" : "NATOREDAMU(YAV.NADOKANA)"
  },
  {
    "code" : "1335",
    "display" : "NATOROTORO(LAUCALA) TK111"
  },
  {
    "code" : "707",
    "display" : "NATOSUI(NARUWAI) TK298299"
  },
  {
    "code" : "2089",
    "display" : "NATOTO"
  },
  {
    "code" : "6190",
    "display" : "NATOTO TK656"
  },
  {
    "code" : "2052",
    "display" : "NATOTO(YAVS.KELA)"
  },
  {
    "code" : "4351",
    "display" : "NATOTOK(YAV.NATOKEA)"
  },
  {
    "code" : "1346",
    "display" : "NATOVATU"
  },
  {
    "code" : "2612",
    "display" : "NATOVATU"
  },
  {
    "code" : "465",
    "display" : "NATOVATU(TECI) TK159-162"
  },
  {
    "code" : "2543",
    "display" : "NATOVATU(YAV.CIBACIBA)"
  },
  {
    "code" : "2074",
    "display" : "NATOVATU(YAV.NAKUMINI)"
  },
  {
    "code" : "6278",
    "display" : "NATOVOLA TK779-781"
  },
  {
    "code" : "609",
    "display" : "NATOVOLI(NAMUAVOIVOI) 452453"
  },
  {
    "code" : "698",
    "display" : "NATOVOLI(YAV.TAVUA)"
  },
  {
    "code" : "1584",
    "display" : "NATOVUMAI(DAVIQELE) TK57"
  },
  {
    "code" : "4815",
    "display" : "NATOWA"
  },
  {
    "code" : "4737",
    "display" : "NATUASALA"
  },
  {
    "code" : "3103",
    "display" : "NATUATUA"
  },
  {
    "code" : "3104",
    "display" : "NATUATUA(SASA) TK467468"
  },
  {
    "code" : "593",
    "display" : "NATUBALETA(BANIKEYA) TK422"
  },
  {
    "code" : "375",
    "display" : "NATUBAMASI"
  },
  {
    "code" : "396",
    "display" : "NATUBAMASI"
  },
  {
    "code" : "3637",
    "display" : "NATUBANIKULA"
  },
  {
    "code" : "560",
    "display" : "NATUBAREWA"
  },
  {
    "code" : "204",
    "display" : "NATUBASALUSALU"
  },
  {
    "code" : "1802",
    "display" : "NATUBESARA(NAICULAGA)TK948-950"
  },
  {
    "code" : "819",
    "display" : "NATUBUCO(DARIA)TK104105"
  },
  {
    "code" : "4425",
    "display" : "NATUBUNIUCA(VITAWA) TK8"
  },
  {
    "code" : "5896",
    "display" : "NATUGOLE (MOKANI) TK350"
  },
  {
    "code" : "4387",
    "display" : "NATUITATA"
  },
  {
    "code" : "5466",
    "display" : "NATUKAI(YAV.VUNIBUA)"
  },
  {
    "code" : "469",
    "display" : "NATUKANI(TAMUSUA) TK175-177"
  },
  {
    "code" : "5500",
    "display" : "NATUKOSOKOSO TK218219"
  },
  {
    "code" : "6317",
    "display" : "NATUKOSOKOSO TK807808"
  },
  {
    "code" : "2445",
    "display" : "NATUKOSOKOSO TK938940"
  },
  {
    "code" : "737",
    "display" : "NATUKOSOKOSO(KIOBO) TK22A"
  },
  {
    "code" : "6311",
    "display" : "NATUKOSOKUSO TK786-788"
  },
  {
    "code" : "3677",
    "display" : "NATUKUA TK271272"
  },
  {
    "code" : "662",
    "display" : "NATUKUTA(NAVAVE) TK230230A"
  },
  {
    "code" : "1818",
    "display" : "NATUKUTA(UDU) TK1003-1005"
  },
  {
    "code" : "515",
    "display" : "NATULA(SOMOSOMO) TK92-95"
  },
  {
    "code" : "3937",
    "display" : "NATUNU(EXTINCT) TK57A"
  },
  {
    "code" : "2005",
    "display" : "NATURI"
  },
  {
    "code" : "5443",
    "display" : "NATURU"
  },
  {
    "code" : "5970",
    "display" : "NATURU TK6364"
  },
  {
    "code" : "1564",
    "display" : "NATURU(NABOUWALU) TK454-456"
  },
  {
    "code" : "1051",
    "display" : "NATURUBU(VUNIWAI) TK240-242"
  },
  {
    "code" : "6090",
    "display" : "NATURUTURUKULA"
  },
  {
    "code" : "6091",
    "display" : "NATURUTURUKULA TK425-427"
  },
  {
    "code" : "5436",
    "display" : "NATUSARA TK321-324"
  },
  {
    "code" : "1562",
    "display" : "NATUSARA(DRAVUNI) TK482-484"
  },
  {
    "code" : "3722",
    "display" : "NATUSASA TK8"
  },
  {
    "code" : "3516",
    "display" : "NATUSASA(NASIROTU) TK282"
  },
  {
    "code" : "3540",
    "display" : "NATUSASA(NAVUREVURE) TK292293"
  },
  {
    "code" : "5514",
    "display" : "NATUTUNI(NAROCAKE) TK292-295"
  },
  {
    "code" : "2374",
    "display" : "NATUVAKASUKA TK714715"
  },
  {
    "code" : "2328",
    "display" : "NATUVAKASUKA(YAV.SAWAIEKE)"
  },
  {
    "code" : "2713",
    "display" : "NATUVATUVA(NABAVATU) TK682683"
  },
  {
    "code" : "6396",
    "display" : "NATUVAVANUA TK73"
  },
  {
    "code" : "683",
    "display" : "NATUVISAKORO(DAMA) TK267268"
  },
  {
    "code" : "3866",
    "display" : "NATUVORA"
  },
  {
    "code" : "3888",
    "display" : "NATUVORA TK1718"
  },
  {
    "code" : "3905",
    "display" : "NATUVORA(NAMUAMUA) TK81"
  },
  {
    "code" : "3896",
    "display" : "NATUVORA(VEIVATULOA) TK67"
  },
  {
    "code" : "2643",
    "display" : "NATUVU(NABUKADOGO) TK612"
  },
  {
    "code" : "188",
    "display" : "NATUVULEVU"
  },
  {
    "code" : "192",
    "display" : "NATUVULEVU TK:108-111"
  },
  {
    "code" : "2001",
    "display" : "NATUWAI"
  },
  {
    "code" : "377",
    "display" : "NATUWAI"
  },
  {
    "code" : "5697",
    "display" : "NAUA(NABOUTINI) TK182183"
  },
  {
    "code" : "5702",
    "display" : "NAUA(NABUKELEVU) TK188188A"
  },
  {
    "code" : "5657",
    "display" : "NAUABALE TK26-28"
  },
  {
    "code" : "3052",
    "display" : "NAUAICOLO(NAUA) TK841"
  },
  {
    "code" : "4158",
    "display" : "NAUAKULA(NARATA) TK344345"
  },
  {
    "code" : "1660",
    "display" : "NAUAUA(MUANISOLO) TK278279"
  },
  {
    "code" : "586",
    "display" : "NAUAVA(TILIVA) TK343344"
  },
  {
    "code" : "2936",
    "display" : "NAUCI"
  },
  {
    "code" : "1249",
    "display" : "NAUDRAU(SUENI) TK1002-1004"
  },
  {
    "code" : "1593",
    "display" : "NAULAGOLALI(KABARIKI) TK41-44"
  },
  {
    "code" : "721",
    "display" : "NAULANA"
  },
  {
    "code" : "2464",
    "display" : "NAULANA TK907908"
  },
  {
    "code" : "591",
    "display" : "NAULANA(BUA) TK332"
  },
  {
    "code" : "1691",
    "display" : "NAULANA(LEVUKA) TK516-518"
  },
  {
    "code" : "4842",
    "display" : "NAULANA(NAVUNIIVI) TK586"
  },
  {
    "code" : "2465",
    "display" : "NAULANA(YAV.NAVITILEVU)"
  },
  {
    "code" : "2637",
    "display" : "NAULI(DAKU) TK620621"
  },
  {
    "code" : "3442",
    "display" : "NAULU"
  },
  {
    "code" : "3443",
    "display" : "NAULU(NAVATUVULA) TK385386"
  },
  {
    "code" : "3145",
    "display" : "NAULUBOKOLA TK175"
  },
  {
    "code" : "3256",
    "display" : "NAULUCAVU TK356"
  },
  {
    "code" : "3348",
    "display" : "NAULUKAROA TK189190"
  },
  {
    "code" : "2391",
    "display" : "NAULUNI"
  },
  {
    "code" : "5566",
    "display" : "NAULUNI(LAMI) TK595"
  },
  {
    "code" : "4412",
    "display" : "NAULUNIKORO(TOGOVERE)TK4549"
  },
  {
    "code" : "2858",
    "display" : "NAULUNIVUAKA"
  },
  {
    "code" : "5257",
    "display" : "NAULUNIVUAKA TK123124"
  },
  {
    "code" : "3590",
    "display" : "NAULUNIVUAKA TK338339"
  },
  {
    "code" : "2910",
    "display" : "NAULUULU(MOUTA) TK78"
  },
  {
    "code" : "2303",
    "display" : "NAULUVATU"
  },
  {
    "code" : "2406",
    "display" : "NAULUVATU"
  },
  {
    "code" : "3557",
    "display" : "NAULUVATU"
  },
  {
    "code" : "6053",
    "display" : "NAULUVATU (LOMAINASAU) TK378"
  },
  {
    "code" : "6381",
    "display" : "NAULUVATU TK12971298"
  },
  {
    "code" : "3879",
    "display" : "NAULUVATU TK3435"
  },
  {
    "code" : "2454",
    "display" : "NAULUVATU TK924925"
  },
  {
    "code" : "1414",
    "display" : "NAULUVATU(BAIDAMUDAMU) TK567"
  },
  {
    "code" : "5716",
    "display" : "NAULUVATU(CAUTATA) TK11801181"
  },
  {
    "code" : "5900",
    "display" : "NAULUVATU(MOKANI) TK337339"
  },
  {
    "code" : "1633",
    "display" : "NAULUVATU(MUANISOLO) TK282-284"
  },
  {
    "code" : "5844",
    "display" : "NAULUVATU(NADALI) TK191"
  },
  {
    "code" : "5848",
    "display" : "NAULUVATU(NADURU) TK209"
  },
  {
    "code" : "5912",
    "display" : "NAULUVATU(NAILA) TK328329"
  },
  {
    "code" : "5516",
    "display" : "NAULUVATU(NAVAKA) TK:243-245"
  },
  {
    "code" : "5396",
    "display" : "NAULUVATU(NUKUI) TK80-82"
  },
  {
    "code" : "3914",
    "display" : "NAULUVATU(SALIADRAU) TK107108"
  },
  {
    "code" : "2090",
    "display" : "NAULUVATU(YAV.RUKURUKU)"
  },
  {
    "code" : "6266",
    "display" : "NAUMI(UCUNIVANUA) TK:950"
  },
  {
    "code" : "6082",
    "display" : "NAUMUNU (VUCI) TK433434"
  },
  {
    "code" : "2667",
    "display" : "NAUMUUMU(NAQUMU) TK639"
  },
  {
    "code" : "4767",
    "display" : "NAUSANA"
  },
  {
    "code" : "4768",
    "display" : "NAUSANA(NAIVOCO) TK879-881"
  },
  {
    "code" : "2141",
    "display" : "NAUSE(YAV.YATUKORO)"
  },
  {
    "code" : "1929",
    "display" : "NAUTO (URUONE) TK16"
  },
  {
    "code" : "1874",
    "display" : "NAUTO(DALICONI)TK69"
  },
  {
    "code" : "2956",
    "display" : "NAUTODAMU(VUNIVUTU) TK151152"
  },
  {
    "code" : "5749",
    "display" : "NAUTODUA TK1199-1203"
  },
  {
    "code" : "2375",
    "display" : "NAUTODUA(YAV.NAUTODUA)"
  },
  {
    "code" : "1375",
    "display" : "NAUTOKARAKARAWA TK22-25"
  },
  {
    "code" : "1899",
    "display" : "NAUTOLEVULEVU TK32"
  },
  {
    "code" : "5418",
    "display" : "NAUTONABO"
  },
  {
    "code" : "5480",
    "display" : "NAUTONABO(NABUDRAU) TK187-189"
  },
  {
    "code" : "3042",
    "display" : "NAUTONAWA(NABUBU) TK831"
  },
  {
    "code" : "5535",
    "display" : "NAUTONIBOKOI(NADORIA)TK455-457"
  },
  {
    "code" : "1646",
    "display" : "NAUTONITEI(JIOMA) TK293"
  },
  {
    "code" : "1713",
    "display" : "NAUTOQUMU TK1269-1271"
  },
  {
    "code" : "1061",
    "display" : "NAUTOSOLO TK243243B"
  },
  {
    "code" : "1154",
    "display" : "NAUTOVUSO(NATEWA) TK308-310"
  },
  {
    "code" : "3291",
    "display" : "NAUTU TK180"
  },
  {
    "code" : "1888",
    "display" : "NAUTU(MUALEVU)TK51-53A"
  },
  {
    "code" : "2106",
    "display" : "NAUTU(YAV.NAKOROTU)"
  },
  {
    "code" : "2555",
    "display" : "NAUTUTU(YAV.VUSAIRAMA)"
  },
  {
    "code" : "2584",
    "display" : "NAUTUTU(YAV.VUSAIRAMA)"
  },
  {
    "code" : "814",
    "display" : "NAUTUUTU"
  },
  {
    "code" : "2249",
    "display" : "NAUTUUTU TK336336A"
  },
  {
    "code" : "3003",
    "display" : "NAUTUUTU(LAGI) TK794795"
  },
  {
    "code" : "2816",
    "display" : "NAUWA"
  },
  {
    "code" : "6098",
    "display" : "NAUWAUWA (VUCI) TK411"
  },
  {
    "code" : "6120",
    "display" : "NAUWE TK159"
  },
  {
    "code" : "2518",
    "display" : "NAVA"
  },
  {
    "code" : "4630",
    "display" : "NAVACIA(NUBUMAKITA) TK7879"
  },
  {
    "code" : "156",
    "display" : "NAVADAMU(NADRUGU) TK2323A"
  },
  {
    "code" : "3668",
    "display" : "NAVADRA(NAKOROVOU) TK245246"
  },
  {
    "code" : "3938",
    "display" : "NAVADRUKAWA(C.S.A.) TK58"
  },
  {
    "code" : "4904",
    "display" : "NAVAIVAI(DAUSIGA) TK798798A"
  },
  {
    "code" : "2351",
    "display" : "NAVAIWAI"
  },
  {
    "code" : "453",
    "display" : "NAVAKA"
  },
  {
    "code" : "1323",
    "display" : "NAVAKA(DAWARA) TK82"
  },
  {
    "code" : "2323",
    "display" : "NAVAKA(NAWAIKAMA) TK739740"
  },
  {
    "code" : "1930",
    "display" : "NAVAKA(URUONE) TK20"
  },
  {
    "code" : "1290",
    "display" : "NAVAKA(WAILEVU) TK476477"
  },
  {
    "code" : "4262",
    "display" : "NAVAKABOKA(NABUTAUTAU) TK:24"
  },
  {
    "code" : "4778",
    "display" : "NAVAKABOTIYAVU"
  },
  {
    "code" : "4426",
    "display" : "NAVAKACACARA(VITAWA) TK99B"
  },
  {
    "code" : "6438",
    "display" : "NAVAKACAVATAKI"
  },
  {
    "code" : "2111",
    "display" : "NAVAKADA"
  },
  {
    "code" : "346",
    "display" : "NAVAKADEVO(NAVALA) TK131132"
  },
  {
    "code" : "12",
    "display" : "NAVAKADEVU"
  },
  {
    "code" : "594",
    "display" : "NAVAKAI(BANIKEYA) TK423424"
  },
  {
    "code" : "3543",
    "display" : "NAVAKAILOMA TK268"
  },
  {
    "code" : "3703",
    "display" : "NAVAKAISAI(NASOQO) TK118119"
  },
  {
    "code" : "3115",
    "display" : "NAVAKALAMA(NACEREYAGA) TK543"
  },
  {
    "code" : "5567",
    "display" : "NAVAKALECALECA TK594"
  },
  {
    "code" : "2838",
    "display" : "NAVAKALEVA (NASEKULA) TK342"
  },
  {
    "code" : "456",
    "display" : "NAVAKALOLO"
  },
  {
    "code" : "4946",
    "display" : "NAVAKALUTUNIQELE TK765"
  },
  {
    "code" : "4892",
    "display" : "NAVAKAMALUTUNABULA TK813A"
  },
  {
    "code" : "4893",
    "display" : "NAVAKAMALUTUNABULA(YAV.NAKASE)"
  },
  {
    "code" : "2963",
    "display" : "NAVAKAOTIWAWA"
  },
  {
    "code" : "4624",
    "display" : "NAVAKARAIVALU TK6364"
  },
  {
    "code" : "4780",
    "display" : "NAVAKARAVI(NAMUAMUA) TK874"
  },
  {
    "code" : "1529",
    "display" : "NAVAKARUKU(NAKORO) TK424"
  },
  {
    "code" : "3807",
    "display" : "NAVAKASIBI TK112"
  },
  {
    "code" : "3759",
    "display" : "NAVAKASIBI TK127"
  },
  {
    "code" : "3100",
    "display" : "NAVAKASOBU TK477478"
  },
  {
    "code" : "2299",
    "display" : "NAVAKATURAGA(YANUCA) TK365-367"
  },
  {
    "code" : "2281",
    "display" : "NAVAKATURAGA(YAV.NAVUTIWAI)"
  },
  {
    "code" : "1612",
    "display" : "NAVAKAUNU(TALAULIA) TK3233"
  },
  {
    "code" : "5080",
    "display" : "NAVAKAVUA"
  },
  {
    "code" : "1152",
    "display" : "NAVAKI(TUKAVESI) TK342-345"
  },
  {
    "code" : "2895",
    "display" : "NAVAKOCA"
  },
  {
    "code" : "1411",
    "display" : "NAVAKUBU(BAIDAMUDAMU) TK625"
  },
  {
    "code" : "4267",
    "display" : "NAVALA"
  },
  {
    "code" : "5275",
    "display" : "NAVALECAVA TK153"
  },
  {
    "code" : "4573",
    "display" : "NAVALEKAU(LAU) TK712713"
  },
  {
    "code" : "770",
    "display" : "NAVALEKULA (NAMALATA)TK 20"
  },
  {
    "code" : "775",
    "display" : "NAVALEKULA(NAMATARI) TK31-33"
  },
  {
    "code" : "798",
    "display" : "NAVALEKULA(WAISA) TK27"
  },
  {
    "code" : "4391",
    "display" : "NAVALELAWA"
  },
  {
    "code" : "4397",
    "display" : "NAVALELAWA"
  },
  {
    "code" : "4392",
    "display" : "NAVALELAWA(YAV.NAVATU)"
  },
  {
    "code" : "174",
    "display" : "NAVALEMAGIMAGI"
  },
  {
    "code" : "5282",
    "display" : "NAVALEVATU TK151"
  },
  {
    "code" : "3808",
    "display" : "NAVALI"
  },
  {
    "code" : "6064",
    "display" : "NAVALISARA (NABITU) TK373-375"
  },
  {
    "code" : "3427",
    "display" : "NAVALIVALI TK210"
  },
  {
    "code" : "182",
    "display" : "NAVANI"
  },
  {
    "code" : "3751",
    "display" : "NAVANIQA"
  },
  {
    "code" : "5316",
    "display" : "NAVANUACA(NARIRI) TK391-393"
  },
  {
    "code" : "6234",
    "display" : "NAVAROVARO TK955"
  },
  {
    "code" : "5859",
    "display" : "NAVASA"
  },
  {
    "code" : "6042",
    "display" : "NAVASA"
  },
  {
    "code" : "6194",
    "display" : "NAVASA (NAMENA) TK645646"
  },
  {
    "code" : "3210",
    "display" : "NAVASA(LUTU) TK19"
  },
  {
    "code" : "6268",
    "display" : "NAVASA(UCUNIVANUA) TK943944"
  },
  {
    "code" : "4868",
    "display" : "NAVASAVASA"
  },
  {
    "code" : "5240",
    "display" : "NAVASAVASA TK162163"
  },
  {
    "code" : "4660",
    "display" : "NAVASAVASA(NABUKADRA) TK936A"
  },
  {
    "code" : "4869",
    "display" : "NAVASAVASA(NAYAVUIRA) TK546"
  },
  {
    "code" : "4661",
    "display" : "NAVASAVASA(YAV.TOGA)"
  },
  {
    "code" : "4845",
    "display" : "NAVASIA(NAVUNIIVI) TK590591"
  },
  {
    "code" : "3584",
    "display" : "NAVASIA(VUNIDAWA) TK352"
  },
  {
    "code" : "856",
    "display" : "NAVASUA(DARIA) TK9091"
  },
  {
    "code" : "3920",
    "display" : "NAVATASI(NASOQO) TK115"
  },
  {
    "code" : "5017",
    "display" : "NAVATU"
  },
  {
    "code" : "3323",
    "display" : "NAVATU (VUISIGA) TK:213"
  },
  {
    "code" : "897",
    "display" : "NAVATU(NASAVU) TK190"
  },
  {
    "code" : "2338",
    "display" : "NAVATU(NUKULOA) TK821-823"
  },
  {
    "code" : "1250",
    "display" : "NAVATU(SUENI) TK1005-1007"
  },
  {
    "code" : "5018",
    "display" : "NAVATU(VEREVERE) TK10021002A"
  },
  {
    "code" : "783",
    "display" : "NAVATUDADABILA TK45"
  },
  {
    "code" : "5801",
    "display" : "NAVATUDAMU"
  },
  {
    "code" : "5799",
    "display" : "NAVATUDAMU(LOGANI) TK266"
  },
  {
    "code" : "3816",
    "display" : "NAVATUDUA(NABAITAVO) TK5960"
  },
  {
    "code" : "3725",
    "display" : "NAVATUDUA(NALUWAI) TK:23"
  },
  {
    "code" : "2693",
    "display" : "NAVATUDUA(RAVIRAVI) TK588589"
  },
  {
    "code" : "3483",
    "display" : "NAVATUKACA"
  },
  {
    "code" : "6439",
    "display" : "NAVATUKALI"
  },
  {
    "code" : "175",
    "display" : "NAVATULEVU"
  },
  {
    "code" : "2732",
    "display" : "NAVATULEVU"
  },
  {
    "code" : "1094",
    "display" : "NAVATUMA(WAIVUNIA) TK582"
  },
  {
    "code" : "1098",
    "display" : "NAVATUMAICAKE(WAIVUNIA) TK591"
  },
  {
    "code" : "2119",
    "display" : "NAVATUNI(WAITOVU) TK3032"
  },
  {
    "code" : "2150",
    "display" : "NAVATUNI(YAV.NAIRAGAVESI)"
  },
  {
    "code" : "2591",
    "display" : "NAVATUNI(YAV.NAIRAGAVESI)"
  },
  {
    "code" : "36",
    "display" : "NAVATUNIMARAVU"
  },
  {
    "code" : "5258",
    "display" : "NAVATUNIMARAVU TK133134"
  },
  {
    "code" : "5207",
    "display" : "NAVATUNITEDRE"
  },
  {
    "code" : "5181",
    "display" : "NAVATUSARA(YAV.NASOQO)"
  },
  {
    "code" : "2683",
    "display" : "NAVATUTOKA(NAVIDAMU) TK602603"
  },
  {
    "code" : "4413",
    "display" : "NAVATUVAKA(YAV.NAVITINI)"
  },
  {
    "code" : "5199",
    "display" : "NAVATUVOKA(NAYAULEVU)TK284-286"
  },
  {
    "code" : "4073",
    "display" : "NAVATUVORIRI"
  },
  {
    "code" : "2329",
    "display" : "NAVAU"
  },
  {
    "code" : "6535",
    "display" : "NAVAU"
  },
  {
    "code" : "5690",
    "display" : "NAVAU TK155157"
  },
  {
    "code" : "561",
    "display" : "NAVAU(BUA) TK355"
  },
  {
    "code" : "4300",
    "display" : "NAVAU(KOROVOU) TK 7273"
  },
  {
    "code" : "2366",
    "display" : "NAVAU(SAWAIEKE) TK748749"
  },
  {
    "code" : "2360",
    "display" : "NAVAU(YAV.NAVURE)"
  },
  {
    "code" : "5826",
    "display" : "NAVAU(YAV.NOKONOKO)"
  },
  {
    "code" : "5099",
    "display" : "NAVAUCAGA(NABOKA) TK343"
  },
  {
    "code" : "2107",
    "display" : "NAVAULEKA(YAV.WAILAILAI)"
  },
  {
    "code" : "6501",
    "display" : "NAVAUQA(NAMOTO) TK103"
  },
  {
    "code" : "1875",
    "display" : "NAVAUVAU(DALICONI)TK70"
  },
  {
    "code" : "3474",
    "display" : "NAVAVA"
  },
  {
    "code" : "1108",
    "display" : "NAVAVA(NAWENI) TK625"
  },
  {
    "code" : "3773",
    "display" : "NAVEICOLEI TK154159"
  },
  {
    "code" : "3594",
    "display" : "NAVEICOVATU TK344345"
  },
  {
    "code" : "3161",
    "display" : "NAVEIDRAVO TK163"
  },
  {
    "code" : "4719",
    "display" : "NAVEIDRAVO(SOWA) TK833834"
  },
  {
    "code" : "3032",
    "display" : "NAVEIDREDRE(GEVO) TK874875"
  },
  {
    "code" : "6297",
    "display" : "NAVEIKILAISAUTU TK755"
  },
  {
    "code" : "4604",
    "display" : "NAVEIQALI(ROKOVUAKA) TK676677"
  },
  {
    "code" : "4713",
    "display" : "NAVEIQAQA"
  },
  {
    "code" : "2344",
    "display" : "NAVEIQARAVI TK760761"
  },
  {
    "code" : "4310",
    "display" : "NAVEISAMA"
  },
  {
    "code" : "1313",
    "display" : "NAVEITOTAKI(DAWARA) TK7980"
  },
  {
    "code" : "2392",
    "display" : "NAVEIVORATI TK791792"
  },
  {
    "code" : "4670",
    "display" : "NAVEIWAVUKA"
  },
  {
    "code" : "5019",
    "display" : "NAVEIWAVUKA"
  },
  {
    "code" : "3324",
    "display" : "NAVEIWAVUKA TK214"
  },
  {
    "code" : "4689",
    "display" : "NAVEIWAVUKA(KAVULA) TK952"
  },
  {
    "code" : "4969",
    "display" : "NAVEIWAVUKA(NAMARAI) TK962"
  },
  {
    "code" : "4950",
    "display" : "NAVEIWAVUKA(NAMARAI) TK998"
  },
  {
    "code" : "5020",
    "display" : "NAVEIWAVUKA(VEREVERE) TK1011"
  },
  {
    "code" : "3921",
    "display" : "NAVEIYARAKI(NASOQO) TK113114"
  },
  {
    "code" : "5695",
    "display" : "NAVEKUCI(WAINIYABIA) TK146147"
  },
  {
    "code" : "1513",
    "display" : "NAVERAULEVU(LAWAKI) TK398-401"
  },
  {
    "code" : "3625",
    "display" : "NAVERE(SAUMAKIA) TK473"
  },
  {
    "code" : "3600",
    "display" : "NAVERE(SEREA) TK:333"
  },
  {
    "code" : "3568",
    "display" : "NAVERE(WAINAWAQA) TK320"
  },
  {
    "code" : "3146",
    "display" : "NAVESI"
  },
  {
    "code" : "948",
    "display" : "NAVESI"
  },
  {
    "code" : "6351",
    "display" : "NAVESI TK10561057"
  },
  {
    "code" : "3147",
    "display" : "NAVESI TK174B"
  },
  {
    "code" : "4895",
    "display" : "NAVESI(DAUSIGA) TK797797A"
  },
  {
    "code" : "1452",
    "display" : "NAVESI(MATANUKU) TK149"
  },
  {
    "code" : "5302",
    "display" : "NAVESI(NAILUVA) TK400"
  },
  {
    "code" : "1235",
    "display" : "NAVESI(SATULAKI) TK988989"
  },
  {
    "code" : "1276",
    "display" : "NAVESI(WAILEVU) TK455-458"
  },
  {
    "code" : "5113",
    "display" : "NAVESI(YAV.NAVESI)"
  },
  {
    "code" : "1015",
    "display" : "NAVESIBASAGA"
  },
  {
    "code" : "4252",
    "display" : "NAVESIQIANI"
  },
  {
    "code" : "1319",
    "display" : "NAVETABANI"
  },
  {
    "code" : "2783",
    "display" : "NAVETATABUA(BATINIKAMA) TK444"
  },
  {
    "code" : "3752",
    "display" : "NAVETAU"
  },
  {
    "code" : "5860",
    "display" : "NAVETAU TK181"
  },
  {
    "code" : "3188",
    "display" : "NAVETAU(VUNIDUBU) TK142"
  },
  {
    "code" : "898",
    "display" : "NAVEWA(NASAVU) TK191"
  },
  {
    "code" : "2911",
    "display" : "NAVIALOA(MOUTA) TK80"
  },
  {
    "code" : "738",
    "display" : "NAVIAVIA(KIOBO) TK67"
  },
  {
    "code" : "6167",
    "display" : "NAVICA TK608"
  },
  {
    "code" : "3014",
    "display" : "NAVICIKO(VITINA) TK805"
  },
  {
    "code" : "1401",
    "display" : "NAVICIYAGA"
  },
  {
    "code" : "6087",
    "display" : "NAVICO (VUCI) TK:418419"
  },
  {
    "code" : "2773",
    "display" : "NAVICOLOA(VESI) TK223"
  },
  {
    "code" : "1324",
    "display" : "NAVICOLOWA"
  },
  {
    "code" : "2624",
    "display" : "NAVIDALO"
  },
  {
    "code" : "6176",
    "display" : "NAVIDAMU(BURELEVU) TK699700"
  },
  {
    "code" : "1291",
    "display" : "NAVIDAMU(WAILEVU)TK469-472"
  },
  {
    "code" : "4497",
    "display" : "NAVIDAWA(MATAWAILEVU) TK612"
  },
  {
    "code" : "2885",
    "display" : "NAVIEREA"
  },
  {
    "code" : "2843",
    "display" : "NAVILEU"
  },
  {
    "code" : "877",
    "display" : "NAVILOBO(MAKOLEI) TK223224"
  },
  {
    "code" : "920",
    "display" : "NAVILOBO(SAOLO) TK199"
  },
  {
    "code" : "925",
    "display" : "NAVILOBO(SAWANI) TK177"
  },
  {
    "code" : "6375",
    "display" : "NAVINAKA TK1312-1314"
  },
  {
    "code" : "342",
    "display" : "NAVINOJI(LEWA) TK169-173"
  },
  {
    "code" : "4108",
    "display" : "NAVIRAGATA"
  },
  {
    "code" : "2950",
    "display" : "NAVIRI(VUNIVUTU) TK172173"
  },
  {
    "code" : "3569",
    "display" : "NAVIRIBALE TK319"
  },
  {
    "code" : "279",
    "display" : "NAVIRILIBU"
  },
  {
    "code" : "3283",
    "display" : "NAVIRITU"
  },
  {
    "code" : "2760",
    "display" : "NAVIRIWALE(MUANAIRA)TK200200A"
  },
  {
    "code" : "754",
    "display" : "NAVIRO(NADIVAKARUA) TK6869"
  },
  {
    "code" : "3708",
    "display" : "NAVIRO(REWASAU) TK92"
  },
  {
    "code" : "1530",
    "display" : "NAVIROBA(NAKORO) TK425-427"
  },
  {
    "code" : "857",
    "display" : "NAVIROVIRO"
  },
  {
    "code" : "858",
    "display" : "NAVIROVIRO(DARIA) TK87-89"
  },
  {
    "code" : "2660",
    "display" : "NAVISALALA(NAKALOU) TK668669"
  },
  {
    "code" : "5231",
    "display" : "NAVISAMA(NARARA) TK139140"
  },
  {
    "code" : "2992",
    "display" : "NAVISENI(WAILEVU) TK19"
  },
  {
    "code" : "1314",
    "display" : "NAVISERE(DAWARA) TK76"
  },
  {
    "code" : "5509",
    "display" : "NAVISERE(NAQARANI) TK:286287"
  },
  {
    "code" : "6070",
    "display" : "NAVISILA TK472-475"
  },
  {
    "code" : "2112",
    "display" : "NAVISIO(YAV.SILAICOLO)"
  },
  {
    "code" : "1327",
    "display" : "NAVISOI(DAWARA) EXT TK70"
  },
  {
    "code" : "493",
    "display" : "NAVITABUA (NACULA) TK:219-226"
  },
  {
    "code" : "498",
    "display" : "NAVITABUA(NAVOTUA) TK240241"
  },
  {
    "code" : "359",
    "display" : "NAVITARUTARU"
  },
  {
    "code" : "3223",
    "display" : "NAVITILEVU TK24"
  },
  {
    "code" : "6139",
    "display" : "NAVITILEVU TK567"
  },
  {
    "code" : "3847",
    "display" : "NAVITILEVU TK8586"
  },
  {
    "code" : "4576",
    "display" : "NAVITILEVU(LAU) TK673673A"
  },
  {
    "code" : "3867",
    "display" : "NAVITILEVU(NAVUNIBUA) TK5657"
  },
  {
    "code" : "3893",
    "display" : "NAVITILEVU(QILAI) TK1314"
  },
  {
    "code" : "4625",
    "display" : "NAVITILEVU(VANUAKULA) TK57"
  },
  {
    "code" : "3874",
    "display" : "NAVITILEVU(VEIVATULOA) TK:8"
  },
  {
    "code" : "344",
    "display" : "NAVITINI(NAGATAGATA) TK166168"
  },
  {
    "code" : "5236",
    "display" : "NAVITINI(NAVUAGA) TK189"
  },
  {
    "code" : "5259",
    "display" : "NAVITINI(REWASA) TK136137"
  },
  {
    "code" : "4359",
    "display" : "NAVITINI(YAV.NAVITINI)"
  },
  {
    "code" : "4846",
    "display" : "NAVITIVANUA(NAVUNIIVI) TK594"
  },
  {
    "code" : "2844",
    "display" : "NAVIURA(NASEKULA) TK272"
  },
  {
    "code" : "6099",
    "display" : "NAVIYABAKI TK404405"
  },
  {
    "code" : "149",
    "display" : "NAVIYAGOIRATU TK1818A"
  },
  {
    "code" : "5645",
    "display" : "NAVIYARAKI TK46-48"
  },
  {
    "code" : "4263",
    "display" : "NAVIYARAKI(NUBUTAUTAU) TK19"
  },
  {
    "code" : "201",
    "display" : "NAVO"
  },
  {
    "code" : "4183",
    "display" : "NAVO"
  },
  {
    "code" : "4184",
    "display" : "NAVO(TAVUA) TK421421A"
  },
  {
    "code" : "847",
    "display" : "NAVOA(DARIA) TK96"
  },
  {
    "code" : "2912",
    "display" : "NAVOALEVU"
  },
  {
    "code" : "1302",
    "display" : "NAVOATU(BATIRI) TK63"
  },
  {
    "code" : "1294",
    "display" : "NAVOAWAKA(NAKASA) TK504505"
  },
  {
    "code" : "382",
    "display" : "NAVOCOTIA"
  },
  {
    "code" : "3304",
    "display" : "NAVOKA"
  },
  {
    "code" : "2120",
    "display" : "NAVOKA TK27-29"
  },
  {
    "code" : "3195",
    "display" : "NAVOKA(NABEWA) TK:150"
  },
  {
    "code" : "3174",
    "display" : "NAVOKA(NAIRUKURUKU) TK121"
  },
  {
    "code" : "2849",
    "display" : "NAVOKA(NASEKULA) TK255"
  },
  {
    "code" : "2271",
    "display" : "NAVOKA(NASESARA) TK300301"
  },
  {
    "code" : "4626",
    "display" : "NAVOKA(VANUAKULA) TK60"
  },
  {
    "code" : "2113",
    "display" : "NAVOKA(VATUKALO) TK:63-65"
  },
  {
    "code" : "5472",
    "display" : "NAVOKAI TK378379"
  },
  {
    "code" : "2114",
    "display" : "NAVOKATIKOIRA(VATUKALO)TK6667"
  },
  {
    "code" : "4662",
    "display" : "NAVOKAVOKA"
  },
  {
    "code" : "4870",
    "display" : "NAVOKAVOKA"
  },
  {
    "code" : "4871",
    "display" : "NAVOKAVOKA TK536537"
  },
  {
    "code" : "6508",
    "display" : "NAVOKAVOKA(NAMOTO) TK110"
  },
  {
    "code" : "4038",
    "display" : "NAVOLA"
  },
  {
    "code" : "5413",
    "display" : "NAVOLAU (VUNUKU) TK41-43"
  },
  {
    "code" : "5360",
    "display" : "NAVOLAU TK67101"
  },
  {
    "code" : "364",
    "display" : "NAVOLE"
  },
  {
    "code" : "390",
    "display" : "NAVOLE"
  },
  {
    "code" : "663",
    "display" : "NAVOLISERE(NAVAVE) TK232232A"
  },
  {
    "code" : "5121",
    "display" : "NAVOLIVOLI(BURELEVU)TK386"
  },
  {
    "code" : "2927",
    "display" : "NAVOLIVOLI(NASASA) TK9293"
  },
  {
    "code" : "4847",
    "display" : "NAVOLIVOLI(NAVUNIIVI) TK595"
  },
  {
    "code" : "4970",
    "display" : "NAVOLIVOLI(YAV.NAVUNISAQIWA)"
  },
  {
    "code" : "4643",
    "display" : "NAVOLIVOLI(YAVUSA SALILI)"
  },
  {
    "code" : "5293",
    "display" : "NAVONO(NABALESERE)TK411412"
  },
  {
    "code" : "4671",
    "display" : "NAVONO(NABUKADRA) TK948"
  },
  {
    "code" : "5021",
    "display" : "NAVONO(VEREVERE) TK1000"
  },
  {
    "code" : "1378",
    "display" : "NAVONOVAKARUA"
  },
  {
    "code" : "1217",
    "display" : "NAVONU(NAKOROUTARI) TK962"
  },
  {
    "code" : "1231",
    "display" : "NAVONU(SATULAKI) TK979"
  },
  {
    "code" : "3235",
    "display" : "NAVORA TK433434"
  },
  {
    "code" : "4317",
    "display" : "NAVORAGA"
  },
  {
    "code" : "4318",
    "display" : "NAVORAGA(NABUKE) TK87-89"
  },
  {
    "code" : "5921",
    "display" : "NAVORARA TK50"
  },
  {
    "code" : "5980",
    "display" : "NAVORARA(VUNIVAIVAI) TK36-38"
  },
  {
    "code" : "11",
    "display" : "NAVORAU"
  },
  {
    "code" : "3015",
    "display" : "NAVOROGA(VITINA) TK806"
  },
  {
    "code" : "4311",
    "display" : "NAVOSABALE"
  },
  {
    "code" : "5732",
    "display" : "NAVOSAKOLEKOLE TK1257-1260"
  },
  {
    "code" : "2031",
    "display" : "NAVOSATUICAKE"
  },
  {
    "code" : "4536",
    "display" : "NAVOSAVOSAWAI TK469470"
  },
  {
    "code" : "5861",
    "display" : "NAVOSAWAKANI"
  },
  {
    "code" : "2470",
    "display" : "NAVOSAYALEWA"
  },
  {
    "code" : "2455",
    "display" : "NAVOSAYALEWA(YAV.NASOQO)"
  },
  {
    "code" : "4795",
    "display" : "NAVOTA"
  },
  {
    "code" : "4805",
    "display" : "NAVOTA TK10331033A"
  },
  {
    "code" : "3269",
    "display" : "NAVOTU TK397"
  },
  {
    "code" : "5552",
    "display" : "NAVOTU(VUNISINU) TK414415A"
  },
  {
    "code" : "771",
    "display" : "NAVOTUA(NAMALATA) TK2425"
  },
  {
    "code" : "4427",
    "display" : "NAVOTUA(VITAWA) TK11"
  },
  {
    "code" : "610",
    "display" : "NAVOTUVOTU TK454455"
  },
  {
    "code" : "699",
    "display" : "NAVOTUVOTU(YAV.TAVUA)"
  },
  {
    "code" : "3033",
    "display" : "NAVUA(GEVO) CSA TK:871 EXTINCT"
  },
  {
    "code" : "1619",
    "display" : "NAVUADRALA(NALOTU) TK8182"
  },
  {
    "code" : "600",
    "display" : "NAVUAIVEI(GALOA) TK433"
  },
  {
    "code" : "4243",
    "display" : "NAVUAKORO"
  },
  {
    "code" : "4872",
    "display" : "NAVUANI(NADREKELI) TK538539"
  },
  {
    "code" : "664",
    "display" : "NAVUANI(NAVAVE) TK233233A"
  },
  {
    "code" : "4829",
    "display" : "NAVUANI(NUKUBALAVU) TK564-566"
  },
  {
    "code" : "4830",
    "display" : "NAVUANI(YAV.NAGILOGILO)"
  },
  {
    "code" : "665",
    "display" : "NAVUANI(YAV.NAGILOGILO)"
  },
  {
    "code" : "4873",
    "display" : "NAVUANI(YAV.NAQELEDAMU)"
  },
  {
    "code" : "6130",
    "display" : "NAVUANILOKA"
  },
  {
    "code" : "5070",
    "display" : "NAVUANIU"
  },
  {
    "code" : "5071",
    "display" : "NAVUANIU(YAV.VATUKORO)"
  },
  {
    "code" : "5572",
    "display" : "NAVUANIWI(MATAISAU)(WALU)"
  },
  {
    "code" : "1502",
    "display" : "NAVUATU(NAVUATU) TK179-181   test"
  },
  {
    "code" : "1257",
    "display" : "NAVUAVUA"
  },
  {
    "code" : "550",
    "display" : "NAVUAVUA(BUA) TK326 (CSA) EXT"
  },
  {
    "code" : "2761",
    "display" : "NAVUAVUA(MUANAIRA) TK193"
  },
  {
    "code" : "551",
    "display" : "NAVUAVUA(NAVOTUA)TK367"
  },
  {
    "code" : "878",
    "display" : "NAVUCIVUCI(MAKOLEI) TK221"
  },
  {
    "code" : "921",
    "display" : "NAVUCIVUCI(SAOLO) TK202"
  },
  {
    "code" : "926",
    "display" : "NAVUCIVUCI(SAWANI) TK175"
  },
  {
    "code" : "5081",
    "display" : "NAVUCU"
  },
  {
    "code" : "6318",
    "display" : "NAVUCU(VEINUQA) TK809-811"
  },
  {
    "code" : "1852",
    "display" : "NAVUCUNIMASI(NAROI) TK420-422"
  },
  {
    "code" : "2414",
    "display" : "NAVUDRAU TK852-855"
  },
  {
    "code" : "2346",
    "display" : "NAVUDRAU(YAV.NAKORO)"
  },
  {
    "code" : "4352",
    "display" : "NAVUDRAU(YAV.NAVUDRAU)"
  },
  {
    "code" : "6191",
    "display" : "NAVUGA TK663664"
  },
  {
    "code" : "4992",
    "display" : "NAVUGA(NAMARAI) TK996"
  },
  {
    "code" : "4954",
    "display" : "NAVUGA(VEREVERE) TK1008"
  },
  {
    "code" : "6494",
    "display" : "NAVUGALOKIA(NAMOTO) TK115116"
  },
  {
    "code" : "6021",
    "display" : "NAVUI (NABOUCIWA) TK543544"
  },
  {
    "code" : "3097",
    "display" : "NAVUILAGI(EXTINCT) TK500"
  },
  {
    "code" : "3591",
    "display" : "NAVUIMAKO TK341"
  },
  {
    "code" : "1871",
    "display" : "NAVUIRA(CIKOBIA)TK83"
  },
  {
    "code" : "2209",
    "display" : "NAVUIVULAIRA TK162163"
  },
  {
    "code" : "5930",
    "display" : "NAVUKAMAI(YAV.DAUNOCO)"
  },
  {
    "code" : "263",
    "display" : "NAVUKE"
  },
  {
    "code" : "1112",
    "display" : "NAVUKEYA(NAWENI) TK629"
  },
  {
    "code" : "6441",
    "display" : "NAVUKUTA TK825826"
  },
  {
    "code" : "595",
    "display" : "NAVULAI(BANIKEYA) TK416-420"
  },
  {
    "code" : "4142",
    "display" : "NAVULASE(YAVULO) TK 1415"
  },
  {
    "code" : "5327",
    "display" : "NAVULEKA"
  },
  {
    "code" : "3683",
    "display" : "NAVULI(MATAIWAILEVU) TK255256"
  },
  {
    "code" : "1726",
    "display" : "NAVULOA"
  },
  {
    "code" : "4398",
    "display" : "NAVULOA"
  },
  {
    "code" : "801",
    "display" : "NAVULOA(COGEA) TK131"
  },
  {
    "code" : "601",
    "display" : "NAVULOA(GALOA) TK436437"
  },
  {
    "code" : "4399",
    "display" : "NAVULOA(NAIVUVUNI) TK19B"
  },
  {
    "code" : "4649",
    "display" : "NAVUNASI"
  },
  {
    "code" : "4743",
    "display" : "NAVUNASI(DELAIYADUA) TK904"
  },
  {
    "code" : "4650",
    "display" : "NAVUNASI(NABUKADRA) TK921A"
  },
  {
    "code" : "4651",
    "display" : "NAVUNASI(YAV.KAVULA)"
  },
  {
    "code" : "3696",
    "display" : "NAVUNAYAROKALOU TK112113"
  },
  {
    "code" : "3558",
    "display" : "NAVUNIBALAWA TK364"
  },
  {
    "code" : "4542",
    "display" : "NAVUNIBAU"
  },
  {
    "code" : "6385",
    "display" : "NAVUNIBITU(NABULINI) TK77"
  },
  {
    "code" : "3544",
    "display" : "NAVUNIBITUKAU TK271"
  },
  {
    "code" : "4761",
    "display" : "NAVUNIBOKOI"
  },
  {
    "code" : "4874",
    "display" : "NAVUNIBOKOI TK548549"
  },
  {
    "code" : "4875",
    "display" : "NAVUNIBOKOI(YAV.NAVATU)"
  },
  {
    "code" : "6456",
    "display" : "NAVUNIBUA TK873874"
  },
  {
    "code" : "602",
    "display" : "NAVUNIBUA(GALOA) TK434"
  },
  {
    "code" : "3236",
    "display" : "NAVUNIBUA(LASELEVU) TK:438"
  },
  {
    "code" : "3292",
    "display" : "NAVUNIBULUMAU"
  },
  {
    "code" : "1393",
    "display" : "NAVUNICAU(VATUVONU) TK49"
  },
  {
    "code" : "130",
    "display" : "NAVUNIDAMANU"
  },
  {
    "code" : "3211",
    "display" : "NAVUNIDANIDANI TK23"
  },
  {
    "code" : "5100",
    "display" : "NAVUNIDAWA(YAV.NANOKO)"
  },
  {
    "code" : "5151",
    "display" : "NAVUNIDERUA(NAIVUTU) TK309310"
  },
  {
    "code" : "3848",
    "display" : "NAVUNIDILO TK8081"
  },
  {
    "code" : "6254",
    "display" : "NAVUNIDILO TK983"
  },
  {
    "code" : "4472",
    "display" : "NAVUNIDOI(BURENITU) TK634-637"
  },
  {
    "code" : "3533",
    "display" : "NAVUNIDRALA TK272273"
  },
  {
    "code" : "4876",
    "display" : "NAVUNIDRIVI TK550551"
  },
  {
    "code" : "4877",
    "display" : "NAVUNIDRIVI(YAV.NAQAMULAGI)"
  },
  {
    "code" : "805",
    "display" : "NAVUNIDROU"
  },
  {
    "code" : "3284",
    "display" : "NAVUNIDROU(WAIRUARUA)TK406407"
  },
  {
    "code" : "71",
    "display" : "NAVUNIIVI"
  },
  {
    "code" : "3212",
    "display" : "NAVUNIKAVIKA TK1415"
  },
  {
    "code" : "6326",
    "display" : "NAVUNIKAVIKA TK736"
  },
  {
    "code" : "487",
    "display" : "NAVUNIKAVIKA(NACULA) TK210-212"
  },
  {
    "code" : "6298",
    "display" : "NAVUNIKAVIKA(NAILEGA)TK740-742"
  },
  {
    "code" : "3328",
    "display" : "NAVUNIKESA TK203"
  },
  {
    "code" : "4903",
    "display" : "NAVUNIKOKA(BURELOA) TK764"
  },
  {
    "code" : "6279",
    "display" : "NAVUNIKOKA(BURERUA) TK782783"
  },
  {
    "code" : "5022",
    "display" : "NAVUNIKOKA(YAV.TOKAIMALO)"
  },
  {
    "code" : "3272",
    "display" : "NAVUNIKORO(NAKOROSULE) TK:376"
  },
  {
    "code" : "708",
    "display" : "NAVUNIKUSIMA TK300-300D"
  },
  {
    "code" : "6519",
    "display" : "NAVUNILALI"
  },
  {
    "code" : "5114",
    "display" : "NAVUNILOCI"
  },
  {
    "code" : "6432",
    "display" : "NAVUNIMAKO"
  },
  {
    "code" : "4502",
    "display" : "NAVUNIMAKO(NAUSORI) TK628"
  },
  {
    "code" : "4554",
    "display" : "NAVUNIMASEI(SOWERI) TK434"
  },
  {
    "code" : "552",
    "display" : "NAVUNIMAVULE(BUA) TK323324"
  },
  {
    "code" : "553",
    "display" : "NAVUNIMAVULE(NAVOTUA) TK366"
  },
  {
    "code" : "1353",
    "display" : "NAVUNIME"
  },
  {
    "code" : "6293",
    "display" : "NAVUNIMOKOSOI TK773-776"
  },
  {
    "code" : "3817",
    "display" : "NAVUNIMONO"
  },
  {
    "code" : "3798",
    "display" : "NAVUNINIU"
  },
  {
    "code" : "3711",
    "display" : "NAVUNINOKONOKO"
  },
  {
    "code" : "31",
    "display" : "NAVUNIREWA"
  },
  {
    "code" : "4482",
    "display" : "NAVUNIREWA"
  },
  {
    "code" : "4483",
    "display" : "NAVUNIREWA CSA TK 609 EXTINCT"
  },
  {
    "code" : "5168",
    "display" : "NAVUNIREWA TK321322"
  },
  {
    "code" : "5260",
    "display" : "NAVUNIREWA(REWASA) TK138"
  },
  {
    "code" : "5056",
    "display" : "NAVUNIREWA(YAV.NAVITINI)"
  },
  {
    "code" : "788",
    "display" : "NAVUNIRIVARIVA TK3940"
  },
  {
    "code" : "3391",
    "display" : "NAVUNISA"
  },
  {
    "code" : "3143",
    "display" : "NAVUNISACIRIMAI TK161"
  },
  {
    "code" : "6209",
    "display" : "NAVUNISALATO TK665666"
  },
  {
    "code" : "5067",
    "display" : "NAVUNISALATO(YAV.VATUKORO)"
  },
  {
    "code" : "4533",
    "display" : "NAVUNISEI(NAMARA)TK460460A"
  },
  {
    "code" : "6299",
    "display" : "NAVUNISINU TK753754"
  },
  {
    "code" : "6359",
    "display" : "NAVUNISISISI(SAVU) TK1074"
  },
  {
    "code" : "3162",
    "display" : "NAVUNISOLE TK166167"
  },
  {
    "code" : "1342",
    "display" : "NAVUNISOWAQA"
  },
  {
    "code" : "2400",
    "display" : "NAVUNITAVOLA(YADUA) TK809810"
  },
  {
    "code" : "2330",
    "display" : "NAVUNITAVOLA(YAV.NAIKASAKASA)"
  },
  {
    "code" : "3642",
    "display" : "NAVUNITIVI(LUTU) TK278280"
  },
  {
    "code" : "4738",
    "display" : "NAVUNITIVI(YAV.NAWAQA)"
  },
  {
    "code" : "147",
    "display" : "NAVUNITO"
  },
  {
    "code" : "6392",
    "display" : "NAVUNIUTO(NABULINI) TK74"
  },
  {
    "code" : "3818",
    "display" : "NAVUNIVASA(NABAITAVO)-TK 6364"
  },
  {
    "code" : "4449",
    "display" : "NAVUNIVAU(VUNITOGOLOA) TK29"
  },
  {
    "code" : "4547",
    "display" : "NAVUNIVESI"
  },
  {
    "code" : "6520",
    "display" : "NAVUNIVESI"
  },
  {
    "code" : "4506",
    "display" : "NAVUNIVESI(NAUSORI) TK620621"
  },
  {
    "code" : "4854",
    "display" : "NAVUNIVONO TK558559"
  },
  {
    "code" : "3293",
    "display" : "NAVUNIVOTOVOTO"
  },
  {
    "code" : "5232",
    "display" : "NAVUNIVUGA(NARARA) TK143144"
  },
  {
    "code" : "2091",
    "display" : "NAVUNIVUTU(YAV.VIRO)"
  },
  {
    "code" : "832",
    "display" : "NAVUNIVUVUDI(NADUA) TK134135"
  },
  {
    "code" : "102",
    "display" : "NAVUNIWATA"
  },
  {
    "code" : "72",
    "display" : "NAVUNIWATA TK646693688-691"
  },
  {
    "code" : "6192",
    "display" : "NAVUNIWAVUDI TK662"
  },
  {
    "code" : "587",
    "display" : "NAVUNIWI(TILIVA) TK347348"
  },
  {
    "code" : "637",
    "display" : "NAVUNIWI(YAV.NASUA)"
  },
  {
    "code" : "3832",
    "display" : "NAVUNIYARO"
  },
  {
    "code" : "421",
    "display" : "NAVUNIYASA"
  },
  {
    "code" : "1105",
    "display" : "NAVUNIYASAWA(YAROI) TK566"
  },
  {
    "code" : "3743",
    "display" : "NAVUNIYASI"
  },
  {
    "code" : "6148",
    "display" : "NAVUNIYASI TK591-594"
  },
  {
    "code" : "4028",
    "display" : "NAVUNUMA TK279-280"
  },
  {
    "code" : "4280",
    "display" : "NAVUNUMA(SAUTABU) TK 156"
  },
  {
    "code" : "2878",
    "display" : "NAVURAGA(YAV.LEKUTULEVU)"
  },
  {
    "code" : "6414",
    "display" : "NAVURAVURA TK61"
  },
  {
    "code" : "739",
    "display" : "NAVURE(KIOBO) TK4"
  },
  {
    "code" : "2987",
    "display" : "NAVUREDAMU"
  },
  {
    "code" : "554",
    "display" : "NAVUREVURE (NAVOTUA) TK365"
  },
  {
    "code" : "2850",
    "display" : "NAVUREVURE(NASEKULA) TK258"
  },
  {
    "code" : "3414",
    "display" : "NAVUREVURE(TAMAVUA) TK180"
  },
  {
    "code" : "555",
    "display" : "NAVUREVUREICAKE(BUA) TK322"
  },
  {
    "code" : "556",
    "display" : "NAVUREVUREIRA(BUA) TK327"
  },
  {
    "code" : "2628",
    "display" : "NAVUREWA TK628629"
  },
  {
    "code" : "2613",
    "display" : "NAVUREWA(YAV.CAWALEVU)"
  },
  {
    "code" : "2121",
    "display" : "NAVUSA"
  },
  {
    "code" : "1409",
    "display" : "NAVUSA(BAIDAMUDAMU) TK568"
  },
  {
    "code" : "1466",
    "display" : "NAVUSA(NAMANUSA) TK124"
  },
  {
    "code" : "325",
    "display" : "NAVUSABALAVU(TAVUA) TK189-192"
  },
  {
    "code" : "5404",
    "display" : "NAVUSABETE"
  },
  {
    "code" : "2142",
    "display" : "NAVUSAIRATU(YAV.NAVUSAIRATU)"
  },
  {
    "code" : "3801",
    "display" : "NAVUSAKACIKACI TK121"
  },
  {
    "code" : "5619",
    "display" : "NAVUSALEVU TK528529"
  },
  {
    "code" : "1563",
    "display" : "NAVUSALEVU(DRAVUNI) TK485-487"
  },
  {
    "code" : "1688",
    "display" : "NAVUSALEVU(GASELE) TK536"
  },
  {
    "code" : "972",
    "display" : "NAVUSAYADI(WELAGI) TK853"
  },
  {
    "code" : "5317",
    "display" : "NAVUTA"
  },
  {
    "code" : "4538",
    "display" : "NAVUTA(NAMARA) TK450451"
  },
  {
    "code" : "5318",
    "display" : "NAVUTA(NARIRI)TK389390"
  },
  {
    "code" : "4360",
    "display" : "NAVUTALAKISE(NAVOLAU) TK102"
  },
  {
    "code" : "2282",
    "display" : "NAVUTI"
  },
  {
    "code" : "2300",
    "display" : "NAVUTI"
  },
  {
    "code" : "3460",
    "display" : "NAVUTI TK306307"
  },
  {
    "code" : "2283",
    "display" : "NAVUTI(MOTURIKI) TK371-373"
  },
  {
    "code" : "2586",
    "display" : "NAVUTIVANUA"
  },
  {
    "code" : "78",
    "display" : "NAVUTIVUTISA"
  },
  {
    "code" : "5192",
    "display" : "NAVUTOCIA(NAYAULEVU)TK287288"
  },
  {
    "code" : "2334",
    "display" : "NAVUTOKA(NAWAIKAMA) TK772-774"
  },
  {
    "code" : "2456",
    "display" : "NAVUTOKA(YAV.CUKU)"
  },
  {
    "code" : "2331",
    "display" : "NAVUTOKA(YAV.NAVUTOKA)"
  },
  {
    "code" : "3704",
    "display" : "NAVUTOSARA(NASOQO) TK120121"
  },
  {
    "code" : "1005",
    "display" : "NAVUTU"
  },
  {
    "code" : "1974",
    "display" : "NAVUTU"
  },
  {
    "code" : "259",
    "display" : "NAVUTU"
  },
  {
    "code" : "5023",
    "display" : "NAVUTU"
  },
  {
    "code" : "5741",
    "display" : "NAVUTU TK1169-1172"
  },
  {
    "code" : "806",
    "display" : "NAVUTU(COGEA) TK126"
  },
  {
    "code" : "4796",
    "display" : "NAVUTU(NABAU) TK10341035"
  },
  {
    "code" : "4683",
    "display" : "NAVUTU(NABUKADRA) TK928"
  },
  {
    "code" : "4971",
    "display" : "NAVUTU(NAMARAI) TK971-973"
  },
  {
    "code" : "2733",
    "display" : "NAVUTU(NASIGASIGA) TK743744"
  },
  {
    "code" : "5024",
    "display" : "NAVUTU(VATURUA) TK1016"
  },
  {
    "code" : "4972",
    "display" : "NAVUTU(YAV.NAKOROTUBU)"
  },
  {
    "code" : "3228",
    "display" : "NAVUTUDRA(NUBUMAKITA) TK:425"
  },
  {
    "code" : "202",
    "display" : "NAVUTUIERE"
  },
  {
    "code" : "4308",
    "display" : "NAVUTULEVU"
  },
  {
    "code" : "5311",
    "display" : "NAVUTULEVU"
  },
  {
    "code" : "5312",
    "display" : "NAVUTULEVU(NARARAVOU)TK424-427"
  },
  {
    "code" : "6418",
    "display" : "NAVUTUQA TK57"
  },
  {
    "code" : "2745",
    "display" : "NAVUTUREREGA(VUNISEA) TK710"
  },
  {
    "code" : "4797",
    "display" : "NAVUVULO(NABAU) TK10401041"
  },
  {
    "code" : "4835",
    "display" : "NAVUVULO(YAV.NAVUVULO)"
  },
  {
    "code" : "4672",
    "display" : "NAVUWANI(NACEVA) TK944"
  },
  {
    "code" : "4690",
    "display" : "NAVUWANI(NAVUTOKA) TK953"
  },
  {
    "code" : "2165",
    "display" : "NAWABULIBULI"
  },
  {
    "code" : "4855",
    "display" : "NAWACIWACI (NAYAVUIRA) TK562"
  },
  {
    "code" : "4579",
    "display" : "NAWACIWACI(LAU) TK687"
  },
  {
    "code" : "312",
    "display" : "NAWADAI(KOROVOU) TK212-214"
  },
  {
    "code" : "3684",
    "display" : "NAWADAIDAI TK257258"
  },
  {
    "code" : "3585",
    "display" : "NAWADAIDAI TK353"
  },
  {
    "code" : "1594",
    "display" : "NAWADALI(KABARIKI) TK38-40"
  },
  {
    "code" : "3337",
    "display" : "NAWADAMU(WAISA) TK194195"
  },
  {
    "code" : "3375",
    "display" : "NAWAIBUTA"
  },
  {
    "code" : "4945",
    "display" : "NAWAIDINA(NALOTO) TK752-754"
  },
  {
    "code" : "4899",
    "display" : "NAWAIDINA(QAKAWA) TK769"
  },
  {
    "code" : "4492",
    "display" : "NAWAIDINA(YAV.NAWAIDINA)"
  },
  {
    "code" : "873",
    "display" : "NAWAIDO(CAVAGA) TK218"
  },
  {
    "code" : "906",
    "display" : "NAWAIDO(NASANA)  TK189"
  },
  {
    "code" : "885",
    "display" : "NAWAIDO(NAWAIDO) TK213214"
  },
  {
    "code" : "907",
    "display" : "NAWAIDO(SAWANI) TK184"
  },
  {
    "code" : "2380",
    "display" : "NAWAIDRANU TK732733"
  },
  {
    "code" : "5224",
    "display" : "NAWAIKEREVUNI(NAIVILACA)"
  },
  {
    "code" : "653",
    "display" : "NAWAIKORO(NABOUWALU) TK245"
  },
  {
    "code" : "666",
    "display" : "NAWAIKORO(NAVAVE) TK228228A"
  },
  {
    "code" : "1467",
    "display" : "NAWAILEKA(NAMANUSA) TK122123"
  },
  {
    "code" : "1570",
    "display" : "NAWAILO(NARIKOSO) TK479480"
  },
  {
    "code" : "4619",
    "display" : "NAWAIMALUA(NASUKAMAI) TK4950"
  },
  {
    "code" : "603",
    "display" : "NAWAIMATE(GALOA) TK441443444"
  },
  {
    "code" : "3294",
    "display" : "NAWAINITU"
  },
  {
    "code" : "4631",
    "display" : "NAWAINITU(NUBUMAKITA)TTK7475"
  },
  {
    "code" : "5768",
    "display" : "NAWAINOVO"
  },
  {
    "code" : "6457",
    "display" : "NAWAIQEA (NAYAVU) TK879880"
  },
  {
    "code" : "3812",
    "display" : "NAWAIREVA TK53"
  },
  {
    "code" : "3229",
    "display" : "NAWAIRUA(NASIRIRI) TK421422"
  },
  {
    "code" : "1379",
    "display" : "NAWAIRUKU"
  },
  {
    "code" : "1354",
    "display" : "NAWAISA"
  },
  {
    "code" : "5140",
    "display" : "NAWAISA(NAILAWA) TK247248"
  },
  {
    "code" : "5057",
    "display" : "NAWAISA(NANUKULOA) TK496496A"
  },
  {
    "code" : "5141",
    "display" : "NAWAISA(YAV.NATAUYA)"
  },
  {
    "code" : "3485",
    "display" : "NAWAISABESABE"
  },
  {
    "code" : "596",
    "display" : "NAWAISAVU(BANIKEYA) TK421"
  },
  {
    "code" : "3450",
    "display" : "NAWAISOMO(DELAILASAKAU) TK:324"
  },
  {
    "code" : "3911",
    "display" : "NAWAISOMO(NAMUAMUA) TK8485"
  },
  {
    "code" : "3305",
    "display" : "NAWAITA"
  },
  {
    "code" : "3203",
    "display" : "NAWAITA TK137"
  },
  {
    "code" : "3175",
    "display" : "NAWAITA(NAIRUKURUKU) TK122"
  },
  {
    "code" : "3295",
    "display" : "NAWAITA(YAV.NATABUIIVALU)"
  },
  {
    "code" : "1265",
    "display" : "NAWAIVATU(VAKATIVA)TK481-484"
  },
  {
    "code" : "6386",
    "display" : "NAWAIVEVE"
  },
  {
    "code" : "3279",
    "display" : "NAWAIVEVE(WAIBALAVU) TK:384"
  },
  {
    "code" : "1756",
    "display" : "NAWAJIA"
  },
  {
    "code" : "1236",
    "display" : "NAWAKA"
  },
  {
    "code" : "237",
    "display" : "NAWAKA"
  },
  {
    "code" : "4632",
    "display" : "NAWAKA(NUBUMAKITA) TK7172"
  },
  {
    "code" : "4112",
    "display" : "NAWAKAI"
  },
  {
    "code" : "3189",
    "display" : "NAWAKANA"
  },
  {
    "code" : "6470",
    "display" : "NAWAKASA (NASAIBITU) TK886"
  },
  {
    "code" : "6290",
    "display" : "NAWAKURA TK769"
  },
  {
    "code" : "6451",
    "display" : "NAWAKURA TK820-822"
  },
  {
    "code" : "2817",
    "display" : "NAWAKUWAQA TK450451"
  },
  {
    "code" : "3854",
    "display" : "NAWALAILEKA"
  },
  {
    "code" : "214",
    "display" : "NAWALEBA"
  },
  {
    "code" : "1561",
    "display" : "NAWANAWAISAU(BULIYA)TK488-490"
  },
  {
    "code" : "3570",
    "display" : "NAWAQA TK313314"
  },
  {
    "code" : "3451",
    "display" : "NAWAQA(DELAILASAKAU) TK332"
  },
  {
    "code" : "5154",
    "display" : "NAWAQA(NAILAWA) TK260261"
  },
  {
    "code" : "5101",
    "display" : "NAWAQA(NAMARA) TK349350"
  },
  {
    "code" : "4276",
    "display" : "NAWAQA(TUBEIRATA)TK183"
  },
  {
    "code" : "4878",
    "display" : "NAWAQA(YAV.NASAUMAKI)"
  },
  {
    "code" : "5155",
    "display" : "NAWAQA(YAV.NASAUMAKI)"
  },
  {
    "code" : "5058",
    "display" : "NAWAQA(YAV.SALADINA)"
  },
  {
    "code" : "5102",
    "display" : "NAWAQA(YAV.SALADINA)"
  },
  {
    "code" : "6419",
    "display" : "NAWAQACA(MANU) TK58"
  },
  {
    "code" : "2099",
    "display" : "NAWAQAI (TK.43)"
  },
  {
    "code" : "2100",
    "display" : "NAWAQAI(YAV.NARAIWAQA)"
  },
  {
    "code" : "4212",
    "display" : "NAWAQAIVALU(KEASI) TK 110111"
  },
  {
    "code" : "5427",
    "display" : "NAWAQAIVANUA TK353-355"
  },
  {
    "code" : "6344",
    "display" : "NAWAQAIVEDE TK1102-1104"
  },
  {
    "code" : "3484",
    "display" : "NAWAQAIVEDE(NADAKUNI) TK:344"
  },
  {
    "code" : "447",
    "display" : "NAWAQALI"
  },
  {
    "code" : "5128",
    "display" : "NAWAQALIVA(BURELEVU) TK383"
  },
  {
    "code" : "5034",
    "display" : "NAWAQALIVA(YAV.NALAWA)"
  },
  {
    "code" : "5862",
    "display" : "NAWAQAMATE"
  },
  {
    "code" : "5059",
    "display" : "NAWAQAVAKARAI TK499499A500"
  },
  {
    "code" : "2220",
    "display" : "NAWAQAVANUA TK217218"
  },
  {
    "code" : "2241",
    "display" : "NAWAQAVANUA(TAI) TK:268"
  },
  {
    "code" : "2828",
    "display" : "NAWAQAVONO"
  },
  {
    "code" : "4836",
    "display" : "NAWAQE"
  },
  {
    "code" : "4229",
    "display" : "NAWAQEA(NAUSORI)TK 9798"
  },
  {
    "code" : "3317",
    "display" : "NAWARAI TK215"
  },
  {
    "code" : "4774",
    "display" : "NAWARAI(NAIVOCO) TK888"
  },
  {
    "code" : "2312",
    "display" : "NAWARAVI"
  },
  {
    "code" : "211",
    "display" : "NAWASAKUBU"
  },
  {
    "code" : "4887",
    "display" : "NAWATEKA"
  },
  {
    "code" : "3349",
    "display" : "NAWAVATU(KALABU) TK191192"
  },
  {
    "code" : "3060",
    "display" : "NAWAVE"
  },
  {
    "code" : "2633",
    "display" : "NAWAVE(BUAVOU) TK653654"
  },
  {
    "code" : "6223",
    "display" : "NAWAVO(QOMA) TK707708"
  },
  {
    "code" : "2609",
    "display" : "NAWAVOLI"
  },
  {
    "code" : "3318",
    "display" : "NAWAVU"
  },
  {
    "code" : "3729",
    "display" : "NAWAVU"
  },
  {
    "code" : "6425",
    "display" : "NAWAWAKIWAI"
  },
  {
    "code" : "6428",
    "display" : "NAWAWAKIWAI"
  },
  {
    "code" : "4973",
    "display" : "NAWAYAGA(NAMARAI) TK974A"
  },
  {
    "code" : "4593",
    "display" : "NAWAYAGA(NAVITILEVU) TK723724"
  },
  {
    "code" : "4493",
    "display" : "NAWAYAGA(YAV.NAWAYAGA)"
  },
  {
    "code" : "4974",
    "display" : "NAWAYAGA(YAV.NAWAYAGA)"
  },
  {
    "code" : "114",
    "display" : "NAWEICAVU(BUKUYA) TK2"
  },
  {
    "code" : "3498",
    "display" : "NAWI TK374"
  },
  {
    "code" : "3012",
    "display" : "NAWI(NAMUKALOU) TK791791A"
  },
  {
    "code" : "2092",
    "display" : "NAWI(YAV.NACUBULEI)"
  },
  {
    "code" : "5115",
    "display" : "NAYABO(NAMARA) TK340F341"
  },
  {
    "code" : "5182",
    "display" : "NAYABO(NAVUNIYAUMUNU)TK318"
  },
  {
    "code" : "5116",
    "display" : "NAYABO(YAV.NALIWANI)"
  },
  {
    "code" : "167",
    "display" : "NAYAGOYAGO (TOGE) TK:30-32"
  },
  {
    "code" : "2859",
    "display" : "NAYALA"
  },
  {
    "code" : "3664",
    "display" : "NAYALASA TK232"
  },
  {
    "code" : "3933",
    "display" : "NAYALASA TK238"
  },
  {
    "code" : "3680",
    "display" : "NAYALASA(NAKOROVOU) TK220221"
  },
  {
    "code" : "5558",
    "display" : "NAYALONILEKUTU TK587"
  },
  {
    "code" : "1889",
    "display" : "NAYAQONA(MUALEVU) TK54-56"
  },
  {
    "code" : "6178",
    "display" : "NAYARAGA(LUVUNAVUAKA)TK697698"
  },
  {
    "code" : "1912",
    "display" : "NAYARAKA (LOMALOMA) TK11"
  },
  {
    "code" : "3837",
    "display" : "NAYARARUKU TK100"
  },
  {
    "code" : "3571",
    "display" : "NAYARARUKU TK311"
  },
  {
    "code" : "5671",
    "display" : "NAYATOKO"
  },
  {
    "code" : "5683",
    "display" : "NAYATOKO"
  },
  {
    "code" : "5684",
    "display" : "NAYATOKO(DRNUKULA) TK:126129"
  },
  {
    "code" : "5675",
    "display" : "NAYATOKO(NUKU) TK9294"
  },
  {
    "code" : "1423",
    "display" : "NAYATUMAIDAKU TK608-610"
  },
  {
    "code" : "316",
    "display" : "NAYAU(NAKOROBOYA) TK245246"
  },
  {
    "code" : "722",
    "display" : "NAYAVALAVALA(NAWACA) TK315-317"
  },
  {
    "code" : "5283",
    "display" : "NAYAVUBASAGA"
  },
  {
    "code" : "5460",
    "display" : "NAYAVUCA(YAV.MATAISAU)"
  },
  {
    "code" : "4208",
    "display" : "NAYAVULAGILAGI(DRAIBA)119-121"
  },
  {
    "code" : "5579",
    "display" : "NAYAVUMATA"
  },
  {
    "code" : "3053",
    "display" : "NAYAVUNUKU(NAUA) TK839840"
  },
  {
    "code" : "1450",
    "display" : "NAYAVUSATAKALA TK555-558"
  },
  {
    "code" : "2332",
    "display" : "NAYAVUTOKA(YAV.NAYAVUTOKA)"
  },
  {
    "code" : "4637",
    "display" : "NAYAVUTOKAICOLO(NUKULAU) TK85"
  },
  {
    "code" : "3657",
    "display" : "NE"
  },
  {
    "code" : "4816",
    "display" : "NENESA"
  },
  {
    "code" : "2871",
    "display" : "NIKA(VUO) TK398"
  },
  {
    "code" : "2872",
    "display" : "NIKAVULU"
  },
  {
    "code" : "1657",
    "display" : "NIUBASAGA(KADAVU) TK322"
  },
  {
    "code" : "6272",
    "display" : "NIUCAVU (NAIGANI) TK:1006"
  },
  {
    "code" : "2879",
    "display" : "NIUDUA"
  },
  {
    "code" : "1208",
    "display" : "NIUKALAKALA(SATULAKI) TK985"
  },
  {
    "code" : "1336",
    "display" : "NIUKASEKASE"
  },
  {
    "code" : "650",
    "display" : "NIUKASIKASI(NAVIQIRI) TK383"
  },
  {
    "code" : "684",
    "display" : "NIUKEAKEA(DAMA) TK265265A"
  },
  {
    "code" : "744",
    "display" : "NIUMA"
  },
  {
    "code" : "2210",
    "display" : "NIUMA TK164165"
  },
  {
    "code" : "794",
    "display" : "NIUMA(WAISA) TK16"
  },
  {
    "code" : "2132",
    "display" : "NIUMA(YAV.NAVUIVULA)"
  },
  {
    "code" : "1209",
    "display" : "NIUOSO(SATULAKI) TK983"
  },
  {
    "code" : "723",
    "display" : "NIURUA"
  },
  {
    "code" : "4379",
    "display" : "NIURUA(NAVOLAU) TK117"
  },
  {
    "code" : "724",
    "display" : "NIURUA(NAWACA) TK320320A"
  },
  {
    "code" : "784",
    "display" : "NIUVOUVOU(NATOKALAU) TK 46"
  },
  {
    "code" : "4744",
    "display" : "NIWAU(DELAIYADUA) TK899900"
  },
  {
    "code" : "2158",
    "display" : "NIWAU(YAV.NIWAU)"
  },
  {
    "code" : "6440",
    "display" : "NOCO(WAINITABUA) TK44"
  },
  {
    "code" : "4900",
    "display" : "NOGA(LABA) TK774-776"
  },
  {
    "code" : "4034",
    "display" : "NOI BATIRI"
  },
  {
    "code" : "3978",
    "display" : "NOI BILA(NARATA) TK220221"
  },
  {
    "code" : "305",
    "display" : "NOI BORO"
  },
  {
    "code" : "4109",
    "display" : "NOI BULI"
  },
  {
    "code" : "3971",
    "display" : "NOI BULI(KOROTOGO) TK 218219"
  },
  {
    "code" : "4246",
    "display" : "NOI DRANU(NADUTA) TK 60"
  },
  {
    "code" : "3984",
    "display" : "NOI DURASI"
  },
  {
    "code" : "4242",
    "display" : "NOI EMALU(NADUTA) TK59"
  },
  {
    "code" : "3969",
    "display" : "NOI LOVO"
  },
  {
    "code" : "4135",
    "display" : "NOI MADUDU"
  },
  {
    "code" : "4128",
    "display" : "NOI MADUDU (NAYAWA) TK:3536A"
  },
  {
    "code" : "4236",
    "display" : "NOI NABAU"
  },
  {
    "code" : "3950",
    "display" : "NOI NABUSA"
  },
  {
    "code" : "3970",
    "display" : "NOI NAREWA"
  },
  {
    "code" : "4035",
    "display" : "NOI NATOGO"
  },
  {
    "code" : "3998",
    "display" : "NOI NAU"
  },
  {
    "code" : "4022",
    "display" : "NOI NAU(BALENABELO) TK 277278"
  },
  {
    "code" : "4161",
    "display" : "NOI REWADRA"
  },
  {
    "code" : "3960",
    "display" : "NOI TASERE"
  },
  {
    "code" : "4036",
    "display" : "NOI TOGOBULA"
  },
  {
    "code" : "3979",
    "display" : "NOI UGA(NARATA) TK 222223"
  },
  {
    "code" : "4151",
    "display" : "NOI URU(TOGAVERE) TK 379379B"
  },
  {
    "code" : "3993",
    "display" : "NOI WAI(VOTUA) TK304"
  },
  {
    "code" : "4047",
    "display" : "NOI WERELEVU"
  },
  {
    "code" : "4168",
    "display" : "NOI YALU(VAGADRA) TK 333-335"
  },
  {
    "code" : "397",
    "display" : "NOIBATIRI"
  },
  {
    "code" : "3675",
    "display" : "NOIMALO TK266267"
  },
  {
    "code" : "5797",
    "display" : "NOKONOKO(RARALEVU) TK249"
  },
  {
    "code" : "3073",
    "display" : "NOKOROLEVU(QELEWARA) TK143144"
  },
  {
    "code" : "5419",
    "display" : "NOQUKUWARA"
  },
  {
    "code" : "2006",
    "display" : "NORO"
  },
  {
    "code" : "641",
    "display" : "NORO"
  },
  {
    "code" : "833",
    "display" : "NORO(NADUA) TK139"
  },
  {
    "code" : "4926",
    "display" : "NOTU(LABA) TK790791"
  },
  {
    "code" : "2907",
    "display" : "NUBU"
  },
  {
    "code" : "5827",
    "display" : "NUBU"
  },
  {
    "code" : "2908",
    "display" : "NUBU(NAKELIKOSO) TK102103"
  },
  {
    "code" : "5303",
    "display" : "NUBU(YAV.NATAUYA)"
  },
  {
    "code" : "4143",
    "display" : "NUBU(YAVULO) TK 16-18"
  },
  {
    "code" : "345",
    "display" : "NUBUILUVA(NAGATAGATA)TK162164"
  },
  {
    "code" : "4725",
    "display" : "NUBULEKA(SOWA) TK853"
  },
  {
    "code" : "6458",
    "display" : "NUBULEVU TK877878"
  },
  {
    "code" : "317",
    "display" : "NUBUNASIGA(KOROBOYA) TK241242"
  },
  {
    "code" : "3016",
    "display" : "NUBUNILAGI(VITINA) TK807808"
  },
  {
    "code" : "2882",
    "display" : "NUBUNILAGI(VUO) TK388"
  },
  {
    "code" : "5241",
    "display" : "NUBUQELE(NAWAMAGIMAGI) TK165"
  },
  {
    "code" : "3299",
    "display" : "NUBUSA"
  },
  {
    "code" : "3486",
    "display" : "NUBUTOLU(NADAKUNI) TK350"
  },
  {
    "code" : "3676",
    "display" : "NUBUTOLU(NAROKOROKOYAWA) TK270"
  },
  {
    "code" : "6131",
    "display" : "NUKU TK149"
  },
  {
    "code" : "3213",
    "display" : "NUKU(LUTU) TK22"
  },
  {
    "code" : "3634",
    "display" : "NUKU(LUTU) TK307308"
  },
  {
    "code" : "1663",
    "display" : "NUKU(NACOMOTO) TK323324"
  },
  {
    "code" : "4715",
    "display" : "NUKU(SOWA) TK822823"
  },
  {
    "code" : "4699",
    "display" : "NUKU(YAV.NADUADUA)"
  },
  {
    "code" : "1081",
    "display" : "NUKUBALAVU TK556557"
  },
  {
    "code" : "1121",
    "display" : "NUKUBALAVU(DREKENIWAI) TK411"
  },
  {
    "code" : "1893",
    "display" : "NUKUBALAVU(MUAMUA) TK103"
  },
  {
    "code" : "2651",
    "display" : "NUKUBALAVU(NADURI) TK571"
  },
  {
    "code" : "4329",
    "display" : "NUKUBATI"
  },
  {
    "code" : "1193",
    "display" : "NUKUBOLU(VUINADI) TK114-116"
  },
  {
    "code" : "4235",
    "display" : "NUKUCIRI(WALA) TK 7980"
  },
  {
    "code" : "3026",
    "display" : "NUKUDAKUNI(VUNIKODI) TK753"
  },
  {
    "code" : "848",
    "display" : "NUKUDAMU(DARIA) TK95"
  },
  {
    "code" : "4810",
    "display" : "NUKUDAMU(NAYAVUIRA) TK553554"
  },
  {
    "code" : "6210",
    "display" : "NUKUDAMU(QELEKURO) TK672673"
  },
  {
    "code" : "4534",
    "display" : "NUKUDAMU(YAV.NUKUDAMU)"
  },
  {
    "code" : "4811",
    "display" : "NUKUDAMU(YAV.NUKUDAMU)"
  },
  {
    "code" : "849",
    "display" : "NUKUDAMUITAI(DARIA) TK9798"
  },
  {
    "code" : "6113",
    "display" : "NUKUDUA TK155"
  },
  {
    "code" : "3500",
    "display" : "NUKUIRA TK377378"
  },
  {
    "code" : "2421",
    "display" : "NUKUIREA TK846847"
  },
  {
    "code" : "6121",
    "display" : "NUKULABA TK162163"
  },
  {
    "code" : "5454",
    "display" : "NUKULAU (NAVATUYABA) TK377"
  },
  {
    "code" : "5750",
    "display" : "NUKULAU TK1194-1198"
  },
  {
    "code" : "716",
    "display" : "NUKULEKA"
  },
  {
    "code" : "615",
    "display" : "NUKULEKA(NASAROWAQA) TK477478"
  },
  {
    "code" : "944",
    "display" : "NUKULEVU(NAKOBO) TK870-872"
  },
  {
    "code" : "1137",
    "display" : "NUKULOA(NASINU) TK445-447"
  },
  {
    "code" : "4745",
    "display" : "NUKUMASIA(DELAIYADUA)TK901902"
  },
  {
    "code" : "6114",
    "display" : "NUKUMOTO"
  },
  {
    "code" : "1772",
    "display" : "NUKUNI(ONOLEVU)TK1197-1200"
  },
  {
    "code" : "3428",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "5992",
    "display" : "NUKUNITABUA"
  },
  {
    "code" : "5363",
    "display" : "NUKUNITABUA TK97-100"
  },
  {
    "code" : "5200",
    "display" : "NUKUNITABUA(YAV.WAI)"
  },
  {
    "code" : "3319",
    "display" : "NUKUNUKU"
  },
  {
    "code" : "1453",
    "display" : "NUKUSE(MATANUKU) TK151"
  },
  {
    "code" : "717",
    "display" : "NUKUSOLEVU"
  },
  {
    "code" : "616",
    "display" : "NUKUSOLEVU TK479480"
  },
  {
    "code" : "5201",
    "display" : "NUKUTABUA"
  },
  {
    "code" : "5646",
    "display" : "NUKUTABUA TK42-45"
  },
  {
    "code" : "4473",
    "display" : "NUKUTABUA(BURENITU) TK647"
  },
  {
    "code" : "5156",
    "display" : "NUKUTABUA(NAILAWA) TK251"
  },
  {
    "code" : "5659",
    "display" : "NUKUTABUA(YANUCA) TK2223"
  },
  {
    "code" : "1698",
    "display" : "NUKUTOLU(NAUCIWAI) TK531532"
  },
  {
    "code" : "4523",
    "display" : "NUKUTORO(LAWAKI) TK479"
  },
  {
    "code" : "5157",
    "display" : "NUKUTUBU(NAILAWA) TK254255"
  },
  {
    "code" : "5158",
    "display" : "NUKUTUBU(YAV.NANOKO)"
  },
  {
    "code" : "2600",
    "display" : "NUKUVURA(YAV.NUKUVURA)"
  },
  {
    "code" : "2381",
    "display" : "NUKUYAWENI"
  },
  {
    "code" : "6502",
    "display" : "NUQA"
  },
  {
    "code" : "4149",
    "display" : "OLO"
  },
  {
    "code" : "1555",
    "display" : "OLORUA(TILIVA) TK376"
  },
  {
    "code" : "1948",
    "display" : "ONE"
  },
  {
    "code" : "2020",
    "display" : "ONEIBAU"
  },
  {
    "code" : "1115",
    "display" : "ONELOA(TACILEVU) TK634"
  },
  {
    "code" : "2765",
    "display" : "ONEVAU"
  },
  {
    "code" : "4513",
    "display" : "ONO"
  },
  {
    "code" : "712",
    "display" : "ONO(NASAU) TK269-271"
  },
  {
    "code" : "1088",
    "display" : "ONOVA(VIVILI) TK592593"
  },
  {
    "code" : "3789",
    "display" : "OVALAUIBURE TK166"
  },
  {
    "code" : "3559",
    "display" : "OVALAUIBURE TK367368"
  },
  {
    "code" : "3136",
    "display" : "QALAKA(NATOVUTOVU) TK764"
  },
  {
    "code" : "5152",
    "display" : "QALAUNIA(NAIVUTU) TK312313"
  },
  {
    "code" : "988",
    "display" : "QALI(LAVENA) TK761"
  },
  {
    "code" : "1742",
    "display" : "QALI(NASAU) TK911912"
  },
  {
    "code" : "2521",
    "display" : "QALIBATI"
  },
  {
    "code" : "1685",
    "display" : "QALICAKE(VUNISEI) TK272-275"
  },
  {
    "code" : "2268",
    "display" : "QALIECOLO(NASESARA) TK320-322"
  },
  {
    "code" : "2269",
    "display" : "QALIERA(NASESARA) TK323324"
  },
  {
    "code" : "1686",
    "display" : "QALIIRA (VUNISEI) TK266-271"
  },
  {
    "code" : "2435",
    "display" : "QALIKASAVU TK869869A"
  },
  {
    "code" : "1740",
    "display" : "QALIKATOLU(SALIA) TK1082-1084"
  },
  {
    "code" : "3017",
    "display" : "QALILEKA(VITINIA) TK803804"
  },
  {
    "code" : "2067",
    "display" : "QALILEVU(YAV.QALIBURE)"
  },
  {
    "code" : "2431",
    "display" : "QALISAU TK864864A"
  },
  {
    "code" : "2021",
    "display" : "QALISAU(YAV.VUVU)"
  },
  {
    "code" : "1692",
    "display" : "QALITAKALA(LEVUKA) TK513-515"
  },
  {
    "code" : "1536",
    "display" : "QALITAKALA(NAKORO) TK442"
  },
  {
    "code" : "2601",
    "display" : "QALITU TK573574"
  },
  {
    "code" : "1531",
    "display" : "QALITU(NAKORO) TK423428"
  },
  {
    "code" : "1153",
    "display" : "QALITU(TUKAVESI) TK346-348"
  },
  {
    "code" : "1579",
    "display" : "QALITU(WAISOMO) TK473"
  },
  {
    "code" : "1506",
    "display" : "QALIVAKALENISAU TK391392"
  },
  {
    "code" : "1577",
    "display" : "QALIVAKATURAGA(VABEA) TK448"
  },
  {
    "code" : "2602",
    "display" : "QALIVANUA"
  },
  {
    "code" : "157",
    "display" : "QALIWAQA (NADRUGU) TK24"
  },
  {
    "code" : "5285",
    "display" : "QALOQALO"
  },
  {
    "code" : "5652",
    "display" : "QALOQALO(SERUA) TK6-7"
  },
  {
    "code" : "5667",
    "display" : "QALOQALO(VUNIBAU) TK5657"
  },
  {
    "code" : "1096",
    "display" : "QAQA(VIVILI) TK595"
  },
  {
    "code" : "2883",
    "display" : "QAQARAVU(VUO) TK385"
  },
  {
    "code" : "1481",
    "display" : "QARA(DRUE) TK172"
  },
  {
    "code" : "2508",
    "display" : "QARAI(YAV.MANUKUIRA)"
  },
  {
    "code" : "3029",
    "display" : "QARAIMASI(DRUADRUA) TK879880"
  },
  {
    "code" : "1116",
    "display" : "QARAKAYA(TACILEVU) TK632633"
  },
  {
    "code" : "3101",
    "display" : "QARANIQOLI(NAVAKASOBU) TK479"
  },
  {
    "code" : "5455",
    "display" : "QARANITOKALAU TK374375"
  },
  {
    "code" : "1212",
    "display" : "QARANIYASE(SATULAKI) TK984"
  },
  {
    "code" : "3067",
    "display" : "QARARAVU(VISOQO) TK822823"
  },
  {
    "code" : "1247",
    "display" : "QARASAKALAVE TK968969"
  },
  {
    "code" : "1605",
    "display" : "QASIBALE(NABUKELEVUIRA)TK1314"
  },
  {
    "code" : "2805",
    "display" : "QATIOTIO(NASEKULA) TK313"
  },
  {
    "code" : "248",
    "display" : "QAU"
  },
  {
    "code" : "1608",
    "display" : "QAVIRO(NASAU) TK52-55"
  },
  {
    "code" : "2788",
    "display" : "QAWAICOLO(VUNIVAU) TK350351"
  },
  {
    "code" : "2873",
    "display" : "QAWAIRA(VUNIVAU) TK349"
  },
  {
    "code" : "1729",
    "display" : "QAWALEKA(WAITABU) TK12561257"
  },
  {
    "code" : "4086",
    "display" : "QELEDRADRA"
  },
  {
    "code" : "289",
    "display" : "QELELEVU"
  },
  {
    "code" : "6471",
    "display" : "QELEMA TK881"
  },
  {
    "code" : "1876",
    "display" : "QELEMA(DALICONI)TK74"
  },
  {
    "code" : "3929",
    "display" : "QELENI(WAINIYAVU) TK119120"
  },
  {
    "code" : "4851",
    "display" : "QELEQELE(NAVUNIIVI) TK582"
  },
  {
    "code" : "4312",
    "display" : "QELETABUA"
  },
  {
    "code" : "3058",
    "display" : "QELEWARA"
  },
  {
    "code" : "4230",
    "display" : "QERELEVU(NAVIYAGO) TK 84"
  },
  {
    "code" : "2050",
    "display" : "QEREQEREICOLO"
  },
  {
    "code" : "3880",
    "display" : "QILAI TK3738"
  },
  {
    "code" : "6115",
    "display" : "QILAI(EXTINCT) TK153"
  },
  {
    "code" : "4400",
    "display" : "QILAQILA(NIUYABABA)TK21A"
  },
  {
    "code" : "4444",
    "display" : "QILAQILA(VUNITOGOLOA) TK25"
  },
  {
    "code" : "4401",
    "display" : "QILAQILA(YAV.QILAQILA)"
  },
  {
    "code" : "1011",
    "display" : "QILO(BIAUGUNU) TK271-274"
  },
  {
    "code" : "994",
    "display" : "QILO(DREKETI) TK668-671"
  },
  {
    "code" : "1800",
    "display" : "QILO(RAVIRAVIICAKE)TK941"
  },
  {
    "code" : "5573",
    "display" : "QIOMILA"
  },
  {
    "code" : "1179",
    "display" : "QOILAGI(VANUAVOU) TK219-222"
  },
  {
    "code" : "3201",
    "display" : "QOMA"
  },
  {
    "code" : "3430",
    "display" : "QOMA TK215"
  },
  {
    "code" : "267",
    "display" : "QOQA"
  },
  {
    "code" : "3088",
    "display" : "QOQOBOU(NAMAKOMAKO) TK489"
  },
  {
    "code" : "1777",
    "display" : "QUA(LOMAJI) TK315"
  },
  {
    "code" : "3137",
    "display" : "RA"
  },
  {
    "code" : "992",
    "display" : "RA"
  },
  {
    "code" : "604",
    "display" : "RA(GALOA) TK430-432"
  },
  {
    "code" : "3030",
    "display" : "RABE(DRUADRUA) TK881882"
  },
  {
    "code" : "1195",
    "display" : "RACIBA(VUINADI) TK132133"
  },
  {
    "code" : "870",
    "display" : "RAIRAICAKE"
  },
  {
    "code" : "1272",
    "display" : "RAIRAIVANUA(URATA) TK542-544"
  },
  {
    "code" : "2263",
    "display" : "RAITENA(NANIUBASAGA) TK306307"
  },
  {
    "code" : "300",
    "display" : "RAIWAQA"
  },
  {
    "code" : "1492",
    "display" : "RAKIRAKI TK212"
  },
  {
    "code" : "470",
    "display" : "RAKIRAKINATO TK178-180"
  },
  {
    "code" : "1730",
    "display" : "RAKUTA(WAITABU) TK1258-1260"
  },
  {
    "code" : "2035",
    "display" : "RAMASI"
  },
  {
    "code" : "2675",
    "display" : "RAMUDU(NASEA) TK651"
  },
  {
    "code" : "1497",
    "display" : "RANO(NAMARA) TK193194 test"
  },
  {
    "code" : "1016",
    "display" : "RARA"
  },
  {
    "code" : "2257",
    "display" : "RARA"
  },
  {
    "code" : "2603",
    "display" : "RARA"
  },
  {
    "code" : "4558",
    "display" : "RARA"
  },
  {
    "code" : "4568",
    "display" : "RARA"
  },
  {
    "code" : "572",
    "display" : "RARA"
  },
  {
    "code" : "5802",
    "display" : "RARA"
  },
  {
    "code" : "5834",
    "display" : "RARA"
  },
  {
    "code" : "6529",
    "display" : "RARA"
  },
  {
    "code" : "859",
    "display" : "RARA"
  },
  {
    "code" : "820",
    "display" : "RARA (DARIA) TK106"
  },
  {
    "code" : "6180",
    "display" : "RARA (QOMA) TK:715716"
  },
  {
    "code" : "1921",
    "display" : "RARA (TUVUCA) TK4445"
  },
  {
    "code" : "6103",
    "display" : "RARA TK168169"
  },
  {
    "code" : "3224",
    "display" : "RARA TK28"
  },
  {
    "code" : "597",
    "display" : "RARA(BANIKEA) TK425426"
  },
  {
    "code" : "860",
    "display" : "RARA(DARIA) TK8586"
  },
  {
    "code" : "6149",
    "display" : "RARA(DELAKADO) TK595-597"
  },
  {
    "code" : "5838",
    "display" : "RARA(MOLITUVA) TK214"
  },
  {
    "code" : "6387",
    "display" : "RARA(NABULINI) TK80"
  },
  {
    "code" : "5845",
    "display" : "RARA(NADALI) TK192193"
  },
  {
    "code" : "5849",
    "display" : "RARA(NADURU) TK206"
  },
  {
    "code" : "690",
    "display" : "RARA(NAGADOA) TK288"
  },
  {
    "code" : "6345",
    "display" : "RARA(NAIMASIMASI) TK1100"
  },
  {
    "code" : "2258",
    "display" : "RARA(NAIVITIRO) TK331332"
  },
  {
    "code" : "840",
    "display" : "RARA(NAKAWAKAWA) TK113114"
  },
  {
    "code" : "6485",
    "display" : "RARA(NALOTO) TK9394"
  },
  {
    "code" : "6200",
    "display" : "RARA(NANANU) TK653"
  },
  {
    "code" : "841",
    "display" : "RARA(NANIUDRAU)  TK121122"
  },
  {
    "code" : "6463",
    "display" : "RARA(NAQIA) TK893-896"
  },
  {
    "code" : "709",
    "display" : "RARA(NARUWAI) TK312"
  },
  {
    "code" : "6472",
    "display" : "RARA(NASAIBITU) TK883"
  },
  {
    "code" : "3780",
    "display" : "RARA(NATAVEA) TK145146"
  },
  {
    "code" : "3140",
    "display" : "RARA(NATOVUTOVU) TK773-775"
  },
  {
    "code" : "5863",
    "display" : "RARA(NAUSORI) TK187"
  },
  {
    "code" : "6453",
    "display" : "RARA(NAVEICOVATU) TK837"
  },
  {
    "code" : "5742",
    "display" : "RARA(OVEA) TK1165-1168"
  },
  {
    "code" : "4605",
    "display" : "RARA(ROKOVUAKA) TK698-700"
  },
  {
    "code" : "6256",
    "display" : "RARA(SAWA) TK999-1000"
  },
  {
    "code" : "6376",
    "display" : "RARA(TONIA) TK1315-1317"
  },
  {
    "code" : "330",
    "display" : "RARA(VANUAKULA)202-203"
  },
  {
    "code" : "6382",
    "display" : "RARA(VATUKARASA) TK1299"
  },
  {
    "code" : "5872",
    "display" : "RARA(VUNIMONO) TK222"
  },
  {
    "code" : "671",
    "display" : "RARA(VUYA) TK241242"
  },
  {
    "code" : "2997",
    "display" : "RARA(WAILEVU) TK1314"
  },
  {
    "code" : "1106",
    "display" : "RARA(YAROI) TK567-569"
  },
  {
    "code" : "481",
    "display" : "RARA(YASAWAIRARA) TK112113"
  },
  {
    "code" : "4474",
    "display" : "RARA(YAV.NABABA)"
  },
  {
    "code" : "4144",
    "display" : "RARAKAVIDI"
  },
  {
    "code" : "4271",
    "display" : "RARAKAVIDI(RAIWAQA) TK198"
  },
  {
    "code" : "4025",
    "display" : "RARALEVU"
  },
  {
    "code" : "4297",
    "display" : "RARALEVU"
  },
  {
    "code" : "4383",
    "display" : "RARALEVU"
  },
  {
    "code" : "5653",
    "display" : "RARALEVU TK1-5"
  },
  {
    "code" : "4264",
    "display" : "RARALEVU(NABUTAUTAU) TK 1718"
  },
  {
    "code" : "2668",
    "display" : "RARALEVU(NAQUMU) CSA TK640 EXT"
  },
  {
    "code" : "4223",
    "display" : "RARALEVU(NASAUCOKO) TK100101"
  },
  {
    "code" : "623",
    "display" : "RARALEVU(VOTUA) TK405-407"
  },
  {
    "code" : "2951",
    "display" : "RARALEVU(VUNIVUTU) TK174175"
  },
  {
    "code" : "1548",
    "display" : "RARAMA(NAKORONAWA) TK345-347"
  },
  {
    "code" : "1237",
    "display" : "RARANICIVI"
  },
  {
    "code" : "5488",
    "display" : "RARANIMASI(NABUDRAU)TK:178-181"
  },
  {
    "code" : "2821",
    "display" : "RARANIMEKE(KOROWIRI) TK424425"
  },
  {
    "code" : "4169",
    "display" : "RARANISAU"
  },
  {
    "code" : "3527",
    "display" : "RARATABUA(NATODRE) TK355"
  },
  {
    "code" : "264",
    "display" : "RARAVATU"
  },
  {
    "code" : "3020",
    "display" : "RARAVU(NUKUSA) TK759760"
  },
  {
    "code" : "817",
    "display" : "RARAVULA(DARIA) TK 101"
  },
  {
    "code" : "842",
    "display" : "RARAVULA(NAKAWAKAWA) TK110"
  },
  {
    "code" : "843",
    "display" : "RARAVULA(NANIUDRAU) TK119"
  },
  {
    "code" : "4145",
    "display" : "RARAVULI TK:388-388D"
  },
  {
    "code" : "273",
    "display" : "RARAWAQA"
  },
  {
    "code" : "2007",
    "display" : "RASEA"
  },
  {
    "code" : "2010",
    "display" : "RASEYA(YAV.VUVU)"
  },
  {
    "code" : "4083",
    "display" : "RASUVA"
  },
  {
    "code" : "2644",
    "display" : "RATINITINI(NABUKADOGO) TK614"
  },
  {
    "code" : "2313",
    "display" : "RATU"
  },
  {
    "code" : "6155",
    "display" : "RATU TK584"
  },
  {
    "code" : "2314",
    "display" : "RATU(NAWAIKAMA) TK779780"
  },
  {
    "code" : "3109",
    "display" : "RAUKANACE(SASA) TK474"
  },
  {
    "code" : "2654",
    "display" : "RAUMALA(NADURI) TK572573"
  },
  {
    "code" : "1780",
    "display" : "RAVANUA(MABULA) TK300-302"
  },
  {
    "code" : "2645",
    "display" : "RAVINIVATU(NABUKADOGO) TK613"
  },
  {
    "code" : "1177",
    "display" : "RAVINIVATU(SEAVACI) TK214215"
  },
  {
    "code" : "828",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "984",
    "display" : "RAVIRAVI"
  },
  {
    "code" : "861",
    "display" : "RAVIRAVI(DARIA) TK80-82"
  },
  {
    "code" : "1770",
    "display" : "RAVIRAVI(MATOKANA)TK12051206"
  },
  {
    "code" : "3043",
    "display" : "RAVIRAVI(NABUBU) TK833834"
  },
  {
    "code" : "789",
    "display" : "RAVIRAVI(RAVIRAVI) TK41"
  },
  {
    "code" : "3944",
    "display" : "RAVITA"
  },
  {
    "code" : "1571",
    "display" : "RAVITA(NARIKOSO) TK476477"
  },
  {
    "code" : "3952",
    "display" : "RAVITA(YADUA) TK 5454A"
  },
  {
    "code" : "1463",
    "display" : "RAVITAKI(NAMANUSA) TK113114"
  },
  {
    "code" : "6142",
    "display" : "RAVOUVOU(SAWAKASA) TK579580"
  },
  {
    "code" : "5812",
    "display" : "RAVUNIVUGALEI TK280281"
  },
  {
    "code" : "6225",
    "display" : "RAWALEVU TK977"
  },
  {
    "code" : "2230",
    "display" : "REGUTU"
  },
  {
    "code" : "1667",
    "display" : "REVO(NIUDUA) TK302"
  },
  {
    "code" : "4754",
    "display" : "REWAISAVU(MATAINANANU) TK891"
  },
  {
    "code" : "183",
    "display" : "ROGOKIBAU"
  },
  {
    "code" : "4010",
    "display" : "ROGOUA(KOMAVE) TK174"
  },
  {
    "code" : "4005",
    "display" : "ROGOUA(NAMATAKULA) TK163164"
  },
  {
    "code" : "3351",
    "display" : "ROKACIKACI"
  },
  {
    "code" : "6164",
    "display" : "ROKACIKACI TK603604"
  },
  {
    "code" : "3376",
    "display" : "ROKACIKACI(TOVUTOVU) TK249A"
  },
  {
    "code" : "2835",
    "display" : "ROKEDRUKEDRU"
  },
  {
    "code" : "3352",
    "display" : "ROKOLAMILAMI"
  },
  {
    "code" : "3420",
    "display" : "ROKOMATOTO"
  },
  {
    "code" : "290",
    "display" : "ROKONA"
  },
  {
    "code" : "3357",
    "display" : "ROKORAITE TK222"
  },
  {
    "code" : "3342",
    "display" : "ROKOTABUTABU"
  },
  {
    "code" : "3370",
    "display" : "ROKOTAKALA"
  },
  {
    "code" : "6273",
    "display" : "ROKOTAKALA TK10071008"
  },
  {
    "code" : "6246",
    "display" : "ROKOTAKALA TK984"
  },
  {
    "code" : "4442",
    "display" : "ROKOTAKALA(YAV.NAMOTUTU)"
  },
  {
    "code" : "3400",
    "display" : "ROKOTAROTARO"
  },
  {
    "code" : "3415",
    "display" : "ROKOTAROTARO TK182"
  },
  {
    "code" : "6127",
    "display" : "ROKOTAROTARO(EXTINCT) TK146"
  },
  {
    "code" : "3392",
    "display" : "ROKOTAROTARO(EXTINCT) TK257"
  },
  {
    "code" : "2740",
    "display" : "ROKOTORA(VUNISEA) TK703704"
  },
  {
    "code" : "6312",
    "display" : "ROKOTUIBAU(NAVUNISOLE) TK789"
  },
  {
    "code" : "6201",
    "display" : "ROKOTUICOLO (NANANU) TK:639"
  },
  {
    "code" : "6257",
    "display" : "ROKOTUICOLO(SAWA) TK997998"
  },
  {
    "code" : "6202",
    "display" : "ROKOTUILOMA (NANANU) TK641"
  },
  {
    "code" : "6132",
    "display" : "ROKOTUILOMA TK550551"
  },
  {
    "code" : "6181",
    "display" : "ROKOTUILOMA TK712-714"
  },
  {
    "code" : "3358",
    "display" : "ROKOTUINAKORO TK221"
  },
  {
    "code" : "1937",
    "display" : "ROKOTUNI"
  },
  {
    "code" : "3361",
    "display" : "ROKOTUNI(KASAVU) TK:232"
  },
  {
    "code" : "815",
    "display" : "ROKOUVI"
  },
  {
    "code" : "3383",
    "display" : "ROKOVURAI TK237"
  },
  {
    "code" : "654",
    "display" : "ROKOWAQA(NABOUWALU) TK247247A"
  },
  {
    "code" : "679",
    "display" : "ROKOWAQA(NAMOTIA) TK256256A"
  },
  {
    "code" : "790",
    "display" : "ROKOWAQA(RAVIRAVI) TK3536"
  },
  {
    "code" : "680",
    "display" : "ROKOWAQA(WAIRIKI) TK254254A"
  },
  {
    "code" : "3362",
    "display" : "ROKOWIRI"
  },
  {
    "code" : "4206",
    "display" : "ROTA(LOMANIKAYA) TK445"
  },
  {
    "code" : "1674",
    "display" : "ROTA(SOSO) TK229"
  },
  {
    "code" : "3934",
    "display" : "ROVADRAU TK240"
  },
  {
    "code" : "3672",
    "display" : "ROVADRAU(NAKOROVOU) TK224"
  },
  {
    "code" : "5635",
    "display" : "RUKUA (RUKUA) TK541542"
  },
  {
    "code" : "1140",
    "display" : "RUKUNA(VIANI) TK386-388"
  },
  {
    "code" : "5753",
    "display" : "RUKUNIIVI"
  },
  {
    "code" : "844",
    "display" : "RUKUNIVATULOA TK117118"
  },
  {
    "code" : "821",
    "display" : "RUKUNIVATULOA(YAV.DARIA)"
  },
  {
    "code" : "302",
    "display" : "RUKURUKU"
  },
  {
    "code" : "5420",
    "display" : "RUKURUKU"
  },
  {
    "code" : "6495",
    "display" : "RUKURUKU"
  },
  {
    "code" : "563",
    "display" : "RUKURUKU TK368A369"
  },
  {
    "code" : "6473",
    "display" : "RUKURUKU TK885"
  },
  {
    "code" : "1418",
    "display" : "RUKURUKU(GALOA) TK646-649"
  },
  {
    "code" : "3852",
    "display" : "RUKURUKU(KOROVOU) TK105"
  },
  {
    "code" : "5794",
    "display" : "RUKURUKU(LOGANI) TK:277"
  },
  {
    "code" : "1454",
    "display" : "RUKURUKU(MATANUKU) TK148"
  },
  {
    "code" : "1460",
    "display" : "RUKURUKU(MUANI) TK160161"
  },
  {
    "code" : "1567",
    "display" : "RUKURUKU(NABOUWALU) TK462-464"
  },
  {
    "code" : "5481",
    "display" : "RUKURUKU(NABUDRAU) TK193-195"
  },
  {
    "code" : "4684",
    "display" : "RUKURUKU(NABUKADRA) TK926927"
  },
  {
    "code" : "634",
    "display" : "RUKURUKU(NAIVAKA) TK393"
  },
  {
    "code" : "4609",
    "display" : "RUKURUKU(NASAU) TK2930"
  },
  {
    "code" : "1811",
    "display" : "RUKURUKU(TAIRA) TK10641065"
  },
  {
    "code" : "3492",
    "display" : "RUKURUKU(YAV.NAKARUKURUKU)"
  },
  {
    "code" : "4663",
    "display" : "RUKURUKU(YAV.RUKURUKU)"
  },
  {
    "code" : "5038",
    "display" : "SAIA(BAROTU) TK513"
  },
  {
    "code" : "4820",
    "display" : "SAIA(NAVUNIIVI) TK598-600"
  },
  {
    "code" : "1402",
    "display" : "SAISAINOKO"
  },
  {
    "code" : "1403",
    "display" : "SAISAINOKO(VATUVONU)EXT TK:558"
  },
  {
    "code" : "3638",
    "display" : "SAIVOU"
  },
  {
    "code" : "5237",
    "display" : "SAIVOU(NAVUAGA) TK192193"
  },
  {
    "code" : "5243",
    "display" : "SAIVOU(YAV.SAIVOU)"
  },
  {
    "code" : "5261",
    "display" : "SAIVOU(YAV.SAIVOU)"
  },
  {
    "code" : "5271",
    "display" : "SAIVOU(YAV.SAIVOU)"
  },
  {
    "code" : "4414",
    "display" : "SAIWALAWALA(YAV.NASESE)"
  },
  {
    "code" : "4915",
    "display" : "SAKASA(DRAUNALEKA) TK758-760"
  },
  {
    "code" : "4975",
    "display" : "SAKASA(NAMARAI) TK965"
  },
  {
    "code" : "5025",
    "display" : "SAKASA(VATURUA) TK1019"
  },
  {
    "code" : "4674",
    "display" : "SAKASA(YAV.WAILADA)"
  },
  {
    "code" : "2886",
    "display" : "SAKEAQISI"
  },
  {
    "code" : "4405",
    "display" : "SALA(YAV.SALA)"
  },
  {
    "code" : "5225",
    "display" : "SALA(YAV.SALA)"
  },
  {
    "code" : "4856",
    "display" : "SALA(YAV.SALADINA)"
  },
  {
    "code" : "3252",
    "display" : "SALADINA(NAKOROSULE) TK366367"
  },
  {
    "code" : "4708",
    "display" : "SALADINA(NANUQA) TK854"
  },
  {
    "code" : "4714",
    "display" : "SALADINA(NAQELEQAQA) TK830"
  },
  {
    "code" : "2443",
    "display" : "SALAKOVA TK933934"
  },
  {
    "code" : "3371",
    "display" : "SALATU"
  },
  {
    "code" : "5580",
    "display" : "SALATU"
  },
  {
    "code" : "6308",
    "display" : "SALATU (NAKALAWACA) TK800"
  },
  {
    "code" : "3595",
    "display" : "SALATU TK343"
  },
  {
    "code" : "3841",
    "display" : "SALATU TK8889"
  },
  {
    "code" : "6322",
    "display" : "SALATU(NAITUTU) TK815"
  },
  {
    "code" : "2068",
    "display" : "SALATU(YAV.QALIBURE)"
  },
  {
    "code" : "1620",
    "display" : "SALEVUTU(NALOTU) TK7980"
  },
  {
    "code" : "3699",
    "display" : "SALIA(NASOQO) TK107"
  },
  {
    "code" : "3649",
    "display" : "SALIADRAU(SAWANIKULA)TK296297"
  },
  {
    "code" : "2197",
    "display" : "SALILI"
  },
  {
    "code" : "3393",
    "display" : "SALILI"
  },
  {
    "code" : "4160",
    "display" : "SALISALI(NAREWA) TK 310"
  },
  {
    "code" : "1150",
    "display" : "SALIYA(BUCA) TK341"
  },
  {
    "code" : "2677",
    "display" : "SAMUNI(NASUVA) TK619"
  },
  {
    "code" : "3923",
    "display" : "SANASANA TK124125"
  },
  {
    "code" : "2531",
    "display" : "SANISUGU"
  },
  {
    "code" : "2008",
    "display" : "SANISUGU(YAV.NAULUNIVUAKA)"
  },
  {
    "code" : "2032",
    "display" : "SANISUGU(YAV.NAULUNIVUAKA)"
  },
  {
    "code" : "1232",
    "display" : "SANITEBE(SATULAKI) TK981"
  },
  {
    "code" : "6134",
    "display" : "SANIVEIKAU TK564-566"
  },
  {
    "code" : "3085",
    "display" : "SAQANI TK512513515516"
  },
  {
    "code" : "2620",
    "display" : "SAQATUALEVU TK582-584"
  },
  {
    "code" : "4031",
    "display" : "SAQILA"
  },
  {
    "code" : "4292",
    "display" : "SAQILA(NALEBALEBA) TK 249250"
  },
  {
    "code" : "4304",
    "display" : "SAQILA(NUBUTOLU) TK7071"
  },
  {
    "code" : "2509",
    "display" : "SARABAU"
  },
  {
    "code" : "276",
    "display" : "SARAVA"
  },
  {
    "code" : "3253",
    "display" : "SARAVA TK364"
  },
  {
    "code" : "4802",
    "display" : "SARAVA(NABAU) TK1036"
  },
  {
    "code" : "624",
    "display" : "SARAVA(VOTUA) TK414415"
  },
  {
    "code" : "3247",
    "display" : "SARAVI(NAKOROSULE) TK381"
  },
  {
    "code" : "1275",
    "display" : "SARI(VUADOMO) TK529-531"
  },
  {
    "code" : "3105",
    "display" : "SASA(SASA) TK470471"
  },
  {
    "code" : "2998",
    "display" : "SASAIVANUA(WAILEVU)CSATK10 EXT"
  },
  {
    "code" : "94",
    "display" : "SASARAVA"
  },
  {
    "code" : "6230",
    "display" : "SATAVU TK964965"
  },
  {
    "code" : "1733",
    "display" : "SAU(YADRANA) TK1291"
  },
  {
    "code" : "1903",
    "display" : "SAUKALOU(LEVUKANA) TK28"
  },
  {
    "code" : "957",
    "display" : "SAUMAICAKE(NAWI) TK882883"
  },
  {
    "code" : "965",
    "display" : "SAUMAIRA(TAVUKI) TK848"
  },
  {
    "code" : "3452",
    "display" : "SAUMAKIA(DELAILASAKAU) TK333"
  },
  {
    "code" : "1761",
    "display" : "SAUMUA"
  },
  {
    "code" : "1479",
    "display" : "SAUMUA (DRUE) TK175176"
  },
  {
    "code" : "5636",
    "display" : "SAUMUA(RUKUA) TK543-545"
  },
  {
    "code" : "2967",
    "display" : "SAUNIDUNA(NAKAMA) TK51"
  },
  {
    "code" : "2979",
    "display" : "SAUNIDUNA(VATULOVONA) TK35"
  },
  {
    "code" : "3004",
    "display" : "SAUNIYALEWA TK783-785"
  },
  {
    "code" : "5670",
    "display" : "SAUNOKONOKO TK110-115"
  },
  {
    "code" : "6226",
    "display" : "SAUNOKONOKO TK976"
  },
  {
    "code" : "1244",
    "display" : "SAUQAQA"
  },
  {
    "code" : "3152",
    "display" : "SAURAVUA"
  },
  {
    "code" : "3196",
    "display" : "SAURAVUA(NABENA) TK151152"
  },
  {
    "code" : "1406",
    "display" : "SAUSAUNIGA TK89A90"
  },
  {
    "code" : "265",
    "display" : "SAUTABU"
  },
  {
    "code" : "1938",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "1949",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "1980",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "2003",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "2043",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "2065",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "2273",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "5262",
    "display" : "SAUTURAGA"
  },
  {
    "code" : "5703",
    "display" : "SAUTURAGA TK185-187"
  },
  {
    "code" : "6135",
    "display" : "SAUTURAGA TK558-561"
  },
  {
    "code" : "5263",
    "display" : "SAUTURAGA(KASIA)"
  },
  {
    "code" : "1808",
    "display" : "SAUTURAGA(KETEI) TK971-973"
  },
  {
    "code" : "1178",
    "display" : "SAUTURAGA(LEKUTULEVU) TK:209"
  },
  {
    "code" : "5698",
    "display" : "SAUTURAGA(NABOUTINI) TK184"
  },
  {
    "code" : "5691",
    "display" : "SAUTURAGA(NAKOROVOU) TK152"
  },
  {
    "code" : "6247",
    "display" : "SAUTURAGA(NALOTO) TK991993"
  },
  {
    "code" : "5286",
    "display" : "SAUTURAGA(NAMUAIMADA) TK169B"
  },
  {
    "code" : "6159",
    "display" : "SAUTURAGA(NASINU) TK619"
  },
  {
    "code" : "6162",
    "display" : "SAUTURAGA(NATALEIRA) TK602"
  },
  {
    "code" : "5864",
    "display" : "SAUTURAGA(NAUSORI) TK186"
  },
  {
    "code" : "4831",
    "display" : "SAUTURAGA(NAYAVUIRA) TK563"
  },
  {
    "code" : "5818",
    "display" : "SAUTURAGA(RARALEVU) TK251"
  },
  {
    "code" : "1815",
    "display" : "SAUTURAGA(TOVU) TK961"
  },
  {
    "code" : "2486",
    "display" : "SAUTURAGA(VANUASO) TK885886"
  },
  {
    "code" : "5763",
    "display" : "SAUTURAGA(WAICOKA) TK11571158"
  },
  {
    "code" : "2499",
    "display" : "SAUTURAGA(YAV.NACEVA)"
  },
  {
    "code" : "5226",
    "display" : "SAUTURAGA(YAV.NAROKO)"
  },
  {
    "code" : "5287",
    "display" : "SAUTURAGA(YAV.NAROKO)"
  },
  {
    "code" : "221",
    "display" : "SAUVANA"
  },
  {
    "code" : "4301",
    "display" : "SAUVANA"
  },
  {
    "code" : "4278",
    "display" : "SAVAI"
  },
  {
    "code" : "2968",
    "display" : "SAVANAURA(NAKAMA) TK50"
  },
  {
    "code" : "2901",
    "display" : "SAVANIVONU(KAVEWA) TK8889"
  },
  {
    "code" : "2942",
    "display" : "SAVANIVONU(MANAIRONU)"
  },
  {
    "code" : "1959",
    "display" : "SAVENA"
  },
  {
    "code" : "2572",
    "display" : "SAVEWA(SINUVACA) TK514"
  },
  {
    "code" : "1994",
    "display" : "SAVEWA(WAITOGA) TK:688689"
  },
  {
    "code" : "1984",
    "display" : "SAVEWA(YAV.SAVEWA)"
  },
  {
    "code" : "5329",
    "display" : "SAVIDI"
  },
  {
    "code" : "3560",
    "display" : "SAVUBOU(VANUAKULA) TK371"
  },
  {
    "code" : "1083",
    "display" : "SAVUDRODRO TK598-600"
  },
  {
    "code" : "1383",
    "display" : "SAVUKALOU(VALENI) TK5"
  },
  {
    "code" : "3209",
    "display" : "SAVUKINAMOTO TK67"
  },
  {
    "code" : "4543",
    "display" : "SAVUKITA"
  },
  {
    "code" : "3737",
    "display" : "SAVULA TK32"
  },
  {
    "code" : "2415",
    "display" : "SAVULAILAI(YAV.NUKUBOLO)"
  },
  {
    "code" : "4746",
    "display" : "SAVULELE"
  },
  {
    "code" : "4747",
    "display" : "SAVULELE(DELAIYADUA) TK905"
  },
  {
    "code" : "2416",
    "display" : "SAVULEVU(NAVUKAILAGI) TK858"
  },
  {
    "code" : "3469",
    "display" : "SAVUMOLI"
  },
  {
    "code" : "991",
    "display" : "SAVUNA(NASELESELE) TK722723"
  },
  {
    "code" : "184",
    "display" : "SAVUSAVU"
  },
  {
    "code" : "5901",
    "display" : "SAVUSAVU(MOKANI)(CSA)TK342343"
  },
  {
    "code" : "605",
    "display" : "SAVUSAVUIVANUA(GALOA)TK427428"
  },
  {
    "code" : "5835",
    "display" : "SAWAI TK217"
  },
  {
    "code" : "879",
    "display" : "SAWAILAU(MAKOLEI) TK220"
  },
  {
    "code" : "922",
    "display" : "SAWAILAU(SAOLO) TK198"
  },
  {
    "code" : "927",
    "display" : "SAWAILAU(SAWANI) TK174"
  },
  {
    "code" : "5775",
    "display" : "SAWAINAMARA(NAKALAWACA) TK1045"
  },
  {
    "code" : "5397",
    "display" : "SAWALEVU(NUKUI) TK85-87"
  },
  {
    "code" : "1543",
    "display" : "SAWANA"
  },
  {
    "code" : "655",
    "display" : "SAWANA"
  },
  {
    "code" : "1781",
    "display" : "SAWANA(MABULA) TK296297"
  },
  {
    "code" : "2610",
    "display" : "SAWANA(NABUNA) TK611-613"
  },
  {
    "code" : "1440",
    "display" : "SAWANA(SOLODAMU) TK571572"
  },
  {
    "code" : "2044",
    "display" : "SAWANI"
  },
  {
    "code" : "2166",
    "display" : "SAWANI(TOKOU) TK384386"
  },
  {
    "code" : "2034",
    "display" : "SAWANIBATI"
  },
  {
    "code" : "2293",
    "display" : "SAWANIKEDE(ULUIBAU) TK351351A"
  },
  {
    "code" : "732",
    "display" : "SAWARA(TAVULOMO) TK278279"
  },
  {
    "code" : "4769",
    "display" : "SAWARUA(NAIVOCO) TK882"
  },
  {
    "code" : "1897",
    "display" : "SAWEILAU(YAVEA)TK8990"
  },
  {
    "code" : "5672",
    "display" : "SAYAKE TK87-91"
  },
  {
    "code" : "3118",
    "display" : "SEAQAQA(NARAVUKA) TK532533"
  },
  {
    "code" : "2573",
    "display" : "SEBU"
  },
  {
    "code" : "2629",
    "display" : "SEBU TK625-627"
  },
  {
    "code" : "4353",
    "display" : "SEKULA(YAV.NABUKELEVU)"
  },
  {
    "code" : "4371",
    "display" : "SEKULA(YAV.NABUKELEVU)"
  },
  {
    "code" : "5650",
    "display" : "SEMA TK49-51"
  },
  {
    "code" : "3986",
    "display" : "SENIBUA"
  },
  {
    "code" : "3363",
    "display" : "SENIBUA TK226"
  },
  {
    "code" : "3973",
    "display" : "SENIBUA(NARORO) TK 213-217"
  },
  {
    "code" : "4268",
    "display" : "SENIKURA"
  },
  {
    "code" : "24",
    "display" : "SENINIU"
  },
  {
    "code" : "4146",
    "display" : "SENIUCI(QEREQERE) TK 390391"
  },
  {
    "code" : "3894",
    "display" : "SENIYALE"
  },
  {
    "code" : "5664",
    "display" : "SENIYALE TK7172"
  },
  {
    "code" : "2722",
    "display" : "SERAU(NABAVATU) TK696697"
  },
  {
    "code" : "2935",
    "display" : "SEREYAGA(NUBU) TK124"
  },
  {
    "code" : "2774",
    "display" : "SERUA(VESI) TK228"
  },
  {
    "code" : "3730",
    "display" : "SESE TK24"
  },
  {
    "code" : "3049",
    "display" : "SEVANICAGI(NASOVIVI) TK846"
  },
  {
    "code" : "4164",
    "display" : "SEWEBOTO(NASOVATAVA) TK 331"
  },
  {
    "code" : "672",
    "display" : "SIGANAYADRENA(VUYA) TK239240"
  },
  {
    "code" : "4848",
    "display" : "SIGANIYAVULA(NAVUNIIVI) TK592"
  },
  {
    "code" : "3980",
    "display" : "SIGARUA(NADRALA) TK224-228"
  },
  {
    "code" : "611",
    "display" : "SIGAWE(NAMUAVOIVOI) TK457458"
  },
  {
    "code" : "700",
    "display" : "SIGAWE(YAV.TAVUA)"
  },
  {
    "code" : "1765",
    "display" : "SIKEI(DOI) TK1210"
  },
  {
    "code" : "4213",
    "display" : "SIKITURU(KEASI) TK 112113"
  },
  {
    "code" : "3296",
    "display" : "SIKO TK177"
  },
  {
    "code" : "3176",
    "display" : "SIKO(NAIRUKURUKU) TK120"
  },
  {
    "code" : "4993",
    "display" : "SIKO(NAMARAI) TK983984"
  },
  {
    "code" : "3306",
    "display" : "SIKO(NAVUNIDAKUA) TK189190"
  },
  {
    "code" : "3204",
    "display" : "SIKO(VUNIDUBA) TK136"
  },
  {
    "code" : "3338",
    "display" : "SIKO(WAISA) TK196"
  },
  {
    "code" : "4994",
    "display" : "SIKO(YAV.VEMALA)"
  },
  {
    "code" : "1547",
    "display" : "SILA"
  },
  {
    "code" : "1540",
    "display" : "SILA(NAKORONAWA) TK343344"
  },
  {
    "code" : "4555",
    "display" : "SILIKINABICI"
  },
  {
    "code" : "2592",
    "display" : "SILISILI"
  },
  {
    "code" : "2614",
    "display" : "SILISILI(YAV.KADE)"
  },
  {
    "code" : "2500",
    "display" : "SILISILI(YAV.KAI KADE)"
  },
  {
    "code" : "1141",
    "display" : "SINU(VIANI) TK389"
  },
  {
    "code" : "2962",
    "display" : "SINU(WAINIKORO) TK5455"
  },
  {
    "code" : "4130",
    "display" : "SINUMATA(NAYAWA) TK 3334"
  },
  {
    "code" : "1785",
    "display" : "SINUWASE(NACEVA) TK331332"
  },
  {
    "code" : "5959",
    "display" : "SIRIA (VADRAI) TK104"
  },
  {
    "code" : "5933",
    "display" : "SIRIA TK9697"
  },
  {
    "code" : "6467",
    "display" : "SISITOVUNIVAU TK891"
  },
  {
    "code" : "2367",
    "display" : "SISIWA(SAWAIEKE) TK744745"
  },
  {
    "code" : "1981",
    "display" : "SISIWA(YAV.NAVURE)"
  },
  {
    "code" : "2339",
    "display" : "SISIWA(YAV.NAVURE)"
  },
  {
    "code" : "6274",
    "display" : "SOGONIWAI (NAIGANI) TK:1009"
  },
  {
    "code" : "6275",
    "display" : "SOGONIWAI (NAIGANI) TK:1010"
  },
  {
    "code" : "1225",
    "display" : "SOKENA"
  },
  {
    "code" : "1125",
    "display" : "SOKENA(DREKENIWAI) TK408409"
  },
  {
    "code" : "5612",
    "display" : "SOKENI(NAWAISOMO) TK493"
  },
  {
    "code" : "6235",
    "display" : "SOLEVU TK963"
  },
  {
    "code" : "874",
    "display" : "SOLEVU(CAVAGA) TK215"
  },
  {
    "code" : "875",
    "display" : "SOLEVU(NADILAU) TK 217"
  },
  {
    "code" : "908",
    "display" : "SOLEVU(NASAWANA) TK178"
  },
  {
    "code" : "909",
    "display" : "SOLEVU(NASAWANA) TK185"
  },
  {
    "code" : "886",
    "display" : "SOLEVU(NAWAIDO) TK204205"
  },
  {
    "code" : "910",
    "display" : "SOLEVU(SAWANI) TK181"
  },
  {
    "code" : "3166",
    "display" : "SOLIA"
  },
  {
    "code" : "5867",
    "display" : "SOLIA TK200"
  },
  {
    "code" : "3881",
    "display" : "SOLIA TK36"
  },
  {
    "code" : "3248",
    "display" : "SOLIA TK380"
  },
  {
    "code" : "3444",
    "display" : "SOLIA(NAVATUVULA) TK381382"
  },
  {
    "code" : "6083",
    "display" : "SOLO (VUCI) TK439440"
  },
  {
    "code" : "1647",
    "display" : "SOLO(JIOMA) TK291292"
  },
  {
    "code" : "5546",
    "display" : "SOLO(TALU) TK444445"
  },
  {
    "code" : "3577",
    "display" : "SOLOIRA(SEREA) TK:330"
  },
  {
    "code" : "1672",
    "display" : "SOLONADI(JIOMA) TK303304"
  },
  {
    "code" : "3738",
    "display" : "SOLONI TK33"
  },
  {
    "code" : "2714",
    "display" : "SOLOURUA(NABAVATU) TK687688"
  },
  {
    "code" : "1258",
    "display" : "SOLOVE"
  },
  {
    "code" : "1084",
    "display" : "SOLOVETINI(SAVUDRODRO) TK601"
  },
  {
    "code" : "1556",
    "display" : "SOLOVIA(TILIVA) TK373374"
  },
  {
    "code" : "772",
    "display" : "SOMOSOMO(NAMALATA) TK21"
  },
  {
    "code" : "776",
    "display" : "SOMOSOMO(NAMATARI) TK34"
  },
  {
    "code" : "503",
    "display" : "SOMOSOMO(SOMOSOMO) TK106-108"
  },
  {
    "code" : "799",
    "display" : "SOMOSOMO(WAISA) TK28"
  },
  {
    "code" : "4087",
    "display" : "SONADRA"
  },
  {
    "code" : "935",
    "display" : "SOSO"
  },
  {
    "code" : "1904",
    "display" : "SOSO(LEVUKANA) TK2122"
  },
  {
    "code" : "2239",
    "display" : "SOSOLEVU(TAI) TK281282"
  },
  {
    "code" : "4894",
    "display" : "SOVAKINADAWA(DRAUNALEKA) TK757"
  },
  {
    "code" : "4995",
    "display" : "SOVATABUA"
  },
  {
    "code" : "4996",
    "display" : "SOVATABUA(NAMARAI) TK968968A"
  },
  {
    "code" : "1155",
    "display" : "SOVATABUA(NATEWA)TK304306307"
  },
  {
    "code" : "5562",
    "display" : "SOVI TK582"
  },
  {
    "code" : "4231",
    "display" : "SOVUSOVU(NAVIYAGO) TK8687"
  },
  {
    "code" : "1724",
    "display" : "SUCUVE(VAKANO) TK1292-1294"
  },
  {
    "code" : "573",
    "display" : "SUELEVU"
  },
  {
    "code" : "3038",
    "display" : "SUELEVU(LAKEBA) TK853854"
  },
  {
    "code" : "509",
    "display" : "SUELEVU(MAROU) TK83-86"
  },
  {
    "code" : "529",
    "display" : "SUELEVU(NASAU) TK33-36"
  },
  {
    "code" : "1668",
    "display" : "SUELEVU(NIUDUA) TK300"
  },
  {
    "code" : "517",
    "display" : "SUELEVU(SOSO) TK64-67"
  },
  {
    "code" : "1489",
    "display" : "SUESUE(NAIKOROKORO) TK213"
  },
  {
    "code" : "1680",
    "display" : "SUESUE(VUKAVU) TK251"
  },
  {
    "code" : "3377",
    "display" : "SUKANADOLI(NAKINI) TK252"
  },
  {
    "code" : "4214",
    "display" : "SUNA"
  },
  {
    "code" : "5428",
    "display" : "SUVA"
  },
  {
    "code" : "6509",
    "display" : "SUVA"
  },
  {
    "code" : "3153",
    "display" : "SUVA(DELAITOGA) TK:156157"
  },
  {
    "code" : "4781",
    "display" : "SUVA(NAMUAMUA) TK871872"
  },
  {
    "code" : "6150",
    "display" : "SUVEINAIKA (DELAKADO) TK599"
  },
  {
    "code" : "6140",
    "display" : "SUVENAIKA TK569570"
  },
  {
    "code" : "2355",
    "display" : "TABAISA"
  },
  {
    "code" : "6195",
    "display" : "TABAKAU (NAMENA) TK642-644"
  },
  {
    "code" : "6269",
    "display" : "TABAKAU(UCUNIVANUA) TK939-942"
  },
  {
    "code" : "2937",
    "display" : "TABALE"
  },
  {
    "code" : "1845",
    "display" : "TABANI(MALOKU) TK434435"
  },
  {
    "code" : "6196",
    "display" : "TABANIMALO(NAMENA) TK:636-638"
  },
  {
    "code" : "3658",
    "display" : "TABARIKI(EXTINCT)-TK309"
  },
  {
    "code" : "3919",
    "display" : "TABARIKI(NASOQO) TK121122"
  },
  {
    "code" : "1126",
    "display" : "TABIA(KORONATOGA) TK441-444"
  },
  {
    "code" : "360",
    "display" : "TABUA"
  },
  {
    "code" : "4286",
    "display" : "TABUAILAGI"
  },
  {
    "code" : "3499",
    "display" : "TABUDRAVU TK373"
  },
  {
    "code" : "2931",
    "display" : "TABUKALESU"
  },
  {
    "code" : "5288",
    "display" : "TABUQAU"
  },
  {
    "code" : "6304",
    "display" : "TABURITI (NAITUTU) TK816"
  },
  {
    "code" : "2267",
    "display" : "TABUTABU"
  },
  {
    "code" : "2274",
    "display" : "TABUTABU(NASESARA) TK294295"
  },
  {
    "code" : "1778",
    "display" : "TABUTOGA(LOMAJI) TK319-321"
  },
  {
    "code" : "1601",
    "display" : "TABUYA(MUAINUKU) TK70-73"
  },
  {
    "code" : "6286",
    "display" : "TACILEVU TK729-731"
  },
  {
    "code" : "577",
    "display" : "TACILEVU(NAVUNIEVU) TK336337"
  },
  {
    "code" : "6075",
    "display" : "TACILEVU(VANUADINA) TK395396"
  },
  {
    "code" : "112",
    "display" : "TACINI"
  },
  {
    "code" : "27",
    "display" : "TACINI"
  },
  {
    "code" : "5648",
    "display" : "TACINI"
  },
  {
    "code" : "75",
    "display" : "TACINI"
  },
  {
    "code" : "28",
    "display" : "TACINI TK:551-553"
  },
  {
    "code" : "3",
    "display" : "TACINI TK551-670"
  },
  {
    "code" : "5668",
    "display" : "TACINI TK58-61"
  },
  {
    "code" : "5654",
    "display" : "TACINI(SERUA) TK8-10"
  },
  {
    "code" : "5696",
    "display" : "TACINI(WAINIYABIA) TK144145"
  },
  {
    "code" : "932",
    "display" : "TACIQI(NAWI) TK885"
  },
  {
    "code" : "5447",
    "display" : "TACIRUA(MUANA) EXT TK393394"
  },
  {
    "code" : "4997",
    "display" : "TADRAWAI"
  },
  {
    "code" : "4664",
    "display" : "TADRAWAI(NABUKADRA) TK939"
  },
  {
    "code" : "4998",
    "display" : "TADRAWAI(NAMARAI) TK993-995"
  },
  {
    "code" : "4999",
    "display" : "TADRAWAI(YAV.DALITAULEVU)"
  },
  {
    "code" : "3167",
    "display" : "TAGATA"
  },
  {
    "code" : "6536",
    "display" : "TAGIKOTO"
  },
  {
    "code" : "522",
    "display" : "TAGOVA(NAMARA) TK45"
  },
  {
    "code" : "3154",
    "display" : "TAI"
  },
  {
    "code" : "6043",
    "display" : "TAI (DRAUBUTA) TK456"
  },
  {
    "code" : "6407",
    "display" : "TAI (NAIBITA) TK66"
  },
  {
    "code" : "6185",
    "display" : "TAI TK690691"
  },
  {
    "code" : "3155",
    "display" : "TAI(DELAITOGA) TK159"
  },
  {
    "code" : "5568",
    "display" : "TAI(LAMI) TK596"
  },
  {
    "code" : "6377",
    "display" : "TAIVUGALEI TK12881289"
  },
  {
    "code" : "2173",
    "display" : "TAKAIDILIGO"
  },
  {
    "code" : "1939",
    "display" : "TAKALA"
  },
  {
    "code" : "1925",
    "display" : "TAKALAI(SUSUI) TK37"
  },
  {
    "code" : "3386",
    "display" : "TAKALAIVUGALEI(KASAVU) TK:229"
  },
  {
    "code" : "2022",
    "display" : "TAKAVESI"
  },
  {
    "code" : "205",
    "display" : "TAKUCI"
  },
  {
    "code" : "5159",
    "display" : "TALAVUNIKULA(NAILAWA)TK258259"
  },
  {
    "code" : "5160",
    "display" : "TALAVUNIKULA(YAV.NASAUMAKI)"
  },
  {
    "code" : "4503",
    "display" : "TALEKINAMASI"
  },
  {
    "code" : "457",
    "display" : "TALENAIKA"
  },
  {
    "code" : "3545",
    "display" : "TALEYA TK269270"
  },
  {
    "code" : "6284",
    "display" : "TALEYA TK727"
  },
  {
    "code" : "2615",
    "display" : "TALICE"
  },
  {
    "code" : "2616",
    "display" : "TALICE TK592593"
  },
  {
    "code" : "2593",
    "display" : "TALICE(YAV.TAGADREGA)"
  },
  {
    "code" : "3068",
    "display" : "TALIYAGA(NAMUKA) TK816817"
  },
  {
    "code" : "2806",
    "display" : "TAMONA"
  },
  {
    "code" : "2993",
    "display" : "TAMONA(WAILEVU) TK22"
  },
  {
    "code" : "474",
    "display" : "TAMUSUA(TAMUSUA) TK125-128"
  },
  {
    "code" : "1632",
    "display" : "TANIBANI(YAKITA) TK102103"
  },
  {
    "code" : "822",
    "display" : "TANIDAMU(COGEA) TK128"
  },
  {
    "code" : "802",
    "display" : "TANIDAMUICAKE"
  },
  {
    "code" : "6174",
    "display" : "TAQA(VOROVORO) TK623624"
  },
  {
    "code" : "1721",
    "display" : "TAQALEVU(TUBOU) TK1237-1240"
  },
  {
    "code" : "1753",
    "display" : "TAQU"
  },
  {
    "code" : "1960",
    "display" : "TARANI"
  },
  {
    "code" : "1950",
    "display" : "TARANI(YAV.KUBUNA)"
  },
  {
    "code" : "2101",
    "display" : "TARAWAU"
  },
  {
    "code" : "2466",
    "display" : "TARISAU(NACAVANADI) TK915916"
  },
  {
    "code" : "5361",
    "display" : "TAROTARO TK8102"
  },
  {
    "code" : "1792",
    "display" : "TARUKUALEKA(TARUKUA) TK309-311"
  },
  {
    "code" : "2887",
    "display" : "TATAQALI"
  },
  {
    "code" : "2980",
    "display" : "TATASIGA"
  },
  {
    "code" : "2981",
    "display" : "TATASIGA(VATULOVONA) TK3942"
  },
  {
    "code" : "4178",
    "display" : "TAUBENI(SOLEVU) TK402"
  },
  {
    "code" : "4101",
    "display" : "TAUBERE"
  },
  {
    "code" : "4179",
    "display" : "TAUBERE"
  },
  {
    "code" : "4180",
    "display" : "TAUBERE(SOLEVU) TK399-401"
  },
  {
    "code" : "4238",
    "display" : "TAUCAKE(KEASI) TK8182"
  },
  {
    "code" : "4528",
    "display" : "TAUKEINIKORO(YAV.ULALAWA)"
  },
  {
    "code" : "1550",
    "display" : "TAUKEINIVATA(SOLOTAVUI) TK370"
  },
  {
    "code" : "5828",
    "display" : "TAUKEINIYAVU TK228229"
  },
  {
    "code" : "2784",
    "display" : "TAULAKEA"
  },
  {
    "code" : "314",
    "display" : "TAUNASAGATI"
  },
  {
    "code" : "6525",
    "display" : "TAUNOVO"
  },
  {
    "code" : "2532",
    "display" : "TAURISAU"
  },
  {
    "code" : "2471",
    "display" : "TAURISAU(VANUAASO) TK893894"
  },
  {
    "code" : "2522",
    "display" : "TAURISAU(YAV.NAULUNIVUAKA)"
  },
  {
    "code" : "4415",
    "display" : "TAUVAU(YAV.TAUVAU)"
  },
  {
    "code" : "4428",
    "display" : "TAUVAU(YAV.TAUVAU)"
  },
  {
    "code" : "3372",
    "display" : "TAUYA"
  },
  {
    "code" : "4287",
    "display" : "TAUYASA"
  },
  {
    "code" : "2717",
    "display" : "TAVA(NABITI) TK725"
  },
  {
    "code" : "1932",
    "display" : "TAVAGA(DAKUILOA) TK881-883"
  },
  {
    "code" : "2718",
    "display" : "TAVAIRA(NABITI) TK728"
  },
  {
    "code" : "4717",
    "display" : "TAVAKINAVONU"
  },
  {
    "code" : "52",
    "display" : "TAVANAKI TK547-633"
  },
  {
    "code" : "2011",
    "display" : "TAVASI"
  },
  {
    "code" : "326",
    "display" : "TAVASI(TAVUA) TK193-195"
  },
  {
    "code" : "1181",
    "display" : "TAVETA(KOROTASERE) TK187-189"
  },
  {
    "code" : "1606",
    "display" : "TAVEU(NABUKELEVUIRA) TK1920"
  },
  {
    "code" : "612",
    "display" : "TAVUA(NAMUAVOIVOI) TK449-451"
  },
  {
    "code" : "5000",
    "display" : "TAVUA(YAV.TAVUA)"
  },
  {
    "code" : "701",
    "display" : "TAVUA(YAV.TAVUA)"
  },
  {
    "code" : "136",
    "display" : "TAVUITOLU"
  },
  {
    "code" : "5600",
    "display" : "TAVUKINIU(LALATI) TK501502"
  },
  {
    "code" : "2928",
    "display" : "TAVULAMI"
  },
  {
    "code" : "2436",
    "display" : "TAVUNA(VIONE) TK868868A"
  },
  {
    "code" : "5088",
    "display" : "TAVURANI"
  },
  {
    "code" : "347",
    "display" : "TAVURAU(NAVALA) TK135136"
  },
  {
    "code" : "6236",
    "display" : "TAVUSAKANA TK958-960"
  },
  {
    "code" : "5366",
    "display" : "TAVUYAGA(LOMANIKORO) TK107108"
  },
  {
    "code" : "4313",
    "display" : "TAWA"
  },
  {
    "code" : "4314",
    "display" : "TAWA (NAKAVU)"
  },
  {
    "code" : "1801",
    "display" : "TAWALIA TK944945"
  },
  {
    "code" : "1526",
    "display" : "TAWARUBO (MATASAWALEVU) TK412"
  },
  {
    "code" : "1054",
    "display" : "TEITEICIVA TK230231231A"
  },
  {
    "code" : "6168",
    "display" : "TELEKA TK613"
  },
  {
    "code" : "1766",
    "display" : "TERUKU(DOI) TK1213"
  },
  {
    "code" : "2947",
    "display" : "TIBITIBI(VUNIVUTU) TK168169"
  },
  {
    "code" : "1359",
    "display" : "TIKINAICAKE(NATUVU) TK105106"
  },
  {
    "code" : "607",
    "display" : "TIKINAICAKE(VOTUA) TK411-413A"
  },
  {
    "code" : "3487",
    "display" : "TIKOKODIGO"
  },
  {
    "code" : "3855",
    "display" : "TIKOKOLEWADRAVU"
  },
  {
    "code" : "6183",
    "display" : "TILIVA TK689"
  },
  {
    "code" : "569",
    "display" : "TILIVA(KOROINASOLO) TK371372"
  },
  {
    "code" : "635",
    "display" : "TILIVA(NAIVAKA) TK395396"
  },
  {
    "code" : "1629",
    "display" : "TILIVA(TAWAVA) TK111112"
  },
  {
    "code" : "2069",
    "display" : "TILIVA(YAV.QALIBURE)"
  },
  {
    "code" : "588",
    "display" : "TILIVAICAKE(TILIVA) TK349349A"
  },
  {
    "code" : "638",
    "display" : "TILIVAICAKE(YAV.NASUA)"
  },
  {
    "code" : "1572",
    "display" : "TILIVAILEWETI (NARIKOSO) TK481"
  },
  {
    "code" : "1824",
    "display" : "TILIVALAILAI(LOMAJI) TK754-757"
  },
  {
    "code" : "1825",
    "display" : "TILIVALEVU(LOMAJI) TK758"
  },
  {
    "code" : "327",
    "display" : "TILIVALEVU(TAVUA) TK186-188"
  },
  {
    "code" : "328",
    "display" : "TILIVASEWA(TAVUA) TK184-185A"
  },
  {
    "code" : "4421",
    "display" : "TIO(YAV.TIO)"
  },
  {
    "code" : "1514",
    "display" : "TIRISAMUTA(LAWAKI) TK404-406"
  },
  {
    "code" : "420",
    "display" : "TIRIVI"
  },
  {
    "code" : "3897",
    "display" : "TK NASOGODAI:NABUKEBUKE TK1A"
  },
  {
    "code" : "1002",
    "display" : "To be Found"
  },
  {
    "code" : "1033",
    "display" : "To be Found"
  },
  {
    "code" : "1058",
    "display" : "To be Found"
  },
  {
    "code" : "1074",
    "display" : "To be Found"
  },
  {
    "code" : "1124",
    "display" : "To be Found"
  },
  {
    "code" : "1128",
    "display" : "To be Found"
  },
  {
    "code" : "1142",
    "display" : "To be Found"
  },
  {
    "code" : "1156",
    "display" : "To be Found"
  },
  {
    "code" : "1218",
    "display" : "To be Found"
  },
  {
    "code" : "1226",
    "display" : "To be Found"
  },
  {
    "code" : "1254",
    "display" : "To be Found"
  },
  {
    "code" : "1280",
    "display" : "To be Found"
  },
  {
    "code" : "1328",
    "display" : "To be Found"
  },
  {
    "code" : "1343",
    "display" : "To be Found"
  },
  {
    "code" : "1347",
    "display" : "To be Found"
  },
  {
    "code" : "1380",
    "display" : "To be Found"
  },
  {
    "code" : "2880",
    "display" : "To be Found"
  },
  {
    "code" : "1087",
    "display" : "TOBILO(SAVUIQALI) TK580-581"
  },
  {
    "code" : "4422",
    "display" : "TOGA"
  },
  {
    "code" : "4888",
    "display" : "TOGA"
  },
  {
    "code" : "5178",
    "display" : "TOGA"
  },
  {
    "code" : "5319",
    "display" : "TOGA"
  },
  {
    "code" : "5383",
    "display" : "TOGA"
  },
  {
    "code" : "6364",
    "display" : "TOGA TK1094-1096"
  },
  {
    "code" : "5089",
    "display" : "TOGA(BURELEVU) TK379"
  },
  {
    "code" : "4200",
    "display" : "TOGA(EKUBU) TK434"
  },
  {
    "code" : "5161",
    "display" : "TOGA(NAILAWA) TK256257"
  },
  {
    "code" : "5213",
    "display" : "TOGA(NAISERELAGI) TK188"
  },
  {
    "code" : "5782",
    "display" : "TOGA(NAKOROLEVU) TK10231024"
  },
  {
    "code" : "5322",
    "display" : "TOGA(NALIWANI) TK431432"
  },
  {
    "code" : "5320",
    "display" : "TOGA(NARIRI)TK394395396"
  },
  {
    "code" : "1855",
    "display" : "TOGA(NAROI) TK412413"
  },
  {
    "code" : "785",
    "display" : "TOGA(NATOKALAU) TK4748"
  },
  {
    "code" : "4889",
    "display" : "TOGA(NAVEIDRALA) TK575"
  },
  {
    "code" : "5744",
    "display" : "TOGA(OVEYA) TK1176"
  },
  {
    "code" : "5296",
    "display" : "TOGA(WACAKENA) TK430"
  },
  {
    "code" : "5162",
    "display" : "TOGA(YAV.NASAUMAKI)"
  },
  {
    "code" : "3214",
    "display" : "TOGADRAVU TK18"
  },
  {
    "code" : "2231",
    "display" : "TOGAIRA"
  },
  {
    "code" : "2221",
    "display" : "TOGAIRA(YAV.LOBAU)"
  },
  {
    "code" : "2585",
    "display" : "TOGAVIAVIA"
  },
  {
    "code" : "2749",
    "display" : "TOGAWILIWILI(LIGAULEVU) TK207"
  },
  {
    "code" : "3685",
    "display" : "TOGOBITU TK259260"
  },
  {
    "code" : "1664",
    "display" : "TOGOMATO(NACOMOTO) TK325326"
  },
  {
    "code" : "6010",
    "display" : "TOKA (DAKU) TK535A535B"
  },
  {
    "code" : "1836",
    "display" : "TOKA(QALIKARUA) TK724725"
  },
  {
    "code" : "1419",
    "display" : "TOKAIDAGA(TAVUKI) TK549-551"
  },
  {
    "code" : "3856",
    "display" : "TOKANASAU"
  },
  {
    "code" : "3827",
    "display" : "TOKAROKIA TK6869"
  },
  {
    "code" : "6503",
    "display" : "TOKAROKOVUAKA (NAMOTO) TK108"
  },
  {
    "code" : "5163",
    "display" : "TOKINEKE(YAV.TOKINEKE)"
  },
  {
    "code" : "4226",
    "display" : "TOKO(NAUSORI) TK 137138"
  },
  {
    "code" : "4594",
    "display" : "TOKOVIRI(NAVITILEVU) TK727728"
  },
  {
    "code" : "4273",
    "display" : "TOKULA"
  },
  {
    "code" : "2225",
    "display" : "TOLACA"
  },
  {
    "code" : "2226",
    "display" : "TOLACA(NASAGA) TK240-244"
  },
  {
    "code" : "48",
    "display" : "TOLUGA"
  },
  {
    "code" : "1426",
    "display" : "TOLUGA(TAVUKI) TK545"
  },
  {
    "code" : "4879",
    "display" : "TOMITOMI"
  },
  {
    "code" : "4880",
    "display" : "TOMITOMI(NAYAVUIRA) TK552"
  },
  {
    "code" : "2741",
    "display" : "TONIKULA(VUNISEA) TK705"
  },
  {
    "code" : "5613",
    "display" : "TONOBO TK486-489"
  },
  {
    "code" : "6258",
    "display" : "TORA (SAWA) TK10011002"
  },
  {
    "code" : "3343",
    "display" : "TORA TK256"
  },
  {
    "code" : "3378",
    "display" : "TORANASAU"
  },
  {
    "code" : "151",
    "display" : "TORE"
  },
  {
    "code" : "1881",
    "display" : "TOTA(MAVANA) TK59"
  },
  {
    "code" : "1573",
    "display" : "TOTE(NARIKOSO) TK478"
  },
  {
    "code" : "3190",
    "display" : "TOVA TK141"
  },
  {
    "code" : "2159",
    "display" : "TOVA(NATOKALAU) TK:402403"
  },
  {
    "code" : "725",
    "display" : "TOVA(NAWACA) TK314314A"
  },
  {
    "code" : "4389",
    "display" : "TOVUTIVUTI TK 3636A"
  },
  {
    "code" : "1078",
    "display" : "TOYAVU(SAVUIQALI) TK578579"
  },
  {
    "code" : "2519",
    "display" : "TUA(NAKODU) TK:451452"
  },
  {
    "code" : "1985",
    "display" : "TUA(YAV.NAKODU)"
  },
  {
    "code" : "1329",
    "display" : "TUAREWA"
  },
  {
    "code" : "1337",
    "display" : "TUAREWA(LAUCALA) TK107"
  },
  {
    "code" : "2719",
    "display" : "TUAREWA(NABITI) TK726"
  },
  {
    "code" : "5913",
    "display" : "TUATUA TK324325"
  },
  {
    "code" : "1412",
    "display" : "TUATUA(BAIDAMUDAMU) TK623"
  },
  {
    "code" : "1070",
    "display" : "TUATUA(NAGIGI) TK619"
  },
  {
    "code" : "2382",
    "display" : "TUATUADONU"
  },
  {
    "code" : "2383",
    "display" : "TUATUADONU(SAWAIEKE) TK730731"
  },
  {
    "code" : "5747",
    "display" : "TUATUAMOTO(SOSO) TK1135-1137"
  },
  {
    "code" : "1933",
    "display" : "TUBA(DAKUILOA) TK872-878"
  },
  {
    "code" : "3669",
    "display" : "TUBAIVUNAQUMU TK241242"
  },
  {
    "code" : "3503",
    "display" : "TUBAIVUNAQUMU TK330"
  },
  {
    "code" : "241",
    "display" : "TUBAKULA"
  },
  {
    "code" : "3906",
    "display" : "TUBALEVU TK8283"
  },
  {
    "code" : "3903",
    "display" : "TUBALEVU(LASELASE) TK91-93"
  },
  {
    "code" : "3889",
    "display" : "TUBALEVU(NAKAVU) TK27"
  },
  {
    "code" : "3648",
    "display" : "TUBALEVU(SAWANIKULA) TK290291"
  },
  {
    "code" : "4644",
    "display" : "TUBALEVU(VANUAKULA) TK42"
  },
  {
    "code" : "3873",
    "display" : "TUBALEVU(WAIVAKA)  TK6768"
  },
  {
    "code" : "2523",
    "display" : "TUDAUNIBAU(YAV.NAULUNIVUAKA)"
  },
  {
    "code" : "6255",
    "display" : "TUDAVIKO(NAVUNIMONO) TK978979"
  },
  {
    "code" : "5705",
    "display" : "TUI - KABA"
  },
  {
    "code" : "5706",
    "display" : "TUI KABA (BAU) TK1105-1110"
  },
  {
    "code" : "5336",
    "display" : "TUI RARA(DOROKAVU) TK9495"
  },
  {
    "code" : "6186",
    "display" : "TUI RARA(LUVUNAVUAKA)TK694695"
  },
  {
    "code" : "6217",
    "display" : "TUIBURENITU"
  },
  {
    "code" : "4332",
    "display" : "TUICAKAU (NAVUTULEVU) TK6667"
  },
  {
    "code" : "6287",
    "display" : "TUICOLO TK732733"
  },
  {
    "code" : "5839",
    "display" : "TUIDI"
  },
  {
    "code" : "5850",
    "display" : "TUIDI"
  },
  {
    "code" : "5851",
    "display" : "TUIDI(NADALI)"
  },
  {
    "code" : "5852",
    "display" : "TUIDI(NADURU) TK203204"
  },
  {
    "code" : "2058",
    "display" : "TUIKABA(YAV.NAKOROTUBU)"
  },
  {
    "code" : "6370",
    "display" : "TUIMATANITAI TK1296"
  },
  {
    "code" : "3755",
    "display" : "TUIMATANITAI TK130131"
  },
  {
    "code" : "6197",
    "display" : "TUIMAUMI TK631-633"
  },
  {
    "code" : "6224",
    "display" : "TUINABULEBULEWA TK705706"
  },
  {
    "code" : "6276",
    "display" : "TUINAIGANI(NAIGANI) TK:1004"
  },
  {
    "code" : "4333",
    "display" : "TUINAMO  TK6364"
  },
  {
    "code" : "6193",
    "display" : "TUINAQILU (NAMENA) TK654"
  },
  {
    "code" : "6137",
    "display" : "TUINARO TK547548"
  },
  {
    "code" : "6213",
    "display" : "TUINAVATULEBA TK688"
  },
  {
    "code" : "6136",
    "display" : "TUINAVITILEVU TK555-557"
  },
  {
    "code" : "6143",
    "display" : "TUINONA TK573-576"
  },
  {
    "code" : "3790",
    "display" : "TUIOVALAU TK165"
  },
  {
    "code" : "5574",
    "display" : "TUIRARA"
  },
  {
    "code" : "3350",
    "display" : "TUIRARA TK194"
  },
  {
    "code" : "2167",
    "display" : "TUIRARA TK390391"
  },
  {
    "code" : "5936",
    "display" : "TUIRARA(NASILAI) TK136137"
  },
  {
    "code" : "5389",
    "display" : "TUIRARA(NASILAI) TK7273"
  },
  {
    "code" : "6237",
    "display" : "TUIVALENI"
  },
  {
    "code" : "6238",
    "display" : "TUIVALENI TK948949"
  },
  {
    "code" : "6141",
    "display" : "TUIVATU TK571572"
  },
  {
    "code" : "1956",
    "display" : "TUIYAKAVA(YAV.YAKAVA)"
  },
  {
    "code" : "5784",
    "display" : "TUKAISECOKO TK10401041"
  },
  {
    "code" : "5368",
    "display" : "TUKANI(NABUA) TK6667"
  },
  {
    "code" : "2233",
    "display" : "TUKOROI(NAVULOA) TK265266"
  },
  {
    "code" : "4032",
    "display" : "TULEIQALI"
  },
  {
    "code" : "4293",
    "display" : "TULEIQALI(NALEBALEBA)TK246-248"
  },
  {
    "code" : "4269",
    "display" : "TULEIQALI(RAIWAQA) TK199"
  },
  {
    "code" : "4023",
    "display" : "TULEIWAILEVU"
  },
  {
    "code" : "4294",
    "display" : "TULEIWAILEVU TK242-245"
  },
  {
    "code" : "5955",
    "display" : "TUMAVIA (TUMAVIA) TK27"
  },
  {
    "code" : "5785",
    "display" : "TUNAKAIVI TK10421043"
  },
  {
    "code" : "4320",
    "display" : "TUNAVITILEVU  TK60-62"
  },
  {
    "code" : "4380",
    "display" : "TUNAVITILEVU(YAV.NAMOTUTU)"
  },
  {
    "code" : "5575",
    "display" : "TUNIDAU"
  },
  {
    "code" : "6239",
    "display" : "TUNIDAU (NALOTO) TK946947"
  },
  {
    "code" : "2734",
    "display" : "TUNIDAU(NASIGASIGA) TK734735"
  },
  {
    "code" : "5748",
    "display" : "TUNIDAU(SOSO) TK1134"
  },
  {
    "code" : "3822",
    "display" : "TUNIDAU(YAV.NADANUYA)"
  },
  {
    "code" : "2533",
    "display" : "TUNIDAUNIBAU"
  },
  {
    "code" : "5729",
    "display" : "TUNIDAUNIBAU"
  },
  {
    "code" : "1850",
    "display" : "TUNIDAUNIBAU(NAROI) TK419"
  },
  {
    "code" : "5795",
    "display" : "TUNIMAKUBU TK278"
  },
  {
    "code" : "2059",
    "display" : "TUNIMAKUBU(YAV.VAGADACIICOLO)"
  },
  {
    "code" : "5738",
    "display" : "TUNIMATA (NATILA) TK11471148"
  },
  {
    "code" : "5786",
    "display" : "TUNIMATA TK10381039"
  },
  {
    "code" : "2324",
    "display" : "TUNIMATA TK741742"
  },
  {
    "code" : "6116",
    "display" : "TUNITOGA TK157"
  },
  {
    "code" : "1025",
    "display" : "TUNUA"
  },
  {
    "code" : "410",
    "display" : "TUNULOA"
  },
  {
    "code" : "430",
    "display" : "TUNULOA"
  },
  {
    "code" : "4166",
    "display" : "TUQERE(NASOVOTAVA) TK 326327"
  },
  {
    "code" : "6262",
    "display" : "TURAGALEWENA TK935"
  },
  {
    "code" : "1856",
    "display" : "TURAGAULU(NAROI) TK408409"
  },
  {
    "code" : "3300",
    "display" : "TURIBULILEKA"
  },
  {
    "code" : "3089",
    "display" : "TURIWAILEVU TK492493"
  },
  {
    "code" : "1773",
    "display" : "TUVANA(VATOA)TK 2233-2235"
  },
  {
    "code" : "3069",
    "display" : "TUVU(VISOQO) TK824-826"
  },
  {
    "code" : "2211",
    "display" : "UAUA(YAV.VATUVATUVA)"
  },
  {
    "code" : "6107",
    "display" : "UCIWAI TK178179"
  },
  {
    "code" : "1062",
    "display" : "UDU(WAINIIKA) TK163-166"
  },
  {
    "code" : "6011",
    "display" : "ULANA (DAKU) TK532533"
  },
  {
    "code" : "5118",
    "display" : "ULAVATABU(NAMARA) TK356357"
  },
  {
    "code" : "3353",
    "display" : "ULIVI TK200"
  },
  {
    "code" : "6454",
    "display" : "ULUDA(NAVEICOVATU) TK838"
  },
  {
    "code" : "6138",
    "display" : "ULUGAI  TK549"
  },
  {
    "code" : "6482",
    "display" : "ULUICAULE (NASAUTOKA) TK91"
  },
  {
    "code" : "6496",
    "display" : "ULUIDREGA(NAMOTO) TK118119"
  },
  {
    "code" : "5853",
    "display" : "ULUIKUKU"
  },
  {
    "code" : "5840",
    "display" : "ULUIKUKU(MOLITUVA) TK211"
  },
  {
    "code" : "5873",
    "display" : "ULUIKUKU(VUNIMONO) TK226"
  },
  {
    "code" : "5304",
    "display" : "ULUILAGI(NAILUVA) TK397398"
  },
  {
    "code" : "3070",
    "display" : "ULUINADUGU(VISOQO) TK818819"
  },
  {
    "code" : "6459",
    "display" : "ULUINAVULA TK875876"
  },
  {
    "code" : "2715",
    "display" : "ULUITOGA(NABAVATU) TK681"
  },
  {
    "code" : "3833",
    "display" : "ULUSICI"
  },
  {
    "code" : "4645",
    "display" : "ULUVATABU(YAVUSA SALILI)"
  },
  {
    "code" : "5796",
    "display" : "UNIMATARUKURUKU-TK 279"
  },
  {
    "code" : "1273",
    "display" : "URATA (URATA) TK538-541"
  },
  {
    "code" : "2203",
    "display" : "UTORI"
  },
  {
    "code" : "2133",
    "display" : "UTORI(YAV.LOVONI)"
  },
  {
    "code" : "4726",
    "display" : "UYABE(SOWA) TK851852"
  },
  {
    "code" : "538",
    "display" : "VACAI(RA) TK193-195"
  },
  {
    "code" : "6169",
    "display" : "VACOLATA TK611612"
  },
  {
    "code" : "1846",
    "display" : "VADALEVU(MALOKU) TK436437"
  },
  {
    "code" : "448",
    "display" : "VADALO"
  },
  {
    "code" : "2341",
    "display" : "VADELA(NUKULOA) TK828-830"
  },
  {
    "code" : "4118",
    "display" : "VADRAIYAWA(LASELASE) TK 4344"
  },
  {
    "code" : "4521",
    "display" : "VADRAKA(LAWAKI) TK478"
  },
  {
    "code" : "1266",
    "display" : "VADRANI(NAKASA) TK496497"
  },
  {
    "code" : "4265",
    "display" : "VADRASIGA(NABUTAUTAU) TK12-15"
  },
  {
    "code" : "2134",
    "display" : "VADRATAU(YAV.TOTOGO)"
  },
  {
    "code" : "143",
    "display" : "VADRATULA"
  },
  {
    "code" : "1796",
    "display" : "VADRAVADRA TK936-938"
  },
  {
    "code" : "4416",
    "display" : "VADRAVADRA(TOGOVERE)TK45A56"
  },
  {
    "code" : "4433",
    "display" : "VADRAVADRA(YAV.NAMACUKU)"
  },
  {
    "code" : "2198",
    "display" : "VADUGU"
  },
  {
    "code" : "1597",
    "display" : "VAGA(MUANINUKU) TK6869"
  },
  {
    "code" : "2902",
    "display" : "VAGA(SOGOBIAU) TK6768"
  },
  {
    "code" : "2060",
    "display" : "VAGADACIICOLO(YAV.VAGADACIICOLO)"
  },
  {
    "code" : "4110",
    "display" : "VAGADRA"
  },
  {
    "code" : "1420",
    "display" : "VAGADRA(NAGONEDAU) TK546-548"
  },
  {
    "code" : "123",
    "display" : "VAGADRA(NASIVIKOSO) TK5A"
  },
  {
    "code" : "733",
    "display" : "VAGALAILAI TK280280A"
  },
  {
    "code" : "4319",
    "display" : "VAGALAILAI(NABUKE) TK90-91"
  },
  {
    "code" : "734",
    "display" : "VAGALAILAI(YAV.MALAKE)"
  },
  {
    "code" : "1866",
    "display" : "VAGANA(VUNUKU) TK449450"
  },
  {
    "code" : "209",
    "display" : "VAGANI"
  },
  {
    "code" : "2160",
    "display" : "VAGAVI"
  },
  {
    "code" : "5208",
    "display" : "VAIKITU(YAV.VAIKITU)"
  },
  {
    "code" : "1357",
    "display" : "VAKALAMA(VUNIDAWAMOLI)TK9394A"
  },
  {
    "code" : "5960",
    "display" : "VAKALI (VADRAI) TK107108"
  },
  {
    "code" : "5934",
    "display" : "VAKALI(NAMUKA) TK9899"
  },
  {
    "code" : "5971",
    "display" : "VAKALI(YAV.VAKALI)"
  },
  {
    "code" : "1035",
    "display" : "VAKALIYACA"
  },
  {
    "code" : "2635",
    "display" : "VAKATAGISAU(DAKU) TK626"
  },
  {
    "code" : "2762",
    "display" : "VAKATAGISAU(KAI KIYA)"
  },
  {
    "code" : "5146",
    "display" : "VAKATAVIYATA(YAV.VAKATAVIYATA)"
  },
  {
    "code" : "2199",
    "display" : "VAKAVANUA TK212213"
  },
  {
    "code" : "2234",
    "display" : "VAKAVANUA(NAVULOA) TK260-262"
  },
  {
    "code" : "2036",
    "display" : "VAKAVANUA(YAV.YAVU)"
  },
  {
    "code" : "1774",
    "display" : "VAKAWAQA(VATOA) TK2230-2232"
  },
  {
    "code" : "141",
    "display" : "VAKINA"
  },
  {
    "code" : "1961",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "2356",
    "display" : "VALEBALAVU"
  },
  {
    "code" : "1951",
    "display" : "VALEBALAVU(YAV.NADAWA)"
  },
  {
    "code" : "5264",
    "display" : "VALEBASAGA"
  },
  {
    "code" : "2012",
    "display" : "VALEBURE"
  },
  {
    "code" : "3436",
    "display" : "VALEBURE TK393"
  },
  {
    "code" : "2594",
    "display" : "VALEBURE(YAV.NAVUANIMOLI)"
  },
  {
    "code" : "4539",
    "display" : "VALEDA(NAMARA)TK452453"
  },
  {
    "code" : "1962",
    "display" : "VALEILAWA"
  },
  {
    "code" : "5626",
    "display" : "VALEILAWA TK549"
  },
  {
    "code" : "5620",
    "display" : "VALEILAWA(DAKUIBEQA) TK530531"
  },
  {
    "code" : "5631",
    "display" : "VALEILAWA(RUKUA) TK556"
  },
  {
    "code" : "1940",
    "display" : "VALEKADRU"
  },
  {
    "code" : "5456",
    "display" : "VALEKALOU"
  },
  {
    "code" : "6108",
    "display" : "VALEKALOU"
  },
  {
    "code" : "1821",
    "display" : "VALEKAVA(LEVUKAIDAKU)TK736-737"
  },
  {
    "code" : "1227",
    "display" : "VALEKULA(NAVAKURU) TK965"
  },
  {
    "code" : "5952",
    "display" : "VALEKUMA TK25"
  },
  {
    "code" : "2143",
    "display" : "VALELAWA"
  },
  {
    "code" : "2888",
    "display" : "VALELAWA"
  },
  {
    "code" : "5353",
    "display" : "VALELAWA"
  },
  {
    "code" : "5880",
    "display" : "VALELAWA TK288289"
  },
  {
    "code" : "6170",
    "display" : "VALELAWA(SILANA) TK614"
  },
  {
    "code" : "1207",
    "display" : "VALELEKA(SUENI)CSA999-1001 EXT"
  },
  {
    "code" : "1059",
    "display" : "VALELEVU"
  },
  {
    "code" : "5362",
    "display" : "VALELEVU"
  },
  {
    "code" : "5457",
    "display" : "VALELEVU"
  },
  {
    "code" : "6092",
    "display" : "VALELEVU (VUCI) TK424"
  },
  {
    "code" : "5829",
    "display" : "VALELEVU TK227"
  },
  {
    "code" : "1653",
    "display" : "VALELEVU TK313"
  },
  {
    "code" : "930",
    "display" : "VALELEVU(DAKUNIBA) TK875877"
  },
  {
    "code" : "1590",
    "display" : "VALELEVU(DAVIQELE) TK1-3"
  },
  {
    "code" : "1843",
    "display" : "VALELEVU(KETEIRA) TK425-427"
  },
  {
    "code" : "936",
    "display" : "VALELEVU(LAMINI) TK827828"
  },
  {
    "code" : "940",
    "display" : "VALELEVU(LOVONIVONU) TK832-834"
  },
  {
    "code" : "880",
    "display" : "VALELEVU(MAKOLEI) TK222"
  },
  {
    "code" : "1455",
    "display" : "VALELEVU(MATANUKU) TK150"
  },
  {
    "code" : "1075",
    "display" : "VALELEVU(NAGIGI) TK607-609"
  },
  {
    "code" : "1621",
    "display" : "VALELEVU(NALOTU) TK7475"
  },
  {
    "code" : "1472",
    "display" : "VALELEVU(NASEGAI) TK126-130"
  },
  {
    "code" : "1158",
    "display" : "VALELEVU(NATEWA) TK299300"
  },
  {
    "code" : "1113",
    "display" : "VALELEVU(NAWENI) TK620621"
  },
  {
    "code" : "1082",
    "display" : "VALELEVU(NUKUBALAVU) TK554555"
  },
  {
    "code" : "5398",
    "display" : "VALELEVU(NUKUI) TK9192"
  },
  {
    "code" : "923",
    "display" : "VALELEVU(SAOLO) TK200201"
  },
  {
    "code" : "928",
    "display" : "VALELEVU(SAWANI) TK176"
  },
  {
    "code" : "964",
    "display" : "VALELEVU(SOMOSOMO) TK801-805"
  },
  {
    "code" : "1117",
    "display" : "VALELEVU(TACILEVU) TK630631"
  },
  {
    "code" : "1292",
    "display" : "VALELEVU(WAILEVU) TK452-454"
  },
  {
    "code" : "1580",
    "display" : "VALELEVU(WAISOMO) TK469-471"
  },
  {
    "code" : "3090",
    "display" : "VALELOA(NAMAKOMAKO) TK494"
  },
  {
    "code" : "5922",
    "display" : "VALEMABO TK4849"
  },
  {
    "code" : "1384",
    "display" : "VALENI(VALENI) TK23"
  },
  {
    "code" : "2706",
    "display" : "VALENIQOLI(YARO) TK629-631"
  },
  {
    "code" : "1159",
    "display" : "VALENISAU(NATEWA) TK297"
  },
  {
    "code" : "5709",
    "display" : "VALENITALI"
  },
  {
    "code" : "5758",
    "display" : "VALENITALI(BAU) TK11221123"
  },
  {
    "code" : "482",
    "display" : "VALEQIA(YASAWAIRARA) TK115116"
  },
  {
    "code" : "5956",
    "display" : "VALERAU (TUMAVIA) TK28"
  },
  {
    "code" : "5495",
    "display" : "VALERAU TK233-236"
  },
  {
    "code" : "5399",
    "display" : "VALERAU(NUKUI) TK8384"
  },
  {
    "code" : "2921",
    "display" : "VALESIVI(NAKELIKOSO) TK108109"
  },
  {
    "code" : "2922",
    "display" : "VALESIVI(YAV.NBUCAKOTO)"
  },
  {
    "code" : "4711",
    "display" : "VALETAKALA TK828829"
  },
  {
    "code" : "3061",
    "display" : "VALETUKI"
  },
  {
    "code" : "3062",
    "display" : "VALETUKI(SOLOWARU) TK867"
  },
  {
    "code" : "1468",
    "display" : "VALEUTU(NAMANUSA) TK120121"
  },
  {
    "code" : "4201",
    "display" : "VALEVALE(EKUBU) TK432433"
  },
  {
    "code" : "1122",
    "display" : "VALEVAVANI(DREKENIWAI) TK410"
  },
  {
    "code" : "1882",
    "display" : "VALEVONO(MAVANA) TK6364"
  },
  {
    "code" : "5395",
    "display" : "VALEVU"
  },
  {
    "code" : "1424",
    "display" : "VALEWAI(NAMALATA) TK605-607"
  },
  {
    "code" : "1565",
    "display" : "VALEWAQA(NABOUWALU) TK457-459"
  },
  {
    "code" : "1099",
    "display" : "VALEWAQA(WAIVUNIA) TK590"
  },
  {
    "code" : "1883",
    "display" : "VALIKA(MAVANA)TK6566"
  },
  {
    "code" : "1407",
    "display" : "VANIVANIYAE TK87A88"
  },
  {
    "code" : "3647",
    "display" : "VANUACA TK286"
  },
  {
    "code" : "3863",
    "display" : "VANUACA(NASIGATOKA) TK69-71"
  },
  {
    "code" : "432",
    "display" : "VANUAKULA"
  },
  {
    "code" : "490",
    "display" : "VANUAKULA TK246-248"
  },
  {
    "code" : "468",
    "display" : "VANUAKULA(NABUKAMA) TK163-166"
  },
  {
    "code" : "6177",
    "display" : "VANUALEVU(BURELEVU) TK701702"
  },
  {
    "code" : "2678",
    "display" : "VANUALEVU(NASUVA) TK617"
  },
  {
    "code" : "1582",
    "display" : "VANUASEVA"
  },
  {
    "code" : "931",
    "display" : "VANUATABU(DAKUNIBA) TK879880"
  },
  {
    "code" : "1203",
    "display" : "VANUATABU(MATALOLO) TK991992"
  },
  {
    "code" : "3744",
    "display" : "VANUAVATU(NASAVU) TK:30"
  },
  {
    "code" : "1180",
    "display" : "VANUAVOU(VANUAVOU) TK217218"
  },
  {
    "code" : "2845",
    "display" : "VAONA(NASEKULA) TK264265"
  },
  {
    "code" : "3963",
    "display" : "VASAVUVUA"
  },
  {
    "code" : "6378",
    "display" : "VASUKIVUGALEI TK1293-1295"
  },
  {
    "code" : "2428",
    "display" : "VATABAKA"
  },
  {
    "code" : "3237",
    "display" : "VATAKESA(LASELEVU) TK436437"
  },
  {
    "code" : "5628",
    "display" : "VATAVATA (DAKUNI)"
  },
  {
    "code" : "134",
    "display" : "VATAWAI"
  },
  {
    "code" : "4941",
    "display" : "VATILOA(RARANIVULI) TK732732A"
  },
  {
    "code" : "6248",
    "display" : "VATOA"
  },
  {
    "code" : "6288",
    "display" : "VATOA"
  },
  {
    "code" : "2115",
    "display" : "VATOKAYA(YAV.SILAICOLO)"
  },
  {
    "code" : "4779",
    "display" : "VATU"
  },
  {
    "code" : "5026",
    "display" : "VATU(VEREVERE) TK1001"
  },
  {
    "code" : "4450",
    "display" : "VATU(VUNITOGOLOA)  TK28"
  },
  {
    "code" : "3632",
    "display" : "VATUBA TK298299"
  },
  {
    "code" : "3690",
    "display" : "VATUBA(REWASAU) TK8687"
  },
  {
    "code" : "1611",
    "display" : "VATUBALA(QALIIRA) TK2324"
  },
  {
    "code" : "255",
    "display" : "VATUBASAGA"
  },
  {
    "code" : "1252",
    "display" : "VATUBULI(MATALOLO) TK1018"
  },
  {
    "code" : "193",
    "display" : "VATUBURU"
  },
  {
    "code" : "297",
    "display" : "VATUCILI(TORE)-TK253-255"
  },
  {
    "code" : "745",
    "display" : "VATUCOU(KIOBO) TK1111A"
  },
  {
    "code" : "795",
    "display" : "VATUCOU(WAISA) TK15"
  },
  {
    "code" : "1404",
    "display" : "VATUCUCU(VATUVONU) TK54"
  },
  {
    "code" : "2510",
    "display" : "VATUDA"
  },
  {
    "code" : "3953",
    "display" : "VATUDAGIA(YADUA) TK:5656A"
  },
  {
    "code" : "3700",
    "display" : "VATUDAMU(NASOQO) TK104"
  },
  {
    "code" : "1022",
    "display" : "VATUDRAVU"
  },
  {
    "code" : "5525",
    "display" : "VATUDUA(VISINU)TK 304-306"
  },
  {
    "code" : "1045",
    "display" : "VATUI"
  },
  {
    "code" : "2625",
    "display" : "VATUKAKA"
  },
  {
    "code" : "2093",
    "display" : "VATUKAKA(YAV.NACUBULEI)"
  },
  {
    "code" : "2128",
    "display" : "VATUKAKA(YAV.NACUBULEI)"
  },
  {
    "code" : "1905",
    "display" : "VATUKATIA(LEVUKANA) TK2627"
  },
  {
    "code" : "1245",
    "display" : "VATUKAU"
  },
  {
    "code" : "1027",
    "display" : "VATUKILI(NABOUTINI) TK244-246"
  },
  {
    "code" : "3948",
    "display" : "VATUKIMOKIMO TK 63"
  },
  {
    "code" : "2735",
    "display" : "VATUKOKA(NASIGASIGA) TK732733"
  },
  {
    "code" : "1194",
    "display" : "VATULALAKEYA(VUINADI)TK112113"
  },
  {
    "code" : "1884",
    "display" : "VATULAMI(MAVANA) TK60-62"
  },
  {
    "code" : "710",
    "display" : "VATULIMALIMA(NARUWAI)TK301302"
  },
  {
    "code" : "3123",
    "display" : "VATULOALOA(NAREQALI) TK546"
  },
  {
    "code" : "1114",
    "display" : "VATULOBE(NAWENI) TK624"
  },
  {
    "code" : "1210",
    "display" : "VATULOGATA(SATULAKI) TK986987"
  },
  {
    "code" : "765",
    "display" : "VATULUTU(KILAKA) TK71"
  },
  {
    "code" : "755",
    "display" : "VATULUTU(NADIVAKARUA) TK58-60"
  },
  {
    "code" : "756",
    "display" : "VATULUTU(NADIVAKARUA) TK76"
  },
  {
    "code" : "1919",
    "display" : "VATULUTU(NAROCIVO) TK29"
  },
  {
    "code" : "766",
    "display" : "VATULUTU(YAV.REWA)"
  },
  {
    "code" : "2161",
    "display" : "VATULUVEA"
  },
  {
    "code" : "1397",
    "display" : "VATUMUA(VATUVONU) TK44"
  },
  {
    "code" : "1303",
    "display" : "VATUMUANI(BATIRI) TK6061"
  },
  {
    "code" : "152",
    "display" : "VATUNADRIMU"
  },
  {
    "code" : "2135",
    "display" : "VATUNI(YAV.TOTOGO)"
  },
  {
    "code" : "37",
    "display" : "VATUNISESARA"
  },
  {
    "code" : "41",
    "display" : "VATUNISESARA&3OTHERS TK520-539"
  },
  {
    "code" : "5276",
    "display" : "VATUNIVITOLO TK154"
  },
  {
    "code" : "291",
    "display" : "VATUNIYAQONA"
  },
  {
    "code" : "3262",
    "display" : "VATURAKAWA TK419420"
  },
  {
    "code" : "315",
    "display" : "VATURAVI"
  },
  {
    "code" : "5437",
    "display" : "VATURAVITA TK316-318"
  },
  {
    "code" : "2361",
    "display" : "VATUROKO(SAWAIEKE) TK726727"
  },
  {
    "code" : "2779",
    "display" : "VATUROVA"
  },
  {
    "code" : "1172",
    "display" : "VATUROVA(KOROTASERE) TK174-178"
  },
  {
    "code" : "4580",
    "display" : "VATURUA"
  },
  {
    "code" : "4606",
    "display" : "VATURUA(KOROIGETI) TK656"
  },
  {
    "code" : "4799",
    "display" : "VATURUA(NABAU) TK1039"
  },
  {
    "code" : "4784",
    "display" : "VATURUA(YAV.VATURUA)"
  },
  {
    "code" : "2726",
    "display" : "VATUSOMI(NAKANACAGI) TK719720"
  },
  {
    "code" : "3065",
    "display" : "VATUSOMI(VISOQO) TK862-864"
  },
  {
    "code" : "3561",
    "display" : "VATUTABU TK362363"
  },
  {
    "code" : "4817",
    "display" : "VATUTAGITAGI"
  },
  {
    "code" : "3619",
    "display" : "VATUTEA TK439440"
  },
  {
    "code" : "2534",
    "display" : "VATUTUVA"
  },
  {
    "code" : "2617",
    "display" : "VATUVADA"
  },
  {
    "code" : "6510",
    "display" : "VATUVALE (YAVUSA VATUVALE)"
  },
  {
    "code" : "6511",
    "display" : "VATUVALE(NAMOTO) TK111112"
  },
  {
    "code" : "5614",
    "display" : "VATUVIA TK485-485B"
  },
  {
    "code" : "2646",
    "display" : "VATUVIRIKIA(NABUKADOGO) TK611"
  },
  {
    "code" : "1095",
    "display" : "VATUVOCETAKI(WAIVUNIA)TK586"
  },
  {
    "code" : "1253",
    "display" : "VATUVODO(MATALOLO)TK10191020"
  },
  {
    "code" : "4818",
    "display" : "VATUVONU"
  },
  {
    "code" : "3249",
    "display" : "VATUVULA"
  },
  {
    "code" : "4691",
    "display" : "VATUVULA"
  },
  {
    "code" : "5072",
    "display" : "VATUVULA"
  },
  {
    "code" : "3916",
    "display" : "VATUVULA TK101-103"
  },
  {
    "code" : "6504",
    "display" : "VATUVULA TK104105"
  },
  {
    "code" : "592",
    "display" : "VATUVULA(BUA) TK334"
  },
  {
    "code" : "5215",
    "display" : "VATUVULA(KASIA) TK130131132"
  },
  {
    "code" : "3902",
    "display" : "VATUVULA(LASELASE) TK90"
  },
  {
    "code" : "5227",
    "display" : "VATUVULA(NAIVILACA)TK182 183"
  },
  {
    "code" : "4843",
    "display" : "VATUVULA(NAVUNIIVI) TK584585"
  },
  {
    "code" : "3883",
    "display" : "VATUVULA(NAVUNISOCO) TK28&28A"
  },
  {
    "code" : "4692",
    "display" : "VATUVULA(NAVUTOKA) TK958"
  },
  {
    "code" : "5272",
    "display" : "VATUVULA(VAIDOKO) TK174"
  },
  {
    "code" : "5228",
    "display" : "VATUVULA(YAV.NAROKO)"
  },
  {
    "code" : "5073",
    "display" : "VATUVULA(YAV.VATUKORO)"
  },
  {
    "code" : "3066",
    "display" : "VATUVURE(VISOQO) TK859-861"
  },
  {
    "code" : "3098",
    "display" : "VATUWA(NASEALEVU) TK497-499"
  },
  {
    "code" : "5586",
    "display" : "VATUWAQA"
  },
  {
    "code" : "1602",
    "display" : "VAUVA(MUANINUKU) TK64-67"
  },
  {
    "code" : "3230",
    "display" : "VAVAROVA(NUBUMAKITA) TK:424"
  },
  {
    "code" : "4354",
    "display" : "VAWA"
  },
  {
    "code" : "331",
    "display" : "VEIDRADRA(VANUAKULA)TK200201"
  },
  {
    "code" : "6147",
    "display" : "VEIKAU TK552553"
  },
  {
    "code" : "6218",
    "display" : "VEIKAU TK678"
  },
  {
    "code" : "1709",
    "display" : "VEIKAU(WACIWACI) TK1252"
  },
  {
    "code" : "2200",
    "display" : "VEIKAU(YAV.NAMARA)"
  },
  {
    "code" : "718",
    "display" : "VEIKURAKURA"
  },
  {
    "code" : "617",
    "display" : "VEIKURAKURA TK481482"
  },
  {
    "code" : "3614",
    "display" : "VEILETIYAKI TK446447"
  },
  {
    "code" : "1007",
    "display" : "VEINIU(WAITABU) TK758"
  },
  {
    "code" : "2913",
    "display" : "VEINIUNIU(MOUTA) TK8283"
  },
  {
    "code" : "6144",
    "display" : "VEINUQA TK577578"
  },
  {
    "code" : "3063",
    "display" : "VEISERERUA(SOLOWARU) TK866"
  },
  {
    "code" : "1330",
    "display" : "VEITURU(DAWARA) TK71"
  },
  {
    "code" : "348",
    "display" : "VEIVATU(NAVALA) TK127-130"
  },
  {
    "code" : "6371",
    "display" : "VEIVEIRAVU TK1290-1292"
  },
  {
    "code" : "2698",
    "display" : "VEIVUDI"
  },
  {
    "code" : "6267",
    "display" : "VERATA"
  },
  {
    "code" : "3263",
    "display" : "VERATA TK411412"
  },
  {
    "code" : "1648",
    "display" : "VERATA(JIOMA) TK297"
  },
  {
    "code" : "1693",
    "display" : "VERATA(NAIOTI) TK528-530"
  },
  {
    "code" : "1429",
    "display" : "VERATA(NAMUANA) TK591-593"
  },
  {
    "code" : "1437",
    "display" : "VERATA(NUKUNUKU) TK584-586"
  },
  {
    "code" : "2775",
    "display" : "VERATA(VESI) TK222"
  },
  {
    "code" : "1649",
    "display" : "VERATA(YAV.DELAIKADAVU)"
  },
  {
    "code" : "539",
    "display" : "VERUKU(TOGA) TK185-189"
  },
  {
    "code" : "3270",
    "display" : "VETAWA(NAWAISOMO) TK:395396"
  },
  {
    "code" : "3504",
    "display" : "VETAWA(YAV.TABAIVUNA)"
  },
  {
    "code" : "1143",
    "display" : "VIANI"
  },
  {
    "code" : "1119",
    "display" : "VIANI(VIANI) TK394-396"
  },
  {
    "code" : "1053",
    "display" : "VICELEYA(NAVETAU) TK285"
  },
  {
    "code" : "5977",
    "display" : "VICO TK46"
  },
  {
    "code" : "986",
    "display" : "VIDAWA(KOROVOU) TK743-745"
  },
  {
    "code" : "402",
    "display" : "VIDILO"
  },
  {
    "code" : "3054",
    "display" : "VIKARO(NAUA) TK844"
  },
  {
    "code" : "1151",
    "display" : "VILACA(BUCA) TK338-340"
  },
  {
    "code" : "2136",
    "display" : "VILOCO(YAV.TOTOGO)"
  },
  {
    "code" : "2661",
    "display" : "VIOKA(NAKALOU) TK672"
  },
  {
    "code" : "958",
    "display" : "VIONE(LAMINI) TK830831"
  },
  {
    "code" : "968",
    "display" : "VIQA"
  },
  {
    "code" : "1669",
    "display" : "VIQA(NIUDUA) TK301"
  },
  {
    "code" : "1134",
    "display" : "VIQA(VIANI) TK393"
  },
  {
    "code" : "4045",
    "display" : "VIQELUKI"
  },
  {
    "code" : "318",
    "display" : "VIRARA(NAKOROBOYA) TK243244"
  },
  {
    "code" : "1019",
    "display" : "VISA(NAVETAU) TK286"
  },
  {
    "code" : "3055",
    "display" : "VISAILELE(NAUA) TK842843"
  },
  {
    "code" : "4266",
    "display" : "VISI(NUBUTAUTAU) TK 20-22"
  },
  {
    "code" : "5515",
    "display" : "VISINU(NAROCAKE) TK:288289"
  },
  {
    "code" : "945",
    "display" : "VISOU (NAKOBO) TK869"
  },
  {
    "code" : "226",
    "display" : "VITA"
  },
  {
    "code" : "2789",
    "display" : "VITADRA(VUNIVAU) TK355"
  },
  {
    "code" : "4559",
    "display" : "VITALA(LAU) TK658"
  },
  {
    "code" : "131",
    "display" : "VITAVA"
  },
  {
    "code" : "3018",
    "display" : "VITINA(VITINA) TK801802"
  },
  {
    "code" : "162",
    "display" : "VIUVASI(TOGE) TK41"
  },
  {
    "code" : "5504",
    "display" : "VIVAU(NAQARANI) TK269270"
  },
  {
    "code" : "6104",
    "display" : "VIWA(EXTINCT) TK171"
  },
  {
    "code" : "5759",
    "display" : "VIWA(VIWA) TK12271228"
  },
  {
    "code" : "2822",
    "display" : "VIYA"
  },
  {
    "code" : "200",
    "display" : "VIYAGOITORA"
  },
  {
    "code" : "1507",
    "display" : "VIYALAVI(KAVALA) TK389390"
  },
  {
    "code" : "299",
    "display" : "VODAWA(TORE)-TK251"
  },
  {
    "code" : "1622",
    "display" : "VODOKANA(NALOTU) TK78"
  },
  {
    "code" : "5090",
    "display" : "VOKI(BURELEVU) TK381381A"
  },
  {
    "code" : "5172",
    "display" : "VOKI(NAYAULEVU) TK292293"
  },
  {
    "code" : "5153",
    "display" : "VOKI(YAV.NALIWANI)"
  },
  {
    "code" : "5173",
    "display" : "VOKI(YAV.NALIWANI)"
  },
  {
    "code" : "4291",
    "display" : "VOLIVOLI"
  },
  {
    "code" : "4782",
    "display" : "VOLIVOLI TK:873"
  },
  {
    "code" : "4927",
    "display" : "VOLIVOLI(LABA) TK787788"
  },
  {
    "code" : "3116",
    "display" : "VOLIVOLI(NACEREYAGA) TK538539"
  },
  {
    "code" : "5305",
    "display" : "VOLIVOLI(NAILUVA) TK399"
  },
  {
    "code" : "5130",
    "display" : "VOLIVOLI(NAMARA) TK358"
  },
  {
    "code" : "1092",
    "display" : "VOLIVOLI(SAVUDRODRO) TK588"
  },
  {
    "code" : "5297",
    "display" : "VOLIVOLI(YAV.NAIOVA)"
  },
  {
    "code" : "5981",
    "display" : "VONOWAI TK3939A"
  },
  {
    "code" : "4948",
    "display" : "VORA"
  },
  {
    "code" : "4949",
    "display" : "VORA(KORODALAWE) TK743-745"
  },
  {
    "code" : "1360",
    "display" : "VOROVORO"
  },
  {
    "code" : "260",
    "display" : "VOROVORO"
  },
  {
    "code" : "2423",
    "display" : "VOSAICAVA"
  },
  {
    "code" : "4290",
    "display" : "VOSAILAGI(VUNAQURU) TK143143A"
  },
  {
    "code" : "2162",
    "display" : "VOSAKACI(YAV.LASAKAU)"
  },
  {
    "code" : "1046",
    "display" : "VOTU"
  },
  {
    "code" : "1841",
    "display" : "VOTUA(CAKOVA) TK454455"
  },
  {
    "code" : "496",
    "display" : "VOTUA(NAMATAYALEVU) TK265-269"
  },
  {
    "code" : "4819",
    "display" : "VOTUA(NAMURIWAI) TK576"
  },
  {
    "code" : "2669",
    "display" : "VOTUA(NAQUMU) TK642"
  },
  {
    "code" : "334",
    "display" : "VOTUALEVU(LEWA) TK178-180"
  },
  {
    "code" : "1461",
    "display" : "VOTUALEVU(MUANI) TK159"
  },
  {
    "code" : "5193",
    "display" : "VOTUVOTU(NAYAULEVU)TK277278"
  },
  {
    "code" : "1281",
    "display" : "VUADOMO(VUADOMO) TK534535"
  },
  {
    "code" : "2037",
    "display" : "VUANIBAU"
  },
  {
    "code" : "6219",
    "display" : "VUANIBAWA(QELEKURO) TK677"
  },
  {
    "code" : "6198",
    "display" : "VUANIBORO (NAMENA) TK634635"
  },
  {
    "code" : "2800",
    "display" : "VUANICAU TK381382384"
  },
  {
    "code" : "5343",
    "display" : "VUANICEVE"
  },
  {
    "code" : "5381",
    "display" : "VUANICEVE"
  },
  {
    "code" : "5375",
    "display" : "VUANICEVE (NADOI) TK21-23"
  },
  {
    "code" : "5414",
    "display" : "VUANICEVE(VUNUKU) TK39"
  },
  {
    "code" : "3394",
    "display" : "VUANIDAKUA"
  },
  {
    "code" : "4006",
    "display" : "VUANIDAKUA(NAMATAKULA)166167"
  },
  {
    "code" : "1757",
    "display" : "VUANIKACU"
  },
  {
    "code" : "3359",
    "display" : "VUANILEBA(KASAVU) TK225"
  },
  {
    "code" : "5344",
    "display" : "VUANIMABA"
  },
  {
    "code" : "5415",
    "display" : "VUANIMABA"
  },
  {
    "code" : "5345",
    "display" : "VUANIMABA (DREKENA) TK117"
  },
  {
    "code" : "5376",
    "display" : "VUANIMABA(NADOI) TK1820"
  },
  {
    "code" : "5416",
    "display" : "VUANIMABA(VUNUKU) TK38"
  },
  {
    "code" : "949",
    "display" : "VUANIMAKITA TK643644"
  },
  {
    "code" : "1722",
    "display" : "VUANIREWA(TUBOU) TK1222-1230"
  },
  {
    "code" : "5665",
    "display" : "VUANISAQIWA TK6366"
  },
  {
    "code" : "966",
    "display" : "VUANISAQIWA(TAVUKI) TK843-845"
  },
  {
    "code" : "1758",
    "display" : "VUANITAVOLA"
  },
  {
    "code" : "5692",
    "display" : "VUANITAVOLA TK148-151"
  },
  {
    "code" : "1746",
    "display" : "VUANITAVOLA(KOMO) TK22742275"
  },
  {
    "code" : "1458",
    "display" : "VUANITOGO(MOKOISA) TK157158"
  },
  {
    "code" : "1551",
    "display" : "VUANITOGO(SOLOTAVUI) TK368"
  },
  {
    "code" : "5868",
    "display" : "VUANIVAIVAI TK196197"
  },
  {
    "code" : "5350",
    "display" : "VUANIVECE"
  },
  {
    "code" : "3360",
    "display" : "VUANIVESI"
  },
  {
    "code" : "5808",
    "display" : "VUANIVUTU (NAQELEDAMU) TK272"
  },
  {
    "code" : "5791",
    "display" : "VUANIVUTU TK265"
  },
  {
    "code" : "5461",
    "display" : "VUCI"
  },
  {
    "code" : "1900",
    "display" : "VUCI (DAKUILOMALOMA) TK34"
  },
  {
    "code" : "1877",
    "display" : "VUCI(DALICONI)TK71-73"
  },
  {
    "code" : "249",
    "display" : "VUCILEVU"
  },
  {
    "code" : "4588",
    "display" : "VUCILEVU"
  },
  {
    "code" : "1026",
    "display" : "VUCIMACA"
  },
  {
    "code" : "4185",
    "display" : "VUCUNISAI(YANUYA) TK408-410"
  },
  {
    "code" : "4456",
    "display" : "VUGALA(YAV.RAVIRAVI)"
  },
  {
    "code" : "999",
    "display" : "VUGALEI (NASELESELE) TK729"
  },
  {
    "code" : "1165",
    "display" : "VUINADI(KOROTASERE) TK190-192"
  },
  {
    "code" : "2727",
    "display" : "VUINAQALUTU TK721722"
  },
  {
    "code" : "1739",
    "display" : "VUINAYAU(NAROCIVO) TK1072-1075"
  },
  {
    "code" : "3329",
    "display" : "VUISIGA TK202"
  },
  {
    "code" : "2867",
    "display" : "VUIYAKANA"
  },
  {
    "code" : "2864",
    "display" : "VUIYAKANA(MATANIWAI) TK417418"
  },
  {
    "code" : "2670",
    "display" : "VUKA(NAQUMU) TK644645"
  },
  {
    "code" : "1682",
    "display" : "VUKAVU(VUKAVU) TK244-249"
  },
  {
    "code" : "2481",
    "display" : "VUKU"
  },
  {
    "code" : "2574",
    "display" : "VUKU(YAV.MATAISAU)"
  },
  {
    "code" : "2013",
    "display" : "VUKU(YAV.VUKU)"
  },
  {
    "code" : "2988",
    "display" : "VULAGI(WAILEVU) TK25"
  },
  {
    "code" : "1398",
    "display" : "VULAVULADAMU(VATUVONU) TK45"
  },
  {
    "code" : "5429",
    "display" : "VUNA (MUANAIRA) TK361362"
  },
  {
    "code" : "5536",
    "display" : "VUNA(NADORIA) TK461-462A"
  },
  {
    "code" : "242",
    "display" : "VUNABAKA"
  },
  {
    "code" : "4007",
    "display" : "VUNABAKA"
  },
  {
    "code" : "4018",
    "display" : "VUNABAKA"
  },
  {
    "code" : "4298",
    "display" : "VUNABAKA(VOLINAGERUA)TK251252"
  },
  {
    "code" : "352",
    "display" : "VUNABALABALA(NAGAGA) TK440"
  },
  {
    "code" : "519",
    "display" : "VUNABUEVU(NALAUWAKI) TK6-8"
  },
  {
    "code" : "527",
    "display" : "VUNABUEVU(NASAU) TK9-13"
  },
  {
    "code" : "531",
    "display" : "VUNABUEVU(WAYALEVU)TK3-5"
  },
  {
    "code" : "533",
    "display" : "VUNABUEVU(YALOBI) TK12"
  },
  {
    "code" : "125",
    "display" : "VUNADAKUA(NATABUQUTO) TK33A"
  },
  {
    "code" : "444",
    "display" : "VUNADOI:NATUBAKITOGA-TK319"
  },
  {
    "code" : "370",
    "display" : "VUNADRALA"
  },
  {
    "code" : "391",
    "display" : "VUNADRALA"
  },
  {
    "code" : "195",
    "display" : "VUNAIVI"
  },
  {
    "code" : "1916",
    "display" : "VUNAIVI(NAMALATA) TK39"
  },
  {
    "code" : "4187",
    "display" : "VUNAIVI(YANUYA) TK403-405"
  },
  {
    "code" : "4048",
    "display" : "VUNAIVIYASEWA"
  },
  {
    "code" : "4175",
    "display" : "VUNAKAVIKA(SOLEVU) TK 396"
  },
  {
    "code" : "4219",
    "display" : "VUNAMARASA TK129130"
  },
  {
    "code" : "189",
    "display" : "VUNAMOLI"
  },
  {
    "code" : "179",
    "display" : "VUNANIU"
  },
  {
    "code" : "4019",
    "display" : "VUNANIU"
  },
  {
    "code" : "4299",
    "display" : "VUNANIU"
  },
  {
    "code" : "530",
    "display" : "VUNASALAMACA(NASAU) TK30-32"
  },
  {
    "code" : "206",
    "display" : "VUNASAQALO"
  },
  {
    "code" : "295",
    "display" : "VUNASINA"
  },
  {
    "code" : "4277",
    "display" : "VUNASONI"
  },
  {
    "code" : "369",
    "display" : "VUNATIVI"
  },
  {
    "code" : "4188",
    "display" : "VUNATIVI(YANUYA) TK406"
  },
  {
    "code" : "220",
    "display" : "VUNATOSIGA"
  },
  {
    "code" : "239",
    "display" : "VUNATOTO"
  },
  {
    "code" : "3999",
    "display" : "VUNATOUTOU"
  },
  {
    "code" : "4024",
    "display" : "VUNAUCI"
  },
  {
    "code" : "3991",
    "display" : "VUNAUCI(VOTUA) TK305"
  },
  {
    "code" : "145",
    "display" : "VUNAVESI"
  },
  {
    "code" : "513",
    "display" : "VUNAVUTU(MUAIRA)TK68-71"
  },
  {
    "code" : "534",
    "display" : "VUNAWI(YALOBI) TK14"
  },
  {
    "code" : "372",
    "display" : "VUNAYAWA"
  },
  {
    "code" : "392",
    "display" : "VUNAYAWA"
  },
  {
    "code" : "3756",
    "display" : "VUNBIWAU"
  },
  {
    "code" : "2687",
    "display" : "VUNIBAKA(NIURUA) TK637"
  },
  {
    "code" : "2575",
    "display" : "VUNIBAKA(YAV.KUBULAU)"
  },
  {
    "code" : "780",
    "display" : "VUNIBAKALAILAI(EXT) TK5354"
  },
  {
    "code" : "5526",
    "display" : "VUNIBAKAVULA(VISINU)TK:301-303"
  },
  {
    "code" : "1304",
    "display" : "VUNIBALAWA(BATIRI) TK62"
  },
  {
    "code" : "834",
    "display" : "VUNIBALAWA(NADUA) TK136137"
  },
  {
    "code" : "5330",
    "display" : "VUNIBAU"
  },
  {
    "code" : "3757",
    "display" : "VUNIBAU (MOTONOKO) TK132"
  },
  {
    "code" : "3092",
    "display" : "VUNIBAU TK486-488"
  },
  {
    "code" : "2204",
    "display" : "VUNIBITU"
  },
  {
    "code" : "2014",
    "display" : "VUNIBOKASI"
  },
  {
    "code" : "2318",
    "display" : "VUNIBOKASI"
  },
  {
    "code" : "2319",
    "display" : "VUNIBOKASI TK766767"
  },
  {
    "code" : "2393",
    "display" : "VUNIBOKASI(YAV.BUREI)"
  },
  {
    "code" : "1797",
    "display" : "VUNIBOSUA(MUANAICAKE)TK939"
  },
  {
    "code" : "1493",
    "display" : "VUNIBOVUA TK206-208"
  },
  {
    "code" : "6352",
    "display" : "VUNIBUA TK1049-1051"
  },
  {
    "code" : "5909",
    "display" : "VUNIBUA TK317318"
  },
  {
    "code" : "1315",
    "display" : "VUNIBUA(DAWARA) TK7475"
  },
  {
    "code" : "5517",
    "display" : "VUNIBUA(NAVAKA) TK240-242"
  },
  {
    "code" : "1862",
    "display" : "VUNIBUA(VADRA) TK444"
  },
  {
    "code" : "5467",
    "display" : "VUNIBUA(YAV.VUNIBUA)"
  },
  {
    "code" : "1995",
    "display" : "VUNIBUCO(WAITOGA) TK675-677"
  },
  {
    "code" : "1963",
    "display" : "VUNIBULU"
  },
  {
    "code" : "5830",
    "display" : "VUNIBULU TK230"
  },
  {
    "code" : "2839",
    "display" : "VUNICAUKURO TK338339"
  },
  {
    "code" : "5874",
    "display" : "VUNIDAKUA TK219-220"
  },
  {
    "code" : "1694",
    "display" : "VUNIDALICE(NAIOTI) TK522523"
  },
  {
    "code" : "5482",
    "display" : "VUNIDAW(ii) TK:196197"
  },
  {
    "code" : "5421",
    "display" : "VUNIDAWA"
  },
  {
    "code" : "5483",
    "display" : "VUNIDAWA 183184"
  },
  {
    "code" : "5914",
    "display" : "VUNIDAWA TK323"
  },
  {
    "code" : "1129",
    "display" : "VUNIDAWA(KORONATOGA) TK437-440"
  },
  {
    "code" : "1822",
    "display" : "VUNIDAWA(LEVUKAIDAKU)TK733-735"
  },
  {
    "code" : "5164",
    "display" : "VUNIDAWA(NAILAWA) TK252253"
  },
  {
    "code" : "3046",
    "display" : "VUNIDAWA(NAISAMUWAQA) TK829"
  },
  {
    "code" : "1741",
    "display" : "VUNIDAWA(SALIA) TK1078-1081"
  },
  {
    "code" : "1233",
    "display" : "VUNIDAWA(SATULAKI) EXT TK978"
  },
  {
    "code" : "5165",
    "display" : "VUNIDAWA(YAV.NANOKO)"
  },
  {
    "code" : "2347",
    "display" : "VUNIDAWAUTO"
  },
  {
    "code" : "5727",
    "display" : "VUNIDILO (KIUVA) TK12361237"
  },
  {
    "code" : "3071",
    "display" : "VUNIDILO(VISOQO) TK820821"
  },
  {
    "code" : "5553",
    "display" : "VUNIDILO(VUNISINU) TK423-426"
  },
  {
    "code" : "5060",
    "display" : "VUNIDOI(YAV.BURENITU)"
  },
  {
    "code" : "6365",
    "display" : "VUNIDOMODUA TK10921093"
  },
  {
    "code" : "1052",
    "display" : "VUNIDRUGU(LAKEBA) TK247-251"
  },
  {
    "code" : "3034",
    "display" : "VUNIEVUEVU(GEVO) TK872873"
  },
  {
    "code" : "1639",
    "display" : "VUNIIVI(DRAVUWALU) TK252-255"
  },
  {
    "code" : "1634",
    "display" : "VUNIIVI(DRAVUWALU) TK285286"
  },
  {
    "code" : "1886",
    "display" : "VUNIIVI(MUALEVU)TK57"
  },
  {
    "code" : "2932",
    "display" : "VUNIIVIDAMU TK129-131"
  },
  {
    "code" : "5473",
    "display" : "VUNIIVIKEIVUAKA TK386"
  },
  {
    "code" : "1228",
    "display" : "VUNIIVILOA"
  },
  {
    "code" : "49",
    "display" : "VUNIIVILOLO"
  },
  {
    "code" : "2275",
    "display" : "VUNIIVISERE"
  },
  {
    "code" : "6000",
    "display" : "VUNIIVISERE TK493493A"
  },
  {
    "code" : "1747",
    "display" : "VUNIKACU(KOMO)TK2276-2278"
  },
  {
    "code" : "6122",
    "display" : "VUNIKALASAI"
  },
  {
    "code" : "5905",
    "display" : "VUNIKALASAI TK335"
  },
  {
    "code" : "1361",
    "display" : "VUNIKASIGA(NATURU) TK100"
  },
  {
    "code" : "1609",
    "display" : "VUNIKAULOA(NASAU) TK47-49"
  },
  {
    "code" : "6538",
    "display" : "VUNIKAVIKA"
  },
  {
    "code" : "6539",
    "display" : "VUNIKAVIKA"
  },
  {
    "code" : "5760",
    "display" : "VUNIKAVIKA (VIWA) TK12291230"
  },
  {
    "code" : "5978",
    "display" : "VUNIKAVIKA TK41-43"
  },
  {
    "code" : "5972",
    "display" : "VUNIKAVIKA TK6768"
  },
  {
    "code" : "5676",
    "display" : "VUNIKAVIKA(BEQA) TK116117"
  },
  {
    "code" : "5448",
    "display" : "VUNIKAVIKA(MUANA) TK391392"
  },
  {
    "code" : "1552",
    "display" : "VUNIKAVIKA(SOLOTAVUI) TK367"
  },
  {
    "code" : "1089",
    "display" : "VUNIKAVIKA(VIVILI) TK594"
  },
  {
    "code" : "3057",
    "display" : "VUNIKELI"
  },
  {
    "code" : "2776",
    "display" : "VUNIKIVA(VESI) TK216-218"
  },
  {
    "code" : "5505",
    "display" : "VUNIKOQO(NAQARANI) TK276277"
  },
  {
    "code" : "1798",
    "display" : "VUNIKORO TK930-932"
  },
  {
    "code" : "1812",
    "display" : "VUNIKORO(TAIRA) TK10661067"
  },
  {
    "code" : "5836",
    "display" : "VUNIKULUVA"
  },
  {
    "code" : "2276",
    "display" : "VUNIKURA"
  },
  {
    "code" : "2438",
    "display" : "VUNIKURA"
  },
  {
    "code" : "6001",
    "display" : "VUNIKURA (BURETU) TK495495A"
  },
  {
    "code" : "5881",
    "display" : "VUNIKURA (DRAVO) TK290-291"
  },
  {
    "code" : "5533",
    "display" : "VUNIKURA TK427"
  },
  {
    "code" : "5400",
    "display" : "VUNIKURA(NUKUI) TK88-90"
  },
  {
    "code" : "1941",
    "display" : "VUNIKURA(YAV.LASAKAU)"
  },
  {
    "code" : "2108",
    "display" : "VUNIKURA(YAV.WAILAILAI)"
  },
  {
    "code" : "5798",
    "display" : "VUNILEBA"
  },
  {
    "code" : "6109",
    "display" : "VUNILOLO TK177"
  },
  {
    "code" : "1508",
    "display" : "VUNILOLO(KAVALA) TK397"
  },
  {
    "code" : "1523",
    "display" : "VUNILOLO(LOMANIKORO) TK439-441"
  },
  {
    "code" : "3215",
    "display" : "VUNILOLODAMU(LUTU) TK1617"
  },
  {
    "code" : "1385",
    "display" : "VUNIMALA (YAV.SEAQAQA)"
  },
  {
    "code" : "1308",
    "display" : "VUNIMALA(BATIRI) TK9"
  },
  {
    "code" : "1386",
    "display" : "VUNIMALA(VALENI) TK1"
  },
  {
    "code" : "1387",
    "display" : "VUNIMALA(VALENI) TK6"
  },
  {
    "code" : "3802",
    "display" : "VUNIMALAWACI(VIRIA) TK119120"
  },
  {
    "code" : "6339",
    "display" : "VUNIMALO TK1084"
  },
  {
    "code" : "3387",
    "display" : "VUNIMALO TK230"
  },
  {
    "code" : "185",
    "display" : "VUNIMASEI"
  },
  {
    "code" : "3813",
    "display" : "VUNIMASI(NABAITAVO) TK5455"
  },
  {
    "code" : "5587",
    "display" : "VUNIMOCELOLO"
  },
  {
    "code" : "2655",
    "display" : "VUNIMOKOSOI (NADURI) EXT TK575"
  },
  {
    "code" : "5430",
    "display" : "VUNIMOKOSOI TK357358"
  },
  {
    "code" : "3578",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "5331",
    "display" : "VUNIMOLI"
  },
  {
    "code" : "3431",
    "display" : "VUNIMOLI TK216"
  },
  {
    "code" : "3517",
    "display" : "VUNIMOLI TK285"
  },
  {
    "code" : "1205",
    "display" : "VUNIMOLI(MATALOLO) TK10141015"
  },
  {
    "code" : "5537",
    "display" : "VUNIMOLI(NADORIA) TK458-460"
  },
  {
    "code" : "5693",
    "display" : "VUNIMOLI(NAKOROVOU) TK158"
  },
  {
    "code" : "3534",
    "display" : "VUNIMOLI(NAULUVATU)-TK 274"
  },
  {
    "code" : "5669",
    "display" : "VUNIMOLI(VUNIBAU) TK:62"
  },
  {
    "code" : "3579",
    "display" : "VUNIMOLI(YAV.VUNIMOLI)"
  },
  {
    "code" : "1362",
    "display" : "VUNIMUA(NATUVU) TK103104"
  },
  {
    "code" : "696",
    "display" : "VUNINIU(NAGADOA) TK285286"
  },
  {
    "code" : "2218",
    "display" : "VUNINIUSAWA TK233234"
  },
  {
    "code" : "5831",
    "display" : "VUNINIUSAWA TK245246"
  },
  {
    "code" : "2242",
    "display" : "VUNINIUSAWA(TAI) TK:270271"
  },
  {
    "code" : "5897",
    "display" : "VUNINOKONOKO TK345"
  },
  {
    "code" : "4334",
    "display" : "VUNINOKONOKO TK6869"
  },
  {
    "code" : "5563",
    "display" : "VUNINOKONOKO(KALOKOLEVU) TK580"
  },
  {
    "code" : "1363",
    "display" : "VUNINUKU(NATURU) TK99"
  },
  {
    "code" : "1408",
    "display" : "VUNINUKU(VUNIDAWAMOLI) TK9192"
  },
  {
    "code" : "1368",
    "display" : "VUNIQAIKACU TK2930"
  },
  {
    "code" : "3330",
    "display" : "VUNIQELE(VUISIGA) TK200201"
  },
  {
    "code" : "1299",
    "display" : "VUNIQESA(BATIRI) TK1617"
  },
  {
    "code" : "728",
    "display" : "VUNIQORI"
  },
  {
    "code" : "1532",
    "display" : "VUNIQORI(NAKORO) TK431"
  },
  {
    "code" : "620",
    "display" : "VUNIQORI(TAVEYA) TK463-465"
  },
  {
    "code" : "729",
    "display" : "VUNIRARA"
  },
  {
    "code" : "685",
    "display" : "VUNIRARA(DAMA) TK263264"
  },
  {
    "code" : "686",
    "display" : "VUNIRARA(MAT.LOMA-I-DAMA)"
  },
  {
    "code" : "621",
    "display" : "VUNIRARA(TAVEYA) TK471472"
  },
  {
    "code" : "1240",
    "display" : "VUNIRORO"
  },
  {
    "code" : "1837",
    "display" : "VUNIRUA"
  },
  {
    "code" : "1838",
    "display" : "VUNIRUA(RAVIRAVI) TK750751"
  },
  {
    "code" : "6059",
    "display" : "VUNISALATO TK361-363"
  },
  {
    "code" : "2544",
    "display" : "VUNISALATO TK516517"
  },
  {
    "code" : "5751",
    "display" : "VUNISALATO(VATANI) TK1204-1209"
  },
  {
    "code" : "2501",
    "display" : "VUNISALATO(YAV.NAGUSU)"
  },
  {
    "code" : "2163",
    "display" : "VUNISALUSALU TK420421"
  },
  {
    "code" : "2417",
    "display" : "VUNISALUSALU TK850851"
  },
  {
    "code" : "4494",
    "display" : "VUNISAQIWA(YAV.VUNISAQIWA)"
  },
  {
    "code" : "3027",
    "display" : "VUNISAVISAVI TK745-748"
  },
  {
    "code" : "1144",
    "display" : "VUNISAWANA(VIANI) TK390-392"
  },
  {
    "code" : "1012",
    "display" : "VUNISEA(BIAUGUNU) TK275-277"
  },
  {
    "code" : "807",
    "display" : "VUNISEA(COGEA) TK124"
  },
  {
    "code" : "5194",
    "display" : "VUNISEA(NAYAULEVU) TK283"
  },
  {
    "code" : "5444",
    "display" : "VUNISEA(WAISALULU) TK343"
  },
  {
    "code" : "3083",
    "display" : "VUNISEALEKA(KOROVULI)TK510511"
  },
  {
    "code" : "1695",
    "display" : "VUNISEI(NAIOTI) TK524-527"
  },
  {
    "code" : "2168",
    "display" : "VUNISELALA(YAV.VUNISELALA)"
  },
  {
    "code" : "3774",
    "display" : "VUNISIGA"
  },
  {
    "code" : "4105",
    "display" : "VUNISIGA"
  },
  {
    "code" : "3775",
    "display" : "VUNISIGA(NAQALI) TK161"
  },
  {
    "code" : "1171",
    "display" : "VUNISIKAU TK202-204"
  },
  {
    "code" : "2618",
    "display" : "VUNISIKECI"
  },
  {
    "code" : "2766",
    "display" : "VUNISINU"
  },
  {
    "code" : "6110",
    "display" : "VUNISINU TK174175"
  },
  {
    "code" : "1309",
    "display" : "VUNISITISITI(BATIRI) TK13"
  },
  {
    "code" : "3113",
    "display" : "VUNISITISITI(NACEREYAGA) TK535"
  },
  {
    "code" : "1388",
    "display" : "VUNISITISITI(VALENI) TK8"
  },
  {
    "code" : "5332",
    "display" : "VUNISONI"
  },
  {
    "code" : "2335",
    "display" : "VUNISONI TK776-778"
  },
  {
    "code" : "5431",
    "display" : "VUNISONI(MUANAIRA) TK363364"
  },
  {
    "code" : "2818",
    "display" : "VUNISONI(NUBUNIKAVULA) TK453"
  },
  {
    "code" : "2938",
    "display" : "VUNITABALEWA (EXTINCT) TK116"
  },
  {
    "code" : "3748",
    "display" : "VUNITARAWAU"
  },
  {
    "code" : "5888",
    "display" : "VUNITAVOLA TK:351351A"
  },
  {
    "code" : "2469",
    "display" : "VUNITAVOLA TK921922"
  },
  {
    "code" : "5710",
    "display" : "VUNITAVOLA(BAU) TK11201121"
  },
  {
    "code" : "6227",
    "display" : "VUNITAVOLA(KUMI) TK:975"
  },
  {
    "code" : "1434",
    "display" : "VUNITAVOLA(NATUMUA) TK615-617"
  },
  {
    "code" : "2401",
    "display" : "VUNITAVOLA(YADUA) TK806807"
  },
  {
    "code" : "3749",
    "display" : "VUNITIVI"
  },
  {
    "code" : "4372",
    "display" : "VUNIUA(NAVOLAU) TK109"
  },
  {
    "code" : "3750",
    "display" : "VUNIUTO"
  },
  {
    "code" : "1922",
    "display" : "VUNIUTO(TUVUCA) TK4243"
  },
  {
    "code" : "2394",
    "display" : "VUNIUTOLOA"
  },
  {
    "code" : "2320",
    "display" : "VUNIUTOLOA TK764765"
  },
  {
    "code" : "2671",
    "display" : "VUNIUTOVULA(NAQUMU) TK641"
  },
  {
    "code" : "5973",
    "display" : "VUNIVADRA TK6566"
  },
  {
    "code" : "1613",
    "display" : "VUNIVADRA(TALAULIA) TK3031"
  },
  {
    "code" : "5449",
    "display" : "VUNIVAIVAI TK395396"
  },
  {
    "code" : "5547",
    "display" : "VUNIVAIVAI(TALU) TK446-448"
  },
  {
    "code" : "5474",
    "display" : "VUNIVAIVAI(VUNISEI) TK387"
  },
  {
    "code" : "3128",
    "display" : "VUNIVAKAWARA(NATUA) TK550551"
  },
  {
    "code" : "3955",
    "display" : "VUNIVALU"
  },
  {
    "code" : "6263",
    "display" : "VUNIVALU TK933934"
  },
  {
    "code" : "6163",
    "display" : "VUNIVALU(NATALEIRA) TK605606"
  },
  {
    "code" : "5510",
    "display" : "VUNIVATU(NAQARANI) TK278279"
  },
  {
    "code" : "1023",
    "display" : "VUNIVATU(VUNIWAI) TK235-239"
  },
  {
    "code" : "3849",
    "display" : "VUNIVAU"
  },
  {
    "code" : "6403",
    "display" : "VUNIVAU(NAIBITA) TK4748"
  },
  {
    "code" : "6408",
    "display" : "VUNIVAU(NAIBITA)TK65"
  },
  {
    "code" : "894",
    "display" : "VUNIVAU(NALEVU) TK169"
  },
  {
    "code" : "895",
    "display" : "VUNIVAU(NASAVU) TK164"
  },
  {
    "code" : "917",
    "display" : "VUNIVAU(NASOLO) TK193"
  },
  {
    "code" : "6426",
    "display" : "VUNIVAU(WAILEVU) TK30"
  },
  {
    "code" : "896",
    "display" : "VUNIVAU(YAV.NABUKAIVITI)"
  },
  {
    "code" : "1369",
    "display" : "VUNIVESI"
  },
  {
    "code" : "4881",
    "display" : "VUNIVESI"
  },
  {
    "code" : "5754",
    "display" : "VUNIVESI"
  },
  {
    "code" : "4475",
    "display" : "VUNIVESI(BONAKINAIDI) TK644"
  },
  {
    "code" : "4508",
    "display" : "VUNIVESI(CUWAINEKE) TK616"
  },
  {
    "code" : "4495",
    "display" : "VUNIVESI(OF OVALAU)"
  },
  {
    "code" : "1441",
    "display" : "VUNIVESI(SOLODAMU) TK575-578"
  },
  {
    "code" : "1008",
    "display" : "VUNIVESI(WAITABU) TK753754"
  },
  {
    "code" : "4882",
    "display" : "VUNIVESI(YAV.TIKOIVATU)"
  },
  {
    "code" : "5882",
    "display" : "VUNIVETAU TK292-294"
  },
  {
    "code" : "1503",
    "display" : "VUNIVETAU(NAVUATU) TK182-184"
  },
  {
    "code" : "1097",
    "display" : "VUNIVIAVIA(VIVILI) TK596"
  },
  {
    "code" : "656",
    "display" : "VUNIVONO(NABOUWALU) TK249249A"
  },
  {
    "code" : "1238",
    "display" : "VUNIVOTA"
  },
  {
    "code" : "6002",
    "display" : "VUNIVOTOVOTO TK494494A"
  },
  {
    "code" : "3432",
    "display" : "VUNIVUTORO TK218"
  },
  {
    "code" : "3753",
    "display" : "VUNIVUTORO TK43"
  },
  {
    "code" : "3289",
    "display" : "VUNIVUTU"
  },
  {
    "code" : "3379",
    "display" : "VUNIVUTU TK209"
  },
  {
    "code" : "3031",
    "display" : "VUNIVUTU(DRUADRUA) TK877878"
  },
  {
    "code" : "1364",
    "display" : "VUNIVUTU(NATURU) TK101102"
  },
  {
    "code" : "2916",
    "display" : "VUNIWADAMU"
  },
  {
    "code" : "2959",
    "display" : "VUNIWADAMU(MOUTA)CSATK:183 EXT"
  },
  {
    "code" : "713",
    "display" : "VUNIWAI(NASAU) TK272273"
  },
  {
    "code" : "2829",
    "display" : "VUNIWAI(NASEA) TK317"
  },
  {
    "code" : "1013",
    "display" : "VUNIWAIRUA(BIAUGUNU) TK278"
  },
  {
    "code" : "2851",
    "display" : "VUNIWASE"
  },
  {
    "code" : "2216",
    "display" : "VUNIWAU"
  },
  {
    "code" : "2227",
    "display" : "VUNIWAU"
  },
  {
    "code" : "3025",
    "display" : "VUNIWESI(NUKUSA) TK761"
  },
  {
    "code" : "3106",
    "display" : "VUNIWESI(SASA) TK465466"
  },
  {
    "code" : "1966",
    "display" : "VUNIWI"
  },
  {
    "code" : "2665",
    "display" : "VUNIWI (NAMAMA) EXTINCT TK586"
  },
  {
    "code" : "1591",
    "display" : "VUNIWI(DAVIQELE) TK67"
  },
  {
    "code" : "1123",
    "display" : "VUNIWI(DREKENIWAI) TK403404"
  },
  {
    "code" : "1498",
    "display" : "VUNIWI(NAMARA) TK189"
  },
  {
    "code" : "1100",
    "display" : "VUNIWI(WAIVUNIA) TK589"
  },
  {
    "code" : "5117",
    "display" : "VUNIYACA"
  },
  {
    "code" : "4857",
    "display" : "VUNIYACA(NAYAVUIRA) TK560"
  },
  {
    "code" : "4770",
    "display" : "VUNIYACA(YAV.NADUADUA)"
  },
  {
    "code" : "1076",
    "display" : "VUNIYARO(NAGIGI) TK612"
  },
  {
    "code" : "5538",
    "display" : "VUNIYASI(NADORIA) TK451-454"
  },
  {
    "code" : "6319",
    "display" : "VUNIYAVU (VEINUQA) TK803804"
  },
  {
    "code" : "5964",
    "display" : "VUNIYAVU TK124-128"
  },
  {
    "code" : "6335",
    "display" : "VUNIYAVU TK919920"
  },
  {
    "code" : "1476",
    "display" : "VUNIYAVU(WAILEVU) TK171"
  },
  {
    "code" : "2384",
    "display" : "VUNIYAVU(YAV.NAIVAKALAU)"
  },
  {
    "code" : "2402",
    "display" : "VUNIYAVU(YAV.NAIVAKALAU)"
  },
  {
    "code" : "2556",
    "display" : "VUNUKU"
  },
  {
    "code" : "2557",
    "display" : "VUNUKU(NASAU) TK540540A"
  },
  {
    "code" : "172",
    "display" : "VURALOSI"
  },
  {
    "code" : "2535",
    "display" : "VUSABALEINASINU"
  },
  {
    "code" : "2801",
    "display" : "VUSADREVU(LOVELOVE) TK376"
  },
  {
    "code" : "1823",
    "display" : "VUSADRUA(LEVUKAIDAKU)TK731732"
  },
  {
    "code" : "2999",
    "display" : "VUSAIBATI(WAILEVU) TK6-8"
  },
  {
    "code" : "1967",
    "display" : "VUSAITABU"
  },
  {
    "code" : "2376",
    "display" : "VUSAKACI(YAV.LASAKAU)"
  },
  {
    "code" : "2812",
    "display" : "VUSAKALOU(MATANIWAI) TK408409"
  },
  {
    "code" : "5819",
    "display" : "VUSAKOLI TK252"
  },
  {
    "code" : "1673",
    "display" : "VUSAMATAI"
  },
  {
    "code" : "5369",
    "display" : "VUSAMATAI (NABUA) TK6465"
  },
  {
    "code" : "1689",
    "display" : "VUSAMATAI(GASELE) TK537"
  },
  {
    "code" : "5384",
    "display" : "VUSAMATAI(NASIGATOKA) TK5354"
  },
  {
    "code" : "6353",
    "display" : "VUSANAITAKA TK1061-1064"
  },
  {
    "code" : "5803",
    "display" : "VUSANAITENA"
  },
  {
    "code" : "5809",
    "display" : "VUSANAITENA TK273"
  },
  {
    "code" : "5370",
    "display" : "VUSANAMU(NABUA) TK6263"
  },
  {
    "code" : "5390",
    "display" : "VUSANIU(NASILAI) TK7677"
  },
  {
    "code" : "5707",
    "display" : "VUSARADAVE(BAU) TK1114-1116"
  },
  {
    "code" : "1952",
    "display" : "VUSARADAVE(YAV.KUBUNA)"
  },
  {
    "code" : "6327",
    "display" : "VUSARAKOLI (VEINUQA) TK739"
  },
  {
    "code" : "2545",
    "display" : "VUSARAKOLI TK522-525"
  },
  {
    "code" : "2546",
    "display" : "VUSARAKOLI(YAV.SAUTURAGA)"
  },
  {
    "code" : "2536",
    "display" : "VUSARATAVUTO"
  },
  {
    "code" : "2418",
    "display" : "VUSARATU"
  },
  {
    "code" : "2422",
    "display" : "VUSARATU"
  },
  {
    "code" : "6249",
    "display" : "VUSARATU (NALOTO) TK:994-996"
  },
  {
    "code" : "6264",
    "display" : "VUSARATU (UCUNIVANUA) TK936"
  },
  {
    "code" : "5708",
    "display" : "VUSARATU(BAU) TK1111-1113"
  },
  {
    "code" : "950",
    "display" : "VUSARATU(NAKOROVOU) TK635-637"
  },
  {
    "code" : "967",
    "display" : "VUSARATU(TAVUKI) TK840-842"
  },
  {
    "code" : "5761",
    "display" : "VUSARATU(VIWA) TK1219-1221"
  },
  {
    "code" : "1161",
    "display" : "VUSARATU(VUSARATU) TK311-316"
  },
  {
    "code" : "6313",
    "display" : "VUSARAVUNIBAU-TK794795"
  },
  {
    "code" : "6340",
    "display" : "VUSAROKACIKACI TK:10811082"
  },
  {
    "code" : "6369",
    "display" : "VUSAROKACIKACI TK1068"
  },
  {
    "code" : "3364",
    "display" : "VUSAROKOTABUTABU(KASAVU) TK228"
  },
  {
    "code" : "6360",
    "display" : "VUSAROKOTABUTABU(SAVU) TK1075"
  },
  {
    "code" : "6361",
    "display" : "VUSAROKOTUNI TK1076"
  },
  {
    "code" : "6341",
    "display" : "VUSAROKOTUNI TK1083"
  },
  {
    "code" : "5846",
    "display" : "VUSAROKOTUNI TK194"
  },
  {
    "code" : "3365",
    "display" : "VUSAROKOVAKA"
  },
  {
    "code" : "6342",
    "display" : "VUSAROKOVURAI"
  },
  {
    "code" : "1163",
    "display" : "VUSASIVO(VUSASIVO) TK321322"
  },
  {
    "code" : "4406",
    "display" : "VUSATABUA(NAREWA) TK1"
  },
  {
    "code" : "4335",
    "display" : "VUSATABUA(NASUVI)  TK65"
  },
  {
    "code" : "4451",
    "display" : "VUSATABUA(VUNITOGOLOA)TK2727B"
  },
  {
    "code" : "4858",
    "display" : "VUSATABUA(YAV.DEWALA)"
  },
  {
    "code" : "3384",
    "display" : "VUSATABUTABU"
  },
  {
    "code" : "1188",
    "display" : "VUSATAKALA(VUINADI)TK134-136"
  },
  {
    "code" : "5841",
    "display" : "VUSATORANIKUKU TK212213"
  },
  {
    "code" : "5854",
    "display" : "VUSATORANIKUKU(NADURU) TK205"
  },
  {
    "code" : "5875",
    "display" : "VUSATORANIKUKU(VUNIMONO) TK221"
  },
  {
    "code" : "1957",
    "display" : "VUSATUIVUTUNA"
  },
  {
    "code" : "5405",
    "display" : "VUSATUNI"
  },
  {
    "code" : "990",
    "display" : "VUSATURAGA(NAIVIIVI) TK739740"
  },
  {
    "code" : "3416",
    "display" : "VUSATURAGA(TAMAVUA) TK183183A"
  },
  {
    "code" : "2261",
    "display" : "VUSONITOKULA"
  },
  {
    "code" : "3308",
    "display" : "VUSOVUSO TK192"
  },
  {
    "code" : "5677",
    "display" : "VUSU TK:104-109 (WAINADIRO)"
  },
  {
    "code" : "5688",
    "display" : "VUSU(GALOA) TK122123"
  },
  {
    "code" : "3626",
    "display" : "VUTIA TK476477"
  },
  {
    "code" : "3627",
    "display" : "VUTIA(YAV.VUTIA)"
  },
  {
    "code" : "6433",
    "display" : "VUTO TK35"
  },
  {
    "code" : "1348",
    "display" : "VUTUNA"
  },
  {
    "code" : "5982",
    "display" : "VUTUVO TK3133"
  },
  {
    "code" : "1968",
    "display" : "VUVU"
  },
  {
    "code" : "2621",
    "display" : "VUWAI"
  },
  {
    "code" : "6354",
    "display" : "VUWAI TK10581059"
  },
  {
    "code" : "673",
    "display" : "VUYA(VUYA) TK234233B"
  },
  {
    "code" : "803",
    "display" : "WACA"
  },
  {
    "code" : "4417",
    "display" : "WACAKENA(YAV.WACAKENA)"
  },
  {
    "code" : "1173",
    "display" : "WACAWACA(NAYARABALE) TK193-196"
  },
  {
    "code" : "1305",
    "display" : "WADRA(BATIRI) TK6566"
  },
  {
    "code" : "4673",
    "display" : "WAI(NABUKADRA) TK949"
  },
  {
    "code" : "4775",
    "display" : "WAI(NAIVOCO) TK885"
  },
  {
    "code" : "4646",
    "display" : "WAI(VANUAKULA) TK37"
  },
  {
    "code" : "4484",
    "display" : "WAI(YAV.NASAU)"
  },
  {
    "code" : "4342",
    "display" : "WAI(YAV.WAI)"
  },
  {
    "code" : "4429",
    "display" : "WAI(YAV.WAI)"
  },
  {
    "code" : "5238",
    "display" : "WAI(YAV.WAI)"
  },
  {
    "code" : "4928",
    "display" : "WAIBASAGA(LABA) TK789"
  },
  {
    "code" : "3472",
    "display" : "WAIBASAGA(NADAKUNI) TK349"
  },
  {
    "code" : "4976",
    "display" : "WAIBASAGA(NAMARAI) TK979"
  },
  {
    "code" : "2953",
    "display" : "WAIBATA(VUNIVUTU) TK166167"
  },
  {
    "code" : "3528",
    "display" : "WAICA"
  },
  {
    "code" : "3551",
    "display" : "WAICA"
  },
  {
    "code" : "3493",
    "display" : "WAICA (NADAKUNI) TK:339"
  },
  {
    "code" : "3461",
    "display" : "WAICA(DEVOIRA) TK308309"
  },
  {
    "code" : "1206",
    "display" : "WAICA(MATALOLO) TK1017"
  },
  {
    "code" : "3107",
    "display" : "WAICAVUSERU(SASA) TK475476"
  },
  {
    "code" : "6336",
    "display" : "WAIDALICE(NAISAUMUA) TK923924"
  },
  {
    "code" : "5559",
    "display" : "WAIDAVUI TK585"
  },
  {
    "code" : "1986",
    "display" : "WAIDRA"
  },
  {
    "code" : "1585",
    "display" : "WAIDRANU(DAVIQELE) TK58"
  },
  {
    "code" : "5354",
    "display" : "WAIDROKA"
  },
  {
    "code" : "3216",
    "display" : "WAIDROMU(LUTU) TK2021"
  },
  {
    "code" : "6151",
    "display" : "WAIDUA TK598"
  },
  {
    "code" : "4776",
    "display" : "WAIDUA(YAV.WAIDUA)"
  },
  {
    "code" : "3184",
    "display" : "WAIKALOU"
  },
  {
    "code" : "6006",
    "display" : "WAIKAVIKA"
  },
  {
    "code" : "4069",
    "display" : "WAIKELIA"
  },
  {
    "code" : "3421",
    "display" : "WAIKELOKELO(NACOKAIKA) TK245"
  },
  {
    "code" : "5987",
    "display" : "WAIKETE TK51-54"
  },
  {
    "code" : "2957",
    "display" : "WAIKILOA"
  },
  {
    "code" : "2860",
    "display" : "WAIKOVU"
  },
  {
    "code" : "2830",
    "display" : "WAIKOVU(NASEKULA) TK283"
  },
  {
    "code" : "2862",
    "display" : "WAIKOVU(NASEKULA) TK296"
  },
  {
    "code" : "1077",
    "display" : "WAILADA(NAGIGI) TK615-617"
  },
  {
    "code" : "2790",
    "display" : "WAILAILAI(VUNIVAU) TK352353"
  },
  {
    "code" : "1789",
    "display" : "WAILEBO(NATOKALAU) TK326327"
  },
  {
    "code" : "1060",
    "display" : "WAILEVU"
  },
  {
    "code" : "2528",
    "display" : "WAILEVU"
  },
  {
    "code" : "6537",
    "display" : "WAILEVU"
  },
  {
    "code" : "2177",
    "display" : "WAILEVU TK140141"
  },
  {
    "code" : "6211",
    "display" : "WAILEVU TK667668"
  },
  {
    "code" : "6464",
    "display" : "WAILEVU TK903-906"
  },
  {
    "code" : "1413",
    "display" : "WAILEVU(BAIDAMUDAMU) TK:624"
  },
  {
    "code" : "4476",
    "display" : "WAILEVU(BURENITU) TK650"
  },
  {
    "code" : "4343",
    "display" : "WAILEVU(DAKUDAKU) TK7879"
  },
  {
    "code" : "1168",
    "display" : "WAILEVU(LEKUTULEVU) TK210211"
  },
  {
    "code" : "1847",
    "display" : "WAILEVU(MALOKU) TK432433"
  },
  {
    "code" : "4260",
    "display" : "WAILEVU(NADRAU) TK910"
  },
  {
    "code" : "954",
    "display" : "WAILEVU(NANUCA) TK823"
  },
  {
    "code" : "5061",
    "display" : "WAILEVU(NANUKULOA) TK495"
  },
  {
    "code" : "3705",
    "display" : "WAILEVU(NASOQO) TK124125"
  },
  {
    "code" : "6153",
    "display" : "WAILEVU(NATALEIRA) TK600"
  },
  {
    "code" : "1790",
    "display" : "WAILEVU(NATOKALAU) TK322323"
  },
  {
    "code" : "3271",
    "display" : "WAILEVU(NAWAISOMO)TK:390391"
  },
  {
    "code" : "5062",
    "display" : "WAILEVU(OF KOROTIKI)"
  },
  {
    "code" : "6146",
    "display" : "WAILEVU(SAWAKASA) TK546"
  },
  {
    "code" : "4457",
    "display" : "WAILEVU(VUNITOGOLOA)TK1212A"
  },
  {
    "code" : "1477",
    "display" : "WAILEVU(WAILEVU) TK164-167"
  },
  {
    "code" : "5298",
    "display" : "WAILEVU(YAV.NASOQO)"
  },
  {
    "code" : "2228",
    "display" : "WAILEVU(YAV.WAILEVU)"
  },
  {
    "code" : "4388",
    "display" : "WAILEVU(YAV.WAILEVU)"
  },
  {
    "code" : "4434",
    "display" : "WAILEVU(YAV.WAILEVU)"
  },
  {
    "code" : "105",
    "display" : "WAILO(SOROKOBA) TK630-632"
  },
  {
    "code" : "2846",
    "display" : "WAILOA"
  },
  {
    "code" : "2045",
    "display" : "WAILOALOA"
  },
  {
    "code" : "5548",
    "display" : "WAILUMU(TALU) TK438439"
  },
  {
    "code" : "1863",
    "display" : "WAILUTU(VADRA) TK440"
  },
  {
    "code" : "3225",
    "display" : "WAIMACA TK26"
  },
  {
    "code" : "2511",
    "display" : "WAIMAKILU"
  },
  {
    "code" : "1037",
    "display" : "WAIMALA(NATUVU) TK296"
  },
  {
    "code" : "6346",
    "display" : "WAIMANU TK1097-1099"
  },
  {
    "code" : "2475",
    "display" : "WAIMARO"
  },
  {
    "code" : "4361",
    "display" : "WAIMARO"
  },
  {
    "code" : "3257",
    "display" : "WAIMARO TK357358"
  },
  {
    "code" : "3828",
    "display" : "WAIMARO TK66"
  },
  {
    "code" : "4477",
    "display" : "WAIMARO(BURENITU) TK630-633"
  },
  {
    "code" : "3529",
    "display" : "WAIMARO(LOMAI) TK351"
  },
  {
    "code" : "3823",
    "display" : "WAIMARO(NABAITAVO) TK4546"
  },
  {
    "code" : "3819",
    "display" : "WAIMARO(NABAITAVO) TK58"
  },
  {
    "code" : "3552",
    "display" : "WAIMARO(NABUKALUKA) TK258259"
  },
  {
    "code" : "3494",
    "display" : "WAIMARO(NADAKUNI) TK334335"
  },
  {
    "code" : "3535",
    "display" : "WAIMARO(NAULUVATU) TK:280"
  },
  {
    "code" : "4942",
    "display" : "WAIMARO(RARANIVULI) TK735-737"
  },
  {
    "code" : "3601",
    "display" : "WAIMARO(SEREA) TK319320"
  },
  {
    "code" : "3495",
    "display" : "WAIMARO(YAV.WAIMARO)"
  },
  {
    "code" : "6530",
    "display" : "WAIMUDU"
  },
  {
    "code" : "3462",
    "display" : "WAINADAWA(DEVOIRA) TK304305"
  },
  {
    "code" : "5543",
    "display" : "WAINASUE TK466-469"
  },
  {
    "code" : "6448",
    "display" : "WAINEKE(NASAU) TK835"
  },
  {
    "code" : "1700",
    "display" : "WAINI(RAKIRAKI) TK498"
  },
  {
    "code" : "1064",
    "display" : "WAINIGADRU(TAWAKE) TK151-153"
  },
  {
    "code" : "2823",
    "display" : "WAINIKAI(KOROWIRI) TK427428"
  },
  {
    "code" : "985",
    "display" : "WAINIKELI"
  },
  {
    "code" : "2897",
    "display" : "WAINIKORO TK5657"
  },
  {
    "code" : "6065",
    "display" : "WAINIKOVI TK376"
  },
  {
    "code" : "1615",
    "display" : "WAINIMALAI(KOROVOU) TK93-95"
  },
  {
    "code" : "3488",
    "display" : "WAINIMOTO"
  },
  {
    "code" : "3489",
    "display" : "WAINIQARUA"
  },
  {
    "code" : "2641",
    "display" : "WAINIQELE(NABOUONO) TK663"
  },
  {
    "code" : "3124",
    "display" : "WAINIQELE(NAREQALI) TK547"
  },
  {
    "code" : "808",
    "display" : "WAINISICI(COGEA) TK127127A"
  },
  {
    "code" : "148",
    "display" : "WAINITABUA"
  },
  {
    "code" : "578",
    "display" : "WAINITANA(NAVUNIEVU) TK341342"
  },
  {
    "code" : "2070",
    "display" : "WAINITURU(YAV.QALIBURE)"
  },
  {
    "code" : "5438",
    "display" : "WAINIULAWE TK324B325"
  },
  {
    "code" : "3129",
    "display" : "WAINIURA (EXTINCT) TK557"
  },
  {
    "code" : "979",
    "display" : "WAINIVAVA"
  },
  {
    "code" : "951",
    "display" : "WAINIYAKU"
  },
  {
    "code" : "3035",
    "display" : "WAINOVO"
  },
  {
    "code" : "5477",
    "display" : "WAINUBU(MATANIMOLI) TK253-255"
  },
  {
    "code" : "1269",
    "display" : "WAINUNU(NAVATUKAWA) TK518-520"
  },
  {
    "code" : "2994",
    "display" : "WAINUNU(WAILEVU) TK15"
  },
  {
    "code" : "6397",
    "display" : "WAINUQA (NAIBITA) TK69"
  },
  {
    "code" : "6483",
    "display" : "WAINUQA(NAMOTO) TK113"
  },
  {
    "code" : "4020",
    "display" : "WAIRABO"
  },
  {
    "code" : "3643",
    "display" : "WAIREVA(LUTU) TK281282"
  },
  {
    "code" : "6220",
    "display" : "WAIRIKI(QELEKURO) TK679680"
  },
  {
    "code" : "1251",
    "display" : "WAIRIKILEVU(SUENI) TK1008-1010"
  },
  {
    "code" : "6285",
    "display" : "WAIRUA TK722723"
  },
  {
    "code" : "5974",
    "display" : "WAIRUA TK8990"
  },
  {
    "code" : "1017",
    "display" : "WAIRUKU"
  },
  {
    "code" : "3332",
    "display" : "WAISA(WAISA) TK199"
  },
  {
    "code" : "3546",
    "display" : "WAISA(YAV.WAISA)"
  },
  {
    "code" : "322",
    "display" : "WAISAI"
  },
  {
    "code" : "2750",
    "display" : "WAISALI(LIGAULEVU) TK209"
  },
  {
    "code" : "1296",
    "display" : "WAISALI(VAKATIVA) TK493-495"
  },
  {
    "code" : "3117",
    "display" : "WAISAVU(NACEREYAGA) EXT TK540"
  },
  {
    "code" : "3185",
    "display" : "WAISEVUGA"
  },
  {
    "code" : "6489",
    "display" : "WAISEVUGA (YAVUSA VUSOVUSO)"
  },
  {
    "code" : "5450",
    "display" : "WAISOUSOU(MUANA) TK390"
  },
  {
    "code" : "3814",
    "display" : "WAITABUA TK5152"
  },
  {
    "code" : "5595",
    "display" : "WAITABUA TK571572"
  },
  {
    "code" : "5642",
    "display" : "WAITAGITAGI(CULANUKU) TK1920"
  },
  {
    "code" : "2948",
    "display" : "WAITAKALA"
  },
  {
    "code" : "2813",
    "display" : "WAITAKALA(MATANIWAI) TK420"
  },
  {
    "code" : "2949",
    "display" : "WAITAKALA(VUNIVUTU) TK170171"
  },
  {
    "code" : "5813",
    "display" : "WAITAMIA TK284"
  },
  {
    "code" : "4771",
    "display" : "WAITOBO(NAIVOCO) TK883"
  },
  {
    "code" : "4693",
    "display" : "WAITOBO(NAVUTOKA) TK955956"
  },
  {
    "code" : "4694",
    "display" : "WAITOBO(YAV.WAITOBO)"
  },
  {
    "code" : "1996",
    "display" : "WAITOGA(WAITOGA) TK685-687"
  },
  {
    "code" : "1598",
    "display" : "WAITOVU(MUANINUKU) TK63"
  },
  {
    "code" : "3475",
    "display" : "WAITUITUI TK341"
  },
  {
    "code" : "1926",
    "display" : "WAITUKA"
  },
  {
    "code" : "3644",
    "display" : "WAITURU"
  },
  {
    "code" : "1987",
    "display" : "WAIVIROCA"
  },
  {
    "code" : "2316",
    "display" : "WAIVOLITA TK736-738"
  },
  {
    "code" : "871",
    "display" : "WAIVOU(NAVAKASALI) TK144"
  },
  {
    "code" : "1786",
    "display" : "WAIVURE(NACEVA) TK330"
  },
  {
    "code" : "1264",
    "display" : "WAIWAI(WAILEVU) TK473474"
  },
  {
    "code" : "4344",
    "display" : "WAKALOU(YAV.WAKALOU)"
  },
  {
    "code" : "3385",
    "display" : "WAKANIMUMU"
  },
  {
    "code" : "5883",
    "display" : "WAKAYA TK297298"
  },
  {
    "code" : "1783",
    "display" : "WALAKEWA(TARUKUA) TK290-293"
  },
  {
    "code" : "2960",
    "display" : "WALANA(VUNIVUTU) TK180181"
  },
  {
    "code" : "4755",
    "display" : "WANAVATU(MATAINANANU) TK893"
  },
  {
    "code" : "4756",
    "display" : "WANAVATU(NATENA) TK896"
  },
  {
    "code" : "952",
    "display" : "WANIMAKILU"
  },
  {
    "code" : "4037",
    "display" : "WAQALIQALI"
  },
  {
    "code" : "4015",
    "display" : "WAQANITABUA TK177178"
  },
  {
    "code" : "4011",
    "display" : "WAQANITABUA(KOMAVE) TK 172"
  },
  {
    "code" : "4008",
    "display" : "WAQANITABUA(NAMATAKULA) TK 165"
  },
  {
    "code" : "4435",
    "display" : "WAQARAVU"
  },
  {
    "code" : "4423",
    "display" : "WAQATUBARUA TK3738"
  },
  {
    "code" : "288",
    "display" : "WAQESARA"
  },
  {
    "code" : "1349",
    "display" : "WAQIRI"
  },
  {
    "code" : "1138",
    "display" : "WARASEA(NASOQO) TK427428"
  },
  {
    "code" : "2763",
    "display" : "WARI (MUANAIRA) EXT TK201202"
  },
  {
    "code" : "3258",
    "display" : "WARICAGO(NAKOROSULE) TK:360"
  },
  {
    "code" : "3572",
    "display" : "WARUCIA TK348348A"
  },
  {
    "code" : "4418",
    "display" : "WARUMATAI(TOGOVERE)TK5253"
  },
  {
    "code" : "606",
    "display" : "WASA(GALOA) TK438439"
  },
  {
    "code" : "2824",
    "display" : "WASAVULU(KOROWIRI) TK422"
  },
  {
    "code" : "2720",
    "display" : "WASAVULU(NABITI) TK729"
  },
  {
    "code" : "3114",
    "display" : "WASAVULU(NACEREYAGA) TK536"
  },
  {
    "code" : "2861",
    "display" : "WASAVULU(NASEKULA) TK236"
  },
  {
    "code" : "2982",
    "display" : "WASAVULU(YAV. WASAVULU)"
  },
  {
    "code" : "4192",
    "display" : "WASEWA(YARO) TK417"
  },
  {
    "code" : "1009",
    "display" : "WASOKI(WAITABU) TK755-757"
  },
  {
    "code" : "825",
    "display" : "WATIA"
  },
  {
    "code" : "826",
    "display" : "WATIA(DARIA) TK160161"
  },
  {
    "code" : "2151",
    "display" : "WAUSOMO"
  },
  {
    "code" : "2152",
    "display" : "WAUSOMO TK380383"
  },
  {
    "code" : "5527",
    "display" : "WAUWA(VISINU) TK:307308A"
  },
  {
    "code" : "1184",
    "display" : "WAVU(KOROTASERE) TK185186"
  },
  {
    "code" : "4302",
    "display" : "WAVUTUJA"
  },
  {
    "code" : "64",
    "display" : "WAVUWAVU"
  },
  {
    "code" : "4478",
    "display" : "WAVUWAVU(BURENITU) TK643"
  },
  {
    "code" : "4859",
    "display" : "WAVUWAVU(NAYAVUIRA) TK561"
  },
  {
    "code" : "2964",
    "display" : "WAVUWAVU(WAVUWAVU) TK176177"
  },
  {
    "code" : "4479",
    "display" : "WAVUWAVU(YAV.WENI)"
  },
  {
    "code" : "6250",
    "display" : "WAWA TK985"
  },
  {
    "code" : "3314",
    "display" : "WAWABURE"
  },
  {
    "code" : "3366",
    "display" : "WAWAECOLO(KASAVU) TK227"
  },
  {
    "code" : "2933",
    "display" : "WAWARI(NAKELIKOSO) TK132134"
  },
  {
    "code" : "3958",
    "display" : "WAYA"
  },
  {
    "code" : "4065",
    "display" : "WAYA"
  },
  {
    "code" : "3956",
    "display" : "WAYA(NADROUMAI) TK:97A97B"
  },
  {
    "code" : "523",
    "display" : "WAYASEWA(NAMARA) TK44"
  },
  {
    "code" : "5229",
    "display" : "WEDALAU(WEDALAU)"
  },
  {
    "code" : "5216",
    "display" : "WEDALAU(YAV.WEDALAU)"
  },
  {
    "code" : "173",
    "display" : "WEILULU"
  },
  {
    "code" : "1446",
    "display" : "WELA(TAVUKI) TK598"
  },
  {
    "code" : "1003",
    "display" : "WELITOA(QELENI) TK737738"
  },
  {
    "code" : "2576",
    "display" : "WELITOA(SINUVACA) TK513"
  },
  {
    "code" : "955",
    "display" : "WELITOA(SOMOSOMO) TK825"
  },
  {
    "code" : "1997",
    "display" : "WELITOA(WAITOGA) TK684"
  },
  {
    "code" : "198",
    "display" : "WERELEVU"
  },
  {
    "code" : "296",
    "display" : "WERELEVU(TORE)-TK256257"
  },
  {
    "code" : "1293",
    "display" : "WEYA(WAILEVU) TK459-461"
  },
  {
    "code" : "2810",
    "display" : "XNAORABE"
  },
  {
    "code" : "1975",
    "display" : "YACATA"
  },
  {
    "code" : "4785",
    "display" : "YADUA(NAKOROVOU) TK1050-1052"
  },
  {
    "code" : "540",
    "display" : "YAKAWE(RA) TK190-192"
  },
  {
    "code" : "1451",
    "display" : "YAKEYA(WAISOMO) TK559-561"
  },
  {
    "code" : "4021",
    "display" : "YAKLAVATU"
  },
  {
    "code" : "33",
    "display" : "YALALEVU"
  },
  {
    "code" : "132",
    "display" : "YALAMARAWA"
  },
  {
    "code" : "285",
    "display" : "YALATINA"
  },
  {
    "code" : "642",
    "display" : "YALAVA(NAVIQIRI) TK390"
  },
  {
    "code" : "2786",
    "display" : "YALELE"
  },
  {
    "code" : "4522",
    "display" : "YALOVIA(LAWAKI) TK472"
  },
  {
    "code" : "1331",
    "display" : "YANAWAI(DAWARA) TK6768"
  },
  {
    "code" : "1816",
    "display" : "YARO(TOVU) TK965"
  },
  {
    "code" : "2144",
    "display" : "YAROVUWAI(YAV.YATUKORO)"
  },
  {
    "code" : "3731",
    "display" : "YASA"
  },
  {
    "code" : "103",
    "display" : "YASAWA"
  },
  {
    "code" : "5074",
    "display" : "YASAWA"
  },
  {
    "code" : "46",
    "display" : "YASAWA TK521-629683"
  },
  {
    "code" : "106",
    "display" : "YASAWA(BATINAVATU)"
  },
  {
    "code" : "5075",
    "display" : "YASAWA(NANUKULOA) TK505"
  },
  {
    "code" : "107",
    "display" : "YASAWA(VUNAVAU)"
  },
  {
    "code" : "4419",
    "display" : "YASAWA(YAV.YASAWA)"
  },
  {
    "code" : "993",
    "display" : "YATAFU"
  },
  {
    "code" : "1872",
    "display" : "YATUNAKORO(CIKOBIA)TK8182"
  },
  {
    "code" : "1623",
    "display" : "YATUSAU(NALOTU) TK86-88"
  },
  {
    "code" : "367",
    "display" : "YAUBABA"
  },
  {
    "code" : "2969",
    "display" : "YAUDIGI(NAKAMA) TK47"
  },
  {
    "code" : "520",
    "display" : "YAUKUVE(NALAUWAKI) TK23-25"
  },
  {
    "code" : "528",
    "display" : "YAUKUVE(NASAU) TK2627"
  },
  {
    "code" : "532",
    "display" : "YAUKUVE(WAYALEVU) TK 18-22"
  },
  {
    "code" : "535",
    "display" : "YAUKUVE(YALOBI) TK15-17"
  },
  {
    "code" : "253",
    "display" : "YAUMALI"
  },
  {
    "code" : "424",
    "display" : "YAV NASOLO TK473-475"
  },
  {
    "code" : "5468",
    "display" : "YAV.VUCI(KOROIBICI)TK379-401"
  },
  {
    "code" : "694",
    "display" : "YAVA(NAGADOA) TK294"
  },
  {
    "code" : "1787",
    "display" : "YAVU(NACEVA) TK333"
  },
  {
    "code" : "5244",
    "display" : "YAVULAGILAGI TK158159"
  },
  {
    "code" : "5245",
    "display" : "YAVULEVU TK157157A"
  },
  {
    "code" : "5063",
    "display" : "YAVULEVU(YAV.NASESE)"
  },
  {
    "code" : "1793",
    "display" : "YAVULIKU(TARUKUA) TK303304"
  },
  {
    "code" : "2395",
    "display" : "YAVULOBO"
  },
  {
    "code" : "1687",
    "display" : "YAVULU(SOSO) TK230231"
  },
  {
    "code" : "282",
    "display" : "YAVUSA NOI TUBAI TK346-354"
  },
  {
    "code" : "2524",
    "display" : "YAVUSAITAKA"
  },
  {
    "code" : "3726",
    "display" : "YAVUSAMATA"
  },
  {
    "code" : "5937",
    "display" : "YAVUSANIU(NASILAI) TK139-141"
  },
  {
    "code" : "2169",
    "display" : "YAVUSARATAVUTO(YAV.YAVUSARATAVUTO)"
  },
  {
    "code" : "488",
    "display" : "YAVUSARATU(NACULA) TK205-209"
  },
  {
    "code" : "518",
    "display" : "YAVUSARATU(SOSO)-TK57-60"
  },
  {
    "code" : "3809",
    "display" : "YAVUSAROKOVASA TK113"
  },
  {
    "code" : "190",
    "display" : "YAVUSASIVO"
  },
  {
    "code" : "4033",
    "display" : "YAVUSASIVO"
  },
  {
    "code" : "4202",
    "display" : "YAVUSATU(EKUBU) TK439"
  },
  {
    "code" : "5367",
    "display" : "YAVUSAVASU TK105106"
  },
  {
    "code" : "2811",
    "display" : "YAVUSESE"
  },
  {
    "code" : "2983",
    "display" : "YAVUSESE(YAV.SOMUNAIRA)"
  },
  {
    "code" : "1533",
    "display" : "YAVUTU(NAKORO) TK429430"
  },
  {
    "code" : "2408",
    "display" : "YAWA"
  },
  {
    "code" : "2958",
    "display" : "YAWA(VUNIVUTU) TK156157"
  },
  {
    "code" : "1829",
    "display" : "YAWA(YAROI) TK709-711"
  },
  {
    "code" : "2525",
    "display" : "YAWA(YAV.MATUKU)"
  },
  {
    "code" : "1734",
    "display" : "YAWALEVU"
  }]
}

```
