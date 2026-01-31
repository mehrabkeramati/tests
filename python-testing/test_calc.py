import unittest
import calc

class TestCalc(unittest.TestCase):
    
    def test_add(self):
        self.assertEqual(calc.Add(10,5),15)
        self.assertEqual(calc.Add(-5,10),5)
        self.assertEqual(calc.Add(-1,-1),-2)
        
        
    def test_subtract(self):
        self.assertEqual(calc.Subtract(1,-1),2)
        self.assertEqual(calc.Subtract(-1,-1),0)
        self.assertEqual(calc.Subtract(10,5),5)
        
    
    def test_multiply(self):
        self.assertEqual(calc.Multiply(0,5),0)
        self.assertEqual(calc.Multiply(1,-5),-5)
        self.assertEqual(calc.Multiply(-2,-5),10)  
        
    def test_divide(self):
        self.assertEqual(calc.Divide(10,-5),-2)
        self.assertEqual(calc.Divide(10,5),2)
        self.assertEqual(calc.Divide(-1,-1),1)
        #self.assertRaises(ValueError,calc.Divide,10,0) #to check the valueError, like this
        
        with self.assertRaises(ValueError):  #or like this!
            calc.Divide(10,0)     
        
        
if __name__ == '__main__': #so we dont have to write long lines in cmd
    unittest.main()