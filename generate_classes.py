import json
import random

random.seed(17)

required_subjects = ["English", "Mathematics", "Science", "History", "Physical Education"]
elective_subjects = [
    "Art", "Music", "Computer Science", "Foreign Language", "Social Studies", "Biology",
    "Chemistry", "Physics", "Algebra", "Geometry", "Calculus", "Literature", "Writing",
    "Drama", "Economics", "Psychology", "Sociology", "Geography", "Philosophy", "Health",
    "Technology", "Engineering", "Robotics", "Photography", "Journalism", "Debate",
    "Astronomy", "Environmental Science", "Anatomy", "Statistics", "Trigonometry"
]

levels = ["I", "II", "III", "Honors", "AP"]
locations = ["Main Campus", "North Campus", "Community Center", "Local College"]
instructor_names = [
    "Mr. Johnson", "Ms. Smith", "Dr. Brown", "Mrs. Davis", "Mr. Wilson", "Ms. Garcia",
    "Dr. Lee", "Mrs. Taylor", "Mr. Anderson", "Ms. Martinez", "Dr. White", "Mrs. Harris",
    "Mr. Clark", "Ms. Lewis", "Dr. Walker", "Mrs. Hall", "Mr. Young", "Ms. King",
    "Dr. Wright", "Mrs. Lopez", "Mr. Hill", "Ms. Green", "Dr. Adams", "Mrs. Baker",
    "Mr. Nelson", "Ms. Carter", "Dr. Mitchell", "Mrs. Perez", "Mr. Roberts", "Ms. Turner",
    "Dr. Phillips", "Mrs. Campbell", "Mr. Parker", "Ms. Evans", "Dr. Edwards", "Mrs. Collins",
    "Mr. Stewart", "Ms. Sanchez", "Dr. Morris", "Mrs. Rogers", "Mr. Reed", "Ms. Cook",
    "Dr. Morgan", "Mrs. Bell", "Mr. Murphy", "Ms. Bailey", "Dr. Rivera", "Mrs. Cooper",
    "Mr. Richardson", "Ms. Cox", "TBD"
]
rooms = [str(room) for room in range(101, 141)] + ["Lab 1", "Lab 2", "Studio A", "Gym", "Media Center"]


def course_type_for_level(level):
    if level == "AP":
        return "AP"
    if level == "Honors":
        return "honors"
    return random.choice(["regular", "concurrent", "off-site"])


def stable_index(subject):
    return sum(ord(ch) for ch in subject)


def build_section(subject, level, section_number, is_required, course_id):
    seed = stable_index(subject) + len(level) * 13 + section_number * 7
    day_pattern = "A" if (seed + course_id) % 2 == 0 else "B"
    period = ((seed // 3) % 6) + 1
    class_type = course_type_for_level(level)
    location = "Main Campus" if class_type != "off-site" else random.choice(locations)
    room = random.choice(rooms) if class_type != "off-site" else random.choice(["Local College", "Community Center"])
    instructor = random.choice(instructor_names)
    max_enrolled = random.randint(22, 34)
    enrolled = random.randint(max(10, max_enrolled - 10), max_enrolled)

    return {
        "id": course_id,
        "subject": subject,
        "isRequired": is_required,
        "level": level,
        "name": f"{subject} {level}",
        "type": class_type,
        "sectionNumber": section_number,
        "sectionCode": f"{subject[:3].upper()}-{level[:2].upper()}-{section_number}",
        "meetingPattern": day_pattern,
        "period": period,
        "instructor": instructor,
        "room": room,
        "enrolled": enrolled,
        "maxEnrolled": max_enrolled,
        "coursePopularity": round(random.uniform(4.5, 9.8), 1),
        "teacherPopularity": round(random.uniform(4.0, 9.9), 1),
        "location": location,
        "description": f"{subject} at the {level.lower()} level. Meets on {day_pattern} days during period {period}."
    }


classes = []
course_id = 1

for subject in required_subjects:
    for level in levels:
        for section_number in range(1, 4):
            classes.append(build_section(subject, level, section_number, True, course_id))
            course_id += 1

two_section_electives = set(elective_subjects[: len(elective_subjects) // 2])

for subject in elective_subjects:
    section_total = 2 if subject in two_section_electives else 1
    for level in levels:
        for section_number in range(1, section_total + 1):
            classes.append(build_section(subject, level, section_number, False, course_id))
            course_id += 1

random.shuffle(classes)

for index, class_obj in enumerate(classes, start=1):
    class_obj["id"] = index

print(json.dumps(classes, indent=2, ensure_ascii=False))