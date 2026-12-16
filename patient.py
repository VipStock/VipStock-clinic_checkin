# Author: Elizabeth Stockbauer
# Patient: stores the information for one patient.


class Patient:

    def __init__(self, patient_id, name, age, reason):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.reason = reason

    def __str__(self):
        return f"{self.patient_id} | {self.name} | Age {self.age} | {self.reason}"
