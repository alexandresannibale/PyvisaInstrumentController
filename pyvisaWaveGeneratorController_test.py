#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 24 14:24:10 2024


@author: alexandre    
"""

from pyvisaWaveGeneratorController import Wave_Function_Generator
import pyvisa

RM = pyvisa.ResourceManager()
print(RM.list_resources())
RM.close()

WG = Wave_Function_Generator("20.20.20.16") 
WG.start_connection()
print(WG.set_parameters("SIN", 1000, 1,2 ))
WG.status()
#WG.close_connection()