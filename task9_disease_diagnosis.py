print("welcome to Jeshi Hospital")

name = input("enter patient name:")
gender = input("enter gender:")
age = input("enter age:")
residence = input("enter place of racidence:")


symptom1 = input("enter symptom 1:").strip().lower()
symptom2 = input("enter symptom 2:").strip().lower()

  #define symptom paie to diagnosis mapping
diagnosis_map = {
    ("fever","headache"):"malaria",
    ("fever","caugh"):"pneumonia",
    ("cough","chest pain"):"pneumonia",
    ("frequent urination","thirst"):"diabetes",
    ("fever","abdominal pain"):"typhoid",
    ("headache","vomiting"):"typhoid"
}
  #normalize symptoms to ensure ordeer doesnt matter by sorting tuple
symptoms = tuple(sorted([symptom1,symptom2]))

  #match
diagnosis = diagnosis_map.get(symptoms)
if diagnosis is None:
    diagnosis = "unrecognized symptom combination"

    #display 
print("\n-----PATIENT DIAGNOSIS----")
print(f"name:{name}")
print(f"gender:{gender}")
print(f"age:{age}")
print(f"residence:{residence}")
print(f"symptoms entered:{symptom1},{symptom2}")
print(f"diagnosis:{diagnosis}")


