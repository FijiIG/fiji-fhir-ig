ValueSet: FijiMedicationRouteVS
Id: fiji-medication-route-vs
Title: "Medication or Vaccine Route Value Set"
Description: """
Valueset for medication and vaccine route.
Used for Medications and Immunization.route
Values are descendants from SNOMED CT Route of Administration concept.
"""
* ^status = #active
* ^experimental = false
* ^publisher = "MHMS Fiji"


* include codes from system $SCT where constraint = "< 284009009"
