#testing
#unittest,pytest
#test design principles,1.test one thing at a time,2. use  meaningful names,3. repeatability,4. self-validating tests,5. timely tests
#python -m unittest(module) discover -s(start) filename
#-v gives desciption of the test syntax -v verbose mode
#it should start wiht test_ example     
#example of a test case
import unittest

import pytest
from sympy import python
class TestStringMethods(unittest.TestCase):
    def test_upper(self):
        self.assertEqual('foo'.upper(), 'FOO')

    def test_isupper(self):
        self.assertTrue('FOO'.isupper())
        self.assertFalse('Foo'.isupper())

    def test_split(self):
        s = 'hello world'
        self.assertEqual(s.split(), ['hello', 'world'])
        # check that s.split fails when the separator is not a string
        with self.assertRaises(TypeError):
            s.split(2)

#test suites combination of test cases and testing modules at once
#example of a test suite
def suite():
    suite = unittest.TestSuite()
    suite.addTest(TestStringMethods('test_upper'))
    suite.addTest(TestStringMethods('test_isupper'))
    suite.addTest(TestStringMethods('test_split'))
    return suite
if __name__ == '__main__':
    runner=unittest.TextTestRunner()
    runner.run(suite())
#python -m unittest test_suite.py 


#unittest fixtures=reuse the testing data,setup and teardown methods
#setup method is called before each test case and teardown method is called after each test case
#teardown method is used to clean up any resources used in the test case,untested one 
class TestStringMethods(unittest.TestCase):
    def setUp(self):
        # setup code here
        self.test_string = 'hello world'

    def tearDown(self):
        # teardown code here
        pass

    def test_upper(self):
        self.assertEqual(self.test_string.upper(), 'HELLO WORLD')

    def test_isupper(self):
        self.assertFalse(self.test_string.isupper())
        self.assertTrue('HELLO'.isupper())

    def test_split(self):
        self.assertEqual(self.test_string.split(), ['hello', 'world'])


#mock objects=used to simulate the behavior of real objects in a controlled way,used to isolate the code being tested from its dependencies,allowing you to test the code in isolation and control the behavior of the dependencies
#such as database connections, web services,email,current time or other external systems,which can be difficult to set up and control in a test environment
#unittest.mock module provides a way to create mock objects and configure their behavior,allowing you to test the code that interacts with these dependencies without actually invoking them
from unittest.mock import patch
@patch('module_name.ClassName')
def test_method(mock_class):
    # configure the mock object
    mock_instance = mock_class.return_value
    mock_instance.method_name.return_value = 'mocked value'

    # call the method being tested
    result = function_being_tested()

    # assert that the method was called with the expected arguments
    mock_instance.method_name.assert_called_once_with(expected_arg1, expected_arg2)

    # assert that the result is as expected
    assert result == 'expected value'
#test automation=process of automating the execution of tests and the comparison of actual results with expected results,which can help to improve the efficiency and effectiveness of the testing process,reduce the time and effort required for manual testing, and increase the coverage and reliability of the tests


#pytest=popular testing framework for python,provides a simple and easy-to-use syntax for writing tests,as well as a rich set of features for test discovery,fixtures,parameterization, and reporting
#more flexible and powerful than unittest,allows you to write tests in a more concise and expressive way,with less boilerplate code and more advanced features such as fixtures,parameterization, and plugins
#python -m pip install pytest
#will not use assert built in ,only using assert command,pytest will automatically discover and run all the test cases in the specified directory or file, and generate a report of the test results

#test discovery=process of automatically finding and running test cases in a codebase,which can help to improve the efficiency and effectiveness of the testing process,reduce the time and effort required for manual testing, and increase the coverage and reliability of the tests
#file name test_*.py or *_test.py, test class name Test*, test method name test_*
#only pytest is used to run all pytest test cases in a directory or file,unittest requires a test suite to be created and run explicitly
#one file pytest -v tests/test_student.py 
#one test pytest -v tests/test_student.py::test_student_name 
#one specific test class pytest -v tests/test_student.py::TestStudent::test_student_name


#pytest fixtures=used to provide a fixed baseline upon which tests can reliably and repeatedly execute,allowing you to set up and tear down test data or resources in a consistent and reusable way,which can help to improve the efficiency and effectiveness of the testing process,reduce the time and effort required for manual testing, and increase the coverage and reliability of the tests
#decorated with @pytest.fixture,can be used to provide test data or resources to multiple test cases,allowing you to avoid duplicating setup and teardown code in each test case,which can help to improve the maintainability and readability of the tests


#pytest parameterization=used to run the same test case with different input values or configurations,allowing you to test a wider range of scenarios and edge cases without duplicating code,which can help to improve the efficiency and effectiveness of the testing process,reduce the time and effort required for manual testing, and increase the coverage and reliability of the tests
@pytest.mark.parametrize("input,expected", [(1, 2), (2, 3), (3, 4)])
def test_increment(input, expected):
    assert increment(input) == expected
#marker slow,parameterized,smoke
#markers=used to categorize or label test cases based on their characteristics or requirements,allowing you to selectively run or skip tests based on their markers,which can help to improve the efficiency and effectiveness of the testing process,reduce the time and effort required for manual testing, and increase the coverage and reliability of the tests
#custom markers can be defined using the @pytest.mark decorator,which can be used to mark

#smoke is a type of marker that is used to indicate that a test case is a smoke test,which is a type of test that is designed to quickly verify that the basic functionality of a system or application is working as expected,without performing a full regression test
#smoke if labeled to 2 in 10 ,only 2 will be executed,pytest -m smoke
#slow is a type of marker that is used to indicate that a test case is a slow test,which is a type of test that takes a long time to execute and may require significant resources or setup,pytest -m slow
#if slow is labeled to 2 in 10 ,only 2 will be executed,pytest -m slow

# separate file pytest.ini is used to define custom markers and their descriptions,which can help to improve the maintainability and readability of the tests,as well as provide documentation for other developers who may be working on the same codebase
# [pytest]
# markers =
#     smoke: a smoke test
#     slow: a slow test
#     integration: an integration test
#     skip: a test that should be skipped