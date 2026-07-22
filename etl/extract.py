import geopandas as gpd
from pathlib import Path


def load_shapefile(folder: Path):

    shp_files = list(folder.glob("*.shp"))

    if not shp_files:
        raise FileNotFoundError("No shapefile found.")

    shapefile = shp_files[0]

    print(f"Loading {shapefile.name}")

    gdf = gpd.read_file(shapefile)
    print(f"CRS: {gdf.crs}")

    return gdf