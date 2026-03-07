kampus = [
    [  # Faculty
        [  # Building
            [  # Floor
                [  # Classroom
                    [  # Table
                        {"isim": "Ali", "yas": 20,"adres":"İstanbul"}, #Table 1 student 1
                        {"isim": "Ayşe", "yas": 21,"adres":"Manisa"} #Table 1 student 2
                    ],
                    [
                        {"isim": "Mehmet", "yas": 22,"adres":"İzmir"},#Table2 student 1
                        {"isim": "Elif", "yas": 20,"adres":"Adana"},#Table2 student 1
                    ]
                ]
            ]
        ]
    ]
]
for Faculty in kampus:
    for Building in Faculty:
        for Floor in Building:
            for Classroom in Floor:
                for Table in Classroom :
                    for ogrenciler in Table:
                        print(ogrenciler)

