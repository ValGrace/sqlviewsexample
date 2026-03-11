drop table nasa_lance.nasa_lance_staging;

create table nasa_lance.nasa_lance_staging (
	latitude FLOAT8,
    longitude FLOAT8,
    bright_ti4 FLOAT8,
    scan FLOAT8,
    track FLOAT8,
    acq_date DATE,
    acq_time TEXT,
    satellite TEXT,
    instrument TEXT,
    confidence TEXT,
    version TEXT,
    bright_ti5 FLOAT8,
    frp FLOAT8,
    daynight TEXT
);

drop materialized view nairobi_flood_hotspots;
create materialized view nasa_lance_hotspots AS 
select 
latitude, longitude, bright_ti4 as temperature, confidence,
(acq_date + (left(acq_time, 2) || ':' || right(acq_time, 2))::interval) as detection_time
from nasa_lance.nasa_lance_staging;

select * from nasa_lance_hotspots;
refresh materialized view nasa_lance_hotspots;


select * from nasa_lance.nasa_lance_staging;



create index idx_lat_lon on nasa_lance_staging (latitude, longitude);
