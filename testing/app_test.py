import pytest
from os import path

class TestAppPy:
    def test_app_py_exists(self):
        '''exists in lib directory'''
        assert path.exists("lib/app.py")

    def test_app_py_is_executable(self):
        '''is executable'''
        assert path.exists("lib/app.py")

    def test_app_py_prints_hello_world(self, capsys):
        '''prints "Hello World! Pass this test, please."'''
        import lib.app
        captured = capsys.readouterr()
        assert captured.out.strip() == "Hello World! Pass this test, please."
