# test: common/test_result.py
#    2026/12/1
#    Author: Peixun Long
#    Computing Center, Institute of High Energy Physics, CAS

import unittest as UT
from pyquantumkit.result import *
from .common import is_exception

class Test_result(UT.TestCase):
    def test_total_shots(self):
        cases = [
            ( {'000111101100': 261, '000111111010': 259, '010011111010': 252, '010011101100': 252},
               1024 ),
            ( [({'qnum1': 44, 'qnum2': 7}, 261), ({'qnum1': 58, 'qnum2': 7}, 259),
               ({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 19}, 252)],
               1024 ),
            ({}, 0),
            ([], 0),
            ("abc", ValueError),
        ]
        for case in cases:
            with self.subTest(case):
                input = case[0]
                expect = case[1]
                if is_exception(expect):
                    self.assertRaises(expect, total_shots, input)
                else:
                    output = total_shots(input)
                    self.assertEqual(output, expect)

    def test_reverse_endianness(self):
        cases = [
            ( {'000111101100': 261, '000111111010': 259, '010011111010': 252, '010011101100': 252} ,
              {'001101111000': 261, '010111111000': 259, '010111110010': 252, '001101110010': 252} ),
            ( [('000111101100', 261), ('000111111010', 259), ('010011101100', 252), ('010011111010', 252)] ,
              [('001101111000', 261), ('010111111000', 259), ('001101110010', 252), ('010111110010', 252)] ,
             ),
            ( [({'qnum1': 44, 'qnum2': 7}, 261), ({'qnum1': 58, 'qnum2': 7}, 259),
               ({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 19}, 252)],
               ValueError ),
            ({}, {}),
            ([], []),
            ("abc", ValueError),
        ]
        for case in cases:
            with self.subTest(case):
                input = case[0]
                expect = case[1]
                if is_exception(expect):
                    self.assertRaises(expect, reverse_endianness, input)
                else:
                    output = reverse_endianness(input)
                    self.assertEqual(output, expect)

    def test_sort_by_frequency(self):
        cases = [
            ( {'010011101100': 252, '000111111010': 259, '010011111010': 252, '000111101100': 261} ,
              [('000111101100', 261), ('000111111010', 259), ('010011101100', 252), ('010011111010', 252)]
            ),
            ( [({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 7}, 261),
               ({'qnum1': 58, 'qnum2': 7}, 259), ({'qnum1': 44, 'qnum2': 19}, 252)] ,
              [({'qnum1': 44, 'qnum2': 7}, 261), ({'qnum1': 58, 'qnum2': 7}, 259),
               ({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 19}, 252)]
            ),
            ({}, []),
            ("abc", ValueError)
        ]
        for case in cases:
            with self.subTest(case):
                input = case[0]
                expect = case[1]
                if is_exception(expect):
                    self.assertRaises(expect, sort_by_frequency, input)
                else:
                    output = sort_by_frequency(input)
                    self.assertEqual(output, expect)
        with self.subTest("test inplace=True"):
            input =  [({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 7}, 261),
                      ({'qnum1': 58, 'qnum2': 7}, 259), ({'qnum1': 44, 'qnum2': 19}, 252)]
            input_backup = copy.deepcopy(input)
            sort_by_frequency(input, True)
            self.assertNotEqual(input, input_backup)
        with self.subTest("test inplace=False"):
            input =  [({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 7}, 261),
                      ({'qnum1': 58, 'qnum2': 7}, 259), ({'qnum1': 44, 'qnum2': 19}, 252)]
            input_backup = copy.deepcopy(input)
            sort_by_frequency(input, False)
            self.assertEqual(input, input_backup)


    def test_highlight_top_k_frequency(self):
        cases = [
            ( {'101001': 205, '111011': 177, '100001': 11, '111001': 211, '001011': 20, '111111': 15, '101010': 15, '101111': 18,
               '011001': 21, '101011': 186, '100111': 1, '101101': 18, '111000': 13, '011011': 10, '111101': 20, '101000': 14,
               '110011': 3, '110010': 1, '010001': 4, '100000': 1, '001001': 20, '101100': 4, '011000': 3, '111010': 9,
               '100011': 4, '110001': 6, '111100': 2, '110111': 1, '011010': 2, '011111': 3, '001000': 1, '001101': 1,
               '111110': 1, '001010': 1, '001111': 1, '011101': 1} , 4,
               [('111001', 211), ('101001', 205), ('101011', 186), ('111011', 177), ("others", 245)]
            ),
             ( [({'qnum1': 1, 'qnum2': 5}, 205), ({'qnum1': 3, 'qnum2': 7}, 177), ({'qnum1': 1, 'qnum2': 4}, 11),
                ({'qnum1': 1, 'qnum2': 7}, 211), ({'qnum1': 3, 'qnum2': 1}, 20), ({'qnum1': 7, 'qnum2': 7}, 15),
                ({'qnum1': 2, 'qnum2': 5}, 15), ({'qnum1': 7, 'qnum2': 5}, 18), ({'qnum1': 1, 'qnum2': 3}, 21),
                ({'qnum1': 3, 'qnum2': 5}, 186), ({'qnum1': 7, 'qnum2': 4}, 1), ({'qnum1': 5, 'qnum2': 5}, 18),
                ({'qnum1': 0, 'qnum2': 7}, 13), ({'qnum1': 3, 'qnum2': 3}, 10), ({'qnum1': 5, 'qnum2': 7}, 20),
                ({'qnum1': 0, 'qnum2': 5}, 14), ({'qnum1': 3, 'qnum2': 6}, 3), ({'qnum1': 2, 'qnum2': 6}, 1),
                ({'qnum1': 1, 'qnum2': 2}, 4), ({'qnum1': 0, 'qnum2': 4}, 1), ({'qnum1': 1, 'qnum2': 1}, 20),
                ({'qnum1': 4, 'qnum2': 5}, 4), ({'qnum1': 0, 'qnum2': 3}, 3), ({'qnum1': 2, 'qnum2': 7}, 9),
                ({'qnum1': 3, 'qnum2': 4}, 4), ({'qnum1': 1, 'qnum2': 6}, 6), ({'qnum1': 4, 'qnum2': 7}, 2),
                ({'qnum1': 7, 'qnum2': 6}, 1), ({'qnum1': 2, 'qnum2': 3}, 2), ({'qnum1': 7, 'qnum2': 3}, 3),
                ({'qnum1': 0, 'qnum2': 1}, 1), ({'qnum1': 5, 'qnum2': 1}, 1), ({'qnum1': 6, 'qnum2': 7}, 1),
                ({'qnum1': 2, 'qnum2': 1}, 1), ({'qnum1': 7, 'qnum2': 1}, 1), ({'qnum1': 5, 'qnum2': 3}, 1)], 4, 
                [({'qnum1': 1, 'qnum2': 7}, 211), ({'qnum1': 1, 'qnum2': 5}, 205), ({'qnum1': 3, 'qnum2': 5}, 186),
                 ({'qnum1': 3, 'qnum2': 7}, 177), ("others", 245)]
            ),
            ( {'010011101100': 252, '000111111010': 259, '010011111010': 252, '000111101100': 261} , 4,
              [('000111101100', 261), ('000111111010', 259), ('010011101100', 252), ('010011111010', 252)]
            ),
            ( {'010011101100': 252, '000111111010': 259, '010011111010': 252, '000111101100': 261} , 7,
              [('000111101100', 261), ('000111111010', 259), ('010011101100', 252), ('010011111010', 252)]
            ),
            ( {'010011101100': 252, '000111111010': 259, '010011111010': 252, '000111101100': 261} , -1, []
            ),
            ( {}, 3, [] ),
            ( [], 0, [] ),
        ]
        for case in cases:
            with self.subTest(case):
                input = case[0]
                k = case[1]
                expect = case[2]
                if is_exception(expect):
                    self.assertRaises(expect, highlight_top_k_frequency, input, k)
                else:
                    output = highlight_top_k_frequency(input, k)
                    self.assertEqual(output, expect)
        with self.subTest("test others='REMAINDER'"):
            input = cases[0][0]
            k = 4
            expect = [('111001', 211), ('101001', 205), ('101011', 186), ('111011', 177), ("REMAINDER", 245)]
            output = highlight_top_k_frequency(input, k, "REMAINDER")
            self.assertEqual(output, expect)
        with self.subTest("test others=None"):
            input = cases[0][0]
            k = 4
            expect = [('111001', 211), ('101001', 205), ('101011', 186), ('111011', 177)]
            output = highlight_top_k_frequency(input, k, None)
            self.assertEqual(output, expect)


    def test_view_qubits(self):
        cases = [
            ({}, [], 'r', {}),
            ({}, [0, 1, 2], 'l', {}),
            ({'00' : 5, '01' : 6, '10' : 7, '11' : 8}, [], 'l', {}),
            ({'00' : 5, '01' : 6, '10' : 7, '11' : 8}, [0], 'l', {'0' : 11, '1' : 15}),
            ({'00' : 5, '01' : 6, '10' : 7, '11' : 8}, [1], 'l', {'0' : 12, '1' : 14}),
            ({'01100' : 12, '01101' : 13, '01110' : 14, '01111' : 15}, [0, 1, 4], 'l', {'010' : 26, '011' : 28}),
            ({'01100' : 12, '01101' : 13, '01110' : 14, '01111' : 15}, [0, 1, 4], 'r', {'000' : 12, '001' : 13, '010' : 14, '011' : 15}),
            ({'00' : 5, '01' : 6, '10' : 7, '11' : 8}, [1, 2], 'r', IndexError),

            ([], [], 'l', []),
            ([], [1, 2, 3], 'r', []),
            ([('000111101100', 261), ('000111111010', 259), ('010011101100', 252), ('010011111010', 252)], [], 'l', []),
            ([('000111101100', 261), ('000111111010', 259), ('010011101100', 252), ('010011111010', 252)], [0, 1], 'r',
             [('10', 511), ('00', 513)] ),
            ("abcdef", [0, 1], 'l', ValueError),
        ]
        for case in cases:
            with self.subTest(case):
                input = case[0]
                indexlist = case[1]
                protocol = case[2]
                expect = case[3]
                if is_exception(expect):
                    self.assertRaises(expect, view_qubits, input, indexlist, protocol)
                else:
                    output = view_qubits(input, indexlist, protocol)
                    if isinstance(output, list):
                        sort_by_frequency(output, True)
                        expect = sort_by_frequency(expect, False)
                    self.assertEqual(output, expect)


    def test_view_qvars(self):
        cases = [
            ( [], [], [] ),
            ( [], [0, 2, 3], []),
            ( [({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 7}, 261),
               ({'qnum1': 58, 'qnum2': 7}, 259), ({'qnum1': 44, 'qnum2': 19}, 252)], [], [] ),
            ( [({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 7}, 261),
               ({'qnum1': 58, 'qnum2': 7}, 259), ({'qnum1': 44, 'qnum2': 19}, 252)], ['qnum1'],
              [({'qnum1' : 58}, 511), ({'qnum1' : 44}, 513)] ),
            ( [({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 7}, 261),
               ({'qnum1': 58, 'qnum2': 7}, 259), ({'qnum1': 44, 'qnum2': 19}, 252)], ['qnum2'],
              [({'qnum2' : 7}, 520), ({'qnum2' : 19}, 504)] ),
        ]
        for case in cases:
            with self.subTest(case):
                input = case[0]
                qvarlist = case[1]
                expect = case[2]
                if is_exception(expect):
                    self.assertRaises(expect, view_qvars, input, qvarlist)
                else:
                    output = view_qvars(input, qvarlist)
                    sort_by_frequency(output, True)
                    expect = sort_by_frequency(expect, False)
                    self.assertEqual(output, expect)


    def test_counts_to_proportions(self):
        cases = [
            ( {}, {} ),
            ( [], [] ),
            ( {'00' : 8, '01' : 4, '10' : 4, '11' : 16}, {'00' : 0.25, '01' : 0.125, '10' : 0.125, '11' : 0.5} ),
            ( [('00', 8), ('01', 4), ('10', 4), ('11', 16)], [('00', 0.25), ('01', 0.125), ('10', 0.125), ('11', 0.5)] ),
        ]
        for case in cases:
            with self.subTest(case):
                input = case[0]
                expect = case[1]
                output = counts_to_proportions(input)
                self.assertEqual(output, expect)


    def test_proportions_to_counts(self):
        cases = [
            ( {}, 100, {} ),
            ( [], 1024, [] ),
            ( {'00' : 0.25, '01' : 0.125, '10' : 0.125, '11' : 0.5}, 32, {'00' : 8, '01' : 4, '10' : 4, '11' : 16} ),
            ( [('00', 0.25), ('01', 0.125), ('10', 0.125), ('11', 0.5)], 32, [('00', 8), ('01', 4), ('10', 4), ('11', 16)] ),
        ]
        for case in cases:
            with self.subTest(case):
                input = case[0]
                total = case[1]
                expect = case[2]
                output = proportions_to_counts(input, total)
                self.assertEqual(output, expect)

