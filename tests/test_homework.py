import os
import sqlite3
import subprocess

import pytest

import homework
from homework import *


# bug report 1
def test_r1_square():
    assert square(5) == 25


# bug report 2
def test_r2_is_eligible():
    assert is_eligible(18) is True


# bug report 3
def test_r3_calculate_average_empty_list():
    assert calculate_average([]) == 0


# bug report 4
def test_r4_remove_duplicates():
    assert remove_duplicates([3, 1, 1, 2]) == [3, 1, 2]


# bug report 5
def test_r5_binary_search_single_element():
    assert binary_search([5], 5) == 0
