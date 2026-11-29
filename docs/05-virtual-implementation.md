# 3D models
<br>

## 1. Movement unit
<p align="center">
<img width="600" height="400" src="images/3d-movement-unit.png" alt="Movement Unit">
</p>
<br>

## 2. Stamping unit
<p align = "center">
<img width="800" height="400" src="images/3d-stamping-unit.png" alt="Stamping Unit">
</p>
<br>


## **Complete model**
<p align = "center">
<img width="1200" height = "700" src = "images/3d-complete-model.png" alt= "3d Model">
</p>
<br>

### All 3D models (Autodesk Inventor) are in [`hardware/cad/`](../hardware/cad/). The original Google Drive link is no longer available.
<br>

# Circuit diagrams

## 1. Movement unit
<p align ="center">
<img width="500" height="500" src="images/circuit-movement-unit.png">
</p> <br>



## 2. Stamping unit
<p align="center">
<img width="500" height="500" src="images/circuit-stamping-unit.png" alt="Stamping Circuit">
</p> <br>

## Complete Circuit Diagram
<p align = "center">
<img width="800" height="600" src="images/circuit-complete.png" alt="Circuit Diagram">
</p> <br>


# Flowcharts

## 1. Conveyor unit
<p align="center">
<img width="600" height="600" src="images/flowchart-conveyor.jpg" alt="Conveyer Flow">
</p> <br>


## 2. Stamping unit
<p align="center">
<img width="600" height="600" src="images/flowchart-stamping.jpg" alt="Stamping Flow">
</p> <br>



## Complete model 
<p align = "center">
<img width="800" height="600" src="images/flowchart-complete.png" alt="Complete Flow">
</p> <br>


#  Bill of Materials

 |Sl No.| Part Name| Material with which the Part is made| Specification of the Part| Quantity Required| Fabrication Process if Needed|
 |------|----------|-------------------------------------|--------------------------|------------------|------------------------------|
 | 01.| Studs | Iron|6mm diameter, 240mm long| 4 | -- |
 | 02.|  Studs | Iron|8mm diameter, 200mm long| 1 |-- |
 | 03.|  Studs | Iron|6mm diameter, 200mm long| 4 | --|
 | 04.| Rod | Nylon|8mm diameter, 200mm long| 1 |-- |
 | 05.| Hallow pipe |Aluminum|8mm diameter, 200mm long| 1 | --|
 | 06.|  Sheet | Acrylic|5mmx80mmx400mm| 2 | Laser cutting |
 | 07.|  Sheet | Acrylic|5mmx80mmx80mm| 1| Laser cutting |
 | 08.| L clamp| Stainless steel| 1-1 bit| 10 |  --  |
 | 09.| Board | Foam | 10mmx240mmx16mm| 1 |-- |
 | 10.| Board | Foam | 10mmx30mmx40mm| 1 | --|
 | 11.| Board | Foam | 8mmx400mmx400mm| 1 | --|
 | 12.| Board | Foam | 240mmx240mmx10mm| 1 |-- |
 | 13.|  Screws   | Stainless steel  | 4mm |  20 | --  |
 | 14.|  Nuts   | Iron  |  M3     |  8 | --  |
 | 15.| Nuts    |  Iron |   M6   |  10  |  -- |
 | 16.|  Bolts   | Iron  |   8mm    |  2 | --  |
 | 17.|   Bolts  | Iron  |   6mm    |  40 | --  |
 | 18.| Bolts    |  Iron |   3mm    | 5  |  -- |
 | 19.|   Wires  |  |Male to female jumper |   12    |  -- |   
 | 20.|  Wires   |   |  hookup wire      |  80cm long | --  |
 | 21.|   Spacers  | Acrylic sheet  |       | 25  |  -- |
 | 22.| Rod | Nylon|20mm diameter, 40mm long| 1 |-- |
 | 23.| L-channel | Stainless steel | 3cm |-- |
 | 24.| L clamp| Stainless steel| 2-2 bit| 10 |  --  |
 | 25.| DC Motor| | 10rpm | 1 | --|
 | 25.| DC Motor| | 100rpm | 1 |-- |
 | 26.| Arduino | | Mega 2560| 1 | --| 
 | 27.|Relay module| | Two channel| 2 | --|
 | 28.| Sensor | | IR | 2 |-- | 
 | 29.| Bread board | | Small | 1|-- |
 | 30.| Belt| Elastic cloth | 15cmx0.2cmx45cm| 1| Stitching|
 
<br>
<br>

# Motor sizing and Battery sizing:

### 1. Motor sizing for DC Motor used for conveyor belt

 Belt weight=0.086kg

 Nylon rod weight=0.035kg

 Total weight=0.121kg

 Force=Weight x coefficient of friction

 Force=0.121 x 0.8 =0.0968N

 Torque=Force x distance=0.0968 x 0.3=0.029 kg-cm

 The calculated battery sizing is 300rpm.

 Since we need a slower motion of the conveyor belt we are using a DC motor of 100rpm.
  
### 2. Motor sizing for DC Motor used in stamping area:

Weights of the linkages of lengths:
 * 18 cm: 31 grm = 0.031 kg
 * 6cm: 12 grm = 0.012 kg 
  > the number of 6 cm linkages used are 2. Therefore, the weight of the 2 6cm linkages = 0.024 kg.
 * 14cm: 26 grm = 0.026 kg
 * 10cm:  20 grm = 0.020 kg

Total weight of the circular discs:
* weight of the circular disc of 7 cm: 18 grm
* Number of circular discs used: 6
Therefore, the weight of the all circular discs: 
    10 X 6 = 60 grm = 0.180 kg 

Therefore, the total weight = 281 grm = 0.281 kg 

Force = weight
Therefore, Force = 0.281 N
Torque = Force X distance = 0.281 X 22.5 X 10^-2
                          = 0.063225 kg-cm


The calculated DC Motor speed is 3.5 rpm.

Since the DC motor is very slow, we have used 10 rpm DC Motor. 
     


### Battery sizing
  
Since we have used 2 DC motors, Arduino, IR sensors, relays.

The adapter required and used is 12V and 2amps.
