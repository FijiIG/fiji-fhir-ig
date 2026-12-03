CodeSystem: FijiAdminZonesCS
Id: fiji-admin-zones
Title: "Health administrative zones in Fiji"
Description: "Health administrative zones in Fiji"

* ^experimental = false
* ^caseSensitive = true
// * ^version = "0.1.0"
* ^url = $admin-zones-cs
* ^status = #active

* #division "Division" "Division - highest level health admin zone"
* #subdivision "Subdivision" "Subdivision - health admin zone part of a Division"
* #medicalarea "MedicalArea" "Medical Area - health admin zone part of a Subdivision"
* #nursingzone "NursingZone" "Nursing Zone - health admin zone part of a Medical Area"

