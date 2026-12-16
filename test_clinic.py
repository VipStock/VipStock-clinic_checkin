# Author: Elizabeth Stockbauer
# Unit tests for the Clinic Check-In Manager.
# Run with:  python3 -m unittest test_clinic -v

import unittest
from patient import Patient
from patient_registry import PatientRegistry
from waiting_room import WaitingRoom
from action_history import ActionHistory
from sort_utils import selection_sort
from clinic_manager import ClinicManager
import validators


class TestValidators(unittest.TestCase):
    def test_valid_id(self):
        self.assertEqual(validators.validate_id(" 1234 "), "1234")

    def test_bad_id(self):
        with self.assertRaises(ValueError):
            validators.validate_id("12a4")
        with self.assertRaises(ValueError):
            validators.validate_id("123")

    def test_name_rules(self):
        self.assertEqual(validators.validate_name("Mary-Ann O'Neil"), "Mary-Ann O'Neil")
        with self.assertRaises(ValueError):
            validators.validate_name("")
        with self.assertRaises(ValueError):
            validators.validate_name("R2D2")

    def test_age_rules(self):
        self.assertEqual(validators.validate_age("45"), 45)
        for bad in ["abc", "-1", "121", ""]:
            with self.assertRaises(ValueError):
                validators.validate_age(bad)

    def test_reason_rules(self):
        with self.assertRaises(ValueError):
            validators.validate_reason("   ")
        with self.assertRaises(ValueError):
            validators.validate_reason("x" * 61)


class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.registry = PatientRegistry()
        self.patient = Patient("1001", "Test Person", 30, "Checkup")

    def test_add_and_find(self):
        self.assertTrue(self.registry.add_patient(self.patient))
        self.assertIs(self.registry.find("1001"), self.patient)

    def test_duplicate_rejected(self):
        self.registry.add_patient(self.patient)
        self.assertFalse(self.registry.add_patient(self.patient))

    def test_find_missing(self):
        self.assertIsNone(self.registry.find("9999"))

    def test_remove(self):
        self.registry.add_patient(self.patient)
        self.assertTrue(self.registry.remove("1001"))
        self.assertFalse(self.registry.remove("1001"))


class TestWaitingRoom(unittest.TestCase):
    def test_fifo_order(self):
        room = WaitingRoom()
        first = Patient("1001", "First", 20, "A")
        second = Patient("1002", "Second", 21, "B")
        room.enqueue(first)
        room.enqueue(second)
        self.assertIs(room.dequeue(), first)
        self.assertIs(room.dequeue(), second)

    def test_empty_dequeue(self):
        self.assertIsNone(WaitingRoom().dequeue())


class TestActionHistory(unittest.TestCase):
    def test_lifo_order(self):
        history = ActionHistory()
        history.push("one")
        history.push("two")
        self.assertEqual(history.pop(), "two")
        self.assertEqual(history.pop(), "one")
        self.assertIsNone(history.pop())


class TestSort(unittest.TestCase):
    def test_sort_by_age(self):
        patients = [Patient("1", "A", 50, "x"), Patient("2", "B", 10, "x"), Patient("3", "C", 30, "x")]
        result = selection_sort(patients, lambda p: p.age)
        self.assertEqual([p.age for p in result], [10, 30, 50])

    def test_original_not_changed(self):
        patients = [Patient("1", "A", 50, "x"), Patient("2", "B", 10, "x")]
        selection_sort(patients, lambda p: p.age)
        self.assertEqual(patients[0].age, 50)

    def test_empty_list(self):
        self.assertEqual(selection_sort([], lambda p: p.age), [])


class TestManager(unittest.TestCase):
    def setUp(self):
        self.manager = ClinicManager()

    def test_check_in(self):
        self.manager.check_in("1001", "Test One", "40", "Cough")
        self.assertEqual(self.manager.waiting_room.get_length(), 1)
        self.assertTrue(self.manager.registry.contains("1001"))

    def test_duplicate_id_rejected(self):
        self.manager.check_in("1001", "Test One", "40", "Cough")
        with self.assertRaises(ValueError):
            self.manager.check_in("1001", "Test Two", "22", "Rash")

    def test_bad_input_changes_nothing(self):
        with self.assertRaises(ValueError):
            self.manager.check_in("1001", "Test One", "abc", "Cough")
        self.assertEqual(self.manager.waiting_room.get_length(), 0)

    def test_call_next_when_empty(self):
        with self.assertRaises(ValueError):
            self.manager.call_next()

    def test_undo_check_in(self):
        self.manager.check_in("1001", "Test One", "40", "Cough")
        self.manager.undo_last_action()
        self.assertEqual(self.manager.waiting_room.get_length(), 0)
        self.assertFalse(self.manager.registry.contains("1001"))

    def test_undo_call_next_returns_to_front(self):
        self.manager.check_in("1001", "Test One", "40", "Cough")
        self.manager.check_in("1002", "Test Two", "22", "Rash")
        self.manager.call_next()
        self.manager.undo_last_action()
        self.assertEqual(self.manager.waiting_room.peek().patient_id, "1001")

    def test_undo_with_nothing(self):
        with self.assertRaises(ValueError):
            self.manager.undo_last_action()

    def test_sorted_view_keeps_queue_order(self):
        self.manager.check_in("1001", "Zed", "40", "A")
        self.manager.check_in("1002", "Amy", "22", "B")
        sorted_list = self.manager.get_waiting_list("Name")
        self.assertEqual(sorted_list[0].name, "Amy")
        self.assertEqual(self.manager.waiting_room.peek().name, "Zed")


if __name__ == "__main__":
    unittest.main()
