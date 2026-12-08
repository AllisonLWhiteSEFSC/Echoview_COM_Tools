# Creating, Exporting, and Importing Lines in Echoview

Lines are often applied early in acoustic data processing workflows to exclude unwanted data (such as datapoints from the near-field and seafloor/acoustic deadzone) from further analysis. Both virtual and editable lines can be created via automation in Echoview. Lines can also be exported and imported through your automated workflow.

## Creating Virtual Lines

The easiest way to create virtual lines is using `CreateLine` in the *command interface*.

!!! example "EXAMPLE 1: Create a Fixed Depth Line"
    The `FixedDepthLineOperator` does not require any operand to generate a virtual line at a fixed depth. The object listed in the command structure can be set to `Ev File`.
  
    === "Python"
  
        ```python
        # Create a fixed-depth line at 1.5 m named "near-field"
        EvApp.Exec("Ev File | CreateLine FixedDepthLineOperator | "
            "Properties DynamicName = | None | "
            "Properties Name = | near-field | "
            "Properties Depth = | 1.5")
        ```

    === "R"

        ```r
        # Create a fixed-depth line at 1.5 m named "near-field"
        EvApp$Exec("Ev File | CreateLine FixedDepthLineOperator | "
            "Properties DynamicName = | None | "
            "Properties Name = | near-field | "
            "Properties Depth = | 1.5")
        ```

!!! example "EXAMPLE 2: Create a Best Bottom Candidate Line Pick"
    The `BestBottomCandidateLinePickOperator` requires one operand: an acoustic variable. 

    === "Python"
  
          ```python
          # Create a best bottom candidate line pick from the raw Sv variable "Fileset 1: Sv pings T1".
          # Best Bottom Candidate Line Pick Properties: 
              # Use backstep: true
              # Discrimination level (dB): -62
              # Peak threshold (dB): -55
              # Maximum dropouts (samples): 1
          EvApp.Exec("Fileset 1: Sv pings T1 | CreateLine BestBottomCandidateLinePickOperator | "
              "Properties Name = | BestBottom | "
              "Properties LinePickUseBackstep = | true | "
              "Properties LinePickDiscriminationLevel = | -62 | "
              "Properties LinePickPeakThreshold = | -55 | "
              "Properties LinePickMaximumDropouts = | 1")
          ```

    === "R"

        ```r
        # Create a best bottom candidate line pick from the raw Sv variable "Fileset 1: Sv pings T1".
            # Best Bottom Candidate Line Pick Properties: 
            # Use backstep: true
            # Discrimination level (dB): -62
            # Peak threshold (dB): -55
            # Maximum dropouts (samples): 1
        EvApp$Exec("Fileset 1: Sv pings T1 | CreateLine BestBottomCandidateLinePickOperator | "
            "Properties Name = | BestBottom | "
            "Properties LinePickUseBackstep = | true | "
            "Properties LinePickDiscriminationLevel = | -62 | "
            "Properties LinePickPeakThreshold = | -55 | "
            "Properties LinePickMaximumDropouts = | 1")
        ```
        
!!! example "EXAMPLE 3: Create a Threshold Offset"
    The `ThresholdOffsetOperator` requires two operands: 1) an acoustic variable and 2) another line from which it's offset. The command structure follows: 
    
    `Acoustic Variable Operand | CreateLine ThresholdOffsetOperator | Line Operand`.

    === "Python"
    
        ```python
        # Create a Threshold Offset from the raw Sv variable "Fileset 1: Sv pings T1" and fixed-depth line "near-field"
        # Threshold Offset Line Properties: 
            # Detect minimum threshold: true
            # Threshold (dB): -70
            # Maximum detection distance (m): 10
            # Direction of detection: Below operand line
        EvApp.Exec("Fileset 1: Sv pings T1 | CreateLine ThresholdOffsetOperator | near-field | "
            "Properties DetectMinimumThreshold =| true | "
            "Properties Threshold =| -70 | "
            "Properties MaximumDistance =| 10 | "
            "Properties DetectUpwards =| false | "
            "Name =| Threshold Cavitation")
        ```

    === "R"
        ```r
        # Create a Threshold Offset from the raw Sv variable "Fileset 1: Sv pings T1" and fixed-depth line "near-field"
            # Threshold Offset Line Properties: 
            # Detect minimum threshold: true
            # Threshold (dB): -70
            # Maximum detection distance (m): 10
            # Direction of detection: Below operand line
        EvApp$Exec("Fileset 1: Sv pings T1 | CreateLine ThresholdOffsetOperator | near-field | "
            "Properties DetectMinimumThreshold =| true | "
            "Properties Threshold =| -70 | "
            "Properties MaximumDistance =| 10 | "
            "Properties DetectUpwards =| false | "
            "Name =| Threshold Cavitation")
        ```

