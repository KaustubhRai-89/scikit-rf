import unittest

import skrf as rf


class HomoDictTest(unittest.TestCase):
    """ """

    def setUp(self):
        with self.assertWarns(FutureWarning):
            self.h = rf.util.HomoDict({"a": "asdf", "b": "ZZZZ"})

    def test_get_item(self):
        self.assertEqual(self.h["a"], "asdf")

    def test_call(self):
        with self.assertWarns(FutureWarning):
            self.assertEqual(self.h.upper()["a"], "ASDF")

    def test_boolean_mask(self):
        with self.assertWarns(FutureWarning):
            match_key = [key for key in self.h.keys() if self.h[key].startswith("a")]
            self.assertEqual(self.h[match_key], "asdf")


class HomoListTest(unittest.TestCase):
    """ """

    def setUp(self):
        with self.assertWarns(FutureWarning):
            self.h = rf.util.HomoList(["asdf", "ZZZZ"])

    def test_get_item(self):
        self.assertEqual(self.h[0], "asdf")

    def test_call(self):
        with self.assertWarns(FutureWarning):
            self.assertEqual(self.h.upper()[0], "ASDF")

    def test_boolean_mask(self):
        with self.assertWarns(FutureWarning):
            match_idx = [idx for idx in range(len(self.h)) if self.h.startswith("a")]
            self.assertEqual(self.h[match_idx], "asdf")


def test_unique_name_duplicate_of_first_item():
    assert rf.util.unique_name('a', ['a', 'b']) == 'a_01'
    assert rf.util.unique_name('a', ['a', 'a'], exclude=1) == 'a_01'
    assert rf.util.unique_name('a_01', ['a_01']) == 'a_02'
    assert rf.util.unique_name('a', ['a', 'b'], exclude=0) == 'a'
