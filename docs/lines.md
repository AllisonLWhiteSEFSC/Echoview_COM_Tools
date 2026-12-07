# Creating, Importing, and Exporting Lines in Echoview

## Creating Virtual Lines

The easiest way to create virtual lines is using `CreateLine` in the command interface.

!!! example "EXAMPLE 1: Create a Fixed Depth Line"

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

  === "Python"
  
    ```python
    # Create a Threshold Offset from the fixed-depth line "near-field"
    thresholdcavitation = EvApp.Exec('Fileset 1: Sv pings T1 | CreateLine ThresholdOffsetOperator | near-field | Properties DetectMinimumThreshold =| true | Properties Threshold =| -70 | Properties MaximumDistance =| 10 | Properties DetectUpwards =| false | Name =| Threshold Cavitation')
    ```

  === "R"

    ```r
    # Create a Threshold Offset from the fixed-depth line "near-field"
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
