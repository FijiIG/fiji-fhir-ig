ValueSet: FijiBodySiteVS
Id: fiji-body-site-vs
Title: "Body Site Value Set"
Description: """
Valueset for bodysite/anatomical structures.
Used for Condition.bodySite and Immunization.site
Values from SNOMED CT anatomical structures.
"""

* ^status = #active
* ^experimental = false
* ^version = "2026-12-04"

// Pulls the entire anatomical structure tree as defined by the HL7 IPS standard
* include codes from system $SCT where constraint = "< 442083009"
