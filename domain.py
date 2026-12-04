from datetime import date
TITLE = 'MerTerre · Cleanup operations'
INTRO = 'Plan cleanups, record completed weigh-ins and locate sites that need attention.'
FIELDS = [('date','Action date','date',None), ('location','Location','text',None), ('category','Waste type','select',['Plastic','Glass','Metal','Cigarette butts','Mixed']), ('status','Status','select',['Planned','Completed']), ('weight','Measured weight (kg)','number',(0,100000)), ('hours','Team work hours','number',(0,100000)), ('lat','Latitude','number',(-90,90)), ('lon','Longitude','number',(-180,180))]
METHOD = 'Removed kg = sum of weigh-ins from completed actions. Kg/h = completed kg / total team work hours on completed actions. Planned actions do not count as impact; map points are distinct locations in the selected period. No biodiversity or emissions estimates.'
IMAGE_WORKFLOW = False
def validate_business(row):
    if row['status'] == 'Completed':
        if row['date'] > date.today().isoformat():
            raise ValueError('Completed cleanups cannot have future dates.')
        if row['hours'] <= 0:
            raise ValueError('Enter team work hours for a completed cleanup.')
    elif row['weight'] != 0:
        raise ValueError('A planned cleanup cannot record removed weight.')
def measure(row):
    return row['weight'] if row['status'] == 'Completed' else 0
def metrics(rows):
    done = [r for r in rows if r['status'] == 'Completed']
    weight = sum(r['weight'] for r in done)
    hours = sum(r['hours'] for r in done)
    return [('Removed', f'{weight:.1f} kg'), ('Completed actions', str(len(done))), ('Planned', str(len(rows)-len(done))), ('Productivity', f'{weight/hours:.1f} kg/h' if hours else '—')]
def map_rows(rows):
    return [{'lat':r['lat'], 'lon':r['lon']} for r in rows]
MEASURE_LABEL = 'Removed waste (kg)'
DEMO = [dict(date=date.today().isoformat(), location='Example beach A', category='Plastic', status='Completed', weight=42.0, hours=12.0, lat=43.2556, lon=5.3730),dict(date=date.today().isoformat(), location='Example beach B', category='Mixed', status='Planned', weight=0.0, hours=0.0, lat=43.2951, lon=5.3744)]

# Normalize historic Portuguese enum values when reading legacy SQLite/CSV data.
LEGACY_VALUES = {'status': {'Planejada': 'Planned', 'Concluída': 'Completed'}, 'category': {'Plástico': 'Plastic', 'Vidro': 'Glass', 'Bitucas': 'Cigarette butts', 'Misto': 'Mixed'}}
