# Creating, Exporting, and Importing Regions in Echoview

Regions are used to classify, exclude, or otherwise annotate datapoints with similar characteristics in Echoview. Like lines, Echoview regions can be created, exported, and imported through scripting.

## Creating Region Classes

Before creating regions, it's useful to create a region class. This is the category that your regions will be grouped under and the name that will be referenced to create, export, and/or import your regions.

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

There are three ways to define new regions to an echogram:

1. Manually define regions in Echoview using a selection tool,
2. Detect regions using algorithms such as `DetectSchools` or `DetectFishTracks`, or
3. Import regions created outside of Echoview.

!!! example "EXAMPLE 1: Define Regions Through the School Detection Algorithm"

!!! example "EXAMPLE 2: Define Regions Through the Fish Track Detection Algorithm"

!!! example "EXAMPLE 3: Import Regions Defined Outside of Echoview"


## Exporting Regions