## Creating Editable Lines

Echoview offers the following [`COM` methods for creating editable lines](https://support.echoview.com/WebHelp/How_To/Run_Echoview_Using_Scripts/COM_Objects/COM_object_EvLinesCollection.htm#Lines_example):

* `CreateFixedDepth`
* `CreateLinePick`
* `CreateOffsetLinear`
* `CreateOffsetOffAxisAngle`

!!! example "EXAMPLE 1: Create a Linear Offset from an Existing Line"
    `CreateOffsetLinear` can be used to create an editable line that is offset from an existing line, such as a best bottom candidate line pick (see Example 2 in [Creating Virtual Lines](#creating-virtual-lines)).

    === "Python"

        ```python
        # Create a COM object for the line "BestBottom"
        bestbottom = EvFile.Lines.FindByName("BestBottom")
        
        # Create an editable line with the following offset properties:
            # Multiply depth by: 1
            # Then add (m): -0.5
            # Span gaps: True
        bottomoffset = EvFile.Lines.CreateOffsetLinear(bestbottom,1,-0.5,True)
        
        # Change the name of the new line to "BottomOffset" in Echoview
        bottomoffset.Name = "BottomOffset"
        ```

    === "R"

        ```r
        # Create a COM object for the line "BestBottom"
        bestbottom <- EvFile$Lines$FindByName("BestBottom")
        
        # Create an editable line with the following linear offset properties:
            # Multiply depth by: 1
            # Then add (m): -0.5
            # Span gaps: True
        bottomoffset <- EvFile$Lines$CreateOffsetLinear(bestbottom,1,-0.5,TRUE)
        
        # Change the name of the new line to "BottomOffset" in Echoview
        bottomoffset$Name <- "BottomOffset"
        ```

???+ note "NOTE:"
    If a name is assigned in Python/R to create an Echoview object via the *command interface*, the object created in Python/R is a simple character string. `COM` methods require a `COM` object first be created in Python/R. In the above example, `bestbottom` needs to be written as a `COM` object to use the `COM` method `CreatOffsetLinear` because the virtual line "BestBottom" created in Example 2 under [Creating Virtual Lines](#creating-virtual-lines) was executed using the *command interface* without assigning a `COM` object.

## Exporting Lines

Lines can be exported from Echoview via `COM` as .evl or .csv files. Only use .csv when exporting simple line depth data that you will not need to re-import into Echoview, otherwise use .evl.

!!! example "EXAMPLE 1: Export a Virtual Line to .evl"
    See Example 3 in [Creating Virtual Lines](#creating-virtual-lines) to create the virtual line "Threshold Cavitation".

    === "Python"

        ```python
        # Create a COM object for the line "Threshold Cavitation"
        thresholdcavitation = EvFile.Lines.FindByName("Threshold Cavitation")
        
        # Export virtual line "Threshold Cavitation" to "thresholdcavitation.evl" in the current directory
        import os
        thresholdcavitation.Export(os.path.join(os.getcwd(),"thresholdcavitation.evl"))
        ```

    === "R"

        ```r
        # Create a COM object for the line "Threshold Cavitation"
        thresholdcavitation <- EvFile$Lines$FindByName("Threshold Cavitation")
        
        # Export virtual line "Threshold Cavitation" to "thresholdcavitation.evl" in the working directory
        thresholdcavitation$Export(paste0(getwd(),"/thresholdcavitation.evl"))
        ```

## Importing an Existing Line

To import lines into Echoview, simply use the `COM` command `Import` on the `COM` object for your .EV File. You can only import lines from .evl files following the [line definition file format](https://support.echoview.com/WebHelp/Using_Echoview/Exporting/Exporting_Data/Exporting_line_data.htm#Line_definition_file_format). The line you import will be an editable line in Echoview, even if it was previously a virtual line exported from Echoview.

!!! example "EXAMPLE 1: Import a Line from .evl"

    === "Python"
        ```python
        # Import a line from .evl
        EvFile.Import(r"InsertPathHere.evl") # replace with the full path to your .evl file.
        ```

    === "R"
        ```r
        # Import a line from .evl
        EvFile$Import("InsertPathHere.evl") # replace with the full path to your .evl file.
        ```
