"""The book's line behind each pass of the word classes (Harf376, Isnad376, Dabt376, Rasm376, Shakl376): the pass → [book:line, the words that stand there]."""

BOOK = {
    "Harf376": {
        "in-illa": ["mufassal:2524", "وإن بمنزلة ما في نفي الحال"],
        "in-noun": ["awdah:1310", "فتنصب المبتدأ ويسمى اسمها"],
        "in-verb": ["ajurrumiyya:54", "والجوازم ثمانية عشر"],
        "an-noun": ["awdah:1310", "فتنصب المبتدأ ويسمى اسمها"],
        "an-verb": ["ajurrumiyya:52", "فالنواصب عشرة"],
        "lakin": ["mufassal:2457", "هي للإستدراك"],
        "kalla": ["mufassal:2751", "هو ردع وزجر"],
        "ala": ["mufassal:2530", "وهي ها وألا وأما"],
        "lima": ["mughni:3336", "ويجب حذف ألف ما الاستفهامية إذا جرت"],
        "man-verb": ["awdah:601", "فإنها تكون للعالم"],
        "man-head": ["awdah:601", "فإنها تكون للعالم"],
        "man-jarr": ["mufassal:2314", "من وإلى وحتى وفي والباء واللام"],
        "min-an": ["mufassal:2314", "من وإلى وحتى وفي والباء واللام"],
        "umm": ["mufassal:881", "الكنية"],
    },
    "Isnad376": {
        "chain": ["ajurrumiyya:64", "الاسم المرفوع المذكور قبله فعله"],
        "an": ["mufassal:2314", "على وعن والكاف"],
        "ibn": ["mufassal:302", "فإن وقعا أتبعت حركة الأول حركة الثاني"],
    },
    "Dabt376": {
        "nasb": ["ajurrumiyya:52", "فالنواصب عشرة"],
        "waw": ["ajurrumiyya:52", "فالنواصب عشرة"],
        "an-fil": ["awdah:1508", "يجب في اسمها كونه مضمرا محذوفا"],
        "tajrid": ["ajurrumiyya:51", "وهو مرفوع أبدا حتى يدخل عليه ناصب أو جازم"],
        "ghayr": ["mufassal:633", "لازمة للإضافة"],
        "idafa": ["mumti:2796", "التنوين لا يمكن اجتماعه مع الإضافة"],
        "basmala": ["mufassal:2339", "مع الباء في بسم الله"],
        "wallah": ["mufassal:2347", "وواو القسم مبدلة عن الباء"],
        "ibn": ["ajurrumiyya:83", "أنا قائم"],
        "farq": ["mufassal:230", "لا رجل أفضل منك"],
        "rawa": ["khasais:1194", "الألف لا يكون ما قبلها إلا مفتوحا"],
        "umm": ["ajurrumiyya:64", "الاسم المرفوع المذكور قبله فعله"],
    },
    "Rasm376": {
        "alif": ["khasais:1194", "الألف لا يكون ما قبلها إلا مفتوحا"],
    },
    "Shakl376": {
        "alif": ["khasais:1194", "الألف لا يكون ما قبلها إلا مفتوحا"],
    },
}
