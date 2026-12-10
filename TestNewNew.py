Alice = {
    "name": "Alice",        
    "age": 27,
    "grade": "A",
    "merit": 5,
    "subject taken": ["Mathematics", "Science", "Physic"],
    "mapped_grade_subjects": {
        "Math": "A",
        "Science": "B",
        "Physic": "A-"
    }
}

print(Alice["mapped_grade_subjects"] ['Math'])
print(Alice["subject taken"] [0])