from project import quemsou, saudacao, encerra_chat
import pytest

def test_quemsou(capsys):
    quemsou()
    captured = capsys.readouterr()
    assert "🤖 ROBOZIN says: I'm your favorite AI assistant and Kevin's final project of the cs50 python course, ask me anything: " in captured.out
def test_saudacao(capsys):
    saudacao()
    captured = capsys.readouterr()
    assert "🤖 ROBOZIN says: 👋 Hello dear friend! I am Kevin's final project of the cs50 python course, ask me anything: " in captured.out
def test_encerra_chat(capsys):
    encerra_chat()
    captured = capsys.readouterr()
    assert "🤖 ROBOZIN says: 👋 Goodbye! " in captured.out

