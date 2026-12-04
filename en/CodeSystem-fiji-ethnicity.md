# Ethnicity - Draft Fiji Core Implementation Guide v0.9.4

## CodeSystem: Ethnicity 

This Code system is referenced in the definition of the following value sets:

* [Fiji Patient Ethnicity Value Set](ValueSet-fiji-ethnicity.md)
* [Fiji Patient Occupation Value Set](ValueSet-fiji-occupation.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "fiji-ethnicity",
  "url" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-ethnicity",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.16.14"
  }],
  "version" : "0.9.4",
  "name" : "FijiEthnicityCS",
  "title" : "Ethnicity",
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
  "description" : "Ethnicity as recorded by Fiji MHMS",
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
  "count" : 3,
  "concept" : [{
    "code" : "iTaukei",
    "display" : "iTaukei",
    "definition" : "iTaukei"
  },
  {
    "code" : "fijiIndianDescent",
    "display" : "Fijian of Indian Descent",
    "definition" : "Fijian of Indian Descent"
  },
  {
    "code" : "other",
    "display" : "Other",
    "definition" : "Other"
  }]
}

```
