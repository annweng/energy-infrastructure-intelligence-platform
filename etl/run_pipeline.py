from config import COLORADO_WELLS_DIR

from extract import load_shapefile

from transform import transform_wells

from load import load_to_postgis


def main():

    print()

    print("Energy Infrastructure Intelligence Platform")

    print("-------------------------------------------")

    gdf = load_shapefile(COLORADO_WELLS_DIR)

    gdf = transform_wells(gdf)

    load_to_postgis(gdf)


if __name__ == "__main__":

    main()