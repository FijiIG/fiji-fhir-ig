# Fiji Patient - iTaukei - Draft Fiji Core Implementation Guide v0.9.4

## Example Patient: Fiji Patient - iTaukei

Profile: [Fiji Patient](StructureDefinition-fiji-patient.md)

Jone Nabou Male, DoB: 1992-04-17 ( http://fhir.health.gov.fj/identifier/national-health-number#FijiPatientIdentifier#FJ-NHI-982345671)

-------

| | |
| :--- | :--- |
| Alt. Name: | Jone Nabou(Official) |
| Contact Detail | Nadi Village, Ba Province |
| Fiji iTaukei Affiliation: | * yasana: Bua
* tikina: Dama
* korodina: Nagadoa
* yavusa: KAI NAROCAKE
* mataqali: TOVA(NATOKALAU) TK:402403
* tokatoka: BURETA
 |
| [Fiji Patient Ethnicity](StructureDefinition-fiji-patient-ethnicity.md) | iTaukei |
| [Fiji Patient Occupation](StructureDefinition-fiji-patient-occupation.md) | Teacher |



## Resource Content

```json
{
  "resourceType" : "Patient",
  "id" : "FijiPatientExample",
  "meta" : {
    "profile" : ["https://core.fhir.health.gov.fj/StructureDefinition/fiji-patient"]
  },
  "extension" : [{
    "extension" : [{
      "url" : "yasana",
      "valueCodeableConcept" : {
        "coding" : [{
          "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-yasana",
          "code" : "10",
          "display" : "Bua"
        }]
      }
    },
    {
      "url" : "tikina",
      "valueCodeableConcept" : {
        "coding" : [{
          "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-tikina",
          "code" : "100",
          "display" : "Dama"
        }]
      }
    },
    {
      "url" : "korodina",
      "valueCodeableConcept" : {
        "coding" : [{
          "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-korodina",
          "code" : "595",
          "display" : "Nagadoa"
        }]
      }
    },
    {
      "url" : "yavusa",
      "valueCodeableConcept" : {
        "coding" : [{
          "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-yavusa",
          "code" : "897",
          "display" : "KAI NAROCAKE"
        }]
      }
    },
    {
      "url" : "mataqali",
      "valueCodeableConcept" : {
        "coding" : [{
          "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-mataqali",
          "code" : "2159",
          "display" : "TOVA(NATOKALAU) TK:402403"
        }]
      }
    },
    {
      "url" : "tokatoka",
      "valueCodeableConcept" : {
        "coding" : [{
          "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-tokatoka",
          "code" : "11544",
          "display" : "BURETA"
        }]
      }
    }],
    "url" : "https://core.fhir.health.gov.fj/StructureDefinition/fiji-iTaukei-affiliation"
  },
  {
    "url" : "https://core.fhir.health.gov.fj/StructureDefinition/fiji-patient-ethnicity",
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-ethnicity",
        "code" : "iTaukei",
        "display" : "iTaukei"
      }],
      "text" : "iTaukei"
    }
  },
  {
    "url" : "https://core.fhir.health.gov.fj/StructureDefinition/fiji-patient-occupation",
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://core.fhir.health.gov.fj/CodeSystem/fiji-occupation",
        "code" : "teacher",
        "display" : "Teacher"
      }],
      "text" : "Teacher"
    }
  }],
  "identifier" : [{
    "system" : "http://fhir.health.gov.fj/identifier/national-health-number",
    "value" : "FJ-NHI-982345671"
  }],
  "name" : [{
    "use" : "official",
    "text" : "Jone Nabou",
    "family" : "Nabou",
    "given" : ["Jone"]
  },
  {
    "use" : "usual",
    "text" : "Jone Nabou",
    "given" : ["Jone"]
  }],
  "gender" : "male",
  "birthDate" : "1992-04-17",
  "address" : [{
    "text" : "Nadi Village, Ba Province",
    "country" : "FJ"
  }]
}

```
