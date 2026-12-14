# Creating, Defining, and Exporting Regions in Echoview

Regions are used to classify, exclude, or otherwise annotate datapoints with similar characteristics in Echoview. Like lines, Echoview regions can be created, imported, and exported through scripting.

## Creating Region Classes

Before creating regions, it's useful to create a designated region class. This is the category that your regions will be grouped under and the name that will be referenced to define and/or export your regions.

!!! example "EXAMPLE 1: Create a New Region Class Named "schools""
    Region classes can be created using the `COM` method `Add()` in the `RegionClasses` `COM` collection.

    === "Python" 

        ```python
        # Create the region class "schools"
        EvFile.RegionClasses.Add("schools")
        ```

    === "R" 

        ```r
        # Create the region class "schools"
        EvFile$RegionClasses$Add("schools")
        ```

## Defining New Regions

There are three ways to define new regions in an echogram:

1. Manually define regions in Echoview using a selection tool,
2. [Detect regions](#detection-algorithms) using algorithms such as `DetectSchools` or `DetectFishTracks`, or
3. [Import regions](#importing-regions) created outside of Echoview.

### Detection Algorithms

!!! example "EXAMPLE 1: Define Regions Through the School Detection Algorithm"
    To detect schools via scripting, first use the *command interface* to set the school detection parameters in the EV File Properties. 

    === "Python"

        ```python
        # Configure school detection parameters:
        EvApp.Exec("School detection configuration 1 | SchoolsDistanceMode =| PingNumber")
        EvApp.Exec("School detection configuration 1 | SchoolsMaximumHorizontalLinkDistanceInPings =| 1") #pings
        EvApp.Exec("School detection configuration 1 | SchoolsMaximumVerticalLinkDistance =| 0.1") #m
        EvApp.Exec("School detection configuration 1 | SchoolsMinimumCandidateVertical =| 0.01") #m
        EvApp.Exec("School detection configuration 1 | SchoolsMinimumCandidateHorizontalPings =| 3") #pings
        EvApp.Exec("School detection configuration 1 | SchoolsMinimumTotalVertical =| 0.01") #m
        EvApp.Exec("School detection configuration 1 | SchoolsMinimumTotalHorizontalPings =| 3") #pings
        ```

    === "R"

        ```r
        # Configure school detection parameters:
        EvApp$Exec("School detection configuration 1 | SchoolsDistanceMode =| PingNumber")
        EvApp$Exec("School detection configuration 1 | SchoolsMaximumHorizontalLinkDistanceInPings =| 1") #pings
        EvApp$Exec("School detection configuration 1 | SchoolsMaximumVerticalLinkDistance =| 0.1") #m
        EvApp$Exec("School detection configuration 1 | SchoolsMinimumCandidateVertical =| 0.01") #m
        EvApp$Exec("School detection configuration 1 | SchoolsMinimumCandidateHorizontalPings =| 3") #pings
        EvApp$Exec("School detection configuration 1 | SchoolsMinimumTotalVertical =| 0.01") #m
        EvApp$Exec("School detection configuration 1 | SchoolsMinimumTotalHorizontalPings =| 3") #pings
        ```

    ???+ tip
        To view available school detection configuration properties and their accepted values, view the "Detection" page under "Singlebeam School Detection Configuration" in the "Properties Information" window in Echoview.

        <div align="center">
          <img src="../assets/ev_school_detection_properties.png" width="70%" alt="Echoview Singlebeam School Detection Configuration in the Properties Information window" />
        </div>

    Once your school detection parameters are configured, use the *command interface* to set the preferred school detection configuration for the acoustic variable you plan to detect schools from and apply a data threshold. 

    === "Python"

        ```python
        # Set the preferred school detection configuration and a minimum data threshold of -60 dB to the variable "Fileset 1: Sv pings T1"
        EvApp.Exec("Fileset 1: Sv pings T1 | Properties PreferredSingleBeamSchoolsDetectionConfiguration = | School detection configuration 1 | "
            "Properties ApplyMinimumDataThreshold = | true | "
            "Properties LockMinimumDataThresholdToMinimumColor = | false | "
            "Properties MinimumDataThreshold = | -60")
        ```
        
    === "R"

        ```r
        # Set the preferred school detection configuration and a minimum data threshold of -60 dB to the variable "Fileset 1: Sv pings T1"
        EvApp$Exec("Fileset 1: Sv pings T1 | Properties PreferredSingleBeamSchoolsDetectionConfiguration = | School detection configuration 1 | "
            "Properties ApplyMinimumDataThreshold = | true | "
            "Properties LockMinimumDataThresholdToMinimumColor = | false | "
            "Properties MinimumDataThreshold = | -60")
        ```

    Now that your school detection parameters are configured, set as the preferred school detection configuration for your acoustic variable, and a data threshold applied to the acoustic variable, you can use the `COM` method `DetectSchools` to run the school detection in Echoview.

    === "Python"

        ```python
        # Create a COM object for the acoustic variable "Fileset 1: Sv pings T1"
        svraw = EvFile.Variables.FindByName("Fileset 1: Sv pings T1")

        # Detect schools with the following arguments:
            # Class = "schools"
            # FirstPing = -1 (default value for the first ping in the echogram)
            # LastPing = =1 (default value for the last ping in the echogram)
            # DeleteExisting = True (deletes existing regions within the assigned class before detecting schools)
        svraw.DetectSchools("schools",-1,-1,True)
        ```

    === "R"

        ```r
        # Create a COM object for the acoustic variable "Fileset 1: Sv pings T1"
        svraw = EvFile$Variables$FindByName("Fileset 1: Sv pings T1")

        # Detect schools with the following arguments:
            # Class = "schools"
            # FirstPing = -1 (default value for the first ping in the echogram)
            # LastPing = =1 (default value for the last ping in the echogram)
            # DeleteExisting = TRUE (deletes existing regions within the assigned class before detecting schools)
        svraw$DetectSchools("schools",-1,-1,TRUE)
        ```
    
!!! example "EXAMPLE 2: Define Regions Through the Fish Track Detection Algorithm"
    Scripting a fish track detection to define regions for single target data is very similar to detecting schools. See Example 2 under [Creating New Acoustic Variables](add_new_variables.md) on how to create a single target detection variable. First, use the *command interface* to set the fish track detection parameters in the EV File Properties.

    === "Python"

        ```python
        # Configure fish track detection parameters:
        EvApp.Exec("Fish track detection configuration 1 | TrackDetectionMaximumPingGap =| 3 | "
            "TrackDetectionWeightMajorAxis = | 30 | "
            "TrackDetectionWeightMinorAxis = | 30 | "
            "TrackDetectionWeightRange = | 40 | "
            "TrackDetectionWeightTs = | 20 | "
            "TrackDetectionWeightPingGap = | 20 | "
            "TrackDetectionMinimumSingleTargets = | 5 | "
            "TrackDetectionMinimumPings = | 4")
        ```

    === "R"

        ```r
        # Configure fish track detection parameters:
        EvApp$Exec("Fish track detection configuration 1 | TrackDetectionMaximumPingGap =| 3 | "
            "TrackDetectionWeightMajorAxis = | 30 | "
            "TrackDetectionWeightMinorAxis = | 30 | "
            "TrackDetectionWeightRange = | 40 | "
            "TrackDetectionWeightTs = | 20 | "
            "TrackDetectionWeightPingGap = | 20 | "
            "TrackDetectionMinimumSingleTargets = | 5 | "
            "TrackDetectionMinimumPings = | 4")
        ```    

    Then, use the *command interface* to set the preferred fish track detection configuration for the single target detection variable you plan to detect fish tracks from and set the TS threshold (defaults to -50 dB). *Optional*: If you haven't already assigned a detailed name to your single target detection variable in Echoview, you can do so via `COM` or the *command interface*. See Example 2 under [Creating New Acoustic Variables](add_new_variables.md) for the creation of the `COM` object `sed`. 

    === "Python"

        ```python
        # Use the COM object "sed" to change the name of the single target detection variable in Echoview
        sed.Name = "Single Target Detection 18kHz"
        
        # Set the preferred fish track detection configuration and a TS threshold of -46 dB to the variable "Single Target Detection 18kHz"
        EvApp.Exec("Single Target Detection 18kHz | Properties PreferredFishTrackDetectionConfiguration = | Fish track detection configuration 1 | "
            "Properties TSThreshold = | -46")
        ```

    === "R"

        ```r
        # Use the COM object "sed" to change the name of the single target detection variable in Echoview
        sed$Name = "Single Target Detection 18kHz"
        
        # Set the preferred fish track detection configuration and a TS threshold of -46 dB to the variable "Single Target Detection 18kHz"
        EvApp$Exec("Single Target Detection 18kHz | Properties PreferredFishTrackDetectionConfiguration = | Fish track detection configuration 1 | "
            "Properties TSThreshold = | -46")
        ```

    After creating a region class to assign the fish tracks to, you can use the `COM` method `DetectFishTracks` to run the fish track detection in Echoview.

    === "Python"

        ```python
        # Create the region class "tracks"
        EvFile.RegionClasses.Add("tracks")

        # Detect fish tracks with the following arguments:
            # Class = "tracks"
            # FirstPing = -1 (default value for the first ping in the echogram)
            # LastPing = =1 (default value for the last ping in the echogram)
            # DeleteExisting = True (deletes existing regions within the assigned class before detecting fish tracks)
        sed.DetectFishTracks("tracks",-1,-1,True)
        ```

    === "R"

        ```r
        # Create the region class "tracks"
        EvFile$RegionClasses.Add("tracks")

        # Detect fish tracks with the following arguments:
            # Class = "tracks"
            # FirstPing = -1 (default value for the first ping in the echogram)
            # LastPing = =1 (default value for the last ping in the echogram)
            # DeleteExisting = TRUE (deletes existing regions within the assigned class before detecting fish tracks)
        sed$DetectFishTracks("tracks",-1,-1,TRUE)
        ```

???+ note "NOTE:"
    The option to save multiple school detection/fish track detection configurations was introduced in Echoview 17. If you are using an older version of Echoview, do not include the specified detection configuration when changing the parameters in the EV File properties or set the preferred detection configuration in your acoustic variable. Example: `EvApp.Exec("School detection configuration 1 | SchoolsDistanceMode = | PingNumber")` in Echoview 17+ would be `EvApp.Exec("SchoolsDistanceMode = | PingNumber")` in older versions.

### Importing Regions

Importing regions into Echoview is similar to importing lines: use the `COM` command `Import` on the `COM` object for your .EV file. You can only import regions from .evr files following the [2D region definition file format](https://support.echoview.com/WebHelp/Reference/File_Formats/Export_File_Formats/2D_Region_definition_file_format.htm#2D_region_definition_file_format). The regions you import into Echoview will be assigned to the region class and type defined in your .evr file. If there are existing regions in your .EV file assigned to the same region class, they will be kept along with the regions you are importing to the same class.

=== "Python"

    ```python
    # Import a region from .evr
    EvFile.Import(r"InsertPathHere.evr") # replace with the full path to your .evr file.
    ```

=== "R"

    ```r
    # Import a region from .evr
    EvFile$Import("InsertPathHere.evr") # replace with the full path to your .evr file.
    ```


## Exporting Regions

Region definitions can be exported from Echoview via `COM` as .evr files. To export an acoustic variable integrated by regions, see Example 3 under [Exporting from Echoview](exporting.md).

!!! example "EXAMPLE 1: Export Definitions of All Regions in a Specified Region Class to .evr"
    See Example 2 under [Detection Algorithms](#detection-algorithms) for the creation and definition of the "tracks" region class.

    === "Python"

        ```python
        # Create a COM object for the region class "tracks"
        tracks = EvFile.RegionClasses.FindByName("tracks")
        
        # Export definitions of regions in the "tracks" class to "tracks.evr" in the current directory
        import os
        tracks.ExportDefinitions(os.path.join(os.getcwd(),"tracks.evr"))
        ```

    === "R"

        ```r
        # Create a COM object for the region class "tracks"
        tracks <- EvFile$RegionClasses$FindByName("tracks")
        
        # Export definitions of regions in the "tracks" class to "tracks.evr" in the working directory
        tracks$ExportDefinitions(paste0(getwd(),"/tracks.evr"))
        ```

!!! example "EXAMPLE 2: Export Definitions of Regions in All Region Classes to .evr"

    === "Python"

        ```python
        # Export definitions of regions in all region classes to "allregions.evr" in the current directory
        import os
        EvFile.Regions.ExportDefinitionsAll(os.path.join(os.getcwd(),"allregions.evr"))
        ```

    === "R"

        ```r
        # Export definitions of regions in all region classes to "allregions.evr" in the working directory
        EvFile$Regions$ExportDefinitionsAll(paste0(getwd(),"/allregions.evr"))
        ```
        
