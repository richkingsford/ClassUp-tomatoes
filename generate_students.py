import json, random

random.seed(42)

with open("classes.json", "r", encoding="utf-8-sig") as f:
    classes = json.load(f)

first_names = [
    "Emma","Liam","Olivia","Noah","Ava","Ethan","Sophia","Mason","Isabella","James",
    "Mia","Logan","Charlotte","Lucas","Amelia","Alexander","Harper","Benjamin","Evelyn","Daniel",
    "Abigail","Henry","Emily","Sebastian","Ella","Jack","Scarlett","Aiden","Grace","Owen",
    "Chloe","Samuel","Zoey","Ryan","Lily","Nathan","Hannah","Caleb","Nora","Dylan",
    "Riley","Luke","Stella","Gabriel","Penelope","Anthony","Layla","Isaac","Ellie","Jayden",
    "Aria","Mateo","Hazel","Leo","Aurora","Lincoln","Savannah","Jaxon","Audrey","Asher",
    "Brooklyn","Christopher","Bella","Josiah","Claire","Andrew","Skylar","Thomas","Lucy","Joshua",
    "Paisley","Ezra","Everly","Adrian","Anna","Cooper","Caroline","Miles","Genesis","Eli",
    "Naomi","Landon","Elena","Jose","Maya","Wesley","Willow","Ezekiel","Madelyn","Carson",
    "Kinsley","Maverick","Aaliyah","Dominic","Ariana","Kai","Allison","Micah","Hailey","Nolan"
]
last_names = [
    "Smith","Johnson","Williams","Brown","Jones","Garcia","Miller","Davis","Rodriguez","Martinez",
    "Hernandez","Lopez","Gonzalez","Wilson","Anderson","Thomas","Taylor","Moore","Jackson","Martin",
    "Lee","Perez","Thompson","White","Harris","Sanchez","Clark","Ramirez","Lewis","Robinson",
    "Walker","Young","Allen","King","Wright","Scott","Torres","Nguyen","Hill","Flores",
    "Green","Adams","Nelson","Baker","Hall","Rivera","Campbell","Mitchell","Carter","Roberts",
    "Phillips","Evans","Turner","Diaz","Parker","Cruz","Edwards","Collins","Reyes","Stewart",
    "Morris","Morales","Murphy","Cook","Rogers","Gutierrez","Ortiz","Morgan","Cooper","Peterson",
    "Bailey","Reed","Kelly","Howard","Ramos","Kim","Cox","Ward","Richardson","Watson",
    "Brooks","Chavez","Wood","James","Bennett","Gray","Mendoza","Ruiz","Hughes","Price",
    "Alvarez","Castillo","Sanders","Patel","Myers","Long","Ross","Foster","Jimenez","Powell"
]
grades = ["Freshman","Sophomore","Junior","Senior"]
grade_weights = [0.25, 0.25, 0.25, 0.25]

section_ids = [c["id"] for c in classes]
section_lookup = {c["id"]: c for c in classes}

students = []
for i in range(1, 1051):
    grade = random.choices(grades, weights=grade_weights, k=1)[0]
    first = random.choice(first_names)
    last = random.choice(last_names)
    gpa = round(random.triangular(1.5, 4.0, 3.2), 2)

    # Each student takes 6-8 sections
    num_sections = random.randint(6, 8)
    # Bias toward higher popularity courses
    weights = [section_lookup[sid]["coursePopularity"] ** 2 for sid in section_ids]
    chosen = set()
    attempts = 0
    while len(chosen) < num_sections and attempts < 50:
        pick = random.choices(section_ids, weights=weights, k=1)[0]
        chosen.add(pick)
        attempts += 1

    students.append({
        "id": i,
        "firstName": first,
        "lastName": last,
        "grade": grade,
        "gpa": gpa,
        "enrolledSections": sorted(chosen)
    })

with open("students.json", "w") as f:
    json.dump(students, f, indent=2)

print(f"Generated {len(students)} students")
