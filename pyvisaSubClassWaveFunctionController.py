#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov 29 13:59:28 2025

@author: alexandre    
"""

import pyvisa


# RM = pyvisa.ResourceManager()
# RM.list_resources()

# DUT = RM.open_resource('TCPIP::20.20.20.8::INSTR')
# print(DUT.query('*IDN?'))

# print(DUT.query("APPLY?"))

# DUT.write('*CLS') # clear status byte
# DUT.write("Apply: SIN 1000") # send command (change frequency fo sin wave)
# DUT.query("*STB?") # check status byte
# DUT.query("syst:eRR?") # return string of all active errors



class Wave_Function_Generator:

    def __init__(self, address,):
        
        self.address = address
        self.RM = pyvisa.ResourceManager()

    def start_connection(self):
        
        self.HD = self.RM.open_resource(f"TCPIP::{self.address}::INSTR")
        IDN= self.HD.query('*IDN?')
        self.manufacturer, self.model, self.serial_number, self.firmware_version = IDN.split(",")
        return self.HD
    
    def set_parameters(self, waveform, frequency, amplitude, offset):
        """ 
        APPLy
            :SINusoid [< frequency> [,<amplitude> [,<offset>] ]]
            :SQUare [<frequency > [,<amplitude > [,<offset >] ]]
            :RAMP [<frequency> [,<amplitude > [,<offset>] ]]
            :PULSe [<frequency> [,<amplitude> [,<offset>] ]]
            :NOISe [<frequency|DEF>1 [,<amplitude> [,<offset>] ]]
            :DC [<frequency|DEF>1 [,<amplitude>|DEF>1 [,<offset>] ]]
            :USER [<frequency> [,<amplitude > [,<offset>] ]]
        APPLy?"""
        return self.command(f"APPLy:{waveform} {frequency}, {amplitude}, {offset}")
        
    
    def command(self, s):
        self.HD.write("*cls") # clear status byte
        self.HD.write(s)
        status = float(self.HD.query("*stb?"))
        
        if status: error = self.HD.query("syst:err?")
        else     : error = "No error"
            
        return status, error
    
    
    def status(self):
        
        M = self.request("Apply?")
        waveform, t = M[0].split(" ")
        f, A, A0 = t.split(',')
        f  = float(f)
        A  = float(A)
        A0 = float(A0)
        
        state = float(self.request("Output?")[0])
        if state == 0: off_on = "off"
        else         : off_on = "on"
        
        print(f"Waveform: {waveform}\nFrequency: {f} Hz\nAmplitude: {A} V\nOffset: {A0} V\nOutput: {off_on}")
 
        
    def request(self, s):
        self.HD.write('*cls') # clear status byte
        parameter = self.HD.query(s)
        status = float(self.HD.query("*stb?"))
        
        if status: error = self.HD.query("syst:err?")
        else     : error = "No error"
        
        parameter = parameter[:-1]
        if parameter[0] == '"' and  parameter[-1] == '"': parameter = parameter[1:-1]
        return parameter, status, error
    
    
    def close_connection(self):
        self.HD.close()
        self.RM.close()

    