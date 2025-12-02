"""
Created on Thu Oct 24 13:59:28 2024

@author: alexandre    
"""

import pyvisa

class InstrumentController:

    def __init__(self, address,):
        
        self.address = address
        self.RM = pyvisa.ResourceManager()

    def start_connection(self):
        
        self.HD = self.RM.open_resource(f"TCPIP::{self.address}::INSTR")
        IDN= self.HD.query('*IDN?')
        self.manufacturer, self.model, self.serial_number, self.firmware_version = IDN.split(",")
        return self.HD
        
    
    def command(self, s):
        
        self.HD.write("*cls") # clear status byte
        self.HD.write(s)
                    
        return self.error_check()
     
    def request(self, s):
        
        self.HD.write('*cls') # clear status byte
        parameter = self.HD.query(s)
        error, status = self.error_check()
        
        if parameter[-1] == '\n': parameter = parameter[0:-1]
        if parameter[0] == '"' and  parameter[-1] == '"': parameter = parameter[1:-1]
        if parameter[0] == "'" and  parameter[-1] == "'": parameter = parameter[1:-1]

        return parameter, status, error
    
    def error_check(self):
        
        status = float(self.HD.query("*stb?"))
        if status: error = self.HD.query("syst:err?")
        else     : error = "No error"
        
        return error, status
    
    def close_connection(self):
        self.HD.close()
        self.RM.close()

    