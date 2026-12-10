# Religious Affiliation - Draft Fiji Core Implementation Guide v0.9.4

## CodeSystem: Religious Affiliation 

This Code system is referenced in the definition of the following value sets:

* [Religious Affiliation Value Set](ValueSet-fiji-religious-affiliation.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "fiji-religious-affiliation",
  "url" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-religious-affiliation",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.16.17"
  }],
  "version" : "0.9.4",
  "name" : "FijiReligiousAffiliationCS",
  "title" : "Religious Affiliation",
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
  "description" : "A code system representing Religious Affiliation used in legacy data in MHMS.\n\nCodes and display names below are derived from authoritative Fiji administrative dataset in 'Reference Data For FHIR IG.xlsx' workbook (see Docs).",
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
  "count" : 33,
  "concept" : [{
    "code" : "140000002",
    "display" : "All Nation"
  },
  {
    "code" : "9",
    "display" : "Anglican"
  },
  {
    "code" : "130000508",
    "display" : "Apostle"
  },
  {
    "code" : "8",
    "display" : "Assembly of God"
  },
  {
    "code" : "14",
    "display" : "Bahai"
  },
  {
    "code" : "11",
    "display" : "Baptist"
  },
  {
    "code" : "16",
    "display" : "Buddist"
  },
  {
    "code" : "320001619",
    "display" : "Christian Greek Orthodox"
  },
  {
    "code" : "140000030",
    "display" : "Christian Mission Fellowship"
  },
  {
    "code" : "150001002",
    "display" : "Christian Outreach Centre"
  },
  {
    "code" : "990000105",
    "display" : "Christian Revival Crusade"
  },
  {
    "code" : "130000509",
    "display" : "Church of Christ"
  },
  {
    "code" : "6",
    "display" : "Church of Nazarene"
  },
  {
    "code" : "320000333",
    "display" : "Church of the Poor"
  },
  {
    "code" : "2",
    "display" : "Congregational Christian Church"
  },
  {
    "code" : "990000106",
    "display" : "Faith Ministry"
  },
  {
    "code" : "150001003",
    "display" : "Gospel"
  },
  {
    "code" : "15",
    "display" : "Hindu"
  },
  {
    "code" : "12",
    "display" : "Jehovah's Witness"
  },
  {
    "code" : "4",
    "display" : "Latter Day Saints"
  },
  {
    "code" : "1",
    "display" : "Methodist"
  },
  {
    "code" : "17",
    "display" : "Muslim"
  },
  {
    "code" : "120001106",
    "display" : "New Life"
  },
  {
    "code" : "120001105",
    "display" : "New Methodist"
  },
  {
    "code" : "13",
    "display" : "Other"
  },
  {
    "code" : "990000107",
    "display" : "Outreach"
  },
  {
    "code" : "140000427",
    "display" : "Penticost"
  },
  {
    "code" : "10",
    "display" : "Protestant"
  },
  {
    "code" : "3",
    "display" : "Roman Catholic"
  },
  {
    "code" : "320000332",
    "display" : "Salvation Army"
  },
  {
    "code" : "5",
    "display" : "Seventh Day Adventist"
  },
  {
    "code" : "320000331",
    "display" : "Sikh"
  },
  {
    "code" : "7",
    "display" : "Unknown"
  }]
}

```
