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

## Importing Regions

## Exporting Regions
