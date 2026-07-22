from database import get_engine


def load_to_postgis(gdf):

    engine = get_engine()

    gdf.to_postgis(
        name="wells",
        con=engine,
        if_exists="append",
        index=False
    )

    print()

    print(f"Inserted {len(gdf)} wells.")