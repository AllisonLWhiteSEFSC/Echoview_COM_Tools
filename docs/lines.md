# Creating, Importing, and Exporting Lines in Echoview

## Creating Virtual Lines

The easiest way to create virtual lines is using `CreateLine` in the command interface.

!!! example "EXAMPLE 1: Create a Fixed Depth Line"
  The `FixedDepthLineOperator` does not require any operand to generate a virtual line at a fixed depth. The object listed in the command structure can be set to `Ev File`.
  
  === "Python"
  
    ```python
    # Create a fixed-depth line at 1.5 m named "near-field"
    nearfield = EvApp.Exec("Ev File | CreateLine FixedDepthLineOperator | Properties DynamicName = | None | Properties Name = | near-field | Properties Depth = | 1.5")
    ```

  === "R"

    ```r
    # Create a fixed-depth line at 1.5 m named "near-field"
    nearfield <- EvApp$Exec("Ev File | CreateLine FixedDepthLineOperator | Properties DynamicName = | None | Properties Name = | near-field | Properties Depth = | 1.5")
    ```

!!! example "EXAMPLE 2: Create a Threshold Offset"
  The `ThresholdOffsetOperator` requires two operands: an acoustic variable and another line from which it's offset. The command structure follows: `Acoustic Variable Operand | CreateLine ThresholdOffsetOperator | Line Operand`.

  === "Python"
  
    ```python
    # Create a Threshold Offset from the raw Sv variable "Fileset 1: Sv pings T1" and fixed-depth line "near-field"
    # Threshold Offset Line Properties: Detect minimum threshold: true; Threshold (dB): -70; Maximum detection distance (m): 10; Direction of detection: Below operand line
    thresholdcavitation = EvApp.Exec('Fileset 1: Sv pings T1 | CreateLine ThresholdOffsetOperator | near-field | Properties DetectMinimumThreshold =| true | Properties Threshold =| -70 | Properties MaximumDistance =| 10 | Properties DetectUpwards =| false | Name =| Threshold Cavitation')
    ```

  === "R"

    ```r
    # Create a Threshold Offset from the raw Sv variable "Fileset 1: Sv pings T1" and fixed-depth line "near-field"
    # Threshold Offset Line Properties: Detect minimum threshold: true; Threshold (dB): -70; Maximum detection distance (m): 10; Direction of detection: Below operand line
    thresholdcavitation <- EvApp$Exec('Fileset 1: Sv pings T1 | CreateLine ThresholdOffsetOperator | near-field | Properties DetectMinimumThreshold =| true | Properties Threshold =| -70 | Properties MaximumDistance =| 10 | Properties DetectUpwards =| false | Name =| Threshold Cavitation')
    ```

!!! example "EXAMPLE 3: Create a Best Bottom Candidate Line Pick"


  === "Python"
  
    ```python

    ```

  === "R"

    ```r

    ```


## Importing an Existing Line

## Exporting Lines
