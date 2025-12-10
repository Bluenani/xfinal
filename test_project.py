import pytest
from project import  summary_pdf, select_task , process_closeness



def test_summary_pdf():

    info = {
        "task": "work",
        "comfort": None,
        "suggestions": "Start with one easy task."
    }

    summary_pdf(info)

def test_select_task():

    assert callable(select_task)


def test_process_closeness_neutral():
    
    result = process_closeness("We talk sometimes.")
    assert isinstance(result, str)
    assert "Thanks for sharing" in result
