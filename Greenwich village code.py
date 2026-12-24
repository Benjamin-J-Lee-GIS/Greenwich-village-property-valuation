fn_city = 'C:/Users/jsl63/Downloads/nyc_mappluto_26v1_arc_shp/MapPLUTO.shp'
iface.addVectorLayer(fn_city, '', 'ogr')

layer = iface.activeLayer()
layer.setSubsetString("Borough = 'MN' AND LandUse IN ('01', '02', '03') AND HistDist LIKE '%Greenwich%'")

