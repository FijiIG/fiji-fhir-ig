# Religious Affiliation Value Set - Draft Fiji Core Implementation Guide v0.9.4

## ValueSet: Religious Affiliation Value Set 

 **References** 

* [Fiji Patient](StructureDefinition-fiji-patient.md)

### Logical Definition (CLD)

 

### Expansion

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "fiji-religious-affiliation",
  "url" : "https://core.fhir.health.gov.fj/ValueSet/fiji-religious-affiliation",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.40.1005.48.35"
  }],
  "version" : "0.9.4",
  "name" : "FijiReligiousAffiliationVS",
  "title" : "Religious Affiliation Value Set",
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
  "description" : "Valueset of Patient Religious Affiliation in Fiji.\n\nIncludes Fiji specific legacy codes and the HL7 Religious Affiliation CodeSystem.",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FJ",
      "display" : "Fiji"
    }]
  }],
  "copyright" : "Distributed under the Creative Commons CC0-1.0 License (https://creativecommons.org/publicdomain/zero/1.0/)",
  "compose" : {
    "include" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/v3-ReligiousAffiliation"
    },
    {
      "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-religious-affiliation"
    }]
  }
}

```
