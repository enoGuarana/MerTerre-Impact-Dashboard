from datetime import date
TITLE = 'MerTerre · Operações de limpeza'
INTRO = 'Planeje ações, registre pesagens concluídas e localize os pontos que precisam de atenção.'
FIELDS = [('date','Data da ação','date',None), ('location','Local','text',None), ('category','Tipo de resíduo','select',['Plástico','Vidro','Metal','Bitucas','Misto']), ('status','Situação','select',['Planejada','Concluída']), ('weight','Peso pesado (kg)','number',(0,100000)), ('hours','Horas de trabalho da equipe','number',(0,100000)), ('lat','Latitude','number',(-90,90)), ('lon','Longitude','number',(-180,180))]
METHOD = 'Kg removidos = soma das pesagens de ações concluídas. Kg/h = kg concluídos ÷ horas totais de trabalho da equipe nas ações concluídas. Planejadas não contam como impacto; pontos são locais distintos no período. Sem inferências sobre biodiversidade ou emissões.'
IMAGE_WORKFLOW = False
def validate_business(row):
    if row['status'] == 'Concluída':
        if row['date'] > date.today().isoformat():
            raise ValueError('Ações concluídas não podem ter data futura.')
        if row['hours'] <= 0:
            raise ValueError('Informe as horas de trabalho para uma ação concluída.')
    elif row['weight'] != 0:
        raise ValueError('Uma ação planejada não pode registrar peso já removido.')
def measure(row):
    return row['weight'] if row['status'] == 'Concluída' else 0
def metrics(rows):
    done = [r for r in rows if r['status'] == 'Concluída']
    weight = sum(r['weight'] for r in done)
    hours = sum(r['hours'] for r in done)
    return [('Removidos', f'{weight:.1f} kg'), ('Ações concluídas', str(len(done))), ('Planejadas', str(len(rows)-len(done))), ('Produtividade', f'{weight/hours:.1f} kg/h' if hours else '—')]
def map_rows(rows):
    return [{'lat':r['lat'], 'lon':r['lon']} for r in rows]
MEASURE_LABEL = 'Resíduos removidos (kg)'
DEMO = [dict(date=date.today().isoformat(), location='Praia de exemplo A', category='Plástico', status='Concluída', weight=42.0, hours=12.0, lat=43.2556, lon=5.3730),dict(date=date.today().isoformat(), location='Praia de exemplo B', category='Misto', status='Planejada', weight=0.0, hours=0.0, lat=43.2951, lon=5.3744)]
