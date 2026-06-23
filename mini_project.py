student = {
    "name":"M Achyuth",
    "age":20,
    "DOB":25/6/2006,
    "DOJ":"28-04-2026",
    "role":"intern",
    "Batch_type" : "summer",
    "cgp":8.0,
    "location":"Bangalore",
    "amount":50000,
   # "skills":["python","html","css","ai","python"]
}
print(student["amount"])
print(student["role"][-2:])
print(student.update({'skills': {'Python', 'SQL', 'Git','Python', 'AI','Git'}}))
print(student.update({
    ('Intern_ID','Roll_No'): ['26AIPYH1092', '238X1A0580']

}))