# Adding New Variables to Echoview Workflows

Now that your `COM` connection is set up, .EV file opened, .raw data added, and .ecs calibration file applied, you can build your processing workflow directly in Echoview by creating new variables and editing variable properties as needed. 

## Creating New Acoustic Variables

To create new variables, you first need to create a `COM` object referencing the parent variable in your `COM` instance. This will become "Operand 1" for the new variable you create. 

=== "Python"

    ```python
    # Create a COM object to reference an existing operand variable for the new variable you want to create.
    svraw = EvFile.Variables.FindByName("Fileset 1: Sv pings T1")
    ```

=== "R"

    ```r
    # Create a COM object to reference an existing operand variable for the new variable you want to create.
    svraw <- EvFile$Variables$FindByName("Fileset 1: Sv pings T1")
    ```

???+ note "NOTE:"
    The variable name in `FindByName()` needs to match the exact name assigned to your operand variable in Echoview, including the transducer number (eg. T1) for raw variables. See <a href="automation">Tips for Automating Batch Processing</a> for information on how to create a list of existing Echoview transducers and variables in Python/R for ease in automating this process.
 
Once you've referenced the operand variable, you can create the new variable directly from the `COM` object you created using the enum value for the new operator listed in Echoview's [EOperators](https://support.echoview.com/WebHelp/How_To/Run_Echoview_Using_Scripts/COM_Objects/EOperator.htm).

!!! example "EXAMPLE 1: Create a Copy Variable"

    === "Python"
    
        ```python
        # Create a new "Copy" variable of the operand variable `svraw`
        svcopy = svraw.AddVariable(16) # 16 is the enum value for the "Copy" operator. Change this value to the enum value for the variable you want to create listed in EOperator.
        ```
    
    === "R"
    
        ```r
        # Create a new "Copy" variable of the operand variable `svraw`
        svcopy <- svraw$AddVariable(16) # 16 is the enum value for the "Copy" operator. Change this value to the enum value for the variable you want to create listed in EOperator.
        ```

???+ note "NOTE:"
    Assigning a name to this action creates a Python or R object that you can then reference when you want to change variable properties or use your new variable as an operand in downstream processing. It **_does not_** change the name of the new variable in Echoview, which defaults to the Echoview naming conventions for new variables ("Copy 1" in this example). It's highly recommended to assign a descriptive name to your new variable in Echoview by [editing the variable properties](#editing-variable-properties).

For variables that require **two or more operands**, you must:

1. Create `COM` objects for both operand variables,
2. Create a `COM` object for your new variable, and
3. Use `SetOperand` to assign all additional operands.

!!! example "EXAMPLE 2: Create a Single Target Detection Variable with Two Operands"
    Create a "single target detection - split beam (method 2)" variable from a raw TS variable and set the second operand to a raw angular position variable:

    === "Python"
    
        ```python
        # 1) Create COM objects to reference the two operands.
        tsraw = EvFile.Variables.FindByName("Fileset 1: TS pings T1")
        apraw = EvFile.Variables.FindByName("Fileset 1: angular position pings T1")
        
        # 2) Create a new "single target detection - split beam (method 2)" variable and associated COM object
        sed = tsraw.AddVariable(75)
    
        # 3) Change the 2nd operator of your new single target detection variable the raw angular position variable `apraw`.
        sed.SetOperand(2,apraw)
        ```

    === "R"
    
        ```r
        # 1) Create COM objects to reference the two operands.
        tsraw <- EvFile$Variables$FindByName("Fileset 1: TS pings T1")
        apraw <- EvFile$Variables$FindByName("Fileset 1: angular position pings T1")
        
        # 2) Create a new "single target detection - split beam (method 2)" variable and associated COM object
        sed <- tsraw$AddVariable(75)
    
        # 3) Change the 2nd operator of your new single target detection variable the raw angular position variable `apraw`.
        sed$SetOperand(2,apraw)
        ```

???+ note "NOTE:"
    When creating variables that _require_ two or more variables (such as "Mask" variables), you may not see the new variable appear in your Echoview Dataflow window until the second operand has been added. The new variable is still created in Echoview, even without a second operand, but it will be Hidden in the Dataflow until you either Show the variable in Echoview by right-clicking in your Dataflow window or until all required operands are added.

## Editing Variable Properties

Most items in the Variable Properties page for Echoview acoustic and virtual variables are accessible and editable via scripting. There are two methods to edit variable properties through scripting: through Echoview's *command interface* or `COM` objects.

### Method 1: Access Echoview's *command interface* via `Exec()`

This is the most efficient method for editing variable properties. The command interface is capable of accessing almost any variable property, and commands can be piped to edit multiple properties in the same line of code. 

In Echoview 15+, you can easily view the command interface nomenclature for variable properties in the "Properties Information" window. Simply (1) click on the variable you want to edit in your Dataflow, then (2) expand the variable properties pages in the "Properties Information" window to see the command interface nomenclature for all available variable properties.

<div align="center">
  <img src="../assets/ev_properties_info.png" width="70%" alt="Echoview Properties Information window" />
</div>

!!! tip
    Select the property in the "Properties Information" window in Echoview to see accepted values.

!!! example "EXAMPLE 1: Change the Variable Name"
    It's highly recommended to assign a descriptive name to variables you create in Echoview rather than simply relying on the default nomenclature. For most variables, you can simply change the `Name` property:

    === "Python"
    
        ```python
        # Change the name of the raw variable "Fileset 1: Sv pings T1" to "Raw Sv 18kHz"
        EvApp.Exec("Fileset 1: Sv pings T1 | Properties Name = | Raw Sv 18kHz")
        ```

    === "R"
    
        ```r
        # Change the name of the raw variable "Fileset 1: Sv pings T1" to "Raw Sv 18kHz"
        EvApp$Exec("Fileset 1: Sv pings T1 | Properties Name = | Raw Sv 18kHz")
        ```

    In Echoview 15+, some variables are automatically assigned dynamic names. `DynamicName` should be disabled before assigning a user-specified name.

    === "Python"
    
        ```python
        # Disable dynamic naming and change the name of the variable "Cell statistic [Mean]" to "Mean Cell Statistic 18kHz"
        EvApp.Exec("Cell statistic [Mean] | Properties DynamicName = | None | Properties Name = | Mean Cell Statistic 18kHz") 
        ```

    === "R"
    
        ```r
        # Disable dynamic naming and change the name of the variable "Cell statistic [Mean]" to "Mean Cell Statistic 18kHz"
        EvApp$Exec("Cell statistic [Mean] | Properties DynamicName = | None | Properties Name = | Mean Cell Statistic 18kHz") 
        ```
    
!!! example "EXAMPLE 2: Set a Minimum Data Threshold"
    To set a minimum data threshold for a variable, you need to change three properties in the *Data* variable properties page. First, you need to `ApplyMinimumDataThreshold`, then disable `LockMinimumDataThresholdToMinimumColor`, and lastly assign a numeric value to `MinimumDataThreshold`. You can change these properties separately, or pipe them into one command with `Exec()`.

    === "Python"
    
        ```python
        # Set a -60 dB minimum data threshold to the raw Sv variable for T1.
        EvApp.Exec("Fileset 1: Sv pings T1 | "
            "Properties ApplyMinimumDataThreshold = | true | "
            "Properties LockMinimumDataThresholdToMinimumColor = | false | "
            "Properties MinimumDataThreshold = | -60")
        ```

    === "R"
    
        ```r
        # Set a -60 dB minimum data threshold to the raw Sv variable for T1.
        EvApp$Exec("Fileset 1: Sv pings T1 | "
            "Properties ApplyMinimumDataThreshold = | true | "
            "Properties LockMinimumDataThresholdToMinimumColor = | false | "
            "Properties MinimumDataThreshold = | -60")
        ```
   
### Method 2: Use built-in `COM` objects
     
Echoview has many built-in `COM` objects which allow users to access methods and properties of various `COM` collections (including variable properties). All `COM` collections are organized in the [Echoview COM object hierarchy](https://support.echoview.com/WebHelp/How_To/Run_Echoview_Using_Scripts/Automation_Using_COM_Objects/com_object_hierarchy.htm) found in Echoview's help contents. Click on a collection on the `COM` tree (such as "EvVariableAcousticProperties") to see all available classes, methods, and properties for that `COM` collection.

<div align="center">
  <img src="../assets/ev_COM_tree.png" width="90%" alt="Echoview COM object hierarchy" />
</div>

!!! example "EXAMPLE 1: Change the Variable Name"
    To access a variable's `COM` object properties, you must first create a `COM` object referencing the variable 

    === "Python"
    
        ```python
        # Create a COM object referencing the raw variable "Fileset 1: Sv pings T1"
        svraw = EvFile.Variables.FindByName("Fileset 1: Sv pings T1")

        # Change the name of the raw variable to "Raw Sv 18kHz"
        svraw.Name = "Raw Sv 18kHz"
        ```

    === "R"
    
        ```r
        # Create a COM object referencing the raw variable "Fileset 1: Sv pings T1"
        svraw <- EvFile$Variables$FindByName("Fileset 1: Sv pings T1")

        # Change the name of the raw variable to "Raw Sv 18kHz"
        svraw$Name <- "Raw Sv 18kHz"
        ```

!!! example "EXAMPLE 2: Set a Minimum Data Threshold"
    Other than `Name`, most variable properties are accessed through the "EvVariableAcousticProperties" `COM` collection. Note that the variable property `COM` objects often have different names than those used in the *command interface*.

    === "Python"
    
        ```python
        # Create a COM object for the raw Sv variable "Fileset 1: Sv pings T1"
        svraw = EvFile.Variables.FindByName("Fileset 1: Sv pings T1")

        # Set a -60 dB minimum data threshold to the raw Sv variable for T1.
        svraw.Properties.Data.ApplyMinimumThreshold = True
        svraw.Properties.Data.LockSvMinimum = False
        svraw.Properties.Data.MinimumThreshold = -60
        ```

    === "R"
    
        ```r
        # Create a COM object for the raw Sv variable "Fileset 1: Sv pings T1"
        svraw <- EvFile$Variables$FindByName("Fileset 1: Sv pings T1")

        # Set a -60 dB minimum data threshold to the raw Sv variable for T1.
        svraw_data <- svraw$Properties$Data
        # Need to break up large chains when using `reticulate`
        svraw_data$ApplyMinimumThreshold <- TRUE
        svraw_data$LockSvMinimum <- FALSE
        svraw_data$MinimumThreshold <- -60
        ```
