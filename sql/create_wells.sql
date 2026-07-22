CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE IF NOT EXISTS wells (

    id SERIAL PRIMARY KEY,

    api_number VARCHAR(25),

    well_name TEXT,

    operator_name TEXT,

    state CHAR(2),

    county TEXT,

    basin TEXT,

    status TEXT,

    latitude DOUBLE PRECISION,

    longitude DOUBLE PRECISION,

    geom geometry(Point,4326)

);

CREATE INDEX idx_wells_geom
ON wells
USING GIST (geom);