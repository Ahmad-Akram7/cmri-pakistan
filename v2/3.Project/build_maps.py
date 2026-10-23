#!/usr/bin/env python3
"""Standalone PyQGIS map generator, QGIS 3.44.
Inside QGIS Console: import runpy; runpy.run_path('/path/build_maps.py', run_name='__main__')
Edit defaults below before use. Outside QGIS, use the QGIS Python environment:
QT_QPA_PLATFORM=offscreen python build_maps.py --csv Processed.csv --boundaries pakistan_adm2.shp --output-dir figures
qgis_process cannot run an arbitrary Python file directly; use this script in the QGIS console or QGIS Python.
"""
import argparse,csv,math,os
from pathlib import Path
from qgis.core import *
from qgis.PyQt.QtCore import Qt,QVariant
from qgis.PyQt.QtGui import QColor,QFont
CSV_DEFAULT=r'/media/ghost/New Volume/Professional/PAPERS/CMRI Paper/v3/Processed.csv'
BOUNDARY_DEFAULT=r'/media/ghost/New Volume/Professional/PAPERS/CMRI Paper/CMRI PAPER v2/2.Processed/CMRI_Results.gpkg'
OUT_DEFAULT=r'/media/ghost/New Volume/Professional/PAPERS/CMRI Paper/CMRI PAPER v2/3.Project'
# Download/extract Admin-2 polygons if not using the existing project geometry:
# https://data.humdata.org/dataset/pakistan-administrative-level-0-1-2-and-3-boundary-polygons-lines-and-central-places

