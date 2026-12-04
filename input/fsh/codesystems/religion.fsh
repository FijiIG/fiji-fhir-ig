CodeSystem: FijiReligiousAffiliationCS
Id: fiji-religious-affiliation
Title: "Religious Affiliation"
Description: """
A code system representing Religious Affiliation used in legacy data in MHMS.

Codes and display names below are derived from authoritative Fiji administrative dataset in 'Reference Data For FHIR IG.xlsx' workbook (see Docs).
"""
* ^url = $religion-cs
* ^status = #active
* ^experimental = false
* ^caseSensitive = true
* ^version = "2026-12-04"
* ^content = #complete

// Populate with coded concepts using the syntax '* #concept_code "concept_description"':

* #140000002 "All Nation"
* #9 "Anglican"
* #130000508 "Apostle"
* #8 "Assembly of God"
* #14 "Bahai"
* #11 "Baptist"
* #16 "Buddist"
* #320001619 "Christian Greek Orthodox"
* #140000030 "Christian Mission Fellowship"
* #150001002 "Christian Outreach Centre"
* #990000105 "Christian Revival Crusade"
* #130000509 "Church of Christ"
* #6 "Church of Nazarene"
* #320000333 "Church of the Poor"
* #2 "Congregational Christian Church"
* #990000106 "Faith Ministry"
* #150001003 "Gospel"
* #15 "Hindu"
* #12 "Jehovah's Witness"
* #4 "Latter Day Saints"
* #1 "Methodist"
* #17 "Muslim"
* #120001106 "New Life"
* #120001105 "New Methodist"
* #13 "Other"
* #990000107 "Outreach"
* #140000427 "Penticost"
* #10 "Protestant"
* #3 "Roman Catholic"
* #320000332 "Salvation Army"
* #5 "Seventh Day Adventist"
* #320000331 "Sikh"
* #7 "Unknown"