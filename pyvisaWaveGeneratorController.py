"""
Created on Thu Oct 24 15:12:42 2024

@author: alexandre    
"""

from instrument_controller import InstrumentController

class Wave_Function_Generator(InstrumentController):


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
    
    @property
    def waveform(self):
        
        return self.request("FUNC?")[0]
    
    @waveform.setter
    def waveform(self, waveform):
    
        err_message, err = self.command(f"FUNC {waveform}")
 
        if err: raise TypeError(err_message)
            
    @property
    def amplitude(self):
        
        return float(self.request("VOLT?")[0])
    
    @amplitude.setter
    def amplitude(self, amplitude):
    
        err_message, err = self.command(f"VOLT {amplitude}")
        
        if err: raise TypeError(err_message)
    
    @property
    def offset(self):
        
        return float(self.request("VOLTage:OFFSet?")[0])
    
    @offset.setter
    def offset(self, offset):

        err_message, err = self.command(f"VOLTage:OFFSet {offset}")
        
        if err: raise TypeError(err_message)

    @property
    def frequency(self):
        
        return float(self.request("FREQ?")[0])
    
    @frequency.setter
    def frequency(self, frequency):
   
        err_message, err = self.command(f"FREQ {frequency}")

        if err: raise TypeError(err_message)
    
    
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
 