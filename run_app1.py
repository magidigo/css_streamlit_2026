# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 22:16:10 2026

@author: matsh
"""

import subprocess

file = "app1.py"

subprocess.Popen(
    ["streamlit","run", file], shell = True
    )