import pytest
from app import add, subtract, multiply, divide

def test_add():
  assert add(2,3) == 5
  assert add(-1,1) == 0
  print (" add test passed")

def test_subtarct():
  assert subtract(5,2) == 3
  assert subtarct(10,10) == 0
  print (" subtract test passed")

def test_multiply():
  assert multiply(2,3) == 6
  assert multiply(0,1) == 0
  print (" multiply test passed")

def test_divide():
  assert divide(20,4) == 5
  assert divide(10,0) == "cannot divide by zero"
  print (" divide test passed")


if __name__ == "__main__":
  test_add()
  test_subtract()
  test_multiply()
  test_divide()
  print("all test passed")
  
