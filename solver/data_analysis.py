import pandas as pd
import numpy as np
import re

def process_data(question, answer):
    # Example: If question involves summing a column
    if "sum" in question.lower():
        nums = [int(n) for n in re.findall(r"\d+", question)]
        return sum(nums)
    return answer
