import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scheduler.models import Process
from scheduler.fifo import run_fifo
from scheduler.lifo import run_lifo
from scheduler.round_robin import run_round_robin
from scheduler.file_io import read_processes_from_file

class TestSchedulers(unittest.TestCase):

    def setUp(self):
        self.procs = [
            Process("P1", 0, 10),
            Process("P2", 2, 5)
        ]

    def test_fifo(self):
        res = run_fifo(self.procs)
        self.assertEqual(len(res.processes), 2)
        p1 = next(p for p in res.processes if p.name == "P1")
        p2 = next(p for p in res.processes if p.name == "P2")
        
        self.assertEqual(p1.tf, 10)
        self.assertEqual(p1.T, 10)
        self.assertEqual(p1.E, 0) 
        self.assertAlmostEqual(p1.I, 1.0) 
        self.assertEqual(p2.tf, 15)
        self.assertEqual(p2.T, 13) 
        self.assertEqual(p2.E, 8) 
        self.assertAlmostEqual(p2.I, 5/13)

    def test_lifo(self):
        res = run_lifo(self.procs)
        self.assertEqual(len(res.processes), 2)
        p1 = next(p for p in res.processes if p.name == "P1")
        p2 = next(p for p in res.processes if p.name == "P2")
        self.assertEqual(p1.tf, 10)
        self.assertEqual(p2.tf, 15)

    def test_round_robin(self):
        res = run_round_robin(self.procs, quantum=4)
        p1 = next(p for p in res.processes if p.name == "P1")
        p2 = next(p for p in res.processes if p.name == "P2")
        self.assertEqual(p2.tf, 13)
        self.assertEqual(p1.tf, 15)

    def test_data_csv_read(self):
        csv_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data.csv'))
        procs = read_processes_from_file(csv_path)
        self.assertEqual(len(procs), 39)

if __name__ == '__main__':
    unittest.main()
