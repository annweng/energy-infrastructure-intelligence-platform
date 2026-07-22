import geopandas as gpd


def transform_wells(gdf: gpd.GeoDataFrame):

    wells = gdf.rename(
        columns={
            "API": "api_number",
            "Operator": "operator_name",
            "Well_Name": "well_name",
            "Facil_Stat": "status",
            "Latitude": "latitude",
            "Longitude": "longitude",
            "geometry": "geom",
        }
    )

    wells = wells[
        [
            "api_number",
            "well_name",
            "operator_name",
            "status",
            "latitude",
            "longitude",
            "geom",
        ]
    ]

    wells = wells.set_geometry("geom")

    wells = wells.to_crs(epsg=4326)

    # Update latitude and longitude from the transformed geometry
    wells["longitude"] = wells.geometry.x
    wells["latitude"] = wells.geometry.y

    print()

    print("Transformed columns:")

    print(wells.columns.tolist())

    print()

    print(wells.head())

    return wells