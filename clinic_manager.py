# Author: Elizabeth Stockbauer
# ClinicManager: connects the registry (hash table), waiting room (queue),
# action history (stack), and sorting. The GUI only talks to this class.

from patient import Patient
from patient_registry import PatientRegistry
from waiting_room import WaitingRoom
from action_history import ActionHistory
from sort_utils import selection_sort
from validators import validate_id, validate_name, validate_age, validate_reason


class ClinicManager:
    """Coordinates the registry, waiting room, and undo history."""

    def __init__(self):
        self.registry = PatientRegistry()
        self.waiting_room = WaitingRoom()
        self.history = ActionHistory()

    def check_in(self, id_text, name_text, age_text, reason_text):
        # Validate first. Bad input raises ValueError before anything changes.
        patient_id = validate_id(id_text)
        name = validate_name(name_text)
        age = validate_age(age_text)
        reason = validate_reason(reason_text)

        if self.registry.contains(patient_id):
            raise ValueError("That patient ID is already registered.")

        patient = Patient(patient_id, name, age, reason)
        self.registry.add_patient(patient)
        self.waiting_room.enqueue(patient)
        self.history.push(("check_in", patient))
        return patient

    def call_next(self):
        if self.waiting_room.is_empty():
            raise ValueError("No patients are waiting.")
        patient = self.waiting_room.dequeue()
        self.history.push(("call_next", patient))
        return patient

    def undo_last_action(self):
        if self.history.is_empty():
            raise ValueError("Nothing to undo.")
        action, patient = self.history.pop()

        if action == "check_in":
            self.waiting_room.remove_last()
            self.registry.remove(patient.patient_id)
        elif action == "call_next":
            self.waiting_room.add_to_front(patient)
        return action, patient

    def look_up(self, id_text):
        patient_id = validate_id(id_text)
        return self.registry.find(patient_id)

    def get_waiting_list(self, sort_by="Arrival order"):
        """Returns the waiting patients. Sorting only affects this copy;
        the real queue order never changes."""
        patients = self.waiting_room.to_list()
        if sort_by == "Name":
            return selection_sort(patients, lambda p: p.name.lower())
        if sort_by == "Age":
            return selection_sort(patients, lambda p: p.age)
        if sort_by == "ID":
            return selection_sort(patients, lambda p: p.patient_id)
        return patients 
