# Exporting Acoustic Data from Echoview

Echoview offers many [`COM` method options for exporting acoustic data](https://support.echoview.com/WebHelp/How_To/Run_Echoview_Using_Scripts/COM_Objects/COM_object_EvVariableAcoustic.htm). 

## Selecting Analysis Variables to Export

Before exporting any acoustic data, check which analysis variables are selected to export in the EV File Properties (F6). For standardization across .EV files, these can be automated through the *command interface*.

!!! example "EXAMPLE: Select All Analysis Variables to Export"

    === "Python"

        ```python
        #Select all analysis variables in EV File Export Properties
        EvApp.Exec("Ev File | Properties ExportAnalysisVariables = | All")
        ```

    === "R"

        ```r
        #Select all analysis variables in EV File Export Properties
        EvApp$Exec("Ev File | Properties ExportAnalysisVariables = | All")
        ```

## Exporting

To export acoustic data from Echoview, use available [`COM` methods for the "EvVariableAcoustic" collection](https://support.echoview.com/WebHelp/How_To/Run_Echoview_Using_Scripts/COM_Objects/COM_object_EvVariableAcoustic.htm).

!!! example "EXAMPLE 1: Export Sv Variable to ICES SONAR-netCDF4 Format"
    
    === "Python"

        ```python
        # Create a COM object for the acoustic variable "Fileset 1: Sv pings T1"
        svraw = EvFile.Variables.FindByName("Fileset 1: Sv pings T1")

        # Export raw Sv data to ICES SONAR-netCDF4 file "rawsv.nc" in the current directory
        import os
        svraw.ExportICESSONARNetCDF4(os.path.join(os.getcwd(),"rawsv.nc"))
        ```

    === "R"

        ```r
        # Create a COM object for the acoustic variable "Fileset 1: Sv pings T1"
        svraw <- EvFile$Variables$FindByName("Fileset 1: Sv pings T1")

        # Export raw Sv data to ICES SONAR-netCDF4 file "rawsv.nc" in the working directory
        import os
        svraw$ExportICESSONARNetCDF4(paste0(getwd(),"/rawsv.nc"))
        ```

!!! example "EXAMPLE 2: Export Sv Variable Integrated by Cells"
    Before exporting acoustic data integrated by cells, configure a display and analysis grid in the acoustic variable properties.

    === "Python"

        ```python
        # Use the command interface to set a 10 m horizontal distance x 10 m vertical depth referenced to water surface grid
        EvApp.Exec("Fileset 1: Sv pings T1 | Properties GridXAxis = | GPSDistanceM | "
           "Properties GridXAxisSpacingInMeters = | 10 | "
           "Properties GridYAxisReference = | WaterSurface | "
           "Properties GridYAxisSpacing = | 10")
        
        # Create a COM object for the acoustic variable "Fileset 1: Sv pings T1"
        svraw = EvFile.Variables.FindByName("Fileset 1: Sv pings T1")

        # Export raw Sv data integrated by cells to "rawsv10x10.csv" in the current directory
        import os
        svraw.ExportIntegrationByCellsAll(os.path.join(os.getcwd(),"rawsv10x10.csv"))        
        ```

    === "R"

        ```r
        # Use the command interface to set a 10 m horizontal distance x 10 m vertical depth referenced to water surface grid
        EvApp$Exec("Fileset 1: Sv pings T1 | Properties GridXAxis = | GPSDistanceM | "
           "Properties GridXAxisSpacingInMeters = | 10 | "
           "Properties GridYAxisReference = | WaterSurface | "
           "Properties GridYAxisSpacing = | 10")
        
        # Create a COM object for the acoustic variable "Fileset 1: Sv pings T1"
        svraw <- EvFile$Variables$FindByName("Fileset 1: Sv pings T1")

        # Export raw Sv data integrated by cells to "rawsv10x10.csv" in the working directory
        svraw$ExportIntegrationByCellsAll(paste0(getwd(),"/rawsv10x10.csv"))        
        ```

!!! example "EXAMPLE 3: Export Sv Variable Integrated by Regions"
    See Example 1 under [Detection Algorithms](regions.md) for the creation/definition of the region class "schools".

    === "Python"

        ```python
        # Create a COM object for the acoustic variable "Fileset 1: Sv pings T1"
        svraw = EvFile.Variables.FindByName("Fileset 1: Sv pings T1")

        # Create a COM object for the region class "schools"
        schools = EvFile.RegionClasses.FindByName("schools")
        
        # Export raw Sv data integrated by regions in the class "schools" to "rawsvschools.csv" in the current directory
        import os
        svraw.ExportIntegrationByRegions(os.path.join(os.getcwd(),"rawsvschools.csv"),schools)
        ```

    === "R"

        ```r
        # Create a COM object for the acoustic variable "Fileset 1: Sv pings T1"
        svraw <- EvFile$Variables$FindByName("Fileset 1: Sv pings T1")

        # Create a COM object for the region class "schools"
        schools <- EvFile$RegionClasses$FindByName("schools")
        
        # Export raw Sv data integrated by regions in the class "schools" to "rawsvschools.csv" in the working directory
        svraw$ExportIntegrationByRegions(paste0(getwd(),"/rawsvschools.csv"),schools)
        ```
