ValueSet: FijiReligiousAffiliationVS
Id: fiji-religious-affiliation
Title: "Religious Affiliation Value Set"
Description: """
Valueset of Patient Religious Affiliation in Fiji.

Includes Fiji specific legacy codes and the HL7 Religious Affiliation CodeSystem.
"""

* ^status = #active
* ^experimental = false
* ^version = "2026-12-04"

* include codes from system $v3-religion-cs
* include codes from system FijiReligiousAffiliationCS