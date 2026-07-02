from smartphone import Smartphone

catalog = [
    Smartphone("Tecno", "ADS-98", "+79998885665"),
    Smartphone("Samsung", "KT-000", "+79098985544"),
    Smartphone("LG", "PO-555", "+75552221313"),
	Smartphone("HY", "II-2", "+70124563258"),
	Smartphone("PL-1", "EE-2", "+71234568596")
]

for Smartphone in catalog:
	print(f"{Smartphone.marka} - {Smartphone.model}. {Smartphone.number}")