def main():
 parser=argparse.ArgumentParser(); parser.add_argument('--csv',default=CSV_DEFAULT); parser.add_argument('--boundaries',default=BOUNDARY_DEFAULT); parser.add_argument('--boundary-key'); parser.add_argument('--output-dir',default=OUT_DEFAULT); parser.add_argument('--overwrite',action='store_true'); args,_=parser.parse_known_args()
 app=QgsApplication.instance(); ownapp=app is None
 if ownapp: app=QgsApplication([],False); app.initQgis()
 project=QgsProject.instance(); out=Path(args.output_dir); out.mkdir(parents=True,exist_ok=True)
 with open(args.csv,newline='',encoding='utf-8-sig') as handle: records=list(csv.DictReader(handle))
 nums=['CMRI','Hazard','Exposure','Vulnerability']; required=['adm2_name_x','adm1_name_x','Risk_Class']+nums
 if not records or any(c not in records[0] for c in required): raise ValueError('Missing CSV fields: '+str(required))
 lookup={r['adm2_name_x']:r for r in records}
 if len(lookup)!=len(records): raise ValueError('Duplicate CSV district names: use official code joins instead')
 for r in records:
  for c in nums:
   if not math.isfinite(float(r[c])): raise ValueError('Nonfinite '+c)
 source=QgsVectorLayer(args.boundaries,'Pakistan Admin-2 source','ogr')
 if not source.isValid() or not source.crs().isValid(): raise ValueError('Invalid boundary source or CRS: '+args.boundaries)
 key=args.boundary_key or next((k for k in ['ADM2_EN','adm2_name_x','ADM2_NAME','district'] if source.fields().indexFromName(k)>=0),None)
 if key is None: raise ValueError('Cannot find ADM2_EN or equivalent district key; pass --boundary-key')
 geometries={}; duplicates=[]
 for f in source.getFeatures():
  name=str(f[key])
  if name in geometries: duplicates.append(name)
  geometries[name]=QgsGeometry(f.geometry())
 if duplicates: raise ValueError('Duplicate boundary district names: '+str(duplicates))
 missing=set(lookup)-set(geometries)
 extra=set(geometries)-set(lookup)
 if missing or extra: raise ValueError('Join mismatch; CSV without geometry: '+str(sorted(missing))+'; polygons without CSV: '+str(sorted(extra)))
 if len(lookup)!=160: raise ValueError('Expected 160 joined districts, found '+str(len(lookup)))
 group=project.layerTreeRoot().addGroup('Manuscript maps'); style=QgsStyle.defaultStyle(); target=QgsCoordinateReferenceSystem('EPSG:32642')
 trans=QgsCoordinateTransform(source.crs(),target,project); extent=trans.transformBoundingBox(source.extent()); extent.scale(1.015); mw=177.; mh=mw*extent.height()/extent.width(); pw=228.6; ph=mh+62
 arrow=next((str(Path(p)/'arrows'/'NorthArrow_02.svg') for p in QgsApplication.svgPaths() if (Path(p)/'arrows'/'NorthArrow_02.svg').exists()),None)
 if not arrow: raise RuntimeError('No QGIS north arrow SVG found')
 specs=[('CMRI','District-Level Climate Migration Risk Index (CMRI), Pakistan','YlOrRd','Figure5_CMRI_Map.png'),('Hazard','District-Level Hazard Component of the CMRI, Pakistan','YlOrRd','Figure7_Hazard_Map.png'),('Exposure','District-Level Exposure Component of the CMRI, Pakistan','YlGnBu','Figure8_Exposure_Map.png'),('Vulnerability','District-Level Vulnerability Component of the CMRI, Pakistan','PuRd','Figure9_Vulnerability_Map.png')]
 def label(lay,text,x,y,w,h,size=8,bold=False,center=False):
  item=QgsLayoutItemLabel(lay); item.setText(text); ft=QFont('DejaVu Serif',size); ft.setBold(bold); item.setFont(ft)
  if center: item.setHAlign(Qt.AlignHCenter)
  item.setVAlign(Qt.AlignVCenter); lay.addLayoutItem(item); item.attemptMove(QgsLayoutPoint(x,y)); item.attemptResize(QgsLayoutSize(w,h)); return item
 for field,title,rampname,filename in specs:
  path=out/filename
  if path.exists() and not args.overwrite: raise FileExistsError(f'{path}: choose a new output folder or --overwrite')
  lyr=QgsVectorLayer('MultiPolygon?crs='+source.crs().authid(),field+' manuscript map','memory'); pr=lyr.dataProvider(); pr.addAttributes([QgsField('District',QVariant.String),QgsField('Province',QVariant.String),QgsField('Risk Class',QVariant.String)]+[QgsField(c,QVariant.Double) for c in nums]); lyr.updateFields(); feats=[]
  for name,r in lookup.items():
   f=QgsFeature(lyr.fields()); f.setGeometry(geometries[name]); f.setAttributes([name,r['adm1_name_x'],r['Risk_Class']]+[float(r[c]) for c in nums]); feats.append(f)
  pr.addFeatures(feats); lyr.updateExtents(); ramp=style.colorRamp(rampname)
  if ramp is None: raise ValueError('Missing QGIS color ramp '+rampname)
  if field=='CMRI':
   cats=[]
   for i,risk in enumerate(['Very Low','Low','Moderate','High','Very High']):
    sym=QgsFillSymbol.createSimple({'color':ramp.color(.15+.75*i/4).name(),'outline_color':'#777777','outline_width':'0.10'}); cats.append(QgsRendererCategory(risk,sym,risk))
   lyr.setRenderer(QgsCategorizedSymbolRenderer('Risk Class',cats))
  else:
   rr=[]
   for i in range(5):
    lo=i/5; hi=(i+1)/5; sym=QgsFillSymbol.createSimple({'color':ramp.color((i+.5)/5).name(),'outline_color':'#777777','outline_width':'0.10'}); rr.append(QgsRendererRange(lo,hi,sym,f'{lo:.1f}–{hi:.1f}'))
   lyr.setRenderer(QgsGraduatedSymbolRenderer(field,rr))
  project.addMapLayer(lyr,False); group.addLayer(lyr).setItemVisibilityChecked(False)
  lay=QgsPrintLayout(project); lay.initializeDefaults(); lay.setName(field+' manuscript figure'); lay.pageCollection().pages()[0].setPageSize(QgsLayoutSize(pw,ph)); lay.renderContext().setDpi(300); label(lay,title.replace(', Pakistan',',\nPakistan'),7,3,pw-14,19,11,True,True)
  mp=QgsLayoutItemMap(lay); mp.setId('District map'); lay.addLayoutItem(mp); mp.attemptMove(QgsLayoutPoint(7,24)); mp.attemptResize(QgsLayoutSize(mw,mh)); mp.setCrs(target); mp.setLayers([lyr]); mp.setKeepLayerSet(True); mp.setKeepLayerStyles(True); mp.zoomToExtent(extent)
  legend=QgsLayoutItemLegend(lay); lay.addLayoutItem(legend); legend.setLinkedMap(mp); legend.setAutoUpdateModel(False); legend.model().rootGroup().clear(); legend.model().rootGroup().addLayer(lyr); legend.setTitle('Risk Class' if field=='CMRI' else field); legend.setStyleFont(QgsLegendStyle.Title,QFont('DejaVu Serif',9)); legend.setStyleFont(QgsLegendStyle.Subgroup,QFont('DejaVu Serif',7)); legend.setStyleFont(QgsLegendStyle.SymbolLabel,QFont('DejaVu Serif',8)); legend.attemptMove(QgsLayoutPoint(188,63)); legend.model().rootGroup().findLayer(lyr.id()).setCustomProperty('legend/title-label',' ')
  pic=QgsLayoutItemPicture(lay); lay.addLayoutItem(pic); pic.attemptMove(QgsLayoutPoint(197,27)); pic.attemptResize(QgsLayoutSize(16,28)); pic.setPicturePath(arrow); pic.setLinkedMap(mp)
  sb=QgsLayoutItemScaleBar(lay); sb.setStyle('Single Box'); sb.setLinkedMap(mp); sb.setUnits(Qgis.DistanceUnit.Kilometers); sb.setUnitsPerSegment(100); sb.setNumberOfSegments(2); sb.setNumberOfSegmentsLeft(0); sb.setUnitLabel('km'); sb.setFont(QFont('DejaVu Serif',8)); sb.setHeight(1.6); lay.addLayoutItem(sb); sb.attemptMove(QgsLayoutPoint(11,24+mh-11))
  label(lay,'Data CRS: EPSG:4326\nMap: UTM 42N',186,115,37,14,7)
  disc=label(lay,'Map lines delineate study areas and do not necessarily depict accepted national boundaries.',7,29+mh,214,12,7); disc.setFrameEnabled(True); disc.setBackgroundEnabled(True)
  label(lay,'Data sources: author compilation from Processed.csv; boundaries from OCHA/HDX.',7,43+mh,214,10,7); project.layoutManager().addLayout(lay)
  setting=QgsLayoutExporter.ImageExportSettings(); setting.dpi=300; code=QgsLayoutExporter(lay).exportToImage(str(path),setting)
  if code!=QgsLayoutExporter.Success: raise RuntimeError('Export failed '+filename+' code '+str(code))
  print(f'Exported {path}; {len(feats)} joined districts')
 if ownapp: app.exitQgis()
if __name__=='__main__': main()
