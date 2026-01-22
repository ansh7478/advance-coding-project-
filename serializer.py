import pickle

def save_student_object(student, filename="student_object.pkl"):
    with open(filename, "wb") as file:
        pickle.dump(student, file)
