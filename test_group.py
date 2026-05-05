#we can import the groupping markers using pytest.init 
import pytest

@pytest.mark.positive
def test_line1(apply):
    print('python is function oriented language')

@pytest.mark.positive
def test_line2(apply):
    print('python is object oriented language')

@pytest.mark.positive
def test_line3(apply):
    print('python used pytest framework')

@pytest.mark.positive
def test_line4(apply):
    print('python have strong community support')

@pytest.mark.positive
@pytest.mark.common
def test_line5(apply):
    print('just for testing')

@pytest.mark.positive
def test_line6(apply):
    print('python have cross-platform functionality')

@pytest.mark.positive
def test_line7(apply):
    print('python is open source and free')

@pytest.mark.Negative
@pytest.mark.common
def test_line8(apply):
    print('just for testing')

@pytest.mark.Negative
def test_line9(apply):
    print('python have slow execution speed')

@pytest.mark.Negative
def test_line10(apply):
    print('python is not useful for mobile deveopment')

@pytest.mark.Negative
def test_line11(apply):
    print('python have Database interactions can be slower')

@pytest.mark.Negative
def test_line12(apply):
    print('python uses more memory compared to low‑level languages.')

@pytest.mark.Negative
def test_line13(apply):
    print('python limits true multi‑threading for CPU‑bound tasks.')

@pytest.mark.Negative
def test_line14(apply):
    print('pythons dynamic typing can cause errors during runtime')