ValueSet: FijiDCMModalityVS
Id: fiji-dcm-modality-vs
Title: "Dicom Modality Value Set"
Description: """
Imaging acquisition modalities based on DICOM CID 29.
"""
* ^status = #active
* ^experimental = false
* ^version = "2026-12-04"


* include codes from system $DCM
// TODO:  create a subset of codes used in the Fiji imaging environment