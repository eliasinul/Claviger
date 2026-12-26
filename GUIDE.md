# Guide to my data services

Written by `./el_claviger.py book` from `registry.yaml`. Edit that file, not this one.

| Service | Key | Data |
|---|---|---|
| [coders](#coders) | `keys/coders_api.yaml` | generators, storage, existing hydro and generic generation costs (supply); substations and transmission lines, with voltage, length and seasonal ratings (network) |
| [edh](#edh) | `keys/edh_api.yaml` | ERA5 hourly single levels (reanalysis-era5-single-levels-v0.zarr) for atlite wind and solar cutouts |
| [cds](#cds) | `keys/cdsapirc` | ERA5 hourly fields for cutouts, through a request queue |
| [clms](#clms) | `keys/clc_api.json` | CORINE Land Cover raster, requested through the @datarequest_post endpoint |
| [zotero](#zotero) | `keys/zotero_api.yaml` | personal reference library; collections under PhD_Thesis, exported to references.bib and references.json |
| [gdrive](#gdrive) | `keys/gdrive.yaml` | prepared weather cutout BC_2024.nc |
| [eia](#eia) | not held | US energy statistics |
| [gurobi](#gurobi) | `keys/gurobi.lic` | solver licence; not a data source |
| [github](#github) | `keys/git-credentials` | code repositories; not a data source |
| [rclone](#rclone) | `keys/rclone.conf` | files on the SFTP server |
| [ssh](#ssh) | `keys/id_rsa` | remote logins; not a data source |
| [gwa](#gwa) | none needed | wind speed at 100 m; capacity factor by IEC class; extreme-load class rasters |
| [atb](#atb) | none needed | wind and solar capital and operating costs; 2024 edition |
| [oep](#oep) | none needed | wind turbine library; including power curves |
| [gaez](#gaez) | none needed | land resource rasters; terrain slope; exclusion areas |
| [worldpop](#worldpop) | none needed | population density and count at 1 km |
| [eccc](#eccc) | none needed | Canadian Protected and Conserved Areas Database; daily hydrometric observations |
| [dem](#dem) | none needed | elevation at 30 m and 90 m |
| [osm](#osm) | none needed | power lines; substations and other map features |
| [bcgov](#bcgov) | none needed | Agricultural Land Reserve; community energy and emissions inventory |
| [bchydro](#bchydro) | none needed | balancing authority load; transmission system map |
| [nrcan](#nrcan) | none needed | Canadian wind turbine database; 2020 land cover |
| [hydrosheds](#hydrosheds) | none needed | HydroBASINS drainage basins |
| [dataverse](#dataverse) | none needed | cropping intensity at 30 m for 2016-2018; tiles N30E080 and N30E090 |
| [worldbank](#worldbank) | none needed | inputs retrieved by the pypsa-eur workflow |
| [eurostat](#eurostat) | none needed | household energy use; nrg_d_hhq |
| [zenodo](#zenodo) | `keys/zenodo_api.yaml` | archived datasets retrieved by the pypsa-eur workflow; my own dataset and code deposits |
| [openalex](#openalex) | none needed | literature search records |
| [gadm](#gadm) | none needed | country, province and district boundaries |
| [gsa](#gsa) | none needed | solar resource and photovoltaic output maps by country |
| [wdpa](#wdpa) | none needed | protected area boundaries and IUCN categories |
| [worldcover](#worldcover) | none needed | global land cover at 10 m, 2021 edition |
| [hydat](#hydat) | none needed | historical river flow and water level at Canadian stations, as one SQLite file |
| [statcan](#statcan) | none needed | monthly electricity generation (table 25-10-0015); population by province (table 17-10-0009) |

## coders

CODERS (Canadian Open-source Database for Energy Research and Systems modelling). Documentation: <https://coders.cme-emh.ca/>

Get or replace the key: <https://auth.sesit.ca/if/flow/api-user-signup/>

Key is sent as: query parameter ?key=`<key>`

**How to use**

- RESource and PyPSA_BC read credentials/coders_api.yaml by themselves; run the workflow normally.
- In Python: requests.get("https://api.sesit.ca/generators", params={"province": "BC", "key": claviger_key("coders")})
- Table names: the /tables address lists them.

**Data used**

- generators, storage, existing hydro and generic generation costs (supply)
- substations and transmission lines, with voltage, length and seasonal ratings (network)

**Used by**

- RESource: grid nodes and lines for BC grid proximity; falls back to OpenStreetMap without a key
- PyPSA_BC: base network and supply tables (config/coders.yaml, coders pull)
- BC_Combined_Modelling, BC_Nexus, Fleet_Electrification: earlier configurations

**Notes**

- Use http(s)://api.sesit.ca; sesit.dev and 206.12.95.102 are marked deprecated in PyPSA_BC.
- Subject to an agreement with the data owners (RESource CAN config). Do not redistribute the tables.

## edh

Earth Data Hub (Destination Earth), ERA5 as Zarr. Documentation: <https://earthdatahub.destine.eu/docs/data-access.html>

Get or replace the key: <https://earthdatahub.destine.eu/account-settings>

**How to use**

- In a RESource config set weather.cutout.module: era5-edh, then run the workflow.
- Check it from PyPSA_BC: uv run python -m pypsa_bc.edh --check
- Other programs: ./el_claviger.py run edh -- python job.py

**Data used**

- ERA5 hourly single levels (reanalysis-era5-single-levels-v0.zarr) for atlite wind and solar cutouts

**Used by**

- RESource: default weather source, weather.cutout.module: era5-edh
- PyPSA_BC: cutout.module: [era5-edh] in config/params.yaml

**Notes**

- No request queue, unlike CDS. Neither project falls back from one to the other.

## cds

Copernicus Climate Data Store (ERA5). Documentation: <https://cds.climate.copernicus.eu/how-to-api>

Get or replace the key: <https://cds.climate.copernicus.eu/how-to-api>

**How to use**

- In a RESource config set weather.cutout.module: era5.
- In Python: cdsapi.Client() finds ~/.cdsapirc; for the vault copy use ./el_claviger.py run cds -- python job.py

**Data used**

- ERA5 hourly fields for cutouts, through a request queue

**Used by**

- RESource: optional weather source, weather.cutout.module: era5
- PyPSA_BC: optional, cutout.module: [era5]

**Notes**

- The ERA5 licence must be accepted in the CDS portal first.
- The cdsapi client reads ~/.cdsapirc, or the file named by CDSAPI_RC. The vault holds a copy.

## clms

Copernicus Land Monitoring Service (CORINE Land Cover). Documentation: <https://land.copernicus.eu/>

Key is sent as: private key signs a token request to land.copernicus.eu/@@oauth2-token

**How to use**

- Sign a token request with the private key (RS256; claims iss=client_id, sub=user_id, aud=token_uri) and post it to token_uri.
- Send the returned token as "Authorization: Bearer `<token>`" to https://land.copernicus.eu/api/@datarequest_post with the DatasetID.
- Worked example: WB-OEMC/models/RESource/notebooks/CorineLandCover_CLC/CLC_playground.ipynb. It prints the access token; clear that output before sharing.

**Data used**

- CORINE Land Cover raster, requested through the @datarequest_post endpoint

**Used by**

- VRE_studies_WB6: land cover for the Western Balkans land availability layers
- WB-OEMC: CLC_playground.ipynb download notebook

**Notes**

- Finished downloads are served from copernicus-fme.eea.europa.eu links.

## zotero

Zotero web API. Documentation: <https://www.zotero.org/support/dev/web_api/v3/start>

Get or replace the key: <https://www.zotero.org/settings/keys>

Key is sent as: Zotero-API-Key header

**How to use**

- Report only: uv run python -m RESource.zotero_sync --paper `<name>`
- Write to the library: add --apply

**Data used**

- personal reference library; collections under PhD_Thesis, exported to references.bib and references.json

**Used by**

- RESource: src/RESource/zotero_sync.py, config/zotero.yaml
- PyPSA_BC: workflow/scripts/documentation/zotero_sync.py

**Notes**

- The sync writes to the library only with --apply.

## gdrive

Google Drive signed download links. Documentation: <https://drive.google.com/>

**How to use**

- Download: open the link in keys/gdrive.yaml, or pass it to curl -L -o BC_2024.nc.

**Data used**

- prepared weather cutout BC_2024.nc

**Used by**

- RESource: file kept in credentials/; no code reads it at present

**Notes**

- A signed link may expire. Copy a fresh one from Drive if the download fails.

## eia

US Energy Information Administration open data. Documentation: <https://www.eia.gov/opendata/documentation.php>

Get or replace the key: <https://www.eia.gov/opendata/register.php>

**How to use**

- Get a key, save it as keys/eia_api.yaml, and add file and format: bare to this entry.
- Address: https://api.eia.gov/v2/ followed by the route and api_key=`<key>`.

**Data used**

- US energy statistics

**Used by**

- pypsa-gsa (cloned from DeltaE): workflow/scripts/eia.py

**Notes**

- No key of yours was found in the work folder.

## gurobi

Gurobi solver licence. Documentation: <https://www.gurobi.com/>

Get or replace the key: <https://portal.gurobi.com/>

**How to use**

- Default: any Gurobi program finds ~/gurobi.lic.
- With the vault copy: ./el_claviger.py run gurobi -- python solve.py

**Data used**

- solver licence
- not a data source

**Used by**

- PyPSA_BC, BC_Nexus, BC_Combined_Modelling, WB-OEMC, Fleet_Electrification: optimisation models

**Notes**

- Tied to one computer and user (HOSTNAME, HOSTID, USERNAME). Another computer needs its own licence.
- Gurobi reads ~/gurobi.lic, or the file named by GRB_LICENSE_FILE. The vault holds a copy.
- The 90-byte gurobi.lic files inside Python environments are the restricted licence shipped with the package.

## github

GitHub login used by git. Documentation: <https://docs.github.com/en/authentication>

Get or replace the key: <https://github.com/settings/tokens>

**How to use**

- git push and git pull read it through credential.helper=store; nothing else is needed.

**Data used**

- code repositories; not a data source

**Used by**

- all projects: push and pull

**Notes**

- Git keeps using ~/.git-credentials. The vault holds a copy; status says when it is out of date.

## rclone

rclone remote "myremote" (SFTP server). Documentation: <https://rclone.org/sftp/>

**How to use**

- List files: rclone lsd myremote:
- Copy files: rclone copy myremote:`<folder>` `<local folder>`

**Data used**

- files on the SFTP server

**Notes**

- rclone keeps using its own file. The vault holds a copy; status says when it is out of date.
- RESource google_drive.py needs a Google Drive remote; this file defines only an SFTP one.

## ssh

SSH key of this computer. Documentation: <https://www.openssh.com/manual.html>

**How to use**

- ssh and git over SSH use it by default.

**Data used**

- remote logins; not a data source

**Notes**

- ssh keeps using ~/.ssh/id_rsa. The vault holds a copy as a backup; prefer a new key on each new computer.

## gwa

Global Wind Atlas. Documentation: <https://globalwindatlas.info/>

**Data used**

- wind speed at 100 m
- capacity factor by IEC class
- extreme-load class rasters

**Used by**

- RESource: wind resource correction and turbine class
- PyPSA_BC: wind speed raster

## atb

NREL Annual Technology Baseline. Documentation: <https://atb.nrel.gov/>

**Data used**

- wind and solar capital and operating costs
- 2024 edition

**Used by**

- RESource: screening cost of energy

## oep

Open Energy Platform. Documentation: <https://openenergy-platform.org/>

**Data used**

- wind turbine library
- including power curves

**Used by**

- RESource: turbine selection

## gaez

FAO Global Agro-Ecological Zones. Documentation: <https://gaez.fao.org/>

**Data used**

- land resource rasters
- terrain slope
- exclusion areas

**Used by**

- RESource: land availability

## worldpop

WorldPop. Documentation: <https://www.worldpop.org/>

**Data used**

- population density and count at 1 km

**Used by**

- RESource: population layers

## eccc

Environment and Climate Change Canada. Documentation: <https://api.weather.gc.ca/>

**Data used**

- Canadian Protected and Conserved Areas Database
- daily hydrometric observations

**Used by**

- RESource: conservation exclusions
- PyPSA_BC: hydro cascade checks

## dem

Copernicus DEM (public S3 buckets). Documentation: <https://registry.opendata.aws/copernicus-dem/>

**Data used**

- elevation at 30 m and 90 m

## osm

OpenStreetMap Overpass. Documentation: <https://wiki.openstreetmap.org/wiki/Overpass_API>

**Data used**

- power lines
- substations and other map features

**Used by**

- RESource: grid fallback when CODERS is not available

## bcgov

BC Government and Agricultural Land Commission. Documentation: <https://www.alc.gov.bc.ca/alr-maps/>

**Data used**

- Agricultural Land Reserve
- community energy and emissions inventory

**Used by**

- RESource: ALR exclusion and community energy data

## bchydro

BC Hydro published documents. Documentation: <https://www.bchydro.com/>

**Data used**

- balancing authority load
- transmission system map

**Used by**

- PyPSA_BC: hourly load

## nrcan

Natural Resources Canada. Documentation: <https://open.canada.ca/>

**Data used**

- Canadian wind turbine database
- 2020 land cover

**Used by**

- RESource: land cover
- PyPSA_BC: existing wind farms

## hydrosheds

HydroSHEDS. Documentation: <https://www.hydrosheds.org/>

**Data used**

- HydroBASINS drainage basins

**Used by**

- PyPSA_BC: hydro inflow basins

## dataverse

Harvard Dataverse. Documentation: <https://dataverse.harvard.edu/>

**Data used**

- cropping intensity at 30 m for 2016-2018
- tiles N30E080 and N30E090

**Used by**

- VRE_studies_BGD: cropland screening scenarios

## worldbank

World Bank API. Documentation: <https://datahelpdesk.worldbank.org/knowledgebase/articles/889392>

**Data used**

- inputs retrieved by the pypsa-eur workflow

**Used by**

- WB-OEMC: models/pypsa-eur/rules/retrieve.smk

## eurostat

Eurostat. Documentation: <https://ec.europa.eu/eurostat>

**Data used**

- household energy use
- nrg_d_hhq

**Used by**

- WB-OEMC: models/pypsa-eur/scripts/retrieve_eurostat_household_data.py

## zenodo

Zenodo. Documentation: <https://developers.zenodo.org/>

Get or replace the key: <https://zenodo.org/account/settings/applications/tokens/new/>

Key is sent as: header Authorization: Bearer `<key>`

**How to use**

- Upload: ./el_claviger.py run zenodo -- python my_upload.py, which reads the ZENODO_TOKEN variable.
- Create a draft, upload files to its bucket link, check it on the website, then publish there.

**Data used**

- archived datasets retrieved by the pypsa-eur workflow
- my own dataset and code deposits

**Used by**

- WB-OEMC: models/pypsa-eur/scripts/_helpers.py

**Notes**

- Downloading public records needs no key; the key is for uploads and drafts.
- Published files cannot be changed; a correction needs a new version with its own DOI.

## openalex

OpenAlex. Documentation: <https://docs.openalex.org/>

**Data used**

- literature search records

**Used by**

- VRE_studies_BGD: literature check

## gadm

GADM (Database of Global Administrative Areas). Documentation: <https://gadm.org/data.html>

**Data used**

- country, province and district boundaries

**Used by**

- RESource: region boundaries
- PyPSA_BC: administrative boundaries

**Notes**

- Non-commercial use only. No redistribution without permission, see https://gadm.org/license.html

## gsa

Global Solar Atlas. Documentation: <https://globalsolaratlas.info/support/methodology>

**Data used**

- solar resource and photovoltaic output maps by country

**Used by**

- RESource: manual cross-check of solar capacity factor maps; not read by the workflow yet

## wdpa

World Database on Protected Areas (WDPA), Protected Planet. Documentation: <https://www.protectedplanet.net/>

**Data used**

- protected area boundaries and IUCN categories

**Used by**

- RESource: conservation exclusions outside Canada
- VRE_studies_WB6: conservation exclusions

**Notes**

- No commercial use without written permission, see https://www.protectedplanet.net/en/legal

## worldcover

ESA WorldCover (European Space Agency). Documentation: <https://esa-worldcover.org/>

**Data used**

- global land cover at 10 m, 2021 edition

**Used by**

- VRE_studies_BGD: land availability and cropland scenarios
- RESource: terrain type for grid routing

**Notes**

- Tiles are downloaded by hand for VRE_studies_BGD.

## hydat

HYDAT, National Water Data Archive (Water Survey of Canada). Documentation: <https://wateroffice.ec.gc.ca/>

**Data used**

- historical river flow and water level at Canadian stations, as one SQLite file

**Used by**

- PyPSA_BC: river flow checks in the hydro cascade studies

**Notes**

- The download file name contains its release date, so an old link can stop working.

## statcan

Statistics Canada. Documentation: <https://www150.statcan.gc.ca/n1/en/type/data>

**Data used**

- monthly electricity generation (table 25-10-0015)
- population by province (table 17-10-0009)

**Used by**

- PyPSA_BC: generation and wind energy calibration
