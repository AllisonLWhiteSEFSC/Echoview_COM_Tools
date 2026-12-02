# Applying a Calibration to an Echoview Fileset

Once you've established a COM connection with Echoview in Python or R and have added .raw data to your Fileset, you can change the calibration parameters recognized by Echoview for your echosounder data using a .ecs file. You can check if a .ecs file has already been applied to your Fileset using `GetCalibrationFileName()`.

=== "Python"

    ```python
    # Check if a .ecs file has already been added to "Fileset 1"
    cal_file = EvFile.Filesets.Item(0).GetCalibrationFileName()
    
    if len(cal_file) < 1:
        print("No .ecs file has been applied to Fileset 1.")
    else:
        print(f"{cal_file} has been applied to Fileset 1.")
    ```

=== "R"

    ```r
    # Check if a .ecs file has already been added to "Fileset 1"
    cal_file <- EvFile$Filesets$Item(0)$GetCalibrationFileName()
    
    if(nchar(cal_file)<1){
      print("No .ecs file has been applied to Fileset 1.")
    } else {
      print(paste(cal_file,"has been applied to Fileset 1."))
    }
    ```

## Adding an Existing .ecs File to a Fileset

If you've already created a .ecs file for your dataset, you can add it to your Fileset using `SetCalibration()`. 

=== "Python"

    ```python
    # Add an existing .ecs file to "Fileset 1"
    EvFile.Filesets.Item(0).SetCalibrationFile(r"InsertPathHere.ecs") # replace this with the path to the existing .ecs file you want to add to "Fileset 1"
    ```
=== "R"

    ```r
    # Add an existing .ecs file to "Fileset 1"
    EvFile$Filesets$Item(0)$SetCalibrationFile("InsertPathHere.ecs") # replace this with the path to the existing .ecs file you want to add to "Fileset 1"
    ```

## Creating a New .ecs File

Echoview does not currently provide a native `COM` method for automating the creation of a new .ecs file template populated with source calibration values taken from your .raw data. However, this workflow can be automated by combining Echoview's `COM` interface (to create a temporary .EV file and load your .raw files) and Echoview's GUI with Python's `pywinauto` package (to trigger the GUI's New calibration file dialog). A utility for creating a new .ecs file template using this method has been provided in the scripts folder of this repository. To deploy it, download [`new_ecs.py`](https://github.com/AllisonLWhiteSEFSC/Echoview_COM_Tools/tree/main/scripts/new_ecs.py) to your current/working directory and **close any open instances of Echoview**.

???+ info "Requirements:"

    * There must not be any open instances of Echoview on your machine.
    * Current/working directory must contain [`new_ecs.py`](https://github.com/AllisonLWhiteSEFSC/Echoview_COM_Tools/tree/main/scripts/new_ecs.py).
    * Current directory must contain at least one .raw file with the same transducer arrangements as the data to be calibrated (preferably a .raw file recorded during the calibration itself)


=== "Python"

    ```python
    # Create a new .ecs file template 
    import new_ecs
    ```

=== "R"

    ```r
    library(reticulate)
    py_require(c("pywin32", "pywinauto", "pyperclip"))
    
    # Create a new .ecs file template 
    py_run_file("new_ecs.py")
    ```

Running this utility will create a .ecs file named "EV Calibration Template.ecs" in your current/working directory that is pre-populated with the source calibration values from your .raw data. Before adding this file to the Fileset of an active .EV file, you still need to manually update the calibration parameters you want to change in this new .ecs file.
