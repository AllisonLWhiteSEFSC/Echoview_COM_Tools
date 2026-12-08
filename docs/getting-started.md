# Accessing Echoview Through `COM`

???+ info "Requirements"
    To access Echoview via Python or R, your machine must have the following:

    * Windows operating system
    * Echoview software installed with an active license (including the Automation Module)
    * Python 3.10+ *OR* R 4.2.0+
    * `pywin32` package (see below for installation)

## Step 1: Install `pywin32`
`pywin32` is the Python package for Windows Extensions, including Component Object Model (COM) support. It can easily by installed in Python via `pip`. 

`pywin32` can also be called in R via the `reticulate` package, and is currently more actively maintained than any native R packages for `COM` applications in Windows.

=== "Python"

    ```python
    pip install pywin32
    ```

=== "R"

    ```r
    library(reticulate)
    py_require("pywin32")
    ```

## Step 2: Open an Echoview instance on your machine
This establishes a `COM` connection between Python (or R) and Echoview. This is the first step in any Echoview `COM` script, whether you are [creating a new .EV file](#step-3-create-a-new-ev-file-and-load-raw-data) or [opening/editing an existing .EV file](#step-4-open-an-existing-ev-file).

=== "Python"

    ```python
    import win32com.client
    import os
    
    # Open Echoview COM connection
    EvApp = win32com.client.Dispatch("EchoviewCom.EvApplication")
    ```

=== "R"

    ```r
    win32 <- import("win32com.client")

    # Open Echoview COM connection
    EvApp <- win32$Dispatch("EchoviewCom.EvApplication")
    ```

## Step 3: Create a new .EV file and load .raw data
Once you've established a `COM` connection, you can create a new .EV file.

=== "Python"

    ```python
    # Create a new EV file
    EvFile = EvApp.NewFile()
    ```

=== "R"

    ```r
    # Create a new EV file
    EvFile <- EvApp$NewFile()
    ```

!!! tip
  If you want to create a new .EV file from a template, enter the full path to your template within `NewFile()`.

### Step 3.1: Add .raw data to your new .EV file
Add .raw files to "Fileset 1" in Echoview by pointing Python/R to a user-specified directory where the .raw files that you would like to add are stored. 

=== "Python"

    ```python
    from glob import glob
    
    # Set the directory where you want to add .raw files from
    target_dir = r"InsertPathHere" # replace this with the path to your directory
    raw_files = sorted(glob(os.path.join(target_dir, '*.raw')))

    # Add the .raw files to `Fileset 1` in Echoview
    for file_path in raw_files:
      EvFile.Filesets.Item(0).Datafiles.Add(file_path)
    ```

=== "R"

    ```r
    # Set the directory where you want to add .raw files from
    target_dir <- "InsertPathHere" # replace this with the path to your directory
    raw_files <- list.files(target_dir,pattern='.raw',full.names = T)
    
    # Add the .raw files to `Fileset 1` in Echoview
    for(file_path in raw_files){
      EvFile$Filesets$Item(0)$Datafiles$Add(file_path)
    }
    ```

Alternatively, you can add all the .raw files in your current directory.

=== "Python"

    ```python
    from glob import glob
    
    # Add all the .raw files in your current directory
    raw_files = sorted(glob(os.path.join(os.getcwd(), '*.raw')))
    
    # Add the .raw files to `Fileset 1` in Echoview
    for file_path in raw_files:
      EvFile.Filesets.Item(0).Datafiles.Add(file_path)
    ```

=== "R"

    ```r
    # Add all the .raw files in your working directory
    raw_files <- list.files(getwd(),pattern='.raw',full.names = T)
    
    # Add the .raw files to `Fileset 1` in Echoview
    for(file_path in raw_files){
      EvFile$Filesets$Item(0)$Datafiles$Add(file_path)
    }
    ```

## Step 4: Open an existing .EV file
To open an existing .EV file, point Python/R to the path where it is stored.

=== "Python"

    ```python
    EvFile = EvApp.OpenFile(r"InsertPathHere.EV") # replace this with the path to your .EV file
    ```

=== "R"

    ```r
    EvFile <- EvApp$OpenFile("InsertPathHere.EV") # replace this with the path to your .EV file
    ```

You can also effectively apply the full workflow from another .EV file to your current .EV file without having to create the .EV file from a template.

=== "Python"

    ```python
    EvFile.Import(r"InsertPathHere.EV") # replace this with the path to the .EV file containing the workflow you want to apply to your active .EV file.
    ```

=== "R"

    ```r
    EvFile$Import("InsertPathHere.EV") # replace this with the path to the .EV file containing the workflow you want to apply to your active .EV file.
    ```

## Step 5: Save your .EV file
To save your new .EV file or to change the name of your existing .EV file, use `SaveAs()`. 

=== "Python"

    ```python
    # Save your .EV file as "New.EV"
    EvFile.SaveAs(r"New.EV") # replace this with the name you want to assign to your new .EV file, including the path to the directory you want to save it to
    ```

=== "R"

    ```r
    # Save your .EV file as "New.EV"
    EvFile$SaveAs("New.EV") # replace this with the name you want to assign to your new .EV file, including the path to the directory you want to save it to
    ```

To simply save changes made to your existing .EV file, use `Save()`.

=== "Python"

    ```python
    # Save changes to your existing .EV file without changing the name
    EvFile.Save()
    ```

=== "R"

    ```r
    # Save changes to your existing .EV file without changing the name
    EvFile$Save()
    ```

## Step 6: Close your .EV file
Run this after saving your .EV file to close Echoview, or run it on its own to close Echoview without saving any changes made to your .EV file.

=== "Python"

    ```python
    # Close Echoview
    EvFile.Close()
    ```

=== "R"

    ```r
    # Close Echoview
    EvFile$Close()
    ```

## Step 7: Close your `COM` connection with Echoview
After you are finished accessing Echoview through `COM`, close the connection.

=== "Python"

    ```python
    # Close Echoview COM connection
    EvApp.Quit()
    ```

=== "R"

    ```r
    # Close Echoview COM connection
    EvApp$Quit()
    ```
