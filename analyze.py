import json

with open('classes.json', 'r', encoding='utf-8-sig') as f:
    data = json.load(f)

num_classes = len(data)
print(f"Number of classes: {num_classes}")

# Calculate averages
total_course_pop = sum(cls['coursePopularity'] for cls in data)
total_teacher_pop = sum(cls['teacherPopularity'] for cls in data)
avg_course_pop = total_course_pop / num_classes
avg_teacher_pop = total_teacher_pop / num_classes

print(f"Average course popularity: {avg_course_pop:.2f}")
print(f"Average teacher popularity: {avg_teacher_pop:.2f}")

# Count by type
from collections import Counter
types = Counter(cls['type'] for cls in data)
print("Classes by type:")
for typ, count in types.items():
    print(f"  {typ}: {count}")

# Total enrolled
total_enrolled = sum(cls['enrolled'] for cls in data)
print(f"Total enrolled students: {total_enrolled}")

# File size
import os
size = os.path.getsize('classes.json')
print(f"File size: {size} bytes")