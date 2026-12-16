# Author: Elizabeth Stockbauer
# Data structure #1: hash table (Python dict) mapping patient ID to Patient.


class PatientRegistry:
    # Hash table (dict) mapping patient ID to Patient.

    def __init__(self):
        self.records = {}

    def add_patient(self, patient):
        # Returns True if added, False if the ID already exists.
        if patient.patient_id in self.records:
            return False
        self.records[patient.patient_id] = patient
        return True

    def find(self, patient_id):
        # Returns the Patient, or None if not found.
        return self.records.get(patient_id)

    def contains(self, patient_id):
        return patient_id in self.records

    def remove(self, patient_id):
        # Returns True if removed, False if the ID wasn't there.
        if patient_id in self.records:
            del self.records[patient_id]
            return True
        return False

    def get_length(self):
        return len(self.records)
