import unittest
from employee import Employee
from unittest.mock import patch #as a decorater or contaxt manager

class TestEmployee(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        print('setupClass')
        
    @classmethod
    def tearDownClass(cls):
        print('teardownClass')
    
    
    def setUp(self): #so we dont repeat creating emp1 and emp2 each time
        self.emp_1 = Employee('Corey','Schafer',50000)
        self.emp_2 = Employee('Sue','Smith',60000)
    def tearDown(self):
        pass
    
    
    
    def test_email(self):
        #self.self.emp_1 = Employee('Corey','Schafer',50000)
        #self.emp_2 = Employee('Sue','Smith',60000)
        
        self.assertEqual(self.emp_1.email,'Corey.Schafer@email.com')
        self.assertEqual(self.emp_2.email,'Sue.Smith@email.com')
        
        self.emp_1.first = 'John'
        self.emp_2.first = 'Jane'
        
        self.assertEqual(self.emp_1.email,'John.Schafer@email.com')
        self.assertEqual(self.emp_2.email,'Jane.Smith@email.com')
        
    def test_fullname(self):
        #self.self.emp_1 = Employee('Corey','Schafer',50000)
        #self.emp_2 = Employee('Sue','Smith',60000)
        
        self.assertEqual(self.emp_1.fullname, 'Corey Schafer')
        self.assertEqual(self.emp_2.fullname,'Sue Smith')
        
        self.emp_1.first = 'John'
        self.emp_2.first = 'Jane'
        
        self.assertEqual(self.emp_1.fullname, 'John Schafer')
        self.assertEqual(self.emp_2.fullname,'Jane Smith')
        
    def test_apply_raise(self):
        #self.emp_1 = Employee('Corey','Schafer',50000)
        #self.emp_2 = Employee('Sue','Smith',60000)
        
        self.emp_1.apply_raise()
        self.emp_2.apply_raise()
        
        self.assertEqual(self.emp_1.pay,52500)
        self.assertEqual(self.emp_2.pay,63000)
        
        
    def test_monthy_schedule(self):
        with patch('employee.requests.get') as mocked_get:
            mocked_get.return_value.ok = True
            mocked_get.return_value.text = 'Success'
            
            schedule = self.emp_1.monthly_schedule('May')
            mocked_get.assert_called_with('http://company.com/Schafer/May')
            self.assertEqual(schedule, 'Success')
        
if __name__ == '__main__':
    unittest.main